"""The admin page's numbers (WBS-6.2, ADR 0026): only for the accounts in ADMIN_EMAILS.

Requests, model calls and online players come from app/monitoring.py (this process, the last
hour); players, games, verdicts and page counts from the database. Counts only: no player's
text, email or name.
"""

from datetime import UTC, date, datetime, timedelta

from fastapi import APIRouter
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app import capacity, monitoring
from app.api.deps import AdminUser, DbSession
from app.models import DebateSession, Game, Turn, UiEventCount, User, Verdict
from app.monitoring import Stats
from app.schemas import (
    AdminStats,
    DatabaseStats,
    Funnel,
    GameStats,
    GateStats,
    Latency,
    MinuteStats,
    ModelStats,
    NameCount,
    RequestStats,
    RouteStats,
    ServerStats,
    TopicCount,
    UiCounts,
    UiStats,
    UserStats,
)

router = APIRouter(prefix="/admin", tags=["admin"])

# A player who stored a turn this recently counts as playing.
PLAYING_MINUTES = 10
# The average game length is taken over the games finished in this many days.
AVERAGE_GAME_DAYS = 30
TOP = 10


def _latency(stats: Stats) -> Latency:
    return Latency(
        count=stats.count,
        errors=stats.errors,
        client_errors=stats.client_errors,
        p50_ms=stats.percentile_ms(50),
        p95_ms=stats.percentile_ms(95),
        p99_ms=stats.percentile_ms(99),
    )


def _request_stats() -> RequestStats:
    totals = monitoring.traffic.totals()
    groups = {kind: Stats() for kind in ("ordinary", "model", "search")}
    routes = []
    for (kind, method, route), stats in totals.items():
        if kind in groups:
            groups[kind].merge(stats)
        routes.append(
            RouteStats(method=method, route=route, kind=kind, **_latency(stats).model_dump())
        )
    routes.sort(key=lambda r: (-r.count, r.route))
    ordinary = dict(monitoring.traffic.per_minute(lambda key: key[0] == "ordinary"))
    per_minute = [
        MinuteStats(
            minute=minute,
            requests=stats.count,
            errors=stats.errors,
            ordinary_p95_ms=ordinary[minute].percentile_ms(95) if minute in ordinary else None,
        )
        for minute, stats in monitoring.traffic.per_minute(lambda key: key[0] != "admin")
    ]
    return RequestStats(
        ordinary=_latency(groups["ordinary"]),
        model=_latency(groups["model"]),
        search=_latency(groups["search"]),
        per_minute=per_minute,
        routes=routes,
    )


def _model_stats() -> list[ModelStats]:
    return sorted(
        (
            ModelStats(
                kind=kind,
                count=stats.count,
                failures=stats.errors,
                p50_ms=stats.percentile_ms(50),
                p95_ms=stats.percentile_ms(95),
            )
            for (kind,), stats in monitoring.models.totals().items()
        ),
        key=lambda m: m.kind,
    )


def _count(db: Session, query) -> int:  # noqa: ANN001 - any select of one count
    return db.scalar(query) or 0


def _utc(value: datetime) -> datetime:
    # SQLite gives back naive times (in UTC); PostgreSQL aware ones.
    return value if value.tzinfo else value.replace(tzinfo=UTC)


def _user_stats(db: Session, now: datetime) -> UserStats:
    playing = (
        select(func.count(func.distinct(Game.owner_id)))
        .join(DebateSession, DebateSession.game_id == Game.id)
        .join(Turn, Turn.session_id == DebateSession.id)
        .where(
            Turn.speaker == "player", Turn.created_at >= now - timedelta(minutes=PLAYING_MINUTES)
        )
    )
    return UserStats(
        online=monitoring.users.online(),
        playing=_count(db, playing),
        total=_count(db, select(func.count()).select_from(User)),
        verified=_count(db, select(func.count()).where(User.email_verified_at.is_not(None))),
        registered_24h=_count(
            db, select(func.count()).where(User.created_at >= now - timedelta(days=1))
        ),
    )


