"""verdicts for API contract v0.3: result kind, adopted side, metric changes, review flag

Revision ID: 0007
Revises: 0006
Create Date: 2026-12-06
"""

from collections.abc import Sequence
from typing import Any

import sqlalchemy as sa
from alembic import op

revision: str = "0007"
down_revision: str | None = "0006"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None

verdicts = sa.table(
    "verdicts",
    sa.column("session_id", sa.Uuid()),
    sa.column("result_kind", sa.String()),
    sa.column("qualitative", sa.JSON()),
    sa.column("quantitative", sa.JSON()),
    sa.column("applied", sa.Boolean()),
    sa.column("adopted_side", sa.String()),
    sa.column("metric_changes", sa.JSON()),
    sa.column("metrics_before", sa.JSON()),
    sa.column("metrics_after", sa.JSON()),
)
sessions = sa.table(
    "debate_sessions", sa.column("id", sa.Uuid()), sa.column("player_side", sa.String())
)


def v03_fields(row: Any) -> dict[str, Any]:
    """The v0.3 fields of a verdict stored by the v0.2 flow."""
    qualitative = dict(row.qualitative)
    # v0.2 judges could declare a draw; v0.3 always names a winner, and the mock judge gives a
    # tie to the opponent. A v0.2 draw changed no metric.
    if qualitative.get("winner") == "draw":
        qualitative |= {"winner": "opponent", "victory_strength": "narrow"}
    side = row.player_side or "for"
    other = "against" if side == "for" else "for"
    proposed = {
        item["metric_id"]: item["delta"]
        for item in (row.quantitative or {}).get("metric_deltas", [])
    }
    changes = []
    for metric_id, before in row.metrics_before.items():
        after = row.metrics_after.get(metric_id, before)
        proposal = proposed.get(metric_id)
        changes.append(
            {
                "metric_id": metric_id,
                "before": before,
                "proposed_delta": proposal,
                "applied_delta": after - before,
                "after": after,
                "capped": bool(row.applied and proposal is not None and before + proposal != after),
            }
        )
    return {
        "qualitative": qualitative,
        "result_kind": "full" if row.applied else "narrative_only",
        "adopted_side": side if qualitative["winner"] == "player" else other,
        "metric_changes": changes,
    }


def upgrade() -> None:
    connection = op.get_bind()

    with op.batch_alter_table("verdicts") as batch:
        batch.add_column(sa.Column("result_kind", sa.String(length=16), nullable=True))
        batch.add_column(sa.Column("adopted_side", sa.String(length=8), nullable=True))
        batch.add_column(sa.Column("metric_changes", sa.JSON(), nullable=True))
        batch.add_column(
            sa.Column("needs_review", sa.Boolean(), server_default=sa.false(), nullable=False)
        )

    rows = connection.execute(
        sa.select(
            verdicts.c.session_id,
            verdicts.c.qualitative,
            verdicts.c.quantitative,
            verdicts.c.applied,
            verdicts.c.metrics_before,
            verdicts.c.metrics_after,
            sessions.c.player_side,
        ).join(sessions, sessions.c.id == verdicts.c.session_id)
    ).all()
    for row in rows:
        connection.execute(
            verdicts.update()
            .where(verdicts.c.session_id == row.session_id)
            .values(**v03_fields(row))
        )

    with op.batch_alter_table("verdicts") as batch:
        batch.alter_column("result_kind", existing_type=sa.String(length=16), nullable=False)
        batch.alter_column("adopted_side", existing_type=sa.String(length=8), nullable=False)
        batch.alter_column("metric_changes", existing_type=sa.JSON(), nullable=False)
        # Null when stage 2 was skipped or produced no valid report.
        batch.alter_column("quantitative", existing_type=sa.JSON(), nullable=True)
        batch.drop_column("applied")
        batch.drop_column("metrics_before")
        batch.drop_column("metrics_after")


def downgrade() -> None:
    connection = op.get_bind()

    with op.batch_alter_table("verdicts") as batch:
        batch.add_column(sa.Column("applied", sa.Boolean(), nullable=True))
        batch.add_column(sa.Column("metrics_before", sa.JSON(), nullable=True))
        batch.add_column(sa.Column("metrics_after", sa.JSON(), nullable=True))

    rows = connection.execute(
        sa.select(
            verdicts.c.session_id,
            verdicts.c.result_kind,
            verdicts.c.quantitative,
            verdicts.c.metric_changes,
        )
    ).all()
    for row in rows:
        connection.execute(
            verdicts.update()
            .where(verdicts.c.session_id == row.session_id)
            .values(
                # v0.2 applied a verdict or not; the neutral rule also applies changes.
                applied=row.result_kind != "narrative_only",
                metrics_before={c["metric_id"]: c["before"] for c in row.metric_changes},
                metrics_after={c["metric_id"]: c["after"] for c in row.metric_changes},
                # v0.2 needs a stage 2 report.
                quantitative=row.quantitative or {"metric_deltas": []},
            )
        )

    with op.batch_alter_table("verdicts") as batch:
        batch.alter_column("applied", existing_type=sa.Boolean(), nullable=False)
        batch.alter_column("metrics_before", existing_type=sa.JSON(), nullable=False)
        batch.alter_column("metrics_after", existing_type=sa.JSON(), nullable=False)
        batch.alter_column("quantitative", existing_type=sa.JSON(), nullable=False)
        batch.drop_column("result_kind")
        batch.drop_column("adopted_side")
        batch.drop_column("metric_changes")
        batch.drop_column("needs_review")
