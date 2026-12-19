"""Async Twitch IRC client for real-time chat collection."""

import asyncio
from collections.abc import Awaitable, Callable
from typing import ClassVar

import structlog

from bdl_gomel_performance.application.ports import IClient
from bdl_gomel_performance.domain.entities.chat_message import ChatMessage
from bdl_gomel_performance.infrastructure.twitch.twitch_message_mapper import (
    TwitchMessageMapper,
)
from bdl_gomel_performance.infrastructure.twitch.twitch_settings import TwitchSettings

logger = structlog.get_logger(__name__)


class TwitchClient(IClient):
    """Async Twitch IRC client with channel configuration and reconnection.

    Connects to Twitch IRC (``irc.twitch.tv``), authenticates with a bot
    OAuth token, joins a channel, and dispatches received chat messages to
    a caller-supplied callback. Implements exponential backoff reconnection
    on connection loss.

    Attributes:
        settings: Twitch credentials and IRC connection configuration.
        channel: Twitch channel name to join (without the leading ``#``).
        reconnect_delay: Initial reconnection delay in seconds.
        max_reconnect_delay: Maximum reconnection delay in seconds.
    """

    _PING: ClassVar[str] = "PING"
    _PONG: ClassVar[str] = "PONG :tmi.twitch.tv"

    def __init__(
        self,
        settings: TwitchSettings,
        reconnect_delay: float = 5.0,
        max_reconnect_delay: float = 60.0,
    ) -> None:
        self._settings = settings
        self._reconnect_delay = reconnect_delay
        self._max_reconnect_delay = max_reconnect_delay
        self._mapper = TwitchMessageMapper()
        self._reader: asyncio.StreamReader | None = None
        self._writer: asyncio.StreamWriter | None = None
        self._running = False

    @property
    def channel(self) -> str:
        """Return the Twitch channel the client is configured to join."""
        return self._settings.channel

    @property
    def is_connected(self) -> bool:
        """Return whether the client is currently connected to Twitch IRC."""
        return self._reader is not None and self._writer is not None

    async def connect(self) -> None:
        """Connect to Twitch IRC, authenticate, and join the configured channel.

        Raises:
            OSError: If the TCP connection cannot be established.
        """
        settings = self._settings
        logger.info(
            "connecting_to_twitch",
            host=settings.host,
            port=settings.port,
            channel=self.channel,
            nick=settings.nick,
        )
        self._reader, self._writer = await asyncio.open_connection(
            settings.host, settings.port
        )

        self._send_raw(f"PASS {settings.oauth_token.get_secret_value()}")
        self._send_raw(f"NICK {settings.nick}")
        self._send_raw(f"USER {settings.nick} 0 * :{settings.nick}")
        self._send_raw(f"JOIN #{self.channel}")

        logger.info(
            "connected_to_twitch",
            channel=self.channel,
            nick=settings.nick,
        )

    def _send_raw(self, message: str) -> None:
        """Write a raw line to the IRC socket.

        Args:
            message: IRC command line to send (without trailing CRLF).

        Raises:
            RuntimeError: If the client is not connected.
        """
        if self._writer is None:
            msg = "TwitchClient is not connected"
            raise RuntimeError(msg)
        self._writer.write((message + "\r\n").encode("utf-8"))

    async def _read_loop(
        self, on_message: Callable[[ChatMessage], Awaitable[None]]
    ) -> None:
        """Read IRC lines, answer pings, and dispatch chat messages.

        Args:
            on_message: Async callback invoked with each chat message.
        """
        assert self._reader is not None
        while self._running:
            line = await self._reader.readline()
            if not line:
                logger.warning("twitch_connection_closed", channel=self.channel)
                return
            decoded = line.decode("utf-8", errors="replace").strip()
            if not decoded:
                continue
            if decoded.startswith(self._PING):
                self._send_raw(self._PONG)
                logger.debug("replied_to_ping", channel=self.channel)
                continue
            message = self._mapper.map(decoded, self.channel)
            if message is not None:
                await on_message(message)

    async def run_forever(
        self, on_message: Callable[[ChatMessage], Awaitable[None]]
    ) -> None:
        """Run the client indefinitely with exponential backoff reconnection.

        Connects, reads messages, and automatically reconnects with
        increasing delay on connection loss until :meth:`disconnect` is
        called.

        Args:
            on_message: Async callback invoked with each chat message.
        """
        self._running = True
        delay = self._reconnect_delay
        while self._running:
            try:
                await self.connect()
                delay = self._reconnect_delay
                await self._read_loop(on_message)
            except asyncio.CancelledError:
                logger.info("twitch_client_cancelled", channel=self.channel)
                break
            except (OSError, ConnectionError) as exc:
                logger.warning(
                    "twitch_connection_error",
                    channel=self.channel,
                    error=str(exc),
                )
            if not self._running:
                break
            logger.info(
                "reconnecting_to_twitch",
                channel=self.channel,
                delay_seconds=delay,
            )
            await asyncio.sleep(delay)
            delay = min(delay * 2, self._max_reconnect_delay)

    async def disconnect(self) -> None:
        """Close the IRC connection and stop the reconnection loop."""
        self._running = False
        if self._writer is not None:
            try:
                self._writer.close()
                await self._writer.wait_closed()
            except OSError, ConnectionError:
                logger.debug("twitch_close_error", channel=self.channel)
            finally:
                self._writer = None
                self._reader = None
        logger.info("disconnected_from_twitch", channel=self.channel)
