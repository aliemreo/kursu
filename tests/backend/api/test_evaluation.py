"""Evaluating sessions and applying their results through the API
(WBS-3.3; FR-09 to FR-13, UC-05, UC-06)."""

import math
import time
import uuid
from collections.abc import Callable
from dataclasses import replace
from typing import Any

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import select
from sqlalchemy.orm import Session

from app import ai, content, models
from app import game as rules
from app.config import settings
from app.content import (
    DEBATE_PERFORMANCE,
    GAME_METRICS,
    METRIC_BY_ID,
    METRICS,
    OTHER_CHOICE,
    PERFORMANCE_CHANGE,
    TOPICS,
)
from app.schemas import CategoryChoice, JudgeQuantitative, MetricDelta

Headers = dict[str, str]


def code(response) -> tuple[int, str]:
    return response.status_code, response.json().get("code")


def game_of(client: TestClient, headers: Headers, game_id: str) -> dict:
    return client.get(f"/api/v1/games/{game_id}", headers=headers).json()


def debate(
    client: TestClient, headers: Headers, game_id: str, session_no: int = 1, side: str = "for"
) -> None:
    """Choose a side if the session asks for one, then play until the debate is over."""
    path = f"/api/v1/games/{game_id}/sessions/{session_no}"
    if game_of(client, headers, game_id)["sessions"][session_no - 1]["status"] == "choosing_side":
        assert client.post(f"{path}/side", json={"side": side}, headers=headers).status_code == 200
    while (status := game_of(client, headers, game_id)["sessions"][session_no - 1]["status"]) in (
        "awaiting_player",
        "awaiting_opponent",
    ):
        if status == "awaiting_player":
            body = {"text": "Eğitime erişim artar.", "client_turn_id": str(uuid.uuid4())}
            response = client.post(f"{path}/turns", json=body, headers=headers)
        else:
            response = client.post(f"{path}/opponent-turn", headers=headers)
        assert response.status_code == 201, response.text


def evaluate(client: TestClient, headers: Headers, game_id: str, session_no: int = 1):
    return client.post(f"/api/v1/games/{game_id}/sessions/{session_no}/evaluation", headers=headers)


def stored_verdict(db: Session, game_id: str, session_no: int = 1) -> models.Verdict | None:
    db.expire_all()
    session = db.scalar(
        select(models.DebateSession).where(
            models.DebateSession.game_id == uuid.UUID(game_id),
            models.DebateSession.session_no == session_no,
        )
    )
    return session.verdict


class CountingJudge(ai.MockJudge):
    def __init__(self) -> None:
        self.calls = 0

    def qualitative(self, request):
        self.calls += 1
        return super().qualitative(request)


class DownJudge(ai.MockJudge):
    def qualitative(self, request):
        raise ai.JudgeUnavailable("down")


class GreedyJudge(ai.MockJudge):
    """The player wins, and every metric changes by `delta` in the adopted side's direction
    (ADR 0023); a metric the policy does not touch stays."""

    def __init__(self, delta: float) -> None:
        self.delta = delta

    def decide(self, request):
        return "player", "clear"

    def quantitative(self, request, qualitative):
        side = request.adopted_side(qualitative.winner)
        return JudgeQuantitative(
            metric_deltas=[
                MetricDelta(metric_id=m, delta=math.copysign(self.delta, effect) if effect else 0)
                for m in request.metric_ids
                for effect in [request.effect(side, m)]
            ]
        )


class UncoveredOutcomeJudge(ai.MockJudge):
    def qualitative(self, request):
        report = super().qualitative(request)
        other = CategoryChoice(
            category_id=report.categories[0].category_id,
            choice_id=OTHER_CHOICE,
            explanation="Seçeneklerde olmayan bir etki",
        )
        return report.model_copy(update={"categories": [other, *report.categories[1:]]})


@pytest.fixture
def use_judge(monkeypatch: pytest.MonkeyPatch) -> Callable[[Any], Any]:
    def use(judge: Any) -> Any:
        monkeypatch.setattr(ai, "get_judge", lambda: judge)
        return judge

    return use


# Applying a result and moving on (FR-12, FR-13, UC-06)


