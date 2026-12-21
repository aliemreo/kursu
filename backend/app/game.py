"""Game rules: create games, open sessions, take turns, judge sessions and apply results.

These functions change ORM objects but never commit; the routes decide when to commit. The
model calls (ask_opponent, stream_opponent, run_judge) touch no database object, so routes run
them outside any transaction.
"""

import logging
import math
import queue
import threading
import time
import uuid
from collections.abc import Callable, Iterator, Mapping
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, replace
from datetime import UTC, datetime
from typing import Any, Literal

from fastapi import status
from pydantic import ValidationError

from app import ai, content, monitoring
from app.ai import side_check
from app.config import settings
from app.content import (
    DEBATE_PERFORMANCE,
    GAME_METRICS,
    MAIN_BENEFIT,
    MAIN_COST,
    OTHER_CHOICE,
    PERFORMANCE_CHANGE,
    TopicConfig,
    final_score,
)
from app.errors import ApiError
from app.models import DebateSession, Game, Turn, User, Verdict
from app.schemas import JudgeQualitative, JudgeQuantitative, ResultKind, Side, Speaker, Topic

logger = logging.getLogger(__name__)


def opposite(side: Side) -> Side:
    return "against" if side == "for" else "for"


def create_game(
    owner: User,
    session_count: int,
    topic_ids: list[str] | None = None,
    played: Mapping[str, int] | None = None,
) -> Game:
    """A new game with a different catalog topic per session and every metric at its start.
    The sessions debate `topic_ids` in their order, or, without them, the topics the player has
    played least (`played`, sessions per topic)."""
    config = content.game_config()
    if not config.min_sessions <= session_count <= config.max_sessions:
        raise ApiError(
            status.HTTP_422_UNPROCESSABLE_CONTENT,
            "INVALID_SESSION_COUNT",
            f"A game has {config.min_sessions} to {config.max_sessions} sessions",
        )
    if topic_ids is None:
        topic_ids = content.pick_topics(session_count, played)
    elif (
        len(topic_ids) != session_count
        or len(set(topic_ids)) != len(topic_ids)
        or not set(topic_ids) <= content.TOPICS.keys()
    ):
        raise ApiError(
            status.HTTP_422_UNPROCESSABLE_CONTENT,
            "INVALID_TOPICS",
            "Choose one different catalog topic for each session",
        )
    sessions = [
        DebateSession(
            session_no=no,
            topic_id=topic_id,
            topic=content.TOPICS[topic_id].topic.model_dump(mode="json"),
            player_side=None,
            max_rounds=config.rounds_per_session,
            status="choosing_side" if no == 1 else "pending",
        )
        for no, topic_id in enumerate(topic_ids, start=1)
    ]
    return Game(
        owner_id=owner.id,
        status="active",
        current_session=1,
        catalog_version=config.catalog_version,
        metrics={metric.id: metric.initial for metric in GAME_METRICS},
        sessions=sessions,
    )


def get_session(game: Game, session_no: int) -> DebateSession:
    if not 1 <= session_no <= len(game.sessions):
        raise ApiError(status.HTTP_404_NOT_FOUND, "SESSION_NOT_FOUND", "Session not found")
    return game.sessions[session_no - 1]


def choose_side(game: Game, session_no: int, side: Side) -> DebateSession:
    """Record the player's side once, while the session is open for it."""
    session = get_session(game, session_no)
    if session.player_side is not None:
        raise ApiError(
            status.HTTP_409_CONFLICT, "SIDE_ALREADY_CHOSEN", "The side is already chosen"
        )
    if session.status != "choosing_side":
        raise ApiError(status.HTTP_409_CONFLICT, "SESSION_NOT_ACTIVE", "The session is not open")
    session.player_side = side
    # The `for` side speaks first, so choosing `against` lets the opponent open.
    advance(session)
    return session