def _game_stats(db: Session, now: datetime) -> GameStats:
    day_ago = now - timedelta(days=1)
    active = (
        select(func.count(func.distinct(DebateSession.game_id)))
        .join(Turn, Turn.session_id == DebateSession.id)
        .where(Turn.created_at >= now - timedelta(hours=1))
    )
    finished = db.execute(
        select(Game.created_at, Game.finished_at)
        .where(Game.finished_at >= now - timedelta(days=AVERAGE_GAME_DAYS))
        .limit(1000)
    ).all()
    minutes = [(_utc(end) - _utc(start)).total_seconds() / 60 for start, end in finished]
    played = func.count().label("sessions")
    top_topics = db.execute(
        select(DebateSession.topic_id, played)
        .where(DebateSession.player_side.is_not(None))
        .group_by(DebateSession.topic_id)
        .order_by(played.desc(), DebateSession.topic_id)
        .limit(5)
    ).all()

    def sessions_in(status: str) -> int:
        return _count(db, select(func.count()).where(DebateSession.status == status))

    def verdicts(*where) -> int:  # noqa: ANN002
        return _count(db, select(func.count()).where(Verdict.created_at >= day_ago, *where))

    return GameStats(
        started_24h=_count(db, select(func.count()).where(Game.created_at >= day_ago)),
        finished_24h=_count(db, select(func.count()).where(Game.finished_at >= day_ago)),
        active_1h=_count(db, active),
        waiting_for_evaluation=sessions_in("awaiting_evaluation"),
        evaluation_failed=sessions_in("evaluation_failed"),
        verdicts_24h=verdicts(),
        narrative_only_24h=verdicts(Verdict.result_kind == "narrative_only"),
        needs_review_24h=verdicts(Verdict.needs_review.is_(True)),
        average_game_minutes=round(sum(minutes) / len(minutes), 1) if minutes else None,
        top_topics=[TopicCount(topic_id=t, sessions=n) for t, n in top_topics],
    )


def _funnel(db: Session) -> Funnel:
    owners = func.count(func.distinct(Game.owner_id))
    return Funnel(
        registered=_count(db, select(func.count()).select_from(User)),
        verified=_count(db, select(func.count()).where(User.email_verified_at.is_not(None))),
        started_game=_count(db, select(owners)),
        got_verdict=_count(
            db,
            select(owners)
            .join(DebateSession, DebateSession.game_id == Game.id)
            .join(Verdict, Verdict.session_id == DebateSession.id),
        ),
        finished_game=_count(db, select(owners).where(Game.status == "finished")),
    )


def _ui_counts(db: Session, since: date) -> UiCounts:
    def top(kind: str) -> list[NameCount]:
        total = func.sum(UiEventCount.count).label("total")
        rows = db.execute(
            select(UiEventCount.name, total)
            .where(UiEventCount.kind == kind, UiEventCount.day >= since)
            .group_by(UiEventCount.name)
            .order_by(total.desc(), UiEventCount.name)
            .limit(TOP)
        ).all()
        return [NameCount(name=name, count=count) for name, count in rows]

    return UiCounts(pages=top("page"), clicks=top("click"))


@router.get("/stats", response_model=AdminStats)
def stats(_: AdminUser, db: DbSession) -> AdminStats:
    """Everything the admin page shows, in one answer."""
    now = datetime.now(UTC)
    today = monitoring.today_in_turkey()
    result = AdminStats(
        generated_at=now,
        started_at=monitoring.STARTED_AT,
        window_minutes=monitoring.WINDOW_MINUTES,
        users=_user_stats(db, now),
        games=_game_stats(db, now),
        funnel=_funnel(db),
        requests=_request_stats(),
        models=_model_stats(),
        capacity=[
            GateStats(
                kind=gate.kind,
                limit=gate.limit,
                max_waiting=gate.max_waiting,
                in_use=gate.in_use,
                waiting=gate.waiting,
                busy=gate.busy,
            )
            for gate in capacity.GATES
        ],
        server=ServerStats(**monitoring.server_stats()),
        database=DatabaseStats(**monitoring.database_stats(db)),
        ui=UiStats(
            today=_ui_counts(db, today),
            last_7_days=_ui_counts(db, today - timedelta(days=6)),
        ),
    )
    db.commit()
    return result
