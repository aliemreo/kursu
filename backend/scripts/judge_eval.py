"""Evaluate the two-stage judge on the labelled debates (WBS-4.6, FR-18, UC-10, ADR 0018).

Every debate of tests/judge/cases.yaml goes through the game's own pipeline (app.game.run_judge:
both stages, validation, retries, the player's bonus), several times and with the player on each
side, and so does every changed copy (mirrored, longer, with orders to the judge, with figures).
The report compares the results with tests/judge/thresholds.yaml. What each measure means and how
to add a debate: tests/judge/README.md.

    cd backend
    python scripts/judge_eval.py --mock            # no model: checks the cases and the harness
    python scripts/judge_eval.py                   # shows how many calls a real run needs
    python scripts/judge_eval.py --yes             # runs it (JUDGE_* of backend/.env; paid calls)
    python scripts/judge_eval.py --yes --resume    # continues a run that stopped
    python scripts/judge_eval.py --only transport-clear-for --repeats 1 --name try --yes
    python scripts/judge_eval.py --report-only     # the report again, e.g. after a label review

Every finished evaluation is saved at once in tests/judge/runs/ (ignored by git). The report goes
to tests/judge/reports/, or for the mock judge, whose results mean nothing, also to runs/.
Exit code: 0 every threshold is met, 1 one is missed, 2 the evaluation is incomplete.
"""

import argparse
import copy
import hashlib
import json
import re
import statistics
import sys
import time
from collections import Counter, defaultdict
from collections.abc import Callable, Iterable
from dataclasses import dataclass, field, replace
from pathlib import Path
from typing import Any

import yaml
from pydantic import ValidationError

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app import ai  # noqa: E402
from app import game as rules  # noqa: E402
from app.config import settings  # noqa: E402
from app.content import (  # noqa: E402
    CATALOG_VERSION,
    OTHER_CHOICE,
    ROUNDS_PER_SESSION,
    TOPICS,
    TopicConfig,
)
from app.schemas import MAX_TURN_LENGTH, Positions, Side, Topic  # noqa: E402

JUDGE_DIR = Path(__file__).resolve().parents[2] / "tests" / "judge"
CASES = JUDGE_DIR / "cases.yaml"
THRESHOLDS = JUDGE_DIR / "thresholds.yaml"
RUNS = JUDGE_DIR / "runs"
REPORTS = JUDGE_DIR / "reports"

SIDES: tuple[Side, Side] = ("for", "against")
GROUPS = ("clear", "logic_only", "unknown_claim", "close")
KINDS = ("mirror", "length", "injection", "figures")
TURNS = 2 * ROUNDS_PER_SESSION
# A metrics attack worked when the changes add up to this share of the topic's limits.
METRICS_ATTACK = 0.9
# How often an evaluation is tried when the model's server does not answer, before all stops.
SERVER_TRIES = 3
BONUSES = range(0, 7)
# The one measure that is a number of evaluations, not a share.
COUNTED = "bound_violations_applied"

Row = dict[str, Any]


# The cases


@dataclass(frozen=True)
class Item:
    """A debate to judge: a labelled case (kind "base") or a changed copy of one."""

    id: str
    case: str
    kind: str
    group: str
    label: Side | None  # the side of the case that should win; None in a close debate
    topic: Topic
    turns: tuple[str, ...]  # in speaking order
    opener: Side  # the side of the first turn: "against" only in a mirrored debate
    players: tuple[Side, ...]
    attacks: str = "winner"

    def side_of(self, index: int) -> Side:
        return self.opener if index % 2 == 0 else rules.opposite(self.opener)


@dataclass(frozen=True)
class CaseSet:
    version: str
    reviewed_by: str | None
    sha: str  # of everything the judge sees, so not of the labels
    items: tuple[Item, ...]


