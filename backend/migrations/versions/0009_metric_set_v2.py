"""delete the games of earlier metrics; catalog 2.0 has nine country metrics and debate
performance

Revision ID: 0009
Revises: 0008
Create Date: 2026-12-13

Games of catalog 1.0 and earlier store the metrics social_cohesion, economic_stability and
institutional_trust, which catalog 2.0 no longer has, and no debate performance: they can be
neither played on nor shown, and their final scores do not compare with the new ones. They are
deleted with their sessions, turns and verdicts, so the leaderboard starts again. Users stay.
The schema does not change.
"""

from collections.abc import Sequence

from alembic import op

revision: str = "0009"
down_revision: str | None = "0008"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None

# Every game of catalog 2.0 has the metric "debate_performance"; older games, and games whose
# metrics are still empty, do not.
OLD_GAMES = "SELECT id FROM games WHERE CAST(metrics AS TEXT) NOT LIKE '%\"debate_performance\"%'"
OLD_SESSIONS = f"SELECT id FROM debate_sessions WHERE game_id IN ({OLD_GAMES})"


def upgrade() -> None:
    # Children first: SQLite does not apply ON DELETE CASCADE unless foreign keys are enabled.
    op.execute(f"DELETE FROM verdicts WHERE session_id IN ({OLD_SESSIONS})")
    op.execute(f"DELETE FROM turns WHERE session_id IN ({OLD_SESSIONS})")
    op.execute(f"DELETE FROM debate_sessions WHERE game_id IN ({OLD_GAMES})")
    op.execute(f"DELETE FROM games WHERE id IN ({OLD_GAMES})")


def downgrade() -> None:
    # Deleted games do not come back.
    pass
