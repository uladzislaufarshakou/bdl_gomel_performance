"""Loopback integration tests for the Twitch guest IRC client."""

import asyncio
import re
from collections.abc import AsyncIterator, Awaitable, Callable
from contextlib import asynccontextmanager
from unittest.mock import AsyncMock, MagicMock, Mock
from uuid import uuid4

import pytest
from aiohttp import web
from aiohttp.test_utils import TestServer

from bdl_gomel_performance.application.ports import IClient
from bdl_gomel_performance.application.services.chat_ingestion_service import (
    ChatIngestionService,
)
from bdl_gomel_performance.domain.entities.chat_message import ChatMessage
from bdl_gomel_performance.domain.repositories.chat_message_repository import (
    ChatMessageRepository,
)
from bdl_gomel_performance.infrastructure.twitch import TwitchClient, TwitchSettings


class TwitchIrcServer:
    """Serve the IRC handshake and chat over a real local WebSocket."""

    def __init__(self) -> None:
        self.headers: list[tuple[str | None, str | None, str | None]] = []
        self.connections: asyncio.Queue[tuple[web.WebSocketResponse, list[str]]] = (
            asyncio.Queue()
        )
        self.pongs: asyncio.Queue[str] = asyncio.Queue()
        self.first_message: str | None = None
        self.refuse_join = False
        self.silent_joins = 0

        app = web.Application()
        app.router.add_get("/chat", self.websocket)
        self.server = TestServer(app)

    async def websocket(self, request: web.Request) -> web.WebSocketResponse:
        """Accept each guest and capture their commands."""
        self.headers.append(
            (
                request.headers.get("Authorization"),
                request.headers.get("Client-Id"),
                request.headers.get("Cookie"),
            )
        )
        socket = web.WebSocketResponse()
        await socket.prepare(request)
        commands: list[str] = []
        nickname = ""
        async for message in socket:
            line = message.data.removesuffix("\r\n")
            commands.append(line)
            if line.startswith("NICK "):
                nickname = line.removeprefix("NICK ")
            elif line.startswith("JOIN "):
                channel = line.removeprefix("JOIN ")
                self.connections.put_nowait((socket, commands))
                if self.silent_joins:
                    self.silent_joins -= 1
                    continue
                if self.refuse_join:
                    await socket.send_str(
                        f":tmi.twitch.tv NOTICE {channel} :Unavailable\r\n"
                    )
                    continue
                welcome = (
                    f":tmi.twitch.tv 366 {nickname} {channel} :End of /NAMES list\r\n"
                )
                await socket.send_str(welcome + (self.first_message or ""))
            elif line.startswith("PONG "):
                self.pongs.put_nowait(line)
        return socket


def chat(text: str, channel: str = "streamer") -> str:
    """Build a chat line with a Twitch message ID."""
    return (
        f"@id={uuid4()};tmi-sent-ts=1735787045123 "
        f":viewer!viewer@viewer.tmi.twitch.tv PRIVMSG #{channel} :{text}\r\n"
    )


@pytest.fixture
async def twitch(monkeypatch: pytest.MonkeyPatch) -> AsyncIterator[TwitchIrcServer]:
    """Route the production client to a local IRC WebSocket."""
    twitch = TwitchIrcServer()
    async with twitch.server:
        endpoint = twitch.server.make_url("/chat").with_scheme("ws")
        monkeypatch.setattr(TwitchClient, "_IRC_URL", str(endpoint))
        yield twitch


@asynccontextmanager
async def running_client(
    client: IClient, on_message: Callable[[ChatMessage], Awaitable[None]]
) -> AsyncIterator[None]:
    """Start the client and wait for it to cleanly disconnect on exit."""
    task = asyncio.create_task(client.run_forever(on_message))
    try:
        yield
    finally:
        await client.disconnect()
        await asyncio.wait_for(task, timeout=2)


