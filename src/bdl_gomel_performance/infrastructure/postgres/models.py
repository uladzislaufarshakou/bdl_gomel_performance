"""SQLAlchemy Core mappings for the versioned Postgres chat schema."""

from sqlalchemy import Column, DateTime, Float, ForeignKey, MetaData, Table, Text, Uuid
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
    Column("toxicity_score", Float),
    Column("topics", JSONB, nullable=False),
)

analysis_results: Table = Table(
    "analysis_results",
    metadata,
    Column("result_id", Uuid, primary_key=True),
    Column("message_id", Uuid, ForeignKey("chat_messages.message_id"), nullable=False),
    Column("toxicity_level", Text, nullable=False),
    Column("toxicity_level_score", Float, nullable=False),
    Column("toxicity_score", Float, nullable=False),
    Column("topics", JSONB, nullable=False),
    Column("analyzed_at", DateTime(timezone=True), nullable=False),
    Column("provider", Text, nullable=False),
)