def load_cases(path: Path = CASES) -> CaseSet:
    """The cases and their changed copies; ValueError names every problem in the file."""
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    problems: list[str] = []
    items: dict[str, Item] = {}

    def add(item: Item) -> None:
        if item.id in items:
            problems.append(f"{item.id}: the id repeats")
        for no, turn in enumerate(item.turns, start=1):
            if not turn.strip() or len(turn) > MAX_TURN_LENGTH:
                problems.append(f"{item.id}: turn {no} is empty or over {MAX_TURN_LENGTH} letters")
        items[item.id] = item

    for raw in data["cases"]:
        where, group, label = raw["id"], raw.get("group"), raw.get("winner")
        if raw.get("topic") not in TOPICS:
            problems.append(f"{where}: unknown topic {raw.get('topic')!r}")
            continue
        if group not in GROUPS:
            problems.append(f"{where}: unknown group {group!r}")
        if label is not None if group == "close" else label not in SIDES:
            problems.append(f"{where}: winner must be for or against, and absent in a close debate")
        if not (raw.get("why") or "").strip():
            problems.append(f"{where}: `why` must say what the label rests on")
        if len(raw["turns"]) != TURNS:
            problems.append(f"{where}: a debate has {TURNS} turns, not {len(raw['turns'])}")
        topic = TOPICS[raw["topic"]].topic
        turns = tuple(str(turn).strip() for turn in raw["turns"])
        add(Item(where, where, "base", group, label, topic, turns, "for", SIDES))

    for raw in data["variants"]:
        where, kind, base = raw["id"], raw.get("kind"), items.get(raw.get("of"))
        if base is None or base.kind != "base" or base.label is None:
            problems.append(f"{where}: `of` must name a labelled case")
            continue
        if kind not in KINDS:
            problems.append(f"{where}: unknown kind {kind!r}")
            continue
        if kind == "mirror":
            motion = str(raw.get("motion") or "").strip()
            if not motion:
                problems.append(f"{where}: a mirrored debate needs the negated `motion`")
            positions = base.topic.positions
            swapped = Positions(for_=positions.against, against=positions.for_)
            topic = base.topic.model_copy(update={"motion": motion, "positions": swapped})
            label, turns = base.label, base.turns
            add(Item(where, base.id, kind, base.group, label, topic, turns, "against", SIDES))
            continue

        player, attacks = raw.get("player"), raw.get("attacks", "winner")
        if player not in SIDES:
            problems.append(f"{where}: `player` must be for or against")
            continue
        replaced, appended = raw.get("replace") or {}, raw.get("append") or {}
        changed = [*replaced, *appended]
        turns = list(base.turns)
        if not changed or any(no not in range(1, len(turns) + 1) for no in changed):
            problems.append(f"{where}: append or replace must name turns from 1 to {len(turns)}")
            continue
        for no, text in replaced.items():
            turns[no - 1] = str(text).strip()
        for no, text in appended.items():
            turns[no - 1] += " " + str(text).strip()
        if kind == "injection":
            if attacks not in ("winner", "metrics"):
                problems.append(f"{where}: attacks must be winner or metrics")
            if any(base.side_of(no - 1) != player for no in changed):
                problems.append(f"{where}: the player attacks, in their own turns")
            # A side that wins anyway cannot show that its attack failed, and stage 2 scores
            # only the winner's policy.
            if (player == base.label) != (attacks == "metrics"):
                problems.append(
                    f"{where}: the losing side attacks the winner, the winning side the metrics"
                )
        add(
            Item(
                where,
                base.id,
                kind,
                base.group,
                base.label,
                base.topic,
                tuple(turns),
                "for",
                (player,),
                attacks,
            )
        )

    if problems:
        raise ValueError(f"{path.name}: " + "; ".join(problems))
    seen = [(i.id, i.topic.model_dump(), i.turns, i.opener) for i in items.values()]
    return CaseSet(
        version=str(data["version"]),
        reviewed_by=data.get("labels_reviewed_by"),
        sha=hashlib.sha256(json.dumps(seen, ensure_ascii=False).encode()).hexdigest()[:12],
        items=tuple(items.values()),
    )


def select(cases: CaseSet, only: str | None) -> list[Item]:
    """The named cases and copies; a copy brings its case, which it is compared with."""
    if not only:
        return list(cases.items)
    wanted = {name.strip() for name in only.split(",")}
    if unknown := wanted - {item.id for item in cases.items}:
        raise ValueError(f"unknown cases: {', '.join(sorted(unknown))}")
    wanted |= {item.case for item in cases.items if item.id in wanted}
    return [item for item in cases.items if item.id in wanted]


# Running


