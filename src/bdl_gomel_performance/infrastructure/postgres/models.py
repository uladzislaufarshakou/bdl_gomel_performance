"""SQLAlchemy Core mappings for the versioned Postgres chat schema."""

from sqlalchemy import (
    CheckConstraint,
    Column,
    DateTime,
    Double,
    ForeignKey,
    Index,
    MetaData,
    Table,
    Text,
    Uuid,
)
from sqlalchemy.dialects.postgresql import JSONB

metadata: MetaData = MetaData()

chat_messages: Table = Table(
    "chat_messages",
    metadata,
    Column("message_id", Uuid, primary_key=True),
    Column("streamer", Text, nullable=False),
    Column("author", Text, nullable=False),
    Column("content", Text, nullable=False),
    Column("sent_at", DateTime(timezone=True), nullable=False),
    Column("received_at", DateTime(timezone=True), nullable=False),
    Column("masked_content", Text),
    Column("toxicity_score", Double),
    Column("topics", JSONB, nullable=False),
    CheckConstraint(
        "toxicity_score BETWEEN 0 AND 1",
        name="chat_messages_toxicity_score_check",
    ),
)

Index(
    "chat_messages_streamer_sent_idx",
    chat_messages.c.streamer,
    chat_messages.c.sent_at.desc(),
    chat_messages.c.message_id.desc(),
)

analysis_results: Table = Table(
    "analysis_results",
    metadata,
    Column("result_id", Uuid, primary_key=True),
    Column(
        "message_id",
        Uuid,
        ForeignKey("chat_messages.message_id", name="analysis_results_message_id_fkey"),
        nullable=False,
    ),
    Column("toxicity_level", Text, nullable=False),
    Column("toxicity_level_score", Double, nullable=False),
    Column("toxicity_score", Double, nullable=False),
    Column("topics", JSONB, nullable=False),
    Column("analyzed_at", DateTime(timezone=True), nullable=False),
    Column("provider", Text, nullable=False),
    CheckConstraint(
        "toxicity_level_score BETWEEN 0 AND 1",
        name="analysis_results_toxicity_level_score_check",
    ),
    CheckConstraint(
        "toxicity_score BETWEEN 0 AND 1",
        name="analysis_results_toxicity_score_check",
    ),
)

Index("analysis_results_message_idx", analysis_results.c.message_id)
