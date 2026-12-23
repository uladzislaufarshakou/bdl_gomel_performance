"""Postgres implementation of the chat message repository."""

from dataclasses import asdict
from datetime import datetime
from uuid import UUID

from sqlalchemy import RowMapping, select
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.ext.asyncio import AsyncEngine
from sqlalchemy.sql import Select

from bdl_gomel_performance.domain import ChatMessage, ChatMessageRepository, Topic

from .models import chat_messages


class PostgresChatMessageRepository(ChatMessageRepository):
    """Persist chat messages and query channel history in Postgres."""

    def __init__(self, engine: AsyncEngine) -> None:
        """Use the shared Postgres engine."""
        self._engine = engine

    async def add(self, message: ChatMessage) -> ChatMessage:
        """Insert a message once and return the stored version on replay."""
        statement = (
            insert(chat_messages)
            .values(asdict(message))
            .on_conflict_do_nothing(index_elements=[chat_messages.c.message_id])
            .returning(chat_messages)
        )
        async with self._engine.begin() as connection:
            result = await connection.execute(statement)
            row = result.mappings().one_or_none()
            if row is None:
                # Read again after the conflicting insert has committed.
                query = select(chat_messages).where(
                    chat_messages.c.message_id == message.message_id
                )
                result = await connection.execute(query)
                row = result.mappings().one()
            return self._to_message(row)

    async def get_by_id(self, message_id: UUID) -> ChatMessage | None:
        """Find a message by ID, returning None when it is absent."""
        query = select(chat_messages).where(chat_messages.c.message_id == message_id)
        async with self._engine.connect() as connection:
            result = await connection.execute(query)
            row = result.mappings().one_or_none()
        return self._to_message(row) if row is not None else None

    async def get_by_streamer(
        self, streamer: str, limit: int = 100
    ) -> list[ChatMessage]:
        """Return the streamer's latest messages in descending send order."""
        query = select(chat_messages).where(chat_messages.c.streamer == streamer)
        return await self._read_history(query, limit)

    async def get_recent(
        self, streamer: str, since: datetime, limit: int = 100
    ) -> list[ChatMessage]:
        """Return the streamer's messages sent strictly after the cutoff."""
        query = select(chat_messages).where(
            chat_messages.c.streamer == streamer, chat_messages.c.sent_at > since
        )
        return await self._read_history(query, limit)

    async def _read_history(self, query: Select, limit: int) -> list[ChatMessage]:
        """Apply the shared ordering and limit for channel history."""
        query = query.order_by(
            chat_messages.c.sent_at.desc(), chat_messages.c.message_id.desc()
        ).limit(max(0, limit))
        async with self._engine.connect() as connection:
            result = await connection.execute(query)
            return [self._to_message(row) for row in result.mappings()]

    @staticmethod
    def _to_message(row: RowMapping) -> ChatMessage:
        """Rehydrate a domain message from its Postgres row."""
        return ChatMessage(
            message_id=row.message_id,
            streamer=row.streamer,
            author=row.author,
            content=row.content,
            sent_at=row.sent_at,
            received_at=row.received_at,
            masked_content=row.masked_content,
            toxicity_score=row.toxicity_score,
            topics=tuple(Topic(**topic) for topic in row.topics),
        )
