from typing import Annotated

from fastapi import APIRouter, Query
from sqlalchemy import func, select

from app import models
from app.api.deps import DbSession, OptionalUser
from app.schemas import Leaderboard, LeaderboardEntry

router = APIRouter(tags=["leaderboard"])


@router.get("/leaderboard", response_model=Leaderboard)
def get_leaderboard(
    db: DbSession,
    user: OptionalUser,
    limit: Annotated[int, Query(ge=1, le=100)] = 20,
) -> Leaderboard:
    """Players ranked by their best final score (FR-15). Public; with a valid token, `me` is
    the caller's own entry, even outside the first `limit`."""
    best = (
        select(models.Game.owner_id, func.max(models.Game.final_score).label("best_score"))
        .where(models.Game.status == "finished", models.Game.final_score.is_not(None))
        .group_by(models.Game.owner_id)
        .subquery()
    )
    # RANK gives equal scores the same rank and skips the following ones (1, 1, 3).
    ranked = (
        select(
            models.User.id.label("user_id"),
            models.User.username,
            best.c.best_score,
            func.rank().over(order_by=best.c.best_score.desc()).label("rank"),
        )
        .join(best, best.c.owner_id == models.User.id)
        .subquery()
    )
    columns = (ranked.c.rank, ranked.c.username, ranked.c.best_score)

    entries = db.execute(
        select(*columns).order_by(ranked.c.rank, ranked.c.username).limit(limit)
    ).all()
    me = (
        db.execute(select(*columns).where(ranked.c.user_id == user.id)).first()
        if user is not None
        else None
    )
    return Leaderboard(
        entries=[LeaderboardEntry(**row._mapping) for row in entries],
        me=LeaderboardEntry(**me._mapping) if me is not None else None,
    )