def test_an_evaluation_applies_the_verdict_and_opens_the_next_session(
    client: TestClient, player: Headers, start_game: Callable[..., dict]
) -> None:
    game = start_game(2, side="for")
    debate(client, player, game["id"])

    response = evaluate(client, player, game["id"])

    assert response.status_code == 200, response.text
    verdict, summary = response.json()["verdict"], response.json()["game"]
    assert verdict["session_no"] == 1
    assert verdict["result_kind"] == "full"
    assert verdict["quantitative"] is not None
    winner = verdict["qualitative"]["winner"]
    assert verdict["adopted_side"] == ("for" if winner == "player" else "against")
    changes = verdict["metric_changes"]
    assert [c["metric_id"] for c in changes] == [m.id for m in GAME_METRICS]
    assert [c["name"] for c in changes] == [m.name for m in GAME_METRICS]
    # The judge proposes changes for the topic's metrics only; the other country metrics stay
    # unchanged, and the engine changes debate performance.
    at_stake = TOPICS[game["sessions"][0]["topic"]["id"]].max_delta
    performance = PERFORMANCE_CHANGE[winner][verdict["qualitative"]["victory_strength"]]
    for change, metric in zip(changes, game["metrics"], strict=True):
        assert change["before"] == metric["value"]
        assert change["after"] == change["before"] + change["applied_delta"]
        if change["metric_id"] in at_stake:
            assert change["applied_delta"] == change["proposed_delta"]
        elif change["metric_id"] == DEBATE_PERFORMANCE.id:
            assert (change["proposed_delta"], change["applied_delta"]) == (None, performance)
        else:
            assert (change["proposed_delta"], change["applied_delta"]) == (None, 0)
    assert (summary["completed_sessions"], summary["current_session"]) == (1, 2)
    assert summary["status"] == "active"

    after = game_of(client, player, game["id"])
    first, second = after["sessions"]
    assert (first["status"], first["verdict_available"]) == ("finished", True)
    assert first["adopted_side"] == verdict["adopted_side"]
    assert (second["status"], second["adopted_side"]) == ("choosing_side", None)
    assert [m["value"] for m in after["metrics"]] == [c["after"] for c in changes]
    stored = client.get(f"/api/v1/games/{game['id']}/sessions/1/verdict", headers=player)
    assert stored.json() == verdict


def test_the_last_evaluation_finishes_the_game_with_its_final_score(
    client: TestClient, player: Headers, start_game: Callable[..., dict]
) -> None:
    game_id = start_game(side="for")["id"]
    debate(client, player, game_id)

    summary = evaluate(client, player, game_id).json()["game"]

    after = game_of(client, player, game_id)
    values = {m["id"]: m["value"] for m in after["metrics"]}
    assert summary["status"] == after["status"] == "finished"
    assert summary["final_score"] == after["final_score"] == content.final_score(values)
    assert summary["finished_at"] is not None
    assert (summary["completed_sessions"], summary["current_session"]) == (1, 1)


def test_a_game_of_several_sessions_carries_its_metrics_through_to_the_end(
    client: TestClient, player: Headers, start_game: Callable[..., dict]
) -> None:
    game_id = start_game(3, side="for")["id"]
    values = [m["value"] for m in game_of(client, player, game_id)["metrics"]]

    for session_no, side in ((1, "for"), (2, "against"), (3, "for")):
        debate(client, player, game_id, session_no, side)
        verdict = evaluate(client, player, game_id, session_no).json()["verdict"]
        assert [c["before"] for c in verdict["metric_changes"]] == values
        values = [c["after"] for c in verdict["metric_changes"]]

    after = game_of(client, player, game_id)
    assert after["status"] == "finished"
    assert after["completed_sessions"] == 3
    assert [m["value"] for m in after["metrics"]] == values
    assert [s["player_side"] for s in after["sessions"]] == ["for", "against", "for"]


