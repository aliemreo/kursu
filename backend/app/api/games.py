import json
import uuid
from collections.abc import Iterator
from typing import Annotated, Any

from fastapi import APIRouter, HTTPException, Path, Response, status
from fastapi.responses import StreamingResponse
from sqlalchemy import func, select
from sqlalchemy.exc import IntegrityError

from app import ai, capacity, models
from app import game as rules
from app.ai.warmup import wake_opponent
from app.api.deps import CurrentUser, DbSession
from app.content import GAME_METRICS
from app.errors import ApiError
from app.schemas import (
    ChooseSideRequest,
    CreateGameRequest,
    EvaluationResult,
    Game,
    GameRename,
    GameResults,
    GameSummary,
    JudgeQualitative,
    JudgeQuantitative,
    Metric,
    MetricChange,
    OpponentTurnResult,
    Session,
    SessionResult,
    Speaker,
    Topic,
    Turn,
    TurnRequest,
    TurnResult,
    Verdict,
)

router = APIRouter(prefix="/games", tags=["games"])

SessionNo = Annotated[int, Path(ge=1)]

# Who speaks next in each session status; no one in the others.
NEXT_SPEAKER: dict[str, Speaker] = {
    "awaiting_player": "player",
    "awaiting_opponent": "opponent",
}


def owned_game(
    db: DbSession, game_id: uuid.UUID, user: models.User, *, lock: bool = False
) -> models.Game:
    """The user's game. With `lock`, the game row stays locked until the request commits, so
    concurrent changes to the same game run one after the other (PostgreSQL; SQLite ignores
    it and serialises writes anyway)."""
    game = db.get(models.Game, game_id, with_for_update=lock)
    # Someone else's game is reported as missing, so game ids cannot be probed.
    if game is None or game.owner_id != user.id:
        raise ApiError(status.HTTP_404_NOT_FOUND, "GAME_NOT_FOUND", "Game not found")
    return game


METRIC_NAMES = {metric.id: metric.name for metric in GAME_METRICS}


def to_metrics(values: dict[str, float]) -> list[Metric]:
    return [
        Metric(id=m.id, name=m.name, value=values[m.id], min=m.min, max=m.max) for m in GAME_METRICS
    ]


def to_verdict(session: models.DebateSession) -> Verdict:
    verdict = session.verdict
    return Verdict(
        session_no=session.session_no,
        result_kind=verdict.result_kind,
        qualitative=JudgeQualitative.model_validate(verdict.qualitative),
        quantitative=(
            JudgeQuantitative.model_validate(verdict.quantitative)
            if verdict.quantitative is not None
            else None
        ),
        rejection_reason=verdict.rejection_reason,
        adopted_side=verdict.adopted_side,
        metric_changes=[
            # A metric removed from the configuration since keeps its id as its name.
            MetricChange(name=METRIC_NAMES.get(change["metric_id"], change["metric_id"]), **change)
            for change in verdict.metric_changes
        ],
        judge_model=verdict.judge_model,
    )


def to_session(session: models.DebateSession) -> Session:
    return Session(
        session_no=session.session_no,
        topic=Topic.model_validate(session.topic),
        player_side=session.player_side,
        status=session.status,
        next_speaker=NEXT_SPEAKER.get(session.status),
        rounds_played=session.rounds_played,
        max_rounds=session.max_rounds,
        turns=[Turn.model_validate(t) for t in session.turns],
        verdict_available=session.verdict is not None,
        adopted_side=session.verdict.adopted_side if session.verdict else None,
    )


def to_summary(game: models.Game) -> GameSummary:
    return GameSummary(
        id=game.id,
        name=game.name,
        status=game.status,
        session_count=len(game.sessions),
        completed_sessions=sum(s.status == "finished" for s in game.sessions),
        current_session=game.current_session,
        final_score=game.final_score,
        created_at=game.created_at,
        finished_at=game.finished_at,
    )


def to_game(game: models.Game) -> Game:
    return Game(
        **to_summary(game).model_dump(),
        catalog_version=game.catalog_version,
        metrics=to_metrics(game.metrics),
        sessions=[to_session(s) for s in game.sessions],
    )


@router.get("", response_model=list[GameSummary])
def list_games(db: DbSession, user: CurrentUser) -> list[GameSummary]:
    """The player's own games, newest first."""
    games = db.scalars(
        select(models.Game)
        .where(models.Game.owner_id == user.id)
        .order_by(models.Game.created_at.desc())
    )
    return [to_summary(g) for g in games]