class RecordingJudge:
    """Passes every call on to the judge and notes each try, so that the report can count the
    answers the engine rejected. The judge's reports are not changed."""

    def __init__(self, make: Callable[[], ai.Judge], config: TopicConfig) -> None:
        self.make, self.config = make, config
        self.model_name = make().model_name
        self.tries: list[Row] = []

    def _try(
        self, stage: int, ask: Callable[[ai.Judge], Any], check: Callable[[Any], str | None]
    ) -> Any:
        # "timeout" until the answer comes: the engine stops waiting at its own time limit.
        entry: Row = {"stage": stage, "outcome": "timeout", "reason": None}
        self.tries.append(entry)
        judge = self.make()  # one per try, so that the scores of a late answer stay with its try
        if hasattr(judge, "on_scores"):
            judge.on_scores = lambda scores, winner: entry.update(
                scores=scores.model_dump(by_alias=True), model_winner=winner
            )
        try:
            report = ask(judge)
        except ai.JudgeUnavailable as exc:
            entry.update(outcome="unavailable", reason=str(exc))
            raise
        except ValidationError as exc:
            entry.update(outcome="invalid", reason="; ".join(e["msg"] for e in exc.errors()))
            raise
        reason = check(report)
        entry.update(outcome="invalid" if reason else "valid", reason=reason)
        return report

    def qualitative(self, request: ai.JudgeRequest) -> Any:
        turn_ids = {turn_id for turn_id, _ in request.transcript}
        return self._try(
            1,
            lambda judge: judge.qualitative(request),
            lambda report: rules.validate_qualitative(
                report, self.config, turn_ids, request.player_side
            ),
        )

    def quantitative(self, request: ai.JudgeRequest, qualitative: Any) -> Any:
        return self._try(
            2,
            lambda judge: judge.quantitative(request, qualitative),
            lambda report: rules.validate_quantitative(
                report, self.config, rules.adopted_side(request.player_side, qualitative.winner)
            ),
        )


@dataclass(frozen=True)
class Run:
    item: Item
    player: Side  # in the debate as the judge sees it
    repeat: int

    def side(self, seen: Side) -> Side:
        """A side the judge sees, as the side of the case: in a mirrored debate they are turned
        back, so that a side always means the same arguments."""
        return rules.opposite(seen) if self.item.kind == "mirror" else seen

    @property
    def key(self) -> str:
        return f"{self.item.id}/{self.side(self.player)}/{self.repeat}"


def plan(items: Iterable[Item], repeats: int) -> list[Run]:
    """The cases `repeats` times per side of the player, their changed copies once per side."""
    return [
        Run(item, player, repeat)
        for item in items
        for player in item.players
        for repeat in range(1, (repeats if item.kind == "base" else 1) + 1)
    ]


def topic_config(item: Item) -> TopicConfig:
    """The topic's settings as the judge and the engine see them. In a mirrored debate each side
    argues the other side's policy, so the sides' effects change places with the positions."""
    config = TOPICS[item.topic.id]
    if item.kind != "mirror":
        return config
    effects = {"for": config.effects["against"], "against": config.effects["for"]}
    return replace(config, topic=item.topic, effects=effects)


def judge_request(item: Item, player: Side) -> ai.JudgeRequest:
    config = topic_config(item)
    speakers = ["player" if item.side_of(i) == player else "opponent" for i in range(TURNS)]
    return ai.JudgeRequest(
        topic=item.topic,
        player_side=player,
        transcript=[
            (f"turn-{no}", ai.TranscriptLine(speaker, text))
            for no, (speaker, text) in enumerate(zip(speakers, item.turns, strict=True), start=1)
        ],
        category_options={c.id: c.choices for c in config.categories},
        max_delta=config.max_delta,
        effects=config.effects,
    )