def topic_config(session: DebateSession) -> TopicConfig:
    """The catalog rules (categories, metric limits) of the session's topic."""
    config = content.TOPICS.get(session.topic_id)
    if config is None:
        raise ApiError(
            status.HTTP_409_CONFLICT,
            "SESSION_NOT_ACTIVE",
            f"Topic {session.topic_id!r} is no longer in the catalog",
        )
    return config


def speaker_at(session: DebateSession, index: int) -> Speaker:
    """Who gives turn `index` (from 0): the `for` side takes the even turns."""
    side: Side = "for" if index % 2 == 0 else "against"
    return "player" if side == session.player_side else "opponent"


def advance(session: DebateSession) -> None:
    """Set the status from the turns so far: each side speaks `max_rounds` times, then the
    session waits for evaluation."""
    count = len(session.turns)
    if count >= 2 * session.max_rounds:
        session.status = "awaiting_evaluation"
    elif speaker_at(session, count) == "player":
        session.status = "awaiting_player"
    else:
        session.status = "awaiting_opponent"


def check_turn(game: Game, session: DebateSession, speaker: Speaker) -> None:
    """Reject a turn by `speaker` unless the session is waiting for exactly that speaker."""
    if game.status == "finished":
        raise ApiError(status.HTTP_409_CONFLICT, "GAME_FINISHED", "The game has already finished")
    if session.status == f"awaiting_{speaker}":
        return
    if session.status in ("awaiting_player", "awaiting_opponent"):
        raise ApiError(status.HTTP_409_CONFLICT, "NOT_YOUR_TURN", f"It is not the {speaker}'s turn")
    raise ApiError(
        status.HTTP_409_CONFLICT, "SESSION_NOT_ACTIVE", "The session is not open for turns"
    )


def find_round(
    session: DebateSession, client_turn_id: uuid.UUID
) -> tuple[Turn, Turn | None] | None:
    """The player turn stored with `client_turn_id` and the opponent's reply to it, if any."""
    for turn in session.turns:
        if turn.client_turn_id == client_turn_id:
            following = turn_at(session, turn.seq + 1)
            return turn, following if following and following.speaker == "opponent" else None
    return None


def turn_at(session: DebateSession, seq: int) -> Turn | None:
    return next((turn for turn in session.turns if turn.seq == seq), None)


def add_player_turn(
    game: Game, session: DebateSession, text: str, client_turn_id: uuid.UUID
) -> Turn:
    check_turn(game, session, "player")
    turn = Turn(
        id=uuid.uuid4(),
        seq=len(session.turns),
        speaker="player",
        text=text,
        citations=[],
        client_turn_id=client_turn_id,
    )
    session.turns.append(turn)
    advance(session)
    return turn


def opponent_request(game: Game, session: DebateSession) -> ai.OpponentRequest:
    """What the opponent needs for its pending turn; fails unless that turn is due."""
    check_turn(game, session, "opponent")
    return ai.OpponentRequest(
        topic=Topic.model_validate(session.topic),
        side=opposite(session.player_side),
        # Speaker and text stay separate, so the adapter can mark the player's text as data.
        transcript=[ai.TranscriptLine(t.speaker, t.text) for t in session.turns],
        round_no=sum(t.speaker == "opponent" for t in session.turns) + 1,
        max_rounds=session.max_rounds,
    )


# Model calls run here so that a try can be abandoned after settings.ai_timeout_seconds even
# when an adapter does not enforce the timeout itself. An abandoned call keeps its worker until
# the adapter returns, so adapters must still time out on their own; the pool bounds the damage.
# Sized like the opponent's gate (app/capacity.py), so an admitted call never waits in here.
_opponent_calls = ThreadPoolExecutor(
    max_workers=settings.ai_max_concurrent, thread_name_prefix="opponent"
)