def played_topics(db: DbSession, user: models.User) -> dict[str, int]:
    """How many sessions of each topic the player has played: those with a chosen side, so a
    topic that was given but never debated does not count."""
    rows = db.execute(
        select(models.DebateSession.topic_id, func.count())
        .join(models.Game)
        .where(models.Game.owner_id == user.id, models.DebateSession.player_side.is_not(None))
        .group_by(models.DebateSession.topic_id)
    )
    return {topic_id: count for topic_id, count in rows}


@router.post("", status_code=status.HTTP_201_CREATED, response_model=Game)
def create_game(body: CreateGameRequest, db: DbSession, user: CurrentUser) -> Game:
    """Start a game with the player's topics or their least played ones; an unfinished earlier
    game stays saved."""
    played = played_topics(db, user) if body.topic_ids is None else None
    game = rules.create_game(user, body.session_count, body.topic_ids, played)
    db.add(game)
    db.commit()
    wake_opponent()  # the first opponent turn is a few screens away
    return to_game(game)


@router.get("/{game_id}", response_model=Game)
def get_game(game_id: uuid.UUID, db: DbSession, user: CurrentUser) -> Game:
    return to_game(owned_game(db, game_id, user))


@router.patch("/{game_id}", response_model=GameSummary)
def rename_game(
    game_id: uuid.UUID, body: GameRename, db: DbSession, user: CurrentUser
) -> GameSummary:
    """Name the game, finished or not; an empty name or null removes the name."""
    game = owned_game(db, game_id, user, lock=True)
    game.name = body.name or None
    db.commit()
    return to_summary(game)


@router.delete("/{game_id}", status_code=status.HTTP_204_NO_CONTENT, response_class=Response)
def delete_game(game_id: uuid.UUID, db: DbSession, user: CurrentUser) -> Response:
    """Delete an unfinished game with its sessions, turns and verdicts. The lock lets a
    request changing the game finish first; one that comes after finds no game (404)."""
    game = owned_game(db, game_id, user, lock=True)
    # A finished game's score is on the leaderboard, so it stays.
    if game.status == "finished":
        raise ApiError(status.HTTP_409_CONFLICT, "GAME_FINISHED", "The game has already finished")
    db.delete(game)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)


@router.get("/{game_id}/results", response_model=GameResults)
def get_results(game_id: uuid.UUID, db: DbSession, user: CurrentUser) -> GameResults:
    """The final score and a summary of every session of a finished game (FR-14)."""
    game = owned_game(db, game_id, user)
    if game.status != "finished":
        raise ApiError(status.HTTP_409_CONFLICT, "GAME_NOT_FINISHED", "The game is not finished")
    sessions = []
    for session in game.sessions:
        verdict = to_verdict(session)
        sessions.append(
            SessionResult(
                session_no=session.session_no,
                topic_title=Topic.model_validate(session.topic).title,
                player_side=session.player_side,
                winner=verdict.qualitative.winner,
                victory_strength=verdict.qualitative.victory_strength,
                result_kind=verdict.result_kind,
                adopted_side=verdict.adopted_side,
                metric_changes=verdict.metric_changes,
            )
        )
    return GameResults(
        game_id=game.id,
        final_score=game.final_score,
        final_metrics=to_metrics(game.metrics),
        sessions=sessions,
        finished_at=game.finished_at,
    )


@router.post("/{game_id}/sessions/{session_no}/side", response_model=Session)
def choose_side(
    game_id: uuid.UUID,
    session_no: SessionNo,
    body: ChooseSideRequest,
    db: DbSession,
    user: CurrentUser,
) -> Session:
    """Choose the player's side; the opponent takes the other one."""
    # Locked, so two requests with different sides cannot both succeed.
    game = owned_game(db, game_id, user, lock=True)
    session = rules.choose_side(game, session_no, body.side)
    db.commit()
    wake_opponent()  # also for later sessions, after the server may have scaled down
    return to_session(session)


def play_opponent(
    db: DbSession, game_id: uuid.UUID, user: models.User, session_no: int
) -> tuple[models.Turn, models.DebateSession]:
    """Generate and store the pending opponent turn.

    The model can take up to a minute or more, so no transaction or row lock is held while it
    works: the state is checked under the lock, the lock is released, the model replies, and
    the turn is stored under the lock only if no other request stored it meanwhile. Otherwise
    the stored turn is returned, so concurrent calls all answer with the same turn.
    """
    request, seq = pending_opponent_turn(db, game_id, user, session_no)
    # After the transaction ended: a busy answer (503 SERVER_BUSY) changes nothing (ADR 0025).
    with capacity.opponent.enter():
        reply = rules.ask_opponent(request)
    return store_opponent_turn(db, game_id, user, session_no, seq, reply)


