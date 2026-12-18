"""Port interface for Twitch IRC chat clients.

Defines the abstraction the application layer depends on for real-time
Twitch chat ingestion. Infrastructure provides a concrete implementation
(:class:`~bdl_gomel_performance.infrastructure.twitch.twitch_client.TwitchClient`)
without the application layer knowing about it.
"""

from abc import ABC, abstractmethod
from collections.abc import Awaitable, Callable


class TwitchClientPort(ABC):
    """Abstract port for connecting to and reading from Twitch IRC chat.

    Implementations live in the infrastructure layer and handle the raw
    IRC connection, authentication, channel join, PING/PONG, and
    reconnection concerns.
    """

    @property
    @abstractmethod
    def channel(self) -> str:
        """Return the Twitch channel the client is configured to join."""

    @property
    @abstractmethod
    def is_connected(self) -> bool:
        """Return whether the client is currently connected to Twitch IRC."""

    @abstractmethod
    async def connect(self) -> None:
        """Connect to Twitch IRC, authenticate, and join the channel."""

    @abstractmethod
    async def disconnect(self) -> None:
        """Close the IRC connection and stop the reconnection loop."""

    @abstractmethod
    async def run_forever(self, on_message: Callable[[str], Awaitable[None]]) -> None:
        """Run the client indefinitely with reconnection until disconnected."""