def ask_opponent(request: ai.OpponentRequest) -> ai.OpponentReply:
    """The opponent's reply, tried 1 + settings.opponent_retries times, each try for at most
    settings.ai_timeout_seconds. Does not touch the database, so it runs outside any
    transaction."""
    opponent = ai.get_opponent()
    tries = 1 + settings.opponent_retries
    for attempt in range(1, tries + 1):
        started = time.monotonic()
        future = _opponent_calls.submit(opponent.reply, request)
        try:
            reply = future.result(timeout=settings.ai_timeout_seconds)
        except ai.OpponentUnavailable:
            _log_try("reply", attempt, tries, started, "unavailable")
            continue
        except TimeoutError:
            # A call that has not started yet is dropped, so a timed-out try costs nothing.
            future.cancel()
            _log_try("reply", attempt, tries, started, "timeout")
            continue
        text = reply.text.strip()
        # An empty reply is invalid output and counts as a failed try.
        if not text:
            _log_try("reply", attempt, tries, started, "empty")
            continue
        # So does a reply for the player's side, except on the last try (ADR 0021).
        if attempt < tries and not side_check.on_side(request, text):
            _log_try("reply", attempt, tries, started, "off_side", chars=len(text))
            continue
        _log_try("reply", attempt, tries, started, "ok", chars=len(text))
        return replace(reply, text=text)
    raise ApiError(
        status.HTTP_503_SERVICE_UNAVAILABLE, "OPPONENT_UNAVAILABLE", "The opponent could not reply"
    )


OpponentEvent = (
    tuple[Literal["delta"], str] | tuple[Literal["reset"], None] | tuple[Literal["reply"], Any]
)


def stream_opponent(request: ai.OpponentRequest) -> Iterator[OpponentEvent]:
    """ask_opponent as a stream (ADR 0009): ("delta", text) pieces of the reply, ("reset", None)
    when a failed try is dropped and the next one starts, then ("reply", OpponentReply). Same
    tries and per-try time limit as ask_opponent, and the same ApiError when all of them fail.
    Does not touch the database."""
    opponent = ai.get_opponent()
    tries = 1 + settings.opponent_retries
    sent = False
    for attempt in range(1, tries + 1):
        if sent:
            yield ("reset", None)
            sent = False
        pieces: queue.Queue[Any] = queue.Queue()
        stop = threading.Event()
        _opponent_calls.submit(_pump, opponent, request, pieces, stop)
        started = time.monotonic()
        deadline = started + settings.ai_timeout_seconds
        first: float | None = None
        outcome = "timeout"
        try:
            while True:
                item = pieces.get(timeout=max(0.0, deadline - time.monotonic()))
                if isinstance(item, Exception):
                    outcome = "unavailable"
                    break
                if isinstance(item, ai.OpponentReply):
                    text = item.text.strip()
                    if not text:  # an empty reply is invalid output, as in ask_opponent
                        outcome = "empty"
                        break
                    if attempt < tries and not side_check.on_side(request, text):
                        outcome = "off_side"  # the client gets a reset, then the next try
                        break
                    _log_try("stream", attempt, tries, started, "ok", first, len(text))
                    yield ("reply", replace(item, text=text))
                    return
                if first is None:
                    first = time.monotonic()
                yield ("delta", item)
                sent = True
        except queue.Empty:
            pass  # this try's time is up
        finally:
            # Also when the client goes away: the adapter stops at its next piece.
            stop.set()
        _log_try("stream", attempt, tries, started, outcome, first)
    raise ApiError(
        status.HTTP_503_SERVICE_UNAVAILABLE, "OPPONENT_UNAVAILABLE", "The opponent could not reply"
    )


def _log_try(
    mode: str,
    attempt: int,
    tries: int,
    started: float,
    outcome: str,
    first: float | None = None,
    chars: int = 0,
) -> None:
    """One line per opponent try, for latency and cost measurements (WBS-4.6). No debate text:
    only the outcome, the times and the reply's length."""
    elapsed = time.monotonic() - started
    failed = outcome in ("unavailable", "timeout", "empty")
    monitoring.record_model("opponent", elapsed, ok=not failed)
    if first is not None:
        monitoring.record_model("opponent_first_piece", first - started)
    first_piece = f", first piece after {first - started:.2f} s" if first is not None else ""
    logger.info(
        "Opponent %s try %d/%d: %s after %.2f s%s, %d characters (%s, %s)",
        mode,
        attempt,
        tries,
        outcome,
        elapsed,
        first_piece,
        chars,
        settings.active_opponent_provider,
        settings.opponent_model or "no model name",
    )


