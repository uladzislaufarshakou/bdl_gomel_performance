"""Chat ingestion application service.

Receives chat messages from the configured client, persists them via the chat
message repository, and publishes them to Redis for the API and web layers.
"""

from collections.abc import Awaitable, Callable
from dataclasses import asdict
from typing import Any

from structlog.typing import FilteringBoundLogger

from bdl_gomel_performance.application.ports import IClient
from bdl_gomel_performance.domain.entities.chat_message import ChatMessage
from bdl_gomel_performance.domain.repositories.chat_message_repository import (
    ChatMessageRepository,
)


class ChatIngestionService:
    """Orchestrates chat ingestion, persistence, and distribution.

    Attributes:
        client: Chat client for the configured channel.
        repository: Persistence adapter for chat messages.
        publish: Optional async callback ``publish(channel, message)`` used
            to broadcast messages to Redis pub/sub.
        logger: Structured logger supplied by the application container.
    """

    def __init__(
        self,
        client: IClient,
        repository: ChatMessageRepository,
        publish: Callable[[str, ChatMessage], Awaitable[None]] | None = None,
        *,
        logger: FilteringBoundLogger,
    ) -> None:
        self._client = client
        self._repository = repository
        self._publish = publish
        self._logger = logger

    @property
    def client(self) -> IClient:
        """Return the chat client used by this service."""
        return self._client

    async def start(self) -> None:
        """Begin ingesting chat from the configured channel.

        This method runs until the client disconnects.
        """
        self._logger.info(
            "ingestion_starting",
            streamer=self._client.channel,
        )
        await self._client.run_forever(self._handle_message)
        self._logger.info("ingestion_stopped", streamer=self._client.channel)

    async def stop(self) -> None:
        """Stop ingestion and disconnect the chat client."""
        await self._client.disconnect()

    async def _handle_message(self, message: ChatMessage) -> None:
        """Persist a chat message and publish it if configured.

        Args:
            message: Domain message received from the chat client.
        """
        await self._repository.add(message)
        self._logger.debug(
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