async def test_guest_ingestion(twitch: TwitchIrcServer, logger: Mock) -> None:
    """Open a guest session and deliver chat to the ingestion service once."""
    twitch.first_message = chat("in the same frame as the join")
    client = TwitchClient(TwitchSettings(channel="streamer"), logger=logger)
    repository = MagicMock(spec=ChatMessageRepository)
    published: asyncio.Queue[ChatMessage] = asyncio.Queue()

    async def publish(channel: str, message: ChatMessage) -> None:
        assert channel == "chat:streamer"
        published.put_nowait(message)

    service = ChatIngestionService(client, repository, publish=publish, logger=logger)
    run = asyncio.create_task(service.start())
    try:
        socket, commands = await asyncio.wait_for(twitch.connections.get(), timeout=2)
        assert twitch.headers == [(None, None, None)]
        assert len(commands) == 3
        assert commands[0] == "CAP REQ :twitch.tv/commands twitch.tv/tags"
        assert re.fullmatch(r"NICK justinfan[0-9]+", commands[1])
        assert commands[2] == "JOIN #streamer"

        first = await asyncio.wait_for(published.get(), timeout=2)
        assert first.content == "in the same frame as the join"
        logger.info.assert_any_call("twitch_irc_joined", channel="streamer")

        await socket.send_str("PING :keepalive-test\r\n")
        assert (
            await asyncio.wait_for(twitch.pongs.get(), timeout=2)
            == "PONG :keepalive-test"
        )

        second = chat("second line")
        await socket.send_str(
            second
            + second
            + chat("outside the channel", channel="other")
            + chat("third line")
        )
        messages = [first] + [
            await asyncio.wait_for(published.get(), timeout=2) for _ in range(2)
        ]
        assert [message.content for message in messages] == [
            "in the same frame as the join",
            "second line",
            "third line",
        ]
        assert [call.args[0] for call in repository.add.await_args_list] == messages
        assert client.is_connected
    finally:
        await service.stop()
        await asyncio.wait_for(run, timeout=2)
    assert not client.is_connected


@pytest.mark.parametrize("requested_reconnect", [False, True])
async def test_rejoins_after_interruption(
    twitch: TwitchIrcServer, requested_reconnect: bool, logger: Mock
) -> None:
    """Rejoin after a socket loss or a Twitch reconnect request."""
    client = TwitchClient(
        TwitchSettings(channel="streamer"), reconnect_delay=0, logger=logger
    )
    async with running_client(client, AsyncMock()):
        first, _ = await asyncio.wait_for(twitch.connections.get(), timeout=2)
        if requested_reconnect:
            await first.send_str(":tmi.twitch.tv RECONNECT\r\n")
        else:
            await first.close()
        second, commands = await asyncio.wait_for(twitch.connections.get(), timeout=2)
        assert first is not second
        assert commands[-1] == "JOIN #streamer"


async def test_retries_after_join_timeout(
    twitch: TwitchIrcServer, monkeypatch: pytest.MonkeyPatch, logger: Mock
) -> None:
    """Discard an unconfirmed connection and try a fresh socket."""
    twitch.silent_joins = 1
    monkeypatch.setattr(TwitchClient, "_CONNECT_TIMEOUT", 0.1)
    client = TwitchClient(
        TwitchSettings(channel="streamer"), reconnect_delay=0, logger=logger
    )
    async with running_client(client, AsyncMock()):
        first, _ = await asyncio.wait_for(twitch.connections.get(), timeout=2)
        second, _ = await asyncio.wait_for(twitch.connections.get(), timeout=2)
        assert first is not second


async def test_reports_guest_join_refusal(
    twitch: TwitchIrcServer, logger: Mock
) -> None:
    """Surface an explicit Twitch refusal and release the connection."""
    twitch.refuse_join = True
    client = TwitchClient(TwitchSettings(channel="streamer"), logger=logger)

    with pytest.raises(ValueError, match="declined guest access to #streamer"):
        await asyncio.wait_for(client.run_forever(AsyncMock()), timeout=2)

    assert not client.is_connected
