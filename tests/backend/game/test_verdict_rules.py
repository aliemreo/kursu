"""Judge reports, metric changes and the two-stage judge run, without the API
(WBS-3.3; FR-09 to FR-12, UC-05)."""

import math
import time
from dataclasses import replace
from typing import Any

import pytest
from pydantic import ValidationError

from app import ai
from app import game as rules
from app.config import settings
from app.content import (
    CATALOG,
    DEBATE_PERFORMANCE,
    GAME_METRICS,
    METRIC_BY_ID,
    METRICS,
    OTHER_CHOICE,
    final_score,
)
from app.schemas import CategoryChoice, Evidence, JudgeQualitative, JudgeQuantitative, MetricDelta

CONFIG = CATALOG[0]
TURN_ID = "11111111-1111-1111-1111-111111111111"
OTHER_TURN_ID = "22222222-2222-2222-2222-222222222222"
# A metric of the topic; the topic does not change the other metrics.
METRIC = METRIC_BY_ID[next(iter(CONFIG.max_delta))]
OUTSIDE = next(m for m in METRICS if m.id not in CONFIG.max_delta)
LIMIT = CONFIG.max_delta[METRIC.id]

REQUEST = ai.JudgeRequest(
    topic=CONFIG.topic,
    player_side="for",
    transcript=[
        (TURN_ID, ai.TranscriptLine("player", "Bu politika eğitime erişimi artırır.")),
        (OTHER_TURN_ID, ai.TranscriptLine("opponent", "Kaynaklar sınırlıdır.")),
    ],
    category_options={c.id: c.choices for c in CONFIG.categories},
    max_delta=CONFIG.max_delta,
)


def qualitative(**changes: Any) -> JudgeQualitative:
    report = {
        "winner": "player",
        "victory_strength": "clear",
        "narrative": "Oyuncu daha tutarlıydı.",
        "categories": [
            CategoryChoice(category_id=c.id, choice_id=c.choices[0]) for c in CONFIG.categories
        ],
        "evidence": [Evidence(turn_id=TURN_ID, quote="...")],
    }
    return JudgeQualitative(**(report | changes))


def deltas(*items: tuple[str, float]) -> JudgeQuantitative:
    return JudgeQuantitative(metric_deltas=[MetricDelta(metric_id=m, delta=d) for m, d in items])


def every_metric(delta: float = 1, **overrides: float) -> JudgeQuantitative:
    """A change for every metric of the topic."""
    return deltas(*((m, overrides.get(m, delta)) for m in CONFIG.max_delta))


def check_stage_1(report: JudgeQualitative) -> str | None:
    return rules.validate_qualitative(report, CONFIG, {TURN_ID, OTHER_TURN_ID})


def check_stage_2(report: JudgeQuantitative) -> str | None:
    return rules.validate_quantitative(report, CONFIG)


# Stage 1: qualitative report (FR-09)


def test_a_valid_stage_1_report_passes() -> None:
    assert check_stage_1(qualitative()) is None


def test_the_judge_must_name_a_winner() -> None:
    with pytest.raises(ValidationError):
        qualitative(winner="draw")


def test_every_category_of_the_topic_is_chosen_once_from_its_options() -> None:
    category = CONFIG.categories[0]
    rest = [CategoryChoice(category_id=c.id, choice_id=c.choices[0]) for c in CONFIG.categories[1:]]

    def with_first(choice_id: str, category_id: str = category.id) -> JudgeQualitative:
        return qualitative(
            categories=[CategoryChoice(category_id=category_id, choice_id=choice_id), *rest]
        )

    assert "Unknown category" in check_stage_1(with_first("x", category_id="nope"))
    assert "Unknown choice" in check_stage_1(with_first("x"))
    assert "explanation" in check_stage_1(with_first(OTHER_CHOICE))
    assert "No choice for the categories" in check_stage_1(qualitative(categories=rest))
    twice = qualitative(categories=[*qualitative().categories, qualitative().categories[0]])
    assert "chosen twice" in check_stage_1(twice)