def _pump(
    opponent: ai.Opponent,
    request: ai.OpponentRequest,
    pieces: "queue.Queue[Any]",
    stop: threading.Event,
) -> None:
    """Runs one try in a worker and passes what it writes to stream_opponent."""
    if stop.is_set():
        return  # the try's time ran out (or the client left) before a worker was free
    try:
        stream = getattr(opponent, "stream", None)
        items = stream(request) if stream else [opponent.reply(request)]
        for item in items:
            if stop.is_set():
                return
            pieces.put(item)
        pieces.put(ai.OpponentUnavailable("the reply ended without a result"))
    except Exception as exc:
        if not isinstance(exc, ai.OpponentUnavailable):
            logger.exception("Opponent stream failed")
        pieces.put(exc)


def add_opponent_turn(session: DebateSession, reply: ai.OpponentReply) -> Turn:
    turn = Turn(
        id=uuid.uuid4(),
        seq=len(session.turns),
        speaker="opponent",
        text=reply.text,
        citations=[c.model_dump(mode="json") for c in reply.citations],
    )
    session.turns.append(turn)
    advance(session)
    return turn


# Evaluation (WBS-3.3, ADR 0005)


def evaluation_request(session: DebateSession) -> tuple[ai.JudgeRequest, TopicConfig]:
    """What the judge needs for a session whose debate is over; fails for any other session."""
    if session.status not in ("awaiting_evaluation", "evaluation_failed"):
        raise ApiError(
            status.HTTP_409_CONFLICT, "SESSION_NOT_ACTIVE", "The debate of this session is not over"
        )
    config = topic_config(session)
    request = ai.JudgeRequest(
        topic=Topic.model_validate(session.topic),
        player_side=session.player_side,
        # Speaker and text stay separate, so the adapter can mark the player's text as data.
        transcript=[(str(t.id), ai.TranscriptLine(t.speaker, t.text)) for t in session.turns],
        category_options={c.id: c.choices for c in config.categories},
        max_delta=config.max_delta,
        effects=config.effects,
    )
    return request, config


def adopted_side(player_side: Side, winner: str) -> Side:
    """The side whose policy is adopted: the winner's (FR-12)."""
    return player_side if winner == "player" else opposite(player_side)


@dataclass(frozen=True)
class Judgement:
    """The judge's validated result for a session, before it is stored."""

    qualitative: JudgeQualitative
    # The applied stage 2 report, or the last rejected one for display; None when there is none.
    quantitative: JudgeQuantitative | None
    result_kind: ResultKind
    # The change to apply per metric id; a metric not named changes by 0.
    deltas: dict[str, float]
    rejection_reason: str | None
    needs_review: bool
    judge_model: str


# Like the opponent's calls: a try can be abandoned when its time is up, even if the adapter
# does not enforce a timeout itself.
_judge_calls = ThreadPoolExecutor(
    max_workers=settings.ai_max_concurrent, thread_name_prefix="judge"
)


