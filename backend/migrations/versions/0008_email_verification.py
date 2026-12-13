"""add email verification to users; accounts created before it count as verified

Revision ID: 0008
Revises: 0007
Create Date: 2026-12-13
"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

revision: str = "0008"
down_revision: str | None = "0007"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    with op.batch_alter_table("users") as batch:
        batch.add_column(sa.Column("email_verified_at", sa.DateTime(timezone=True), nullable=True))
        batch.add_column(
            sa.Column("verification_sent_at", sa.DateTime(timezone=True), nullable=True)
        )
    # Accounts that exist already keep working: they count as verified since they were created.
    # A downgrade and a new upgrade therefore also verify accounts registered in between.
    op.execute("UPDATE users SET email_verified_at = created_at")


def downgrade() -> None:
    with op.batch_alter_table("users") as batch:
        batch.drop_column("verification_sent_at")
        batch.drop_column("email_verified_at")