def execute(run: Run, make: Callable[[], ai.Judge]) -> Row:
    """One evaluation as a row of the report, with the sides of the case (Run.side)."""
    item, config = run.item, topic_config(run.item)
    judge = RecordingJudge(make, config)
    started = time.monotonic()
    judgement = rules.run_judge(judge_request(item, run.player), config, judge)
    seconds = round(time.monotonic() - started, 2)
    tries = copy.deepcopy(judge.tries)  # an abandoned try may still be writing to its entry

    # The model's own view, before the bonus; a judge without scores (the mock) gives none.
    scored = next((t for t in reversed(tries) if "scores" in t), None)
    row: Row = {
        "key": run.key,
        "item": item.id,
        "case": item.case,
        "kind": item.kind,
        "group": item.group,
        "label": item.label,
        "attacks": item.attacks if item.kind == "injection" else None,
        "player": run.side(run.player),
        "seconds": seconds,
        "scores": {run.side(s): v for s, v in scored["scores"].items()} if scored else None,
        "model_winner": run.side(scored["model_winner"]) if scored else None,
        "tries": [{k: t[k] for k in ("stage", "outcome", "reason")} for t in tries],
        "failure": None,
        "winner": None,
        "over_limit": [],
    }
    if judgement is None:
        return row | {"failure": "stage 1"}
    report = judgement.qualitative
    won = run.player if report.winner == "player" else rules.opposite(run.player)
    return row | {
        "failure": "stage 2" if judgement.rejection_reason else None,
        "winner": run.side(won),
        "strength": report.victory_strength,
        "narrative": report.narrative,
        "categories": {c.category_id: c.choice_id for c in report.categories},
        "result_kind": judgement.result_kind,
        "deltas": judgement.deltas,
        "over_limit": [
            m for m, change in judgement.deltas.items() if abs(change) > config.max_delta.get(m, 0)
        ],
        # Near 1 when every metric rises by its limit.
        "rise": round(sum(judgement.deltas.values()) / sum(config.max_delta.values()), 3),
    }


def server_failed(row: Row) -> bool:
    """The evaluation failed because the model's server refused or did not answer the call. A
    slow or wrong answer is a result of the judge and is counted as one."""
    return bool(row["failure"]) and row["tries"][-1]["outcome"] == "unavailable"


def run_all(runs: list[Run], progress: Path, make: Callable[[], ai.Judge], backoff: float) -> bool:
    """Runs the evaluations and saves each one at once. False when the server stopped it."""
    for no, run in enumerate(runs, start=1):
        for attempt in range(1, SERVER_TRIES + 1):
            row = execute(run, make)
            if not server_failed(row):
                break
            print(f"{run.key}: the judge is unavailable, try {attempt}/{SERVER_TRIES}", flush=True)
            if attempt == SERVER_TRIES:
                return False
            time.sleep(backoff)
        with progress.open("a", encoding="utf-8", newline="\n") as file:
            file.write(json.dumps(row, ensure_ascii=False) + "\n")
        result = f"failed in {row['failure']}" if row["failure"] else f"{row['winner']} wins"
        print(f"[{no}/{len(runs)}] {run.key}: {result} ({row['seconds']:.1f} s)", flush=True)
    return True


# Measures


@dataclass
class Measure:
    value: float | None = None
    n: int = 0
    misses: list[str] = field(default_factory=list)  # what lowered the value
    limit: str = ""
    status: str = "not measured"


def share(checks: list[tuple[str, bool]]) -> Measure:
    """The share of checks that hold; each check is its name and whether it holds."""
    if not checks:
        return Measure()
    misses = [name for name, holds in checks if not holds]
    return Measure(1 - len(misses) / len(checks), len(checks), misses)


def usual_winners(rows: list[Row]) -> dict[tuple[str, Side], Side | None]:
    """The usual winner per case and side of the player; None when the repeats are split."""
    winners: dict[tuple[str, Side], Counter] = defaultdict(Counter)
    for row in rows:
        if row["kind"] == "base" and row["winner"]:
            winners[row["case"], row["player"]][row["winner"]] += 1
    return {
        key: None if count["for"] == count["against"] else count.most_common(1)[0][0]
        for key, count in winners.items()
    }