def ask_stage[R](
    stage: str,
    ask: Callable[[ai.JudgeRequest], R],
    request: ai.JudgeRequest,
    validate: Callable[[R], str | None],
    deadline: float,
) -> tuple[R | None, R | None, str]:
    """One judge stage, tried 1 + settings.judge_retries times until its report passes
    `validate`. A try may take settings.ai_timeout_seconds, and none runs past `deadline`
    (a time.monotonic() value).

    Returns (report, None, "") for a valid report, otherwise (None, the last rejected report or
    None, why the last try failed). Why a report was rejected is sent with the next try as
    `feedback`, so a real adapter can constrain its prompt.
    """
    tries = 1 + settings.judge_retries
    rejected: R | None = None
    feedback: str | None = None
    reason = ""
    for attempt in range(1, tries + 1):
        remaining = deadline - time.monotonic()
        if remaining <= 0:
            reason = "The evaluation ran out of time"
            logger.warning("Judge %s: no time left for try %d of %d", stage, attempt, tries)
            break
        # A try that the budget cuts short leaves no time for another one.
        cut_by_budget = remaining < settings.ai_timeout_seconds
        started = time.monotonic()
        future = _judge_calls.submit(ask, replace(request, feedback=feedback))
        try:
            report = future.result(timeout=min(settings.ai_timeout_seconds, remaining))
        except TimeoutError:
            future.cancel()  # not started yet: dropped, so the timed-out try costs nothing
            if cut_by_budget:
                reason = "The evaluation ran out of time"
                monitoring.record_model("judge", time.monotonic() - started, ok=False)
                logger.warning("Judge %s, try %d of %d: %s", stage, attempt, tries, reason)
                break
            reason = "The judge did not answer in time"
        except ai.JudgeUnavailable as exc:
            reason = f"The judge is unavailable: {exc}".removesuffix(": ")
        except ValidationError as exc:
            reason = feedback = "The report does not match the schema: " + "; ".join(
                f"{'.'.join(map(str, error['loc']))}: {error['msg']}" for error in exc.errors()
            )
        else:
            invalid = validate(report)
            if invalid is None:
                monitoring.record_model("judge", time.monotonic() - started)
                # One line per try with its time, to calibrate the load tests' mock delays; no text.
                logger.info(
                    "Judge %s try %d/%d: ok after %.2f s (%s)",
                    stage,
                    attempt,
                    tries,
                    time.monotonic() - started,
                    settings.judge_model or "mock",
                )
                return report, None, ""
            rejected, reason, feedback = report, invalid, invalid
        monitoring.record_model("judge", time.monotonic() - started, ok=False)
        logger.warning(
            "Judge %s, try %d of %d failed after %.2f s: %s",
            stage,
            attempt,
            tries,
            time.monotonic() - started,
            reason,
        )
    return None, rejected, reason


def run_judge(
    request: ai.JudgeRequest, config: TopicConfig, judge: ai.Judge | None = None
) -> Judgement | None:
    """Both judge stages with validation and retries (FR-09 to FR-11), within
    settings.evaluation_budget_seconds. None when stage 1 fails; when only stage 2 fails, the
    result is narrative-only. Touches no database object. `judge` replaces the configured one
    (the judge evaluation, WBS-4.6)."""
    judge = judge or ai.get_judge()
    deadline = time.monotonic() + settings.evaluation_budget_seconds
    turn_ids = {turn_id for turn_id, _ in request.transcript}

    qualitative, _, reason = ask_stage(
        "stage 1",
        judge.qualitative,
        request,
        lambda report: validate_qualitative(report, config, turn_ids, request.player_side),
        deadline,
    )
    if qualitative is None:
        logger.error("Evaluation of topic %r failed in stage 1: %s", request.topic.id, reason)
        return None

    # Without a valid stage 2 the result is narrative-only, and the team reviews it.
    narrative_only = Judgement(
        qualitative=qualitative,
        quantitative=None,
        result_kind="narrative_only",
        deltas={},
        rejection_reason=None,
        needs_review=True,
        judge_model=judge.model_name,
    )

    if any(choice.choice_id == OTHER_CHOICE for choice in qualitative.categories):
        # An outcome the options do not cover: no metric changes are asked for, and the
        # topic's rule decides (UC-05 A1).
        logger.warning("Evaluation of topic %r found an uncovered outcome", request.topic.id)
        if config.unknown_claim_rule == "neutral":
            return replace(narrative_only, result_kind="neutral", deltas=config.neutral_deltas)
        return narrative_only

    quantitative, rejected, reason = ask_stage(
        "stage 2",
        lambda req: judge.quantitative(req, qualitative),
        request,
        lambda report: validate_quantitative(
            report, config, adopted_side(request.player_side, qualitative.winner)
        ),
        deadline,
    )
    if quantitative is None:
        logger.error("Evaluation of topic %r failed in stage 2: %s", request.topic.id, reason)
        return replace(narrative_only, quantitative=rejected, rejection_reason=reason)
    return replace(
        narrative_only,
        quantitative=quantitative,
        result_kind="full",
        deltas={item.metric_id: item.delta for item in quantitative.metric_deltas},
        needs_review=False,
    )