def test_a_change_beyond_a_metric_bound_is_capped_and_shown(
    client: TestClient,
    player: Headers,
    start_game: Callable[..., dict],
    use_judge: Callable,
    db_session: Session,
) -> None:
    game = start_game(side="for")
    game_id = game["id"]
    # Topics are picked at random: push a metric that this game's topic raises when the player,
    # on the "for" side, wins.
    config = TOPICS[game["sessions"][0]["topic"]["id"]]
    metric = METRIC_BY_ID[next(m for m in config.max_delta if config.effect("for", m) > 0)]
    stored = db_session.get(models.Game, uuid.UUID(game_id))
    stored.metrics = stored.metrics | {metric.id: metric.max - 1}
    db_session.commit()
    debate(client, player, game_id)
    use_judge(GreedyJudge(5))

    changes = evaluate(client, player, game_id).json()["verdict"]["metric_changes"]

    capped = next(c for c in changes if c["metric_id"] == metric.id)
    assert (capped["proposed_delta"], capped["applied_delta"]) == (5, 1)
    assert (capped["after"], capped["capped"]) == (metric.max, True)
    assert [c["metric_id"] for c in changes if c["capped"]] == [metric.id]


# Repeated calls (FR-12, NFR-05)


def test_a_repeated_evaluation_returns_the_verdict_without_judging_again(
    client: TestClient, player: Headers, start_game: Callable[..., dict], use_judge: Callable
) -> None:
    game_id = start_game(2, side="for")["id"]
    debate(client, player, game_id)
    judge = use_judge(CountingJudge())

    first = evaluate(client, player, game_id)
    # The game moves on before the call is repeated (a late retry, another tab).
    debate(client, player, game_id, 2, side="for")
    moved_on = game_of(client, player, game_id)
    again = evaluate(client, player, game_id)

    assert (first.status_code, again.status_code) == (200, 200)
    assert again.json()["verdict"] == first.json()["verdict"]
    assert judge.calls == 1
    assert game_of(client, player, game_id) == moved_on
    assert moved_on["sessions"][1]["status"] == "awaiting_evaluation"


def test_a_verdict_that_could_not_be_applied_is_applied_by_the_next_call(
    client: TestClient,
    player: Headers,
    start_game: Callable[..., dict],
    use_judge: Callable,
    monkeypatch: pytest.MonkeyPatch,
    db_session: Session,
) -> None:
    """UC-06 E1: the stored verdict survives a failure while applying it, and is applied once."""
    game = start_game(2, side="for")
    debate(client, player, game["id"])
    judge = use_judge(CountingJudge())
    apply_verdict = rules.apply_verdict

    def broken(*args):
        raise RuntimeError("database went away")

    monkeypatch.setattr(rules, "apply_verdict", broken)
    with pytest.raises(RuntimeError):
        evaluate(client, player, game["id"])
    db_session.rollback()  # what closing the request's database session does

    waiting = game_of(client, player, game["id"])
    assert waiting["sessions"][0]["status"] == "evaluated"
    assert waiting["sessions"][0]["verdict_available"] is True
    assert (waiting["metrics"], waiting["current_session"]) == (game["metrics"], 1)

    monkeypatch.setattr(rules, "apply_verdict", apply_verdict)
    response = evaluate(client, player, game["id"])

    assert response.status_code == 200
    assert judge.calls == 1
    after = game_of(client, player, game["id"])
    assert (after["sessions"][0]["status"], after["current_session"]) == ("finished", 2)
    expected = [c["after"] for c in response.json()["verdict"]["metric_changes"]]
    assert [m["value"] for m in after["metrics"]] == expected


def test_concurrent_evaluations_store_and_apply_one_verdict(
    client: TestClient, player: Headers, start_game: Callable[..., dict], use_judge: Callable
) -> None:
    """A second request arrives while the judge is still working on the first one."""
    game_id = start_game(2, side="for")["id"]
    debate(client, player, game_id)
    inner: list = []

    class SlowJudge(ai.MockJudge):
        calls = 0

        def qualitative(self, request):
            SlowJudge.calls += 1
            report = super().qualitative(request)
            if SlowJudge.calls == 1:
                # While the first call waits for the judge, a second call completes.
                inner.append(evaluate(client, player, game_id))
                return report.model_copy(update={"narrative": "dış istek"})
            return report.model_copy(update={"narrative": "iç istek"})

    use_judge(SlowJudge())

    outer = evaluate(client, player, game_id)

    assert (outer.status_code, inner[0].status_code) == (200, 200)
    assert outer.json()["verdict"] == inner[0].json()["verdict"]
    assert outer.json()["verdict"]["qualitative"]["narrative"] == "iç istek"
    after = game_of(client, player, game_id)
    assert (after["completed_sessions"], after["current_session"]) == (1, 2)


