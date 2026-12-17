"""recompute the final score of finished games with the balanced formula (ADR 0023)

Revision ID: 0012
Revises: 0011
Create Date: 2026-12-17

A finished game stores its final score, and the leaderboard ranks it. Every stored score is
computed again from the game's final metrics, so that games from before and after contract 0.9.1
compare. The formula is copied here, because a migration must not change when the app code
does. The downgrade computes the formula of contract 0.9.0 again: 70% the plain mean of the
country metrics. The schema does not change.
"""

from collections.abc import Callable, Sequence
from typing import Any

import sqlalchemy as sa
from alembic import op

revision: str = "0012"
down_revision: str | None = "0011"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None

COUNTRY_METRICS = (
    "budget",
    "urban_satisfaction",
    "rural_satisfaction",
    "social_peace",
    "freedoms",
    "public_security",
    "income_equality",
    "public_welfare",
    "business_satisfaction",
    "public_services",
)
DEBATE_PERFORMANCE = "debate_performance"
PERFORMANCE_WEIGHT = 0.3

games = sa.table(
    "games",
    sa.column("id", sa.Uuid()),
    sa.column("metrics", sa.JSON()),
    sa.column("final_score", sa.Float()),
)


def balanced(value: float) -> float:
    """content.country_value of contract 0.9.1."""
    gap = value - 50
    return 50 + gap * (0.5 if gap >= 0 else 3)


def plain(value: float) -> float:
    return value


def final_score(metrics: dict[str, Any], country_value: Callable[[float], float]) -> float | None:
    """The final score of `metrics`, or None for a game that does not hold every metric."""
    if any(m not in metrics for m in (*COUNTRY_METRICS, DEBATE_PERFORMANCE)):
        return None
    country = sum(country_value(metrics[m]) for m in COUNTRY_METRICS) / len(COUNTRY_METRICS)
    score = (1 - PERFORMANCE_WEIGHT) * country + PERFORMANCE_WEIGHT * metrics[DEBATE_PERFORMANCE]
    return round(min(100.0, max(0.0, score)), 1)


def recompute(country_value: Callable[[float], float]) -> None:
    connection = op.get_bind()
    finished = sa.select(games.c.id, games.c.metrics).where(games.c.final_score.is_not(None))
    for game_id, metrics in connection.execute(finished).all():
        score = final_score(metrics or {}, country_value)
        if score is not None:
            connection.execute(
                games.update().where(games.c.id == game_id).values(final_score=score)
            )


def upgrade() -> None:
    recompute(balanced)


def downgrade() -> None:
    recompute(plain)