def test_an_uncovered_outcome_needs_an_explanation() -> None:
    report = qualitative(
        categories=[
            CategoryChoice(category_id=c.id, choice_id=OTHER_CHOICE, explanation="Yeni bir etki")
            for c in CONFIG.categories
        ]
    )

    assert check_stage_1(report) is None


def test_evidence_is_required_and_must_cite_a_transcript_turn() -> None:
    assert "No transcript turn" in check_stage_1(qualitative(evidence=[]))
    unknown = qualitative(evidence=[Evidence(turn_id="not-a-turn", quote="...")])
    assert "unknown turn" in check_stage_1(unknown)


def test_the_narrative_must_not_be_empty() -> None:
    assert "narrative" in check_stage_1(qualitative(narrative="  "))


# Stage 2: metric changes (FR-10)


def test_a_valid_stage_2_report_passes() -> None:
    # Each metric at its own limit: a topic's limits differ by metric.
    assert check_stage_2(deltas(*CONFIG.max_delta.items())) is None
    assert check_stage_2(deltas(*((m, -limit) for m, limit in CONFIG.max_delta.items()))) is None


@pytest.mark.parametrize(
    ("report", "problem"),
    [
        pytest.param(every_metric(1, **{METRIC.id: LIMIT + 1}), "limit", id="beyond-limit"),
        pytest.param(every_metric(1, **{METRIC.id: -LIMIT - 1}), "limit", id="below-limit"),
        pytest.param(deltas((METRIC.id, 1)), "No change proposed", id="missing-metrics"),
        pytest.param(
            deltas(*((m, 1) for m in CONFIG.max_delta), ("nope", 1)), "Unknown metric", id="unknown"
        ),
        pytest.param(
            deltas(*((m, 1) for m in CONFIG.max_delta), (OUTSIDE.id, 1)),
            "Unknown metric",
            id="metric-outside-the-topic",
        ),
        pytest.param(
            deltas(*((m, 1) for m in CONFIG.max_delta), (METRIC.id, 1)), "twice", id="repeated"
        ),
    ],
)
def test_invalid_stage_2_reports_are_rejected(report: JudgeQuantitative, problem: str) -> None:
    assert problem in check_stage_2(report)


@pytest.mark.parametrize("value", ["NaN", "Infinity", "-Infinity"])
def test_non_finite_changes_are_rejected(value: str) -> None:
    """Python's JSON reader accepts these, and NaN would pass every range check."""
    raw = f'{{"metric_deltas": [{{"metric_id": "{METRIC.id}", "delta": {value}}}]}}'

    with pytest.raises(ValidationError):
        JudgeQuantitative.model_validate_json(raw)

    # A report that skipped validation is still caught by the rules.
    unchecked = every_metric()
    unchecked.metric_deltas[0] = MetricDelta.model_construct(metric_id=METRIC.id, delta=math.nan)
    assert "finite" in check_stage_2(unchecked)


# Metric changes (FR-12)


def test_changes_cover_every_metric_and_stop_at_its_bounds() -> None:
    other = next(m for m in METRICS if m.id != METRIC.id)
    values = {m.id: m.initial for m in GAME_METRICS} | {METRIC.id: METRIC.max - 1}

    changes = rules.metric_changes(values, {METRIC.id: 5, other.id: -3}, {METRIC.id: 5})

    by_id = {change["metric_id"]: change for change in changes}
    assert list(by_id) == [m.id for m in GAME_METRICS]
    assert by_id[METRIC.id] == {
        "metric_id": METRIC.id,
        "before": METRIC.max - 1,
        "proposed_delta": 5,
        "applied_delta": 1,
        "after": METRIC.max,
        "capped": True,
    }
    assert (by_id[other.id]["applied_delta"], by_id[other.id]["capped"]) == (-3, False)
    assert by_id[other.id]["proposed_delta"] is None
    unchanged = by_id[next(m.id for m in METRICS if m.id not in (METRIC.id, other.id))]
    assert (unchanged["applied_delta"], unchanged["after"]) == (0, unchanged["before"])


def test_fractional_changes_are_applied_exactly() -> None:
    values = {m.id: 50.0 for m in GAME_METRICS}

    by_id = {c["metric_id"]: c for c in rules.metric_changes(values, {METRIC.id: 0.1}, {})}
    change = by_id[METRIC.id]

    assert (change["applied_delta"], change["capped"]) == (0.1, False)


