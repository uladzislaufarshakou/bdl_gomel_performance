"""Receive public Twitch chat as an IRC guest over a secure WebSocket."""

import asyncio
import secrets
from collections import OrderedDict
from collections.abc import AsyncIterator, Awaitable, Callable
from typing import ClassVar
from uuid import UUID

from aiohttp import (
    ClientError,
    ClientSession,
    ClientTimeout,
    ClientWebSocketResponse,
    WSMsgType,
)
from structlog.typing import FilteringBoundLogger

from bdl_gomel_performance.application.ports import IClient
from bdl_gomel_performance.domain.entities.chat_message import ChatMessage
from bdl_gomel_performance.infrastructure.twitch.twitch_message_mapper import (
    TwitchMessageMapper,
)
from bdl_gomel_performance.infrastructure.twitch.twitch_settings import TwitchSettings

type MessageHandler = Callable[[ChatMessage], Awaitable[None]]


class TwitchClient(IClient):
    """Join a public Twitch channel as a read-only guest."""

    _IRC_URL: ClassVar[str] = "wss://irc-ws.chat.twitch.tv:443"
    _CONNECT_TIMEOUT: ClassVar[float] = 10.0
    _RECENT_MESSAGE_LIMIT: ClassVar[int] = 4096
    _PING: ClassVar[str] = "PING "
    _PONG: ClassVar[str] = "PONG "
    _RECONNECT: ClassVar[str] = ":tmi.twitch.tv RECONNECT"

    def __init__(
        self,
        settings: TwitchSettings,
        reconnect_delay: float = 5.0,
        max_reconnect_delay: float = 60.0,
        *,
        logger: FilteringBoundLogger,
    ) -> None:
        """Configure the client and its retry timing.

        Args:
            settings: Twitch channel to follow.
            reconnect_delay: Initial retry delay in seconds.
            max_reconnect_delay: Maximum retry delay in seconds.
            logger: Structured logger supplied by the application container.
        """
        self._settings = settings
        self._logger = logger
        self._mapper = TwitchMessageMapper()
        self._reconnect_delay = reconnect_delay
        self._max_reconnect_delay = max_reconnect_delay
        self._connection_lock = asyncio.Lock()
        self._stopped = asyncio.Event()
        self._running = False
        self._session: ClientSession | None = None
        self._socket: ClientWebSocketResponse | None = None
        self._lines: AsyncIterator[str] | None = None
        self._seen_messages: OrderedDict[UUID, None] = OrderedDict()

    @property
    def channel(self) -> str:
        """Return the Twitch channel login to follow."""
        return self._settings.channel

    @property
    def is_connected(self) -> bool:
        """Return whether the joined IRC WebSocket is open."""
        return self._socket is not None and not self._socket.closed

    async def connect(self) -> None:
        """Open a guest connection and wait for Twitch to confirm the join."""
        async with self._connection_lock:
            if self.is_connected:
                return
            await self._close_connection()

            session = ClientSession(timeout=ClientTimeout(total=self._CONNECT_TIMEOUT))
            try:
                socket = await session.ws_connect(self._IRC_URL)
                lines = self._read_lines(socket)
                nickname = f"justinfan{secrets.randbelow(900_000_000) + 100_000_000}"
                await socket.send_str("CAP REQ :twitch.tv/commands twitch.tv/tags\r\n")
                await socket.send_str(f"NICK {nickname}\r\n")
                await socket.send_str(f"JOIN #{self.channel}\r\n")
                async with asyncio.timeout(self._CONNECT_TIMEOUT):
                    await self._wait_for_join(lines, nickname)
            except BaseException:
                await session.close()
                raise

            self._session = session
            self._socket = socket
            self._lines = lines
            self._logger.info("twitch_irc_joined", channel=self.channel)

    async def disconnect(self) -> None:
        """Stop the reconnect loop and close the IRC connection."""
        self._stopped.set()
        async with self._connection_lock:
            await self._close_connection()

    async def run_forever(self, on_message: MessageHandler) -> None:
        """Receive public chat and rejoin after an interruption.

        Args:
            on_message: Async callback invoked with each chat message.

        Raises:
            RuntimeError: If the client is already running.
        """
        if self._running:
            msg = "TwitchClient is already running"
            raise RuntimeError(msg)

        self._running = True
        self._stopped.clear()
        delay = self._reconnect_delay
        try:
            while not self._stopped.is_set():
                try:
                    await self.connect()
                except (ClientError, ConnectionError, TimeoutError) as exc:
                    self._logger.warning(
                        "twitch_irc_connect_failed", error_type=type(exc).__name__
                    )
                else:
                    delay = self._reconnect_delay
                    await self._dispatch_messages(on_message)
                    await self._close_connection()

                if not self._stopped.is_set():
                    self._logger.info(
                        "twitch_irc_reconnecting",
                        channel=self.channel,
                        delay_seconds=delay,
                    )
                    try:
                        await asyncio.wait_for(self._stopped.wait(), timeout=delay)
                    except TimeoutError:
                        delay = min(delay * 2, self._max_reconnect_delay)
        finally:
            try:
                await self.disconnect()
            finally:
                self._running = False

    async def _read_lines(self, socket: ClientWebSocketResponse) -> AsyncIterator[str]:
        """Answer IRC pings and yield complete lines from WebSocket frames."""
        async for frame in socket:
            if frame.type != WSMsgType.TEXT:
                continue
            for line in frame.data.split("\r\n"):
                if line.startswith(self._PING):
                    await socket.send_str(
                        f"{self._PONG}{line.removeprefix(self._PING)}\r\n"
                    )
                elif line:
                    yield line

    async def _wait_for_join(self, lines: AsyncIterator[str], nickname: str) -> None:
        """Read the join acknowledgement while retaining any later chat lines."""
        channel = f"#{self.channel}"
        async for line in lines:
            command = line.partition(" ")[2] if line.startswith("@") else line
            parts = command.split(maxsplit=4)
            if parts[1:4] == ["366", nickname, channel]:
                return
            if parts[1:3] == ["ROOMSTATE", channel]:
                return
            if parts[1:3] == ["JOIN", channel] and parts[0].startswith(f":{nickname}!"):
                return
            if parts[1:3] in (["NOTICE", "*"], ["NOTICE", channel]) or parts[1:2] == [
                "403"
            ]:
                msg = f"Twitch declined guest access to {channel}"
                raise ValueError(msg)
        msg = f"Twitch closed the connection before joining {channel}"
        raise ConnectionError(msg)

    async def _dispatch_messages(self, on_message: MessageHandler) -> None:
        """Deliver each message once and rejoin when Twitch requests a reconnect."""
        lines = self._lines
        if lines is None:
            return

        async for line in lines:
            if self._stopped.is_set() or line == self._RECONNECT:
                return

            message = self._mapper.map(line)
            if (
                message is None
                or message.streamer != self.channel
                or message.message_id in self._seen_messages
            ):
                continue

            await on_message(message)
            self._seen_messages[message.message_id] = None
            if len(self._seen_messages) > self._RECENT_MESSAGE_LIMIT:
                self._seen_messages.popitem(last=False)

    async def _close_connection(self) -> None:
        """Release the active WebSocket and its HTTP session."""
        socket, self._socket = self._socket, None
        session, self._session = self._session, None
        self._lines = None
        try:
            if socket is not None:
                await socket.close()
        finally:
            if session is not None:
                await session.close()
