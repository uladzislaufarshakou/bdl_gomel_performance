"""Async Twitch IRC client for real-time chat collection."""

import asyncio
from collections.abc import Awaitable, Callable

import structlog

from bdl_gomel_performance.application.ports import IClient
from bdl_gomel_performance.domain.entities.chat_message import ChatMessage
from bdl_gomel_performance.infrastructure.twitch.twitch_auth import TwitchAuth
from bdl_gomel_performance.infrastructure.twitch.twitch_message_mapper import (
    TwitchMessageMapper,
)

logger = structlog.get_logger(__name__)

_PING = "PING"
_PONG = "PONG :tmi.twitch.tv"


class TwitchClient(IClient):
    """Async Twitch IRC client with channel configuration and reconnection.

    Connects to Twitch IRC (``irc.twitch.tv``), authenticates with a bot
    OAuth token, joins a channel, and dispatches received chat messages to
    a caller-supplied callback. Implements exponential backoff reconnection
    on connection loss.

    Attributes:
        auth: Twitch credentials used to authenticate the IRC connection.
        channel: Twitch channel name to join (without the leading ``#``).
        host: IRC server hostname.
        port: IRC server port.
        reconnect_delay: Initial reconnection delay in seconds.
        max_reconnect_delay: Maximum reconnection delay in seconds.
    """

    def __init__(
        self,
        auth: TwitchAuth,
        channel: str,
        host: str = "irc.twitch.tv",
        port: int = 6667,
        reconnect_delay: float = 5.0,
        max_reconnect_delay: float = 60.0,
    ) -> None:
        self._auth = auth
        self._channel = channel
        self._host = host
        self._port = port
        self._reconnect_delay = reconnect_delay
        self._max_reconnect_delay = max_reconnect_delay
        self._mapper = TwitchMessageMapper()
        self._reader: asyncio.StreamReader | None = None
        self._writer: asyncio.StreamWriter | None = None
        self._running = False

    @property
    def channel(self) -> str:
        """Return the Twitch channel the client is configured to join."""
        return self._channel

    @property
    def is_connected(self) -> bool:
        """Return whether the client is currently connected to Twitch IRC."""
        return self._reader is not None and self._writer is not None

    async def connect(self) -> None:
        """Connect to Twitch IRC, authenticate, and join the configured channel.

        Raises:
            OSError: If the TCP connection cannot be established.
        """
        logger.info(
            "connecting_to_twitch",
            host=self._host,
            port=self._port,
            channel=self._channel,
            nick=self._auth.nick,
        )
        self._reader, self._writer = await asyncio.open_connection(
            self._host, self._port
        )

        self._send_raw(f"PASS {self._auth.oauth_token}")
        self._send_raw(f"NICK {self._auth.nick}")
        self._send_raw(f"USER {self._auth.nick} 0 * :{self._auth.nick}")
        self._send_raw(f"JOIN #{self._channel}")

        logger.info(
            "connected_to_twitch",
            channel=self._channel,
            nick=self._auth.nick,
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
                logger.warning("twitch_connection_closed", channel=self._channel)
                return
            decoded = line.decode("utf-8", errors="replace").strip()
            if not decoded:
                continue
            if decoded.startswith(_PING):
                self._send_raw(_PONG)
                logger.debug("replied_to_ping", channel=self._channel)
                continue
            message = self._mapper.map(decoded, self._channel)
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
                logger.info("twitch_client_cancelled", channel=self._channel)
                break
            except (OSError, ConnectionError) as exc:
                logger.warning(
                    "twitch_connection_error",
                    channel=self._channel,
                    error=str(exc),
                )
            if not self._running:
                break
            logger.info(
                "reconnecting_to_twitch",
                channel=self._channel,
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
                logger.debug("twitch_close_error", channel=self._channel)
            finally:
                self._writer = None
                self._reader = None
        logger.info("disconnected_from_twitch", channel=self._channel)