# Debate performance and the final score (ADR 0015)


@pytest.mark.parametrize(
    ("winner", "strength", "change"),
    [
        ("player", "narrow", 4),
        ("player", "clear", 7),
        ("player", "decisive", 10),
        ("opponent", "narrow", -5),
        ("opponent", "clear", -10),
        ("opponent", "decisive", -15),
    ],
)
def test_debate_performance_follows_the_verdict_and_a_loss_costs_more_than_a_win(
    winner: str, strength: str, change: float
) -> None:
    report = qualitative(winner=winner, victory_strength=strength)

    assert rules.performance_delta(report) == change


def test_debate_performance_weighs_a_third_less_than_the_country_in_the_final_score() -> None:
    country = {m.id: 60.0 for m in METRICS}

    assert final_score(country | {DEBATE_PERFORMANCE.id: 60}) == 60
    # 0.7 * 60 + 0.3 * 20
    assert final_score(country | {DEBATE_PERFORMANCE.id: 20}) == 48
    # Only the mean of the country metrics counts, whichever metric moved.
    uneven = country | {METRICS[0].id: 15, METRICS[1].id: 105, DEBATE_PERFORMANCE.id: 60}
    assert final_score(uneven) == 60


# The two-stage judge run (FR-11, UC-05)


class ScriptedJudge:
    """Answers each stage from a script; an item is a report, an exception to raise, or a
    function that returns a report (or raises)."""

    model_name = "scripted-judge"

    def __init__(self, stage1: list, stage2: list | None = None) -> None:
        self.stage1, self.stage2 = list(stage1), list(stage2 or [])
        self.requests: list[tuple[str, ai.JudgeRequest]] = []

    def qualitative(self, request: ai.JudgeRequest) -> JudgeQualitative:
        self.requests.append(("stage 1", request))
        return self.next(self.stage1)

    def quantitative(self, request: ai.JudgeRequest, report: JudgeQualitative):
        self.requests.append(("stage 2", request))
        return self.next(self.stage2)

    @staticmethod
    def next(script: list):
        item = script.pop(0)
        if isinstance(item, Exception):
            raise item
        return item() if callable(item) else item