def pending_opponent_turn(
    db: DbSession, game_id: uuid.UUID, user: models.User, session_no: int
) -> tuple[ai.OpponentRequest, int]:
    """What the opponent needs, and the position of its turn; fails unless that turn is due.
    Ends the transaction, so no lock is held while the model works."""
    game = owned_game(db, game_id, user, lock=True)
    session = rules.get_session(game, session_no)
    request = rules.opponent_request(game, session)
    seq = len(session.turns)
    db.commit()  # nothing changed; ends the transaction and releases the lock
    return request, seq


def store_opponent_turn(
    db: DbSession,
    game_id: uuid.UUID,
    user: models.User,
    session_no: int,
    seq: int,
    reply: ai.OpponentReply,
) -> tuple[models.Turn, models.DebateSession]:
    """Store the reply as the turn at `seq`, unless another request stored that turn first;
    then that turn is returned."""
    db.expire_all()  # read what other requests stored while the model worked
    game = owned_game(db, game_id, user, lock=True)
    session = rules.get_session(game, session_no)
    if len(session.turns) == seq and session.status == "awaiting_opponent":
        turn = rules.add_opponent_turn(session, reply)
        try:
            db.commit()
            return turn, session
        except IntegrityError:
            # Another request stored this turn between our check and our commit.
            db.rollback()
            session = rules.get_session(owned_game(db, game_id, user), session_no)
    db.commit()
    stored = rules.turn_at(session, seq)
    if stored is None or stored.speaker != "opponent":
        raise ApiError(status.HTTP_409_CONFLICT, "NOT_YOUR_TURN", "No opponent turn is pending")
    return stored, session


def stored_round(
    session: models.DebateSession, client_turn_id: uuid.UUID, response: Response
) -> TurnResult | None:
    """The earlier answer for a resent turn (200), or None for a new turn."""
    stored = rules.find_round(session, client_turn_id)
    if stored is None:
        return None
    player_turn, opponent_turn = stored
    response.status_code = status.HTTP_200_OK
    return TurnResult(
        player_turn=Turn.model_validate(player_turn),
        opponent_turn=Turn.model_validate(opponent_turn) if opponent_turn else None,
        session=to_session(session),
    )


@router.post(
    "/{game_id}/sessions/{session_no}/turns",
    status_code=status.HTTP_201_CREATED,
    response_model=TurnResult,
)
def submit_turn(
    game_id: uuid.UUID,
    session_no: SessionNo,
    body: TurnRequest,
    response: Response,
    db: DbSession,
    user: CurrentUser,
) -> TurnResult:
    """Store the player's turn, then generate the opponent's reply if one is due.

    The player's turn is committed before the opponent is asked, so it is kept when the
    opponent fails; the client then retries with the opponent-turn endpoint.
    """
    try:
        game = owned_game(db, game_id, user, lock=True)
        session = rules.get_session(game, session_no)
        # Checked before the turn rules: a resent turn may arrive after the session moved on.
        if (earlier := stored_round(session, body.client_turn_id, response)) is not None:
            db.commit()
            return earlier
        player_turn = rules.add_player_turn(game, session, body.text, body.client_turn_id)
        try:
            db.commit()
        except IntegrityError:
            # A concurrent request stored this turn (same client id) or this position first.
            db.rollback()
            session = rules.get_session(owned_game(db, game_id, user), session_no)
            if (earlier := stored_round(session, body.client_turn_id, response)) is not None:
                return earlier
            raise ApiError(
                status.HTTP_409_CONFLICT, "NOT_YOUR_TURN", "This turn was already played"
            ) from None

        opponent_turn = None
        if session.status == "awaiting_opponent" and body.opponent_reply == "inline":
            opponent_turn, session = play_opponent(db, game_id, user, session_no)
    except HTTPException:
        db.rollback()
        raise
    return TurnResult(
        player_turn=Turn.model_validate(player_turn),
        opponent_turn=Turn.model_validate(opponent_turn) if opponent_turn else None,
        session=to_session(session),
    )


@router.post(
    "/{game_id}/sessions/{session_no}/opponent-turn",
    status_code=status.HTTP_201_CREATED,
    response_model=OpponentTurnResult,
)
def request_opponent_turn(
    game_id: uuid.UUID, session_no: SessionNo, db: DbSession, user: CurrentUser
) -> OpponentTurnResult:
    """Generate the pending opponent turn: the opening, a retry, or after resuming."""
    try:
        turn, session = play_opponent(db, game_id, user, session_no)
    except HTTPException:
        db.rollback()
        raise
    return OpponentTurnResult(opponent_turn=Turn.model_validate(turn), session=to_session(session))


