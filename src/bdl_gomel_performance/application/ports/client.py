"""Platform-neutral port for real-time chat clients."""

from abc import ABC, abstractmethod
from collections.abc import Awaitable, Callable

from bdl_gomel_performance.domain.entities.chat_message import ChatMessage


class IClient(ABC):
    """Deliver chat messages from a configured channel."""

    @property
    @abstractmethod
    def channel(self) -> str:
        """Return the identifier for the configured chat channel."""

    @abstractmethod
    async def disconnect(self) -> None:
        """Stop receiving chat messages and release the client's resources."""

    @abstractmethod
    async def run_forever(
        self, on_message: Callable[[ChatMessage], Awaitable[None]]
    ) -> None:
        """Receive chat messages until disconnected.

        Args:
            on_message: Async callback invoked with each chat message.
        """