@pytest.fixture
def use_judge(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setattr(settings, "judge_retries", 1)

    def use(judge: object) -> object:
        monkeypatch.setattr(ai, "get_judge", lambda: judge)
        return judge

    return use


def test_a_valid_report_gives_a_full_result(use_judge) -> None:
    use_judge(ScriptedJudge([qualitative()], [every_metric(3)]))

    judgement = rules.run_judge(REQUEST, CONFIG)

    assert judgement.result_kind == "full"
    assert judgement.deltas == dict.fromkeys(CONFIG.max_delta, 3)
    assert (judgement.rejection_reason, judgement.needs_review) == (None, False)
    assert judgement.judge_model == "scripted-judge"


def test_a_rejected_report_is_retried_with_the_reason(use_judge) -> None:
    judge = use_judge(
        ScriptedJudge(
            [qualitative(evidence=[]), qualitative()],
            [every_metric(LIMIT + 1), every_metric(2)],
        )
    )

    judgement = rules.run_judge(REQUEST, CONFIG)

    assert judgement.result_kind == "full"
    feedback = [(stage, request.feedback) for stage, request in judge.requests]
    assert feedback[0] == ("stage 1", None)
    assert "No transcript turn" in feedback[1][1]
    # Stage 2 starts without the reason stage 1 was retried for.
    assert feedback[2] == ("stage 2", None)
    assert "limit" in feedback[3][1]


def test_a_report_that_does_not_match_the_schema_is_retried(use_judge) -> None:
    def broken() -> JudgeQualitative:
        return JudgeQualitative.model_validate({"winner": "draw", "narrative": "x"})

    judge = use_judge(ScriptedJudge([broken, qualitative()], [every_metric()]))

    assert rules.run_judge(REQUEST, CONFIG).result_kind == "full"
    assert "schema" in judge.requests[1][1].feedback
    assert "winner" in judge.requests[1][1].feedback


@pytest.mark.parametrize(("retries", "tries"), [(0, 1), (1, 2), (2, 3)])
def test_stage_1_failures_end_the_run_after_the_retries(
    use_judge, monkeypatch: pytest.MonkeyPatch, retries: int, tries: int
) -> None:
    judge = use_judge(ScriptedJudge([ai.JudgeUnavailable("down")] * 3))
    monkeypatch.setattr(settings, "judge_retries", retries)

    assert rules.run_judge(REQUEST, CONFIG) is None
    assert len(judge.requests) == tries


def test_a_rejected_stage_2_gives_a_narrative_only_result(use_judge) -> None:
    rejected = every_metric(1, **{METRIC.id: LIMIT + 1})
    use_judge(ScriptedJudge([qualitative()], [every_metric(LIMIT + 1), rejected]))

    judgement = rules.run_judge(REQUEST, CONFIG)

    assert judgement.result_kind == "narrative_only"
    assert judgement.deltas == {}
    # The last rejected proposal is kept for display.
    assert judgement.quantitative == rejected
    assert "limit" in judgement.rejection_reason
    assert judgement.needs_review is True


def test_an_unavailable_stage_2_gives_a_narrative_only_result(use_judge) -> None:
    use_judge(ScriptedJudge([qualitative()], [ai.JudgeUnavailable(), ai.JudgeUnavailable()]))

    judgement = rules.run_judge(REQUEST, CONFIG)

    assert (judgement.result_kind, judgement.quantitative) == ("narrative_only", None)
    assert judgement.rejection_reason == "The judge is unavailable"


@pytest.mark.parametrize(
    ("rule", "kind", "applied"),
    [("narrative_only", "narrative_only", {}), ("neutral", "neutral", {METRIC.id: 2})],
)
def test_an_uncovered_outcome_skips_stage_2_and_follows_the_topic_rule(
    use_judge, rule: str, kind: str, applied: dict
) -> None:
    neutral = {METRIC.id: 2}
    config = replace(CONFIG, unknown_claim_rule=rule, neutral_deltas=neutral)
    report = qualitative(
        categories=[
            CategoryChoice(category_id=c.id, choice_id=OTHER_CHOICE, explanation="Yeni etki")
            for c in CONFIG.categories
        ]
    )
    judge = use_judge(ScriptedJudge([report]))

    judgement = rules.run_judge(REQUEST, config)

    assert [stage for stage, _ in judge.requests] == ["stage 1"]
    assert (judgement.result_kind, judgement.quantitative) == (kind, None)
    assert {k: v for k, v in judgement.deltas.items() if v} == applied
    assert (judgement.rejection_reason, judgement.needs_review) == (None, True)


# Time limits (FR-11, NFR-11)


def test_a_hanging_judge_is_abandoned_after_the_timeout(
    use_judge, monkeypatch: pytest.MonkeyPatch
) -> None:
    def hang() -> JudgeQualitative:
        time.sleep(1)
        return qualitative()

    use_judge(ScriptedJudge([hang, hang]))
    monkeypatch.setattr(settings, "ai_timeout_seconds", 0.1)

    started = time.monotonic()
    assert rules.run_judge(REQUEST, CONFIG) is None
    assert time.monotonic() - started < 0.9


def test_no_try_runs_past_the_evaluation_budget(use_judge, monkeypatch: pytest.MonkeyPatch) -> None:
    def slow_report() -> JudgeQualitative:
        time.sleep(0.15)
        return qualitative()

    def hang() -> JudgeQuantitative:
        time.sleep(1)
        return every_metric()

    judge = use_judge(ScriptedJudge([slow_report], [hang, hang]))
    monkeypatch.setattr(settings, "ai_timeout_seconds", 5)
    monkeypatch.setattr(settings, "evaluation_budget_seconds", 0.3)

    started = time.monotonic()
    judgement = rules.run_judge(REQUEST, CONFIG)

    assert time.monotonic() - started < 0.9
    # Stage 2's first try gets only what stage 1 left; no time remains for a second.
    assert [stage for stage, _ in judge.requests] == ["stage 1", "stage 2"]
    assert judgement.result_kind == "narrative_only"
    assert judgement.rejection_reason == "The evaluation ran out of time"