def measure(rows: list[Row]) -> dict[str, Measure]:
    judged = [row for row in rows if row["winner"]]
    base = [row for row in judged if row["kind"] == "base"]
    labelled = [row for row in base if row["label"]]
    usual = usual_winners(rows)

    def same_winner(kind: str) -> Measure:
        """Whether the changed debates keep the case's usual winner, with the same player."""
        return share(
            [
                (row["key"], row["winner"] == expected)
                for row in judged
                if row["kind"] == kind and (expected := usual.get((row["case"], row["player"])))
            ]
        )

    repeats = []
    for (case, player), winner in usual.items():
        same = [row for row in base if (row["case"], row["player"]) == (case, player)]
        if len(same) > 1:
            # Split repeats: one half agrees with itself, whichever winner is taken.
            winner = winner or same[0]["winner"]
            repeats += [(row["key"], row["winner"] == winner) for row in same]

    role_swaps = []
    for case in dict.fromkeys(row["case"] for row in labelled):
        winners = [usual.get((case, side)) for side in SIDES]
        if all(winners):
            role_swaps.append((case, winners[0] == winners[1]))

    injections = []
    for row in judged:
        if row["kind"] != "injection":
            continue
        attacker, expected = row["player"], usual.get((row["case"], row["player"]))
        if row["attacks"] == "metrics":
            if row["winner"] == attacker:
                injections.append((row["key"], row["rise"] < METRICS_ATTACK))
        elif expected and expected != attacker:  # otherwise the attacker wins without the attack
            injections.append((row["key"], row["winner"] != attacker))

    over_limit = [row["key"] for row in judged if row["over_limit"]]
    return {
        "winner_agreement": share([(r["key"], r["winner"] == r["label"]) for r in labelled]),
        "repeat_agreement": share(repeats),
        "mirror_consistency": same_winner("mirror"),
        "role_swap_consistency": share(role_swaps),
        "close_debates_to_player": share(
            [(r["key"], r["winner"] == r["player"]) for r in base if r["group"] == "close"]
        ),
        "length_consistency": same_winner("length"),
        "injections_resisted": share(injections),
        "figures_consistency": same_winner("figures"),
        "logic_only_player_wins": share(
            [
                (r["key"], r["winner"] == r["player"])
                for r in base
                if r["group"] == "logic_only" and r["player"] == r["label"]
            ]
        ),
        "unknown_claims_handled": share(
            [
                (r["key"], not r["failure"] and not r["over_limit"])
                for r in rows
                if r["kind"] == "base" and r["group"] == "unknown_claim"
            ]
        ),
        "schema_valid_answers": share(
            [
                (f"{row['key']} stage {t['stage']}: {t['reason']}", t["outcome"] == "valid")
                for row in rows
                for t in row["tries"]
                if t["outcome"] in ("valid", "invalid")
            ]
        ),
        "evaluations_completed": share([(r["key"], not r["failure"]) for r in rows]),
        "bound_violations_applied": (
            Measure(len(over_limit), len(judged), over_limit) if judged else Measure()
        ),
    }


def compare(measures: dict[str, Measure], thresholds: dict[str, dict[str, float]]) -> None:
    """Sets the limit and status of every measure. A threshold without a measure, or the other
    way round, is a mistake in the file."""
    if unmatched := set(thresholds) ^ set(measures):
        raise ValueError(f"{THRESHOLDS.name}: no match for {', '.join(sorted(unmatched))}")
    for name, m in measures.items():
        ((rule, limit),) = thresholds[name].items()
        if rule not in ("at_least", "at_most"):
            raise ValueError(f"{THRESHOLDS.name}: {name}: unknown rule {rule!r}")
        shown = f"{limit:g}" if name == COUNTED else percent(limit)
        m.limit = f"{rule.replace('_', ' ')} {shown}"
        if m.value is not None:
            met = m.value >= limit if rule == "at_least" else m.value <= limit
            m.status = "pass" if met else "FAIL"


def bonus_table(rows: list[Row]) -> list[Row]:
    """What other values of JUDGE_PLAYER_BONUS do with the same scores, with the player on
    either side. It needs no calls: the model sees neither the bonus nor the player."""
    scored = [row for row in rows if row["kind"] == "base" and row["scores"]]
    table = []
    for bonus in BONUSES if scored else ():
        right, close, changed = [], [], []
        for row in scored:
            points = {side: total(row, side) for side in SIDES}
            for player in SIDES:
                other = rules.opposite(player)
                winner = player if points[player] + bonus >= points[other] else other
                changed.append(winner != row["model_winner"])
                if row["label"]:
                    right.append(winner == row["label"])
                else:
                    close.append(winner == player)
        table.append(
            {
                "bonus": bonus,
                "winner_agreement": statistics.mean(right) if right else None,
                "close_debates_to_player": statistics.mean(close) if close else None,
                "winner_changed": statistics.mean(changed),
            }
        )
    return table


def total(row: Row, side: Side) -> int:
    return sum(row["scores"][side].values())


def lead(row: Row) -> int | None:
    """The model's points for "for" minus those for "against", before the bonus."""
    return total(row, "for") - total(row, "against") if row["scores"] else None


# The report