# Judge failures (FR-11, UC-05 E1, E2)


def test_a_failed_stage_1_changes_nothing_and_can_be_retried(
    client: TestClient, player: Headers, start_game: Callable[..., dict], use_judge: Callable
) -> None:
    game = start_game(side="for")
    debate(client, player, game["id"])
    use_judge(DownJudge())

    failed = evaluate(client, player, game["id"])

    assert code(failed) == (503, "EVALUATION_FAILED")
    after = game_of(client, player, game["id"])
    assert after["sessions"][0]["status"] == "evaluation_failed"
    assert (after["metrics"], after["status"]) == (game["metrics"], "active")
    verdict = client.get(f"/api/v1/games/{game['id']}/sessions/1/verdict", headers=player)
    assert code(verdict) == (409, "EVALUATION_NOT_READY")

    use_judge(ai.MockJudge())
    retried = evaluate(client, player, game["id"])

    assert retried.status_code == 200
    assert retried.json()["verdict"]["result_kind"] == "full"
    assert game_of(client, player, game["id"])["status"] == "finished"


def test_a_timed_out_judge_fails_the_evaluation_cleanly(
    client: TestClient,
    player: Headers,
    start_game: Callable[..., dict],
    use_judge: Callable,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    class HangingJudge(ai.MockJudge):
        def qualitative(self, request):
            time.sleep(1)
            return super().qualitative(request)

    game_id = start_game(side="for")["id"]
    debate(client, player, game_id)
    use_judge(HangingJudge())
    monkeypatch.setattr(settings, "ai_timeout_seconds", 0.1)
    monkeypatch.setattr(settings, "judge_retries", 0)

    started = time.monotonic()
    response = evaluate(client, player, game_id)

    assert code(response) == (503, "EVALUATION_FAILED")
    assert time.monotonic() - started < 0.9
    assert game_of(client, player, game_id)["sessions"][0]["status"] == "evaluation_failed"


def test_a_rejected_stage_2_gives_a_narrative_only_result_and_the_game_goes_on(
    client: TestClient,
    player: Headers,
    start_game: Callable[..., dict],
    use_judge: Callable,
    db_session: Session,
) -> None:
    game = start_game(2, side="for")
    debate(client, player, game["id"])
    use_judge(GreedyJudge(999))

    response = evaluate(client, player, game["id"])

    assert response.status_code == 200
    verdict = response.json()["verdict"]
    assert verdict["result_kind"] == "narrative_only"
    assert "limit" in verdict["rejection_reason"]
    config = TOPICS[game["sessions"][0]["topic"]["id"]]
    *country, performance = verdict["metric_changes"]
    # The player won on the "for" side: 999 in that side's direction, 0 where it changes nothing.
    assert [c["proposed_delta"] for c in country] == [
        math.copysign(999, config.effect("for", m.id)) if config.effect("for", m.id) else 0
        if m.id in config.max_delta
        else None
        for m in METRICS
    ]
    assert [c["applied_delta"] for c in country] == [0] * len(METRICS)
    # Stage 1 named a winner, so debate performance changes all the same.
    qualitative = verdict["qualitative"]
    expected = PERFORMANCE_CHANGE[qualitative["winner"]][qualitative["victory_strength"]]
    assert (performance["proposed_delta"], performance["applied_delta"]) == (None, expected)
    after = game_of(client, player, game["id"])
    assert after["metrics"][:-1] == game["metrics"][:-1]
    assert after["metrics"][-1]["value"] == performance["after"]
    assert after["current_session"] == 2
    assert stored_verdict(db_session, game["id"]).needs_review is True


@pytest.mark.parametrize(
    ("rule", "kind", "applied"),
    [("narrative_only", "narrative_only", 0), ("neutral", "neutral", 3)],
)
def test_an_uncovered_outcome_follows_the_topic_rule_and_is_flagged(
    client: TestClient,
    player: Headers,
    start_game: Callable[..., dict],
    use_judge: Callable,
    monkeypatch: pytest.MonkeyPatch,
    db_session: Session,
    rule: str,
    kind: str,
    applied: float,
) -> None:
    metric = METRICS[0]
    for topic_id, config in TOPICS.items():
        neutral = {m.id: 0 for m in METRICS} | {metric.id: 3}
        monkeypatch.setitem(
            TOPICS, topic_id, replace(config, unknown_claim_rule=rule, neutral_deltas=neutral)
        )
    game_id = start_game(side="for")["id"]
    debate(client, player, game_id)
    use_judge(UncoveredOutcomeJudge())

    verdict = evaluate(client, player, game_id).json()["verdict"]

    assert (verdict["result_kind"], verdict["quantitative"]) == (kind, None)
    assert verdict["rejection_reason"] is None
    first = verdict["metric_changes"][0]
    assert (first["proposed_delta"], first["applied_delta"]) == (None, applied)
    assert stored_verdict(db_session, game_id).needs_review is True


# What the judge is told


def test_the_judge_gets_the_transcript_with_turn_ids_and_the_topic_rules(
    client: TestClient, player: Headers, start_game: Callable[..., dict], use_judge: Callable
) -> None:
    requests: list[ai.JudgeRequest] = []

    class RecordingJudge(ai.MockJudge):
        def qualitative(self, request):
            requests.append(request)
            return super().qualitative(request)

    game_id = start_game(side="against")["id"]
    debate(client, player, game_id)
    use_judge(RecordingJudge())
    evaluate(client, player, game_id)

    (request,) = requests
    session = game_of(client, player, game_id)["sessions"][0]
    config = TOPICS[session["topic"]["id"]]
    assert [(turn_id, line.speaker, line.text) for turn_id, line in request.transcript] == [
        (t["id"], t["speaker"], t["text"]) for t in session["turns"]
    ]
    assert (request.player_side, request.topic.id, request.feedback) == (
        "against",
        session["topic"]["id"],
        None,
    )
    assert request.category_options == {c.id: c.choices for c in config.categories}
    assert request.max_delta == config.max_delta


# Who may evaluate what


def test_only_a_finished_debate_can_be_evaluated(
    client: TestClient, player: Headers, start_game: Callable[..., dict]
) -> None:
    unchosen = start_game(side=None)["id"]
    running = start_game(2, side="for")["id"]
    client.post(
        f"/api/v1/games/{running}/sessions/1/turns",
        json={"text": "İlk tur", "client_turn_id": str(uuid.uuid4())},
        headers=player,
    )

    assert code(evaluate(client, player, unchosen)) == (409, "SESSION_NOT_ACTIVE")
    assert code(evaluate(client, player, running)) == (409, "SESSION_NOT_ACTIVE")
    assert code(evaluate(client, player, running, 2)) == (409, "SESSION_NOT_ACTIVE")
    assert code(evaluate(client, player, running, 3)) == (404, "SESSION_NOT_FOUND")
    assert game_of(client, player, running)["sessions"][0]["status"] == "awaiting_player"


def test_other_players_cannot_evaluate_or_read_verdicts(
    client: TestClient,
    register: Callable[[str], Headers],
    player: Headers,
    start_game: Callable[..., dict],
) -> None:
    game_id = start_game(side="for")["id"]
    debate(client, player, game_id)
    stranger = register("yabanci")

    assert code(evaluate(client, stranger, game_id)) == (404, "GAME_NOT_FOUND")
    assert game_of(client, player, game_id)["sessions"][0]["status"] == "awaiting_evaluation"
    evaluate(client, player, game_id)
    verdict = client.get(f"/api/v1/games/{game_id}/sessions/1/verdict", headers=stranger)
    assert code(verdict) == (404, "GAME_NOT_FOUND")
    assert evaluate(client, {}, game_id).status_code == 401
