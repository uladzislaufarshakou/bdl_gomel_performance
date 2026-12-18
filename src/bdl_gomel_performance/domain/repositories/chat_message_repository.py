"""Abstract repository interface for chat messages."""

from abc import ABC, abstractmethod
from datetime import datetime
from uuid import UUID

from bdl_gomel_performance.domain.entities.chat_message import ChatMessage


class ChatMessageRepository(ABC):
    """Abstract interface for persisting and querying chat messages.

    Implementations live in the infrastructure layer and must not leak
    infrastructure concerns into the domain or application layers.
    """

    @abstractmethod
    async def add(self, message: ChatMessage) -> ChatMessage:
        """Persist a new chat message and return the persisted message.

        Args:
            message: The chat message to persist.

        Returns:
            The persisted chat message, possibly with assigned identifiers.
        """

    @abstractmethod
    async def get_by_id(self, message_id: UUID) -> ChatMessage | None:
        """Return the chat message with the given identifier, if any.

        Args:
            message_id: Identifier of the message to retrieve.

        Returns:
            The chat message, or ``None`` if no message exists with that
            identifier.
        """

    @abstractmethod
    async def get_by_streamer(
        self,
        streamer: str,
        limit: int = 100,
    ) -> list[ChatMessage]:
        """Return the most recent messages for a streamer.

        Args:
            streamer: Twitch channel name.
            limit: Maximum number of messages to return.

        Returns:
            List of chat messages for the streamer, most recent first.
        """

    @abstractmethod
    async def get_recent(
        self,
        streamer: str,
        since: datetime,
        limit: int = 100,
    ) -> list[ChatMessage]:
        """Return messages for a streamer sent after a given timestamp.

        Args:
            streamer: Twitch channel name.
            since: Lower bound (exclusive) for message send time (UTC).
            limit: Maximum number of messages to return.

        Returns:
            List of chat messages sent after ``since``, most recent first.
        """