def validate_qualitative(
    report: JudgeQualitative, config: TopicConfig, turn_ids: set[str], player_side: Side
) -> str | None:
    """Why a stage 1 report cannot be used, or None if it is valid (FR-09, FR-11). The main
    benefit and cost must agree with the winner's side's effects (ADR 0023)."""
    options = {c.id: c.choices for c in config.categories}
    seen: set[str] = set()
    for choice in report.categories:
        if choice.category_id not in options:
            return f"Unknown category {choice.category_id!r}"
        if choice.category_id in seen:
            return f"Category {choice.category_id!r} chosen twice"
        seen.add(choice.category_id)
        if choice.choice_id == OTHER_CHOICE:
            if not (choice.explanation or "").strip():
                return f"Category {choice.category_id!r} is 'other' without an explanation"
        elif choice.choice_id not in options[choice.category_id]:
            return f"Unknown choice {choice.choice_id!r} for {choice.category_id!r}"
    if missing := [category_id for category_id in options if category_id not in seen]:
        return f"No choice for the categories {missing}"
    if not report.narrative.strip():
        return "The narrative is empty"
    if not report.evidence:
        return "No transcript turn is cited as evidence"
    for evidence in report.evidence:
        if evidence.turn_id not in turn_ids:
            return f"Evidence cites unknown turn {evidence.turn_id!r}"
    return benefit_and_cost_problem(report, config, adopted_side(player_side, report.winner))


def benefit_and_cost_problem(
    report: JudgeQualitative, config: TopicConfig, adopted: Side
) -> str | None:
    """The main benefit must be a metric the adopted side raises and the main cost one it
    lowers, when it has such a metric. Named by side, as the judge sees the debate."""
    if not config.effects:
        return None
    chosen = {choice.category_id: choice.choice_id for choice in report.categories}
    for category_id, wanted, verb in ((MAIN_BENEFIT, 1, "raises"), (MAIN_COST, -1, "lowers")):
        metrics = [m for m in config.max_delta if config.effect(adopted, m) * wanted > 0]
        choice = chosen.get(category_id)
        if metrics and choice not in (*metrics, OTHER_CHOICE, None):
            return (
                f"{category_id} must be a metric the {adopted!r} side's policy {verb}: "
                f"one of {metrics}"
            )
    return None


def validate_quantitative(
    report: JudgeQuantitative, config: TopicConfig, adopted: Side
) -> str | None:
    """Why a stage 2 report cannot be applied, or None if it is valid (FR-10, FR-11). Every
    change follows the direction of the adopted side's effect (ADR 0023)."""
    seen: set[str] = set()
    for item in report.metric_deltas:
        if item.metric_id not in config.max_delta:
            return f"Unknown metric {item.metric_id!r}"
        if item.metric_id in seen:
            return f"Metric {item.metric_id!r} changed twice"
        seen.add(item.metric_id)
        # The schema already refuses NaN and infinity; this also covers unvalidated reports.
        if not math.isfinite(item.delta):
            return f"Change for {item.metric_id!r} is not a finite number"
        if abs(item.delta) > config.max_delta[item.metric_id]:
            return f"Change {item.delta} for {item.metric_id!r} exceeds the topic's limit"
        if problem := direction_problem(item.metric_id, item.delta, config, adopted):
            return problem
    if missing := [metric_id for metric_id in config.max_delta if metric_id not in seen]:
        return f"No change proposed for the metrics {missing}"
    return None


