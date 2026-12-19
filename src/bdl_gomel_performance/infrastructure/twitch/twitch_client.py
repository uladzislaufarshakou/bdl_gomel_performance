"""Receive Twitch chat through EventSub WebSockets."""

import asyncio
from collections import OrderedDict
from collections.abc import Awaitable, Callable
from typing import Any, ClassVar

import structlog
from aiohttp import (
    ClientError,
    ClientSession,
    ClientTimeout,
    ClientWebSocketResponse,
    WSMsgType,
)

from bdl_gomel_performance.application.ports import IClient
from bdl_gomel_performance.domain.entities.chat_message import ChatMessage
from bdl_gomel_performance.infrastructure.twitch.twitch_api import TwitchApi
from bdl_gomel_performance.infrastructure.twitch.twitch_message_mapper import (
    TwitchMessageMapper,
)
from bdl_gomel_performance.infrastructure.twitch.twitch_settings import TwitchSettings

logger = structlog.get_logger(__name__)

type MessageHandler = Callable[[ChatMessage], Awaitable[None]]


class TwitchClient(IClient):
    """Subscribe to a Twitch channel's chat as an authenticated user."""

    _EVENTSUB_URL: ClassVar[str] = "wss://eventsub.wss.twitch.tv/ws"
    _CONNECT_TIMEOUT: ClassVar[float] = 10.0
    _TOKEN_VALIDATION_INTERVAL: ClassVar[float] = 3600.0
    _RECENT_EVENT_LIMIT: ClassVar[int] = 4096

    def __init__(
        self,
        settings: TwitchSettings,
        reconnect_delay: float = 5.0,
        max_reconnect_delay: float = 60.0,
    ) -> None:
        """Configure the client and its retry timing.

        Args:
            settings: Twitch credentials and target channel.
            reconnect_delay: Initial retry delay in seconds.
            max_reconnect_delay: Maximum retry delay in seconds.
        """
        self._settings = settings
        self._api = TwitchApi(settings)
        self._mapper = TwitchMessageMapper()
        self._reconnect_delay = reconnect_delay
        self._max_reconnect_delay = max_reconnect_delay
        self._connection_lock = asyncio.Lock()
        self._stopped = asyncio.Event()
        self._running = False
        self._session: ClientSession | None = None
        self._socket: ClientWebSocketResponse | None = None
        self._keepalive_seconds: float = 0.0
        self._validate_at: float = 0.0
        self._seen_events: OrderedDict[str, None] = OrderedDict()

    @property
    def channel(self) -> str:
        """Return the Twitch channel login to follow."""
        return self._settings.channel

    @property
    def is_connected(self) -> bool:
        """Return whether the subscribed WebSocket is open."""
        return self._socket is not None and not self._socket.closed

    async def connect(self) -> None:
        """Validate the user token, connect, and subscribe to the channel."""
        async with self._connection_lock:
            if self.is_connected:
                return
            await self._close_connection()

            session = ClientSession(timeout=ClientTimeout(total=self._CONNECT_TIMEOUT))
            try:
                user_id = await self._api.validate_user(session)
                self._validate_at = (
                    asyncio.get_running_loop().time() + self._TOKEN_VALIDATION_INTERVAL
                )
                channel_id = await self._api.resolve_channel(session, self.channel)
                socket, session_id, keepalive = await self._open_socket(
                    session, self._EVENTSUB_URL
                )
                await self._api.subscribe_to_chat(
                    session, session_id, user_id, channel_id
                )
            except BaseException:
                await session.close()
                raise

            self._session = session
            self._socket = socket
            self._keepalive_seconds = keepalive
            logger.info("twitch_eventsub_subscribed", channel=self.channel)

    async def disconnect(self) -> None:
        """Stop the reconnect loop and close the EventSub connection."""
        self._stopped.set()
        async with self._connection_lock:
            await self._close_connection()

    async def run_forever(self, on_message: MessageHandler) -> None:
        """Receive chat events and resubscribe after network interruptions.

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
                    logger.warning(
                        "twitch_eventsub_connect_failed", error_type=type(exc).__name__
                    )
                else:
                    delay = self._reconnect_delay
                    await self._read_loop(on_message)
                    await self._close_connection()

                if not self._stopped.is_set():
                    logger.info(
                        "twitch_eventsub_reconnecting",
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

    async def _open_socket(
        self, session: ClientSession, url: str
    ) -> tuple[ClientWebSocketResponse, str, float]:
        """Open an EventSub socket and read its welcome message."""
        socket = await session.ws_connect(url)
        try:
            async with asyncio.timeout(self._CONNECT_TIMEOUT):
                frame = await self._receive(socket)
            if frame is None or frame["metadata"]["message_type"] != "session_welcome":
                msg = "Twitch EventSub closed before sending a welcome message"
                raise ConnectionError(msg)
            welcome = frame["payload"]["session"]
            return socket, welcome["id"], welcome["keepalive_timeout_seconds"]
        except BaseException:
            await socket.close()
            raise

    async def _read_loop(self, on_message: MessageHandler) -> None:
        """Read notifications and enforce Twitch's keepalive and token deadlines."""
        session = self._session
        if session is None:
            return

        loop = asyncio.get_running_loop()
        keepalive_at = loop.time() + self._keepalive_seconds
        while not self._stopped.is_set() and (socket := self._socket) is not None:
            now = loop.time()
            if now >= keepalive_at:
                logger.warning(
                    "twitch_eventsub_keepalive_timeout", channel=self.channel
                )
                return
            if now >= self._validate_at:
                try:
                    await self._api.validate_user(session)
                except ClientError, ConnectionError, TimeoutError:
                    return
                self._validate_at = loop.time() + self._TOKEN_VALIDATION_INTERVAL

            try:
                async with asyncio.timeout_at(min(keepalive_at, self._validate_at)):
                    frame = await self._receive(socket)
            except TimeoutError:
                continue
            if frame is None:
                return

            kind = frame["metadata"]["message_type"]
            if kind == "session_reconnect":
                url = frame["payload"]["session"]["reconnect_url"]
                await self._handoff(session, socket, url, on_message)
                if self._socket is socket:
                    return
                keepalive_at = loop.time() + self._keepalive_seconds
            else:
                if kind in ("notification", "session_keepalive"):
                    keepalive_at = loop.time() + self._keepalive_seconds
                await self._dispatch(frame, on_message)

    async def _handoff(
        self,
        session: ClientSession,
        previous: ClientWebSocketResponse,
        url: str,
        on_message: MessageHandler,
    ) -> None:
        """Continue reading the old socket until Twitch moves its subscription."""

        async def open_replacement() -> None:
            try:
                socket, _, keepalive = await self._open_socket(session, url)
                if self._stopped.is_set():
                    await socket.close()
                    return
                self._socket = socket
                self._keepalive_seconds = keepalive
            except (ClientError, ConnectionError, TimeoutError) as exc:
                logger.warning(
                    "twitch_eventsub_handoff_failed", error_type=type(exc).__name__
                )
            finally:
                await previous.close()

        async with asyncio.TaskGroup() as group:
            group.create_task(open_replacement())
            while (
                not self._stopped.is_set()
                and (frame := await self._receive(previous)) is not None
            ):
                await self._dispatch(frame, on_message)

    @staticmethod
    async def _receive(socket: ClientWebSocketResponse) -> dict[str, Any] | None:
        """Read an EventSub JSON frame, or return None for a closed socket."""
        message = await socket.receive()
        if message.type == WSMsgType.TEXT:
            return message.json()
        return None

    async def _dispatch(
        self, frame: dict[str, Any], on_message: MessageHandler
    ) -> None:
        """Dispatch a chat notification once and surface subscription revocations."""
        metadata = frame["metadata"]
        if metadata["message_type"] == "revocation":
            status = frame["payload"]["subscription"]["status"]
            msg = f"Twitch revoked the chat subscription: {status}"
            raise RuntimeError(msg)

        if metadata["message_type"] != "notification":
            return

        event_id = metadata["message_id"]
        if event_id in self._seen_events:
            return
        message = self._mapper.map(frame)
        if message is None:
            return

        await on_message(message)
        self._seen_events[event_id] = None
        if len(self._seen_events) > self._RECENT_EVENT_LIMIT:
            self._seen_events.popitem(last=False)

    async def _close_connection(self) -> None:
        """Release the active WebSocket and its HTTP session."""
        socket, self._socket = self._socket, None
        session, self._session = self._session, None
        try:
            if socket is not None:
                await socket.close()
        finally:
            if session is not None:
                await session.close()
