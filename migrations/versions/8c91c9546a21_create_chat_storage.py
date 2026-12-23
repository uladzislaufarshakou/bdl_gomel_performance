"""Create the chat messages and analysis results tables."""

import sqlalchemy as sa
from alembic import op
from sqlalchemy.dialects.postgresql import JSONB

revision: str = "8c91c9546a21"
down_revision: str | None = None
branch_labels: str | None = None
depends_on: str | None = None


def upgrade() -> None:
    """Create both storage tables and their query indexes."""
    op.create_table(
        "chat_messages",
        sa.Column("message_id", sa.Uuid(), primary_key=True),
        sa.Column("streamer", sa.Text(), nullable=False),
        sa.Column("author", sa.Text(), nullable=False),
        sa.Column("content", sa.Text(), nullable=False),
        sa.Column("sent_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("received_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("masked_content", sa.Text()),
        sa.Column("toxicity_score", sa.Double()),
        sa.Column("topics", JSONB(), nullable=False),
        sa.CheckConstraint(
            "toxicity_score BETWEEN 0 AND 1",
            name="chat_messages_toxicity_score_check",
        ),
    )
    op.create_index(
        "chat_messages_streamer_sent_idx",
        "chat_messages",
        ["streamer", sa.text("sent_at DESC"), sa.text("message_id DESC")],
    )
    op.create_table(
        "analysis_results",
        sa.Column("result_id", sa.Uuid(), primary_key=True),
        sa.Column("message_id", sa.Uuid(), nullable=False),
        sa.Column("toxicity_level", sa.Text(), nullable=False),
        sa.Column("toxicity_level_score", sa.Double(), nullable=False),
        sa.Column("toxicity_score", sa.Double(), nullable=False),
        sa.Column("topics", JSONB(), nullable=False),
        sa.Column("analyzed_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("provider", sa.Text(), nullable=False),
        sa.ForeignKeyConstraint(
            ["message_id"],
            ["chat_messages.message_id"],
            name="analysis_results_message_id_fkey",
        ),
        sa.CheckConstraint(
            "toxicity_level_score BETWEEN 0 AND 1",
            name="analysis_results_toxicity_level_score_check",
        ),
        sa.CheckConstraint(
            "toxicity_score BETWEEN 0 AND 1",
            name="analysis_results_toxicity_score_check",
        ),
    )
    op.create_index("analysis_results_message_idx", "analysis_results", ["message_id"])


def downgrade() -> None:
    """Drop the storage tables and their indexes in dependency order."""
    op.drop_table("analysis_results")
    op.drop_table("chat_messages")
