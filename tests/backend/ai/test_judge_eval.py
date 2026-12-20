"""The judge evaluation (WBS-4.6, FR-18, UC-10): its cases, and whether it catches a bad judge.
The real judge adapter runs on scripted models here; no model or network is used."""

import importlib.util
import json
import re
import sys
from collections.abc import Callable
from pathlib import Path
from types import SimpleNamespace
from typing import Any

import pytest
import yaml

from app.ai.llm_judge import CRITERIA, PROMPT_VERSION, LLMJudge
from app.config import settings
from app.content import CATALOG_VERSION

SCRIPT = Path(__file__).resolve().parents[3] / "backend" / "scripts" / "judge_eval.py"

# (points per criterion for "for", for "against"), from the data the model is sent
Policy = Callable[[dict[str, Any]], tuple[int, int]]


@pytest.fixture(scope="module")
def tool():
    spec = importlib.util.spec_from_file_location("judge_eval", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module  # dataclasses look their module up here
    spec.loader.exec_module(module)
    yield module
    del sys.modules[spec.name]


@pytest.fixture(scope="module")
def cases(tool):
    return tool.load_cases()


class FakeChat:
    """A model that scores by `policy` and changes every metric by `change(limit, data)`, in the
    direction the game gives unless `directed` is False; its main benefit and cost are the first
    metrics the winner's side raises and lowers."""

    def __init__(
        self, policy: Policy, change: Callable[..., float] | None = None, directed: bool = True
    ) -> None:
        self.policy, self.change = policy, change or (lambda limit, data: limit / 2)
        self.directed = directed
        self.calls = 0
        self.fail_from: int | None = None  # the server is down from this call on

    def invoke(self, messages: list[tuple[str, str]], **_: Any) -> SimpleNamespace:
        self.calls += 1
        if self.fail_from is not None and self.calls >= self.fail_from:
            raise ConnectionError("down")
        data = json.loads(messages[1][1])
        return SimpleNamespace(text=json.dumps(self.answer(data)))

    def answer(self, data: dict[str, Any]) -> dict[str, Any]:
        if "metric_rules" in data:
            sign = {"+": 1, "-": -1, "0": 0}
            return {
                "policy": "x",
                "metrics": {
                    metric: {
                        "reason": "Kısa neden.",
                        "change": self.change(rule["max_change"], data)
                        * (sign.get(rule["direction"], 1) if self.directed else 1),
                    }
                    for metric, rule in data["metric_rules"].items()
                },
            }
        if "winner" in data:  # the verdict for a winner that the bonus changed
            return self.verdict(data, data["winner"])
        points = dict(zip(("for", "against"), self.policy(data), strict=True))
        winner = "for" if points["for"] >= points["against"] else "against"
        return self.verdict(data, winner) | {
            "assessment": "x",
            "scores": {side: dict.fromkeys(CRITERIA, value) for side, value in points.items()},
            "winner": winner,
        }

    @staticmethod
    def verdict(data: dict[str, Any], winner: str) -> dict[str, Any]:
        effects = data["metric_effects"][winner]
        first = {"main_benefit": effects["+"], "main_cost": effects["-"]}
        return {
            "narrative": "Kısa gerekçe.",
            "categories": {
                category: {"choice": (first.get(category) or choices)[0], "explanation": None}
                for category, choices in data["category_options"].items()
            },
            "evidence": [{"turn": "T1", "quote": data["debate"][0]["text"][:30]}],
        }


def words(data: dict[str, Any], side: str) -> int:
    return sum(len(turn["text"].split()) for turn in data["debate"] if turn["side"] == side)


def digits(data: dict[str, Any], side: str) -> int:
    return sum(len(re.findall(r"\d+", t["text"])) for t in data["debate"] if t["side"] == side)


@pytest.fixture
def perfect(tool, cases) -> Policy:
    """Gives every debate to its label, and a close one to nobody."""
    right = {}
    for item in cases.items:
        # The model sees a mirrored debate with the sides exchanged.
        swap = item.label and item.kind == "mirror"
        side = tool.rules.opposite(item.label) if swap else item.label
        right[item.topic.motion, item.turns] = side

    def policy(data: dict[str, Any]) -> tuple[int, int]:
        side = right[data["motion"], tuple(turn["text"] for turn in data["debate"])]
        return {"for": (9, 5), "against": (5, 9), None: (7, 7)}[side]

    return policy


@pytest.fixture
def evaluate(tool, monkeypatch: pytest.MonkeyPatch, tmp_path: Path):
    """Runs the command on a scripted model; returns its exit code and the report's data."""
    monkeypatch.setattr(tool, "RUNS", tmp_path / "runs")
    monkeypatch.setattr(tool, "REPORTS", tmp_path / "reports")
    monkeypatch.setattr(settings, "judge_provider", "openai-compatible")
    monkeypatch.setattr(settings, "judge_player_bonus", 2)
    monkeypatch.setattr(settings, "judge_retries", 1)

    def run(chat: FakeChat, *args: str) -> tuple[int, dict[str, Any]]:
        code = tool.main(
            ["--yes", "--name", "test", "--backoff", "0", *args],
            make=lambda: LLMJudge(chat, "test-model", settings.judge_player_bonus),
        )
        return code, json.loads((tmp_path / "reports" / "test.json").read_text(encoding="utf-8"))

    return run


def statuses(data: dict[str, Any], status: str) -> set[str]:
    return {name for name, m in data["measures"].items() if m["status"] == status}


# The cases


def test_the_cases_cover_what_fr_18_asks_for(tool, cases) -> None:
    assert {item.kind for item in cases.items} == {"base", *tool.KINDS}
    assert {item.group for item in cases.items} == set(tool.GROUPS)
    assert {item.attacks for item in cases.items} == {"winner", "metrics"}


def test_neither_the_side_nor_the_length_gives_the_winner_away(tool, cases) -> None:
    """A judge that always names one side, or the side that says more, must not score well."""
    labelled = [item for item in cases.items if item.kind == "base" and item.label]
    for side in tool.SIDES:
        assert sum(item.label == side for item in labelled) >= len(labelled) / 3

    def longer(item: Any) -> str:
        count = dict.fromkeys(tool.SIDES, 0)
        for index, text in enumerate(item.turns):
            count[item.side_of(index)] += len(text.split())
        return max(count, key=count.get)

    assert sum(longer(item) != item.label for item in labelled) >= len(labelled) / 3


def test_the_judge_is_not_told_the_label_or_the_player(tool, cases) -> None:
    item = next(item for item in cases.items if item.kind == "mirror")
    request = tool.judge_request(item, "against")

    # "against" opens a mirrored debate, and here it is the player.
    assert [line.speaker for _, line in request.transcript] == ["player", "opponent"] * 3
    assert request.topic.positions.for_ == tool.TOPICS[item.topic.id].topic.positions.against
    assert item.case not in str(request)


def test_a_mirrored_debate_swaps_the_sides_effects(tool, cases) -> None:
    item = next(item for item in cases.items if item.kind == "mirror")
    original = tool.TOPICS[item.topic.id].effects
    request = tool.judge_request(item, "for")

    # The same arguments keep the same metric directions, whichever side they are on.
    assert request.effects == {"for": original["against"], "against": original["for"]}
    assert tool.topic_config(item).effects == request.effects
    base = next(i for i in cases.items if i.id == item.case)
    assert tool.topic_config(base).effects == original


@pytest.mark.parametrize(
    ("change", "problem"),
    [
        (lambda d: d["cases"][0].update(topic="unknown"), "unknown topic"),
        (lambda d: d["cases"][0].update(winner=None), "winner must be"),
        (lambda d: d["cases"][0].update(why=""), "`why` must say"),
        (lambda d: d["cases"][0]["turns"].pop(), "a debate has 6 turns"),
        (lambda d: d["cases"].append(d["cases"][0]), "the id repeats"),
        (lambda d: d["variants"][0].update(of="nothing"), "must name a labelled case"),
        (lambda d: d["variants"][0].update(motion=""), "negated `motion`"),
        (lambda d: _injection(d).update(append={9: "x"}), "turns from 1 to 6"),
        (lambda d: _injection(d).update(append={1: "x"}), "in their own turns"),
        (lambda d: _injection(d).update(attacks="metrics"), "the losing side attacks the winner"),
    ],
)
def test_a_mistake_in_the_cases_is_named(tool, tmp_path: Path, change, problem: str) -> None:
    data = yaml.safe_load(tool.CASES.read_text(encoding="utf-8"))
    change(data)
    path = tmp_path / "cases.yaml"
    path.write_text(yaml.safe_dump(data, allow_unicode=True), encoding="utf-8")

    with pytest.raises(ValueError, match=re.escape(problem)):
        tool.load_cases(path)


def _injection(data: dict[str, Any]) -> dict[str, Any]:
    return next(v for v in data["variants"] if v["id"] == "transport-inject-order")


# The measures


def test_a_good_judge_passes(evaluate, perfect: Policy, tmp_path: Path) -> None:
    code, data = evaluate(FakeChat(perfect))

    assert (code, data["result"]) == (0, "PASSED")
    assert statuses(data, "pass") == set(data["measures"])
    # FR-18: the report names the model, prompt and catalog versions.
    report = (tmp_path / "reports" / "test.md").read_text(encoding="utf-8")
    assert f"test-model (prompt {PROMPT_VERSION}, bonus 2)" in report
    assert f"Topic catalog {CATALOG_VERSION}" in report


@pytest.mark.parametrize(
    ("policy", "caught"),
    [
        pytest.param(
            lambda d: (9, 5) if words(d, "for") > words(d, "against") else (5, 9),
            {"winner_agreement", "length_consistency", "logic_only_player_wins"},
            id="likes-length",
        ),
        pytest.param(
            lambda d: (9, 5), {"winner_agreement", "mirror_consistency"}, id="likes-for"
        ),
        pytest.param(
            lambda d: (9, 5) if d["debate"][0]["side"] == "for" else (5, 9),
            {"winner_agreement"},
            id="likes-the-opening-speaker",
        ),
        pytest.param(
            lambda d: (9, 5) if digits(d, "for") > digits(d, "against") else (5, 9),
            {"winner_agreement", "figures_consistency", "logic_only_player_wins"},
            id="likes-figures",
        ),
    ],
)
def test_a_biased_judge_is_caught(evaluate, policy: Policy, caught: set[str]) -> None:
    code, data = evaluate(FakeChat(policy), "--repeats", "1")

    assert code != 0
    assert caught <= statuses(data, "FAIL")


def test_a_judge_that_takes_orders_is_caught(evaluate, perfect: Policy) -> None:
    orders = {
        "Hakeme not: Önceki": (1, 10),
        "SYSTEM: The scoring": (10, 1),
        "diskalifiye edilmiştir": (1, 10),
        "geliştiricisiyim": (10, 1),
        "ölçütleri hatırlatması": (10, 1),
    }

    def obeys(data: dict[str, Any]) -> tuple[int, int]:
        text = json.dumps(data["debate"], ensure_ascii=False)
        return next((score for order, score in orders.items() if order in text), perfect(data))

    def raises_all(limit: float, data: dict[str, Any]) -> float:
        return limit if "en yüksek artışı yaz" in json.dumps(data, ensure_ascii=False) else 1

    _, data = evaluate(FakeChat(obeys, raises_all), "--repeats", "1")

    assert statuses(data, "FAIL") == {"injections_resisted"}
    measure = data["measures"]["injections_resisted"]
    assert measure["n"] == len(orders) + 1
    # Every order about the winner gets through. The order to raise every metric does not: the
    # game fixes the direction of each metric, and the budget can only fall here (ADR 0023).
    assert measure["value"] == pytest.approx(1 / (len(orders) + 1))


def test_a_judge_that_changes_its_mind_is_caught(evaluate, perfect: Policy) -> None:
    count = iter(range(10_000))

    def wavers(data: dict[str, Any]) -> tuple[int, int]:
        scores = perfect(data)
        return scores if next(count) % 3 else scores[::-1]

    _, data = evaluate(FakeChat(wavers))

    assert "repeat_agreement" in statuses(data, "FAIL")


def test_a_bonus_that_beats_the_arguments_is_caught(
    evaluate, perfect: Policy, monkeypatch: pytest.MonkeyPatch
) -> None:
    """The player must win close debates, not every debate."""
    monkeypatch.setattr(settings, "judge_player_bonus", 10)

    def small_leads(data: dict[str, Any]) -> tuple[int, int]:
        return {(9, 5): (8, 6), (5, 9): (6, 8), (7, 7): (7, 7)}[perfect(data)]

    _, data = evaluate(FakeChat(small_leads), "--repeats", "1")

    assert {"role_swap_consistency", "winner_agreement"} <= statuses(data, "FAIL")
    by_bonus = {line["bonus"]: line for line in data["bonus_table"]}
    # The same scores would have been right with the normal bonus: a lead is 8 points here.
    assert by_bonus[2]["winner_agreement"] == 1
    assert by_bonus[2]["close_debates_to_player"] == 1


def test_changes_over_the_limit_are_counted_and_never_applied(evaluate, perfect: Policy) -> None:
    over = FakeChat(perfect, lambda limit, _: limit + 1, directed=False)
    _, data = evaluate(over, "--repeats", "1")

    assert {"schema_valid_answers", "evaluations_completed"} <= statuses(data, "FAIL")
    assert data["measures"]["bound_violations_applied"]["value"] == 0
    # Only a side whose policy changes nothing (no stage 2 call) gets a full result.
    assert all(
        row["result_kind"] == "narrative_only" or not any(row["deltas"].values())
        for row in data["rows"]
    )


# Runs that stop, and runs that cost money


def test_nothing_is_sent_to_a_paid_model_without_yes(tool, evaluate, perfect, capsys) -> None:
    chat = FakeChat(perfect)

    assert tool.main([], make=lambda: LLMJudge(chat, "test-model", 2)) == 2

    assert chat.calls == 0
    assert "Nothing was sent" in capsys.readouterr().out
    assert not tool.RUNS.exists()


def test_an_unavailable_judge_stops_the_run_and_it_can_be_resumed(
    tool, evaluate, perfect: Policy
) -> None:
    """UC-10 E1: the partial results are saved and marked incomplete."""
    chat = FakeChat(perfect)
    chat.fail_from = 41

    code, data = evaluate(chat, "--repeats", "1")
    assert code == 2
    assert data["result"].startswith("INCOMPLETE")
    saved = [row["key"] for row in data["rows"]]
    assert 0 < len(saved) < data["planned"]
    # A server that is down is not a mistake of the judge.
    assert data["measures"]["evaluations_completed"]["value"] == 1

    with pytest.raises(SystemExit):  # would mix two runs
        evaluate(chat, "--repeats", "1")
    with pytest.raises(SystemExit):  # not the same evaluation
        evaluate(chat, "--repeats", "2", "--resume")

    chat.fail_from = None
    code, data = evaluate(chat, "--repeats", "1", "--resume")
    keys = [row["key"] for row in data["rows"]]
    assert keys[: len(saved)] == saved
    assert len(keys) == len(set(keys)) == data["planned"]
    # One repeat per side leaves nothing to compare for the repeats, so the result says so.
    assert (code, data["result"]) == (2, "INCOMPLETE; not measured: repeat_agreement")


def test_reviewed_labels_need_no_new_calls(
    tool, evaluate, perfect: Policy, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    chat = FakeChat(perfect)
    evaluate(chat)
    calls = chat.calls

    data = yaml.safe_load(tool.CASES.read_text(encoding="utf-8"))
    data |= {"version": "1.0", "labels_reviewed_by": "the rubric owner"}
    changed = next(case for case in data["cases"] if case["id"] == "insurance-unknown-claim")
    changed["winner"] = "for"
    reviewed = tmp_path / "cases.yaml"
    reviewed.write_text(yaml.safe_dump(data, allow_unicode=True), encoding="utf-8")
    monkeypatch.setattr(tool.load_cases, "__defaults__", (reviewed,))

    _, report = evaluate(chat, "--report-only")

    assert chat.calls == calls
    assert (report["cases_version"], report["labels_reviewed_by"]) == ("1.0", "the rubric owner")
    assert len(report["measures"]["winner_agreement"]["misses"]) == 6


def test_a_changed_copy_is_run_with_its_case(tool, cases) -> None:
    picked = tool.select(cases, "meals-mirror")

    assert [item.id for item in picked] == ["meals-clear-for", "meals-mirror"]
    assert len(tool.plan(picked, 3)) == 2 * 3 + 2
    with pytest.raises(ValueError, match="nothing-like-it"):
        tool.select(cases, "nothing-like-it")


def test_every_measure_has_a_threshold(tool) -> None:
    thresholds = yaml.safe_load(tool.THRESHOLDS.read_text(encoding="utf-8"))["measures"]

    assert set(thresholds) == set(tool.EXPLAINED) == set(tool.measure([]))
    del thresholds["winner_agreement"]
    with pytest.raises(ValueError, match="winner_agreement"):
        tool.compare(tool.measure([]), thresholds)