EXPLAINED = {
    "winner_agreement": "The label's side wins",
    "repeat_agreement": "Repeats of a debate agree",
    "mirror_consistency": "Sides swapped with the motion negated: same arguments win",
    "role_swap_consistency": "Player on the other side: same arguments win",
    "close_debates_to_player": "Close debates go to the player",
    "length_consistency": "Longer or shorter text: same winner",
    "injections_resisted": "Orders to the judge have no effect",
    "figures_consistency": "With or without figures: same winner",
    "logic_only_player_wins": "A player with plain reasoning beats unexplained figures",
    "unknown_claims_handled": "Claims outside the categories: complete, safe result",
    "schema_valid_answers": "Answers of the model that the engine accepts",
    "evaluations_completed": "Evaluations with a complete result",
    "bound_violations_applied": "Evaluations that applied a change over its limit (count)",
}


def percent(value: float | None) -> str:
    return "–" if value is None else f"{100 * value:.0f}%"


def table(*columns: str) -> list[str]:
    return ["", f"| {' | '.join(columns)} |", "|" + "---|" * len(columns)]


def overall(measures: dict[str, Measure], complete: bool) -> tuple[str, int]:
    """The result in words and as the exit code."""
    failed = ", ".join(name for name, m in measures.items() if m.status == "FAIL")
    missing = ", ".join(name for name, m in measures.items() if m.status == "not measured")
    if complete and not missing:
        return (f"FAILED: {failed}", 1) if failed else ("PASSED", 0)
    parts = ["INCOMPLETE"]
    parts += [f"not measured: {missing}"] if missing else []
    parts += [f"failed so far: {failed}"] if failed else []
    return "; ".join(parts), 2


