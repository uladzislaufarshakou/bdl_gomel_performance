"""Chat ingestion application service.

Orchestrates real-time Twitch chat ingestion: maps raw IRC lines to
:class:`ChatMessage` domain entities, persists them via the chat message
repository, and publishes them to Redis for distribution to the API/web
layer.
"""

from collections.abc import Awaitable, Callable
from dataclasses import asdict
from typing import Any

import structlog

from bdl_gomel_performance.application.ports.twitch_client_port import (
    TwitchClientPort,
)
from bdl_gomel_performance.domain.entities.chat_message import ChatMessage
from bdl_gomel_performance.domain.repositories.chat_message_repository import (
    ChatMessageRepository,
)
from bdl_gomel_performance.infrastructure.twitch.twitch_message_mapper import (
    TwitchMessageMapper,
)

logger = structlog.get_logger(__name__)


class ChatIngestionService:
    """Orchestrates Twitch chat ingestion, persistence, and distribution.

    Connects a :class:`TwitchClient` to a channel, maps each received IRC
    line to a :class:`ChatMessage`, persists it through the
    :class:`ChatMessageRepository`, and optionally publishes it to a Redis
    channel for live delivery to clients.

    Attributes:
        client: Twitch IRC client used to receive raw chat lines.
        repository: Persistence adapter for chat messages.
        mapper: Maps raw IRC lines to :class:`ChatMessage` entities.
        publish: Optional async callback ``publish(channel, message)`` used
            to broadcast messages to Redis pub/sub.
    """

    def __init__(
        self,
        client: TwitchClientPort,
        repository: ChatMessageRepository,
        mapper: TwitchMessageMapper,
        publish: Callable[[str, ChatMessage], Awaitable[None]] | None = None,
    ) -> None:
        self._client = client
        self._repository = repository
        self._mapper = mapper
        self._publish = publish

    @property
    def client(self) -> TwitchClientPort:
        """Return the Twitch client port used by this service."""
        return self._client

    async def start(self) -> None:
        """Begin ingesting chat from the configured Twitch channel.

        Runs the client's reconnection loop, dispatching each received line
        to :meth:`_handle_message`. This method blocks until the client is
        disconnected.
        """
        logger.info(
            "ingestion_starting",
            streamer=self._client.channel,
        )
        await self._client.run_forever(self._handle_message)
        logger.info("ingestion_stopped", streamer=self._client.channel)

    async def stop(self) -> None:
        """Stop ingestion and close the Twitch IRC connection."""
        await self._client.disconnect()

    async def _handle_message(self, raw_line: str) -> None:
        """Map, persist, and publish a single raw IRC line.

        Args:
            raw_line: Raw IRC line received from Twitch.
        """
        message = self._mapper.map(raw_line, self._client.channel)
        if message is None:
            return

        await self._repository.add(message)
        logger.debug(
            "message_persisted",
            streamer=message.streamer,
            author=message.author,
            message_id=str(message.message_id),
        )

        if self._publish is not None:
            await self._publish(f"chat:{message.streamer}", message)

    @staticmethod
    def serialize_message(message: ChatMessage) -> dict[str, Any]:
        """Serialize a :class:`ChatMessage` to a JSON-friendly dict.

        Args:
            message: The chat message to serialize.

        Returns:
            A dict suitable for publishing over Redis pub/sub.
        """
        data = asdict(message)
        data["message_id"] = str(message.message_id)
        data["sent_at"] = message.sent_at.isoformat()
        data["received_at"] = message.received_at.isoformat()
        if message.masked_content is not None:
            data["masked_content"] = message.masked_content
        if message.toxicity_score is not None:
            data["toxicity_score"] = message.toxicity_score
        data["topics"] = [topic.name for topic in message.topics]
        return data