def direction_problem(
    metric_id: str, delta: float, config: TopicConfig, adopted: Side
) -> str | None:
    """Why a change goes against the adopted side's effect on the metric, or None. A topic
    without effects allows either direction."""
    if not config.effects:
        return None
    effect = config.effect(adopted, metric_id)
    if effect == 0 and delta != 0:
        return f"{metric_id!r} does not change under the {adopted!r} side's policy: propose 0"
    if effect * delta < 0:
        allowed = "0 or more" if effect > 0 else "0 or less"
        return (
            f"Change {delta} for {metric_id!r} goes against the {adopted!r} side's policy: "
            f"propose {allowed}"
        )
    return None


def metric_changes(
    values: dict[str, float], deltas: dict[str, float], proposed: dict[str, float]
) -> list[dict[str, Any]]:
    """What applying `deltas` does to every metric. A metric stops at its own bounds; the
    change is then marked capped, so it is shown and never cut silently."""
    changes = []
    for metric in GAME_METRICS:
        before, delta = values[metric.id], deltas.get(metric.id, 0)
        after = min(metric.max, max(metric.min, before + delta))
        capped = after != before + delta
        changes.append(
            {
                "metric_id": metric.id,
                "before": before,
                "proposed_delta": proposed.get(metric.id),
                "applied_delta": after - before if capped else delta,
                "after": after,
                "capped": capped,
            }
        )
    return changes


def performance_delta(qualitative: JudgeQualitative) -> float:
    """The change of the player's debate performance after a session (ADR 0015)."""
    return PERFORMANCE_CHANGE[qualitative.winner][qualitative.victory_strength]


def store_verdict(game: Game, session: DebateSession, judgement: Judgement) -> Verdict:
    """Store the judgement and what it does to every metric; the session is then `evaluated`.
    Debate performance changes with every verdict, also when stage 2 failed. Nothing is
    applied to the game yet (apply_verdict)."""
    proposed = (
        {item.metric_id: item.delta for item in judgement.quantitative.metric_deltas}
        if judgement.quantitative
        else {}
    )
    side, winner = session.player_side, judgement.qualitative.winner
    session.verdict = Verdict(
        result_kind=judgement.result_kind,
        qualitative=judgement.qualitative.model_dump(mode="json"),
        quantitative=(
            judgement.quantitative.model_dump(mode="json") if judgement.quantitative else None
        ),
        rejection_reason=judgement.rejection_reason,
        # The winning side's policy is adopted (FR-12).
        adopted_side=adopted_side(side, winner),
        metric_changes=metric_changes(
            game.metrics,
            judgement.deltas | {DEBATE_PERFORMANCE.id: performance_delta(judgement.qualitative)},
            proposed,
        ),
        needs_review=judgement.needs_review,
        judge_model=judgement.judge_model,
    )
    session.status = "evaluated"
    return session.verdict


def mark_evaluation_failed(session: DebateSession) -> None:
    """Stage 1 failed: metrics stay unchanged and the evaluation can be repeated."""
    session.status = "evaluation_failed"


def apply_verdict(game: Game, session: DebateSession) -> None:
    """Apply the stored verdict of an `evaluated` session: its metric changes, then the next
    session opens or the game finishes with its final score (FR-12, FR-13). The session is
    `finished` afterwards, so the verdict is never applied twice."""
    if session.status != "evaluated" or session.verdict is None:
        raise ValueError(f"Session {session.session_no} has no verdict waiting to be applied")
    game.metrics = game.metrics | {
        change["metric_id"]: change["after"] for change in session.verdict.metric_changes
    }
    session.status = "finished"
    if session.session_no < len(game.sessions):
        game.current_session = session.session_no + 1
        game.sessions[session.session_no].status = "choosing_side"
    else:
        game.status = "finished"
        game.final_score = final_score(game.metrics)
        game.finished_at = datetime.now(UTC)