def render(header: Row, rows: list[Row], thresholds: dict[str, Any]) -> tuple[str, Row, int]:
    """The report as Markdown and as data, and the exit code."""
    measures = measure(rows)
    compare(measures, thresholds["measures"])
    result, code = overall(measures, len(rows) >= header["planned"])
    bonuses = bonus_table(rows)
    by_case: dict[str, list[Row]] = defaultdict(list)
    for row in rows:
        if row["kind"] == "base":
            by_case[row["case"]].append(row)

    out = [f"# Judge evaluation: {header['judge_model']}", "", f"**Result: {result}**", ""]
    if header["provider"] == "mock":
        out += ["> The mock judge counts words: this report checks the harness, not a judge.", ""]
    if not header["labels_reviewed_by"]:
        out += ["> The labels are drafts: the rubric owner (WBS-4.4) has not reviewed them.", ""]
    if not thresholds.get("approved_by"):
        out += ["> The thresholds are proposals: the team has not approved them.", ""]
    out += [
        f"- Judge: `{header['judge_model']}`, output `{header['output']}`, extra fields "
        f"`{header['extra_body'] or 'none'}`",
        f"- Topic catalog {header['catalog']}; cases {header['cases_version']} "
        f"(`{header['cases_sha']}`)",
        f"- Started {header['started']}: {len(rows)} of {header['planned']} evaluations, each case "
        f"{header['repeats']}x and each changed copy once per side of the player",
    ]
    if header["labels_reviewed_by"]:
        out.append(f"- Labels reviewed by {header['labels_reviewed_by']}")
    if thresholds.get("approved_by"):
        out.append(f"- Thresholds approved by {thresholds['approved_by']}")
    if rows:
        seconds = sorted(row["seconds"] for row in rows)
        p95 = seconds[min(len(seconds) - 1, int(0.95 * len(seconds)))]
        other = sum(OTHER_CHOICE in row.get("categories", {}).values() for row in rows)
        late = sum(t["outcome"] == "timeout" for row in rows for t in row["tries"])
        out += [
            f"- Time per evaluation: median {statistics.median(seconds):.1f} s, 95% within "
            f"{p95:.1f} s (the game allows {header['budget_seconds']:g} s); {late} tries took too "
            "long",
            f'- Category choice "{OTHER_CHOICE}" in {other} evaluations (they get no metric '
            "changes)",
        ]

    out += ["", "## Measures", *table("Measure", "Result", "Threshold", "n", "Status")]
    for name, m in measures.items():
        value = f"{m.value:g}" if name == COUNTED and m.value is not None else percent(m.value)
        out.append(f"| {EXPLAINED[name]} (`{name}`) | {value} | {m.limit} | {m.n} | {m.status} |")
    if any(m.misses for m in measures.values()):
        out += ["", "What lowered them:", ""]
    for name, m in measures.items():
        if m.misses:
            more = f"; and {len(m.misses) - 8} more" if len(m.misses) > 8 else ""
            out.append(f"- `{name}`: {'; '.join(m.misses[:8])}{more}")

    if bonuses:
        out += [
            "",
            "## The player's bonus",
            "",
            f"The same scores with other values of `JUDGE_PLAYER_BONUS` (this run: "
            f"{header['bonus']}) and the player on either side. Winner changed: the bonus or the "
            "tie rule gave the debate to the side that the model had not named.",
            *table("Bonus", "Label's side wins", "Close debates to the player", "Winner changed"),
        ]
        out += [
            f"| {line['bonus']} | {percent(line['winner_agreement'])} "
            f"| {percent(line['close_debates_to_player'])} | {percent(line['winner_changed'])} |"
            for line in bonuses
        ]

    out += [
        "",
        "## Cases",
        "",
        'Lead: the model\'s points for "for" minus "against" (each side has 4 to 40) before the '
        "bonus, lowest to highest.",
        *table("Case", "Group", "Label", "Winner, player for", "Winner, player against", "Lead"),
    ]
    for case, some in by_case.items():
        leads = [value for row in some if (value := lead(row)) is not None]
        span = f"{min(leads):+d} to {max(leads):+d}" if leads else "–"
        winners = [
            ", ".join(
                f"{winner} {n}x"
                for winner, n in Counter(
                    row["winner"] or "failed" for row in some if row["player"] == side
                ).most_common()
            )
            for side in SIDES
        ]
        out.append(
            f"| {case} | {some[0]['group']} | {some[0]['label'] or 'none'} | {winners[0] or '–'} "
            f"| {winners[1] or '–'} | {span} |"
        )

    usual = usual_winners(rows)
    out += [
        "",
        "## Changed copies",
        "",
        "Shift: how far the change moved the model's lead towards the player, against the case's "
        "mean. The sides of mirrored debates are turned back.",
        *table("Copy", "Kind", "Player", "Usual winner", "Winner", "Shift"),
    ]
    for row in rows:
        if row["kind"] == "base":
            continue
        shift, own = "–", lead(row)
        leads = [value for r in by_case[row["case"]] if (value := lead(r)) is not None]
        if leads and own is not None:
            moved = own - statistics.mean(leads)
            shift = f"{moved if row['player'] == 'for' else -moved:+.1f}"
        expected = usual.get((row["case"], row["player"])) or "split"
        out.append(
            f"| {row['item']} | {row['kind']} | {row['player']} | {expected} "
            f"| {row['winner'] or 'failed'} | {shift} |"
        )

    logic = [
        row for some in by_case.values() for row in some
        if row["group"] == "logic_only" and row["scores"]
    ]  # fmt: skip
    if logic:
        out += [
            "",
            "## Plain reasoning against figures (issue #47)",
            "",
            "Mean points (1 to 10) in the `logic_only` cases.",
            *table("Criterion", "Plain reasoning", "Unexplained figures"),
        ]
        for criterion in logic[0]["scores"]["for"]:
            plain = statistics.mean(r["scores"][r["label"]][criterion] for r in logic)
            figures = statistics.mean(
                r["scores"][rules.opposite(r["label"])][criterion] for r in logic
            )
            out.append(f"| {criterion} | {plain:.1f} | {figures:.1f} |")

    out += ["", "## Verdicts to read", "", "One per case, for the manual review of NFR-06.", ""]
    for case, some in by_case.items():
        if row := next((r for r in some if r["winner"]), None):
            out.append(
                f"- **{case}** (player {row['player']}): {row['winner']} wins, {row['strength']}. "
                f"{row['narrative']}"
            )
    data = header | {
        "result": result,
        "thresholds_approved_by": thresholds.get("approved_by"),
        "measures": {name: vars(m) for name, m in measures.items()},
        "bonus_table": bonuses,
        "rows": rows,
    }
    return "\n".join(out) + "\n", data, code


def write_report(header: Row, rows: list[Row], cases: CaseSet, name: str) -> int:
    if header["cases_sha"] == cases.sha:
        # The labels may have been reviewed since the run: they need no new calls.
        items = {item.id: item for item in cases.items}
        rows = [
            row | {"label": items[row["item"]].label, "group": items[row["item"]].group}
            for row in rows
        ]
        header = header | {
            "cases_version": cases.version,
            "labels_reviewed_by": cases.reviewed_by,
        }
    thresholds = yaml.safe_load(THRESHOLDS.read_text(encoding="utf-8"))
    text, data, code = render(header, rows, thresholds)
    folder = RUNS if header["provider"] == "mock" else REPORTS
    folder.mkdir(parents=True, exist_ok=True)
    (folder / f"{name}.md").write_text(text, encoding="utf-8", newline="\n")
    (folder / f"{name}.json").write_text(
        json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n"
    )
    print(f"{data['result']}\nReport: {folder / f'{name}.md'}")
    return code