@router.post(
    "/{game_id}/sessions/{session_no}/opponent-turn/stream",
    response_class=StreamingResponse,
    responses={200: {"content": {"text/event-stream": {}}}},
)
def stream_opponent_turn(
    game_id: uuid.UUID, session_no: SessionNo, db: DbSession, user: CurrentUser
) -> StreamingResponse:
    """The pending opponent turn as server-sent events while it is written (ADR 0009).

    The turn is checked before the stream starts, so those errors are ordinary JSON responses.
    Errors after that arrive as an `error` event, because the 200 status is already sent.
    """
    try:
        request, seq = pending_opponent_turn(db, game_id, user, session_no)
    except HTTPException:
        db.rollback()
        raise
    # Before the stream starts, so a busy answer is an ordinary 503 SERVER_BUSY (ADR 0025).
    permit = capacity.opponent.enter()

    def events() -> Iterator[str]:
        try:
            for kind, value in rules.stream_opponent(request):
                if kind == "delta":
                    yield sse("delta", {"text": value})
                elif kind == "reset":
                    yield sse("reset", {})
                else:
                    turn, session = store_opponent_turn(db, game_id, user, session_no, seq, value)
                    result = OpponentTurnResult(
                        opponent_turn=Turn.model_validate(turn), session=to_session(session)
                    )
                    yield sse("done", result.model_dump(mode="json", by_alias=True))
        except ApiError as exc:
            db.rollback()
            yield sse("error", {"detail": exc.detail, "code": exc.code})
        finally:
            permit.release()  # also when the client leaves and the generator is closed

    stream = events()
    permit.release_with(stream)  # a stream dropped before it started never runs its finally
    # no-cache and X-Accel-Buffering: proxies (nginx) must pass each event on at once.
    headers = {"Cache-Control": "no-cache", "X-Accel-Buffering": "no"}
    return StreamingResponse(stream, media_type="text/event-stream", headers=headers)


def sse(event: str, data: dict[str, Any]) -> str:
    """One server-sent event. JSON keeps the data on one line, as the format needs."""
    return f"event: {event}\ndata: {json.dumps(data, ensure_ascii=False)}\n\n"


@router.post("/{game_id}/sessions/{session_no}/evaluation", response_model=EvaluationResult)
def evaluate_session(
    game_id: uuid.UUID, session_no: SessionNo, db: DbSession, user: CurrentUser
) -> EvaluationResult:
    """Judge the session and apply the result. Repeating the call never judges or applies a
    session twice: once it has a verdict, the stored verdict is returned.

    As for opponent turns, no transaction or row lock is held while the judge works: the state
    is checked under the lock, the lock is released, the judge runs, and the verdict is stored
    under the lock only if no other request stored one meanwhile. The verdict is committed
    first (`evaluated`) and applied in a second commit (`finished`), so a failure while
    applying keeps the verdict, and the next call applies it without judging again.
    """
    try:
        game = owned_game(db, game_id, user, lock=True)
        session = rules.get_session(game, session_no)
        if session.verdict is None:
            request, config = rules.evaluation_request(session)
            db.commit()  # nothing changed; ends the transaction and releases the lock

            # The session is unchanged here, so a busy answer leaves it to be evaluated again.
            with capacity.judge.enter():
                judgement = rules.run_judge(request, config)

            db.expire_all()  # read what other requests stored while the judge worked
            game = owned_game(db, game_id, user, lock=True)
            session = rules.get_session(game, session_no)
            if session.verdict is None:
                if judgement is None:
                    rules.mark_evaluation_failed(session)
                    db.commit()
                    raise ApiError(
                        status.HTTP_503_SERVICE_UNAVAILABLE,
                        "EVALUATION_FAILED",
                        "The judge could not evaluate the session; try again",
                    )
                rules.store_verdict(game, session, judgement)
                db.commit()
                # The commit released the lock; take it again, with fresh state, to apply.
                db.expire_all()
                game = owned_game(db, game_id, user, lock=True)
                session = rules.get_session(game, session_no)
        if session.status == "evaluated":
            rules.apply_verdict(game, session)
        db.commit()  # also ends the transaction, and the lock, when nothing changed
    except HTTPException:
        db.rollback()
        raise
    return EvaluationResult(verdict=to_verdict(session), game=to_summary(game))


@router.get("/{game_id}/sessions/{session_no}/verdict", response_model=Verdict)
def get_verdict(
    game_id: uuid.UUID, session_no: SessionNo, db: DbSession, user: CurrentUser
) -> Verdict:
    session = rules.get_session(owned_game(db, game_id, user), session_no)
    if session.verdict is None:
        raise ApiError(
            status.HTTP_409_CONFLICT, "EVALUATION_NOT_READY", "The session has not been judged yet"
        )
    return to_verdict(session)
