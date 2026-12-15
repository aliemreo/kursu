"""rename the metric economic_prosperity to public_welfare and add business_satisfaction
(catalog 3.0)

Revision ID: 0011
Revises: 0010
Create Date: 2026-12-15

Stored games and verdicts keep metric ids in JSON: the game's metrics, the verdict's metric
changes, the stage 2 report and the main benefit and cost of the stage 1 report. Every one is
renamed, so earlier games still open and show their history. Every game gets the new metric at
its initial value, 50. The schema does not change.
"""

from collections.abc import Callable, Sequence
from typing import Any

import sqlalchemy as sa
from alembic import op

revision: str = "0011"
down_revision: str | None = "0010"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None

OLD, NEW, ADDED = "economic_prosperity", "public_welfare", "business_satisfaction"
INITIAL = 50.0

games = sa.table("games", sa.column("id", sa.Uuid()), sa.column("metrics", sa.JSON()))
verdicts = sa.table(
    "verdicts",
    sa.column("session_id", sa.Uuid()),
    sa.column("qualitative", sa.JSON()),
    sa.column("quantitative", sa.JSON(none_as_null=True)),
    sa.column("metric_changes", sa.JSON()),
)


def renamed(value: Any, old: str, new: str) -> Any:
    """`value` with every dictionary key and string equal to `old` replaced by `new`."""
    if isinstance(value, dict):
        return {(new if k == old else k): renamed(v, old, new) for k, v in value.items()}
    if isinstance(value, list):
        return [renamed(item, old, new) for item in value]
    return new if value == old else value


def without_added(changes: list[dict[str, Any]] | None) -> list[dict[str, Any]] | None:
    """A list of per-metric entries without those of the added metric (for the downgrade)."""
    if changes is None:
        return None
    return [item for item in changes if item.get("metric_id") != ADDED]


def rewrite(
    game_metrics: Callable[[dict[str, Any]], dict[str, Any]],
    verdict: Callable[[dict[str, Any]], dict[str, Any]],
) -> None:
    connection = op.get_bind()
    for game_id, metrics in connection.execute(sa.select(games.c.id, games.c.metrics)).all():
        connection.execute(
            games.update().where(games.c.id == game_id).values(metrics=game_metrics(metrics or {}))
        )
    rows = connection.execute(
        sa.select(
            verdicts.c.session_id,
            verdicts.c.qualitative,
            verdicts.c.quantitative,
            verdicts.c.metric_changes,
        )
    ).mappings()
    for row in rows.all():
        connection.execute(
            verdicts.update()
            .where(verdicts.c.session_id == row["session_id"])
            .values(**verdict(dict(row)))
        )


def upgrade() -> None:
    def game_metrics(metrics: dict[str, Any]) -> dict[str, Any]:
        metrics = renamed(metrics, OLD, NEW)
        # Only games that hold metrics: a game created without them stays as it is.
        if metrics and ADDED not in metrics:
            metrics[ADDED] = INITIAL
        return metrics

    def verdict(row: dict[str, Any]) -> dict[str, Any]:
        return {
            "qualitative": renamed(row["qualitative"], OLD, NEW),
            "quantitative": renamed(row["quantitative"], OLD, NEW),
            "metric_changes": renamed(row["metric_changes"], OLD, NEW),
        }

    rewrite(game_metrics, verdict)


def downgrade() -> None:
    def game_metrics(metrics: dict[str, Any]) -> dict[str, Any]:
        metrics = renamed(metrics, NEW, OLD)
        metrics.pop(ADDED, None)
        return metrics

    def verdict(row: dict[str, Any]) -> dict[str, Any]:
        quantitative = renamed(row["quantitative"], NEW, OLD)
        if quantitative is not None:
            quantitative = {
                **quantitative,
                "metric_deltas": without_added(quantitative.get("metric_deltas")) or [],
            }
        # A main benefit or cost of the added metric stays: catalog 2.0 only shows it.
        return {
            "qualitative": renamed(row["qualitative"], NEW, OLD),
            "quantitative": quantitative,
            "metric_changes": without_added(renamed(row["metric_changes"], NEW, OLD)) or [],
        }

    rewrite(game_metrics, verdict)