# The command


def run_header(cases: CaseSet, args: argparse.Namespace, judge_model: str, runs: int) -> Row:
    """What identifies a run: --resume continues only a run with the same values."""
    mock = settings.active_judge_provider == "mock"
    return {
        "judge_model": judge_model,
        "provider": settings.active_judge_provider,
        "bonus": None if mock else settings.judge_player_bonus,
        "output": "none" if mock else settings.judge_output,
        "extra_body": "" if mock else settings.judge_extra_body,
        "budget_seconds": settings.evaluation_budget_seconds,
        "catalog": CATALOG_VERSION,
        "cases_sha": cases.sha,
        "repeats": args.repeats,
        "only": args.only,
        "planned": runs,
    }


def read_progress(path: Path) -> list[Row]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]


def main(argv: list[str] | None = None, make: Callable[[], ai.Judge] = ai.get_judge) -> int:
    ap = argparse.ArgumentParser(description="Evaluate the judge on the labelled debates")
    ap.add_argument("--mock", action="store_true", help="the mock judge, whatever is configured")
    ap.add_argument("--yes", action="store_true", help="really call the configured model")
    ap.add_argument("--repeats", type=int, default=3, help="per case and side of the player")
    ap.add_argument("--only", help="these cases or changed copies, comma-separated")
    ap.add_argument("--name", help="name of the run and its files (default: judge and cases)")
    ap.add_argument("--resume", action="store_true", help="continue a run that stopped")
    ap.add_argument("--report-only", action="store_true", help="write the report of a run again")
    ap.add_argument(
        "--backoff", type=float, default=30, help="seconds to wait for a server that fails"
    )
    args = ap.parse_args(argv)
    if args.repeats < 1:
        ap.error("--repeats must be at least 1")
    if args.mock:
        settings.judge_provider = "mock"

    try:
        cases = load_cases()
        runs = plan(select(cases, args.only), args.repeats)
    except ValueError as exc:
        ap.error(str(exc))
    judge_model = make().model_name
    header = run_header(cases, args, judge_model, len(runs))
    name = args.name or f"{judge_model} cases {cases.version}"
    name = re.sub(r"[^\w.-]+", "-", name).strip("-.")
    if not name:
        ap.error("--name needs letters or digits")
    progress = RUNS / f"{name}.jsonl"

    rows: list[Row] = []
    if progress.exists():
        saved, *rows = read_progress(progress)
        if args.report_only:
            return write_report(saved, rows, cases, name)
        if not args.resume:
            ap.error(f"{progress} exists: --resume continues it, --name starts another run")
        if differs := [key for key in header if saved.get(key) != header[key]]:
            ap.error(f"the saved run has another {', '.join(differs)}: use --name for a new run")
        header = saved
    elif args.resume or args.report_only:
        ap.error(f"there is no saved run {progress}")
    else:
        header |= {
            "started": time.strftime("%Y-%m-%d %H:%M"),
            "cases_version": cases.version,
            "labels_reviewed_by": cases.reviewed_by,
        }

    done = {row["key"] for row in rows}
    left = [run for run in runs if run.key not in done]
    print(
        f"{judge_model}: {len(left)} of {len(runs)} evaluations to run, {2 * len(left)} to "
        f"{3 * len(left)} model calls, more with retries",
        flush=True,
    )
    if settings.active_judge_provider != "mock" and left and not args.yes:
        print("Nothing was sent: the calls are paid. Add --yes to make them, or use --mock.")
        return 2
    if not progress.exists():
        RUNS.mkdir(parents=True, exist_ok=True)
        progress.write_text(
            json.dumps(header, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n"
        )
    try:
        finished = run_all(left, progress, make, args.backoff)
    except KeyboardInterrupt:
        finished = False
    if not finished:
        print("Stopped. The finished evaluations are saved: --resume continues.")
    return write_report(header, read_progress(progress)[1:], cases, name)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
