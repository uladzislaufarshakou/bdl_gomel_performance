"""Integration tests for the Twitch EventSub client using a loopback server."""

import asyncio
from collections.abc import AsyncIterator, Awaitable, Callable
from contextlib import asynccontextmanager
from typing import Any
from unittest.mock import AsyncMock, MagicMock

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
from bdl_gomel_performance.infrastructure.twitch.twitch_api import TwitchApi


class TwitchServer:
    """Provide Twitch token validation, Helix, and EventSub on a local socket."""

    def __init__(self) -> None:
        self.validation_status = 200
        self.token_details: dict[str, Any] = {
            "user_id": "111",
            "client_id": "test-client",
            "scopes": ["user:read:chat"],
        }
        self.channel_results = [{"id": "222"}]
        self.keepalive_seconds = 10.0
        self.sockets: asyncio.Queue[web.WebSocketResponse] = asyncio.Queue()
        self.closed: asyncio.Queue[web.WebSocketResponse] = asyncio.Queue()
        self.subscribed: asyncio.Queue[dict[str, Any]] = asyncio.Queue()
        self.headers: list[tuple[str, str, str]] = []
        self.logins: list[str] = []
        self.subscription_statuses: asyncio.Queue[int] = asyncio.Queue()
        self.app = web.Application()
        self.app.add_routes(
            [
                web.get("/oauth2/validate", self.validate),
                web.get("/helix/users", self.users),
                web.post("/helix/eventsub/subscriptions", self.subscribe),
                web.get("/ws", self.websocket),
                web.get("/migrate", self.websocket),
            ]
        )
        self.server = TestServer(self.app)
        self.connections = 0

    async def validate(self, request: web.Request) -> web.Response:
        """Return the configured user token validation response."""
        self._record_credentials(request)
        return web.json_response(self.token_details, status=self.validation_status)

    async def users(self, request: web.Request) -> web.Response:
        """Return the configured channel ID."""
        self._record_credentials(request)
        self.logins.append(request.query["login"])
        return web.json_response({"data": self.channel_results})

    async def subscribe(self, request: web.Request) -> web.Response:
        """Capture a subscription request and return its configured status."""
        self._record_credentials(request)
        self.subscribed.put_nowait(await request.json())
        status = (
            202
            if self.subscription_statuses.empty()
            else self.subscription_statuses.get_nowait()
        )
        return web.json_response({}, status=status)

    async def websocket(self, request: web.Request) -> web.WebSocketResponse:
        """Open an EventSub socket and defer migrated welcomes to the test."""
        self.connections += 1
        socket = web.WebSocketResponse()
        await socket.prepare(request)
        if request.path == "/ws":
            await socket.send_json(
                welcome(str(self.connections), self.keepalive_seconds)
            )
        self.sockets.put_nowait(socket)
        async for _ in socket:
            pass
        self.closed.put_nowait(socket)
        return socket

    def _record_credentials(self, request: web.Request) -> None:
        self.headers.append(
            (
                request.path,
                request.headers["Authorization"],
                request.headers["Client-Id"],
            )
        )


def event(kind: str, payload: dict[str, Any]) -> dict[str, Any]:
    """Build a Twitch EventSub envelope for a control message."""
    return {"metadata": {"message_type": kind}, "payload": payload}


def welcome(session_id: str, keepalive_seconds: float = 10.0) -> dict[str, Any]:
    """Build the frame that welcomes a WebSocket session."""
    return event(
        "session_welcome",
        {"session": {"id": session_id, "keepalive_timeout_seconds": keepalive_seconds}},
    )


def chat(event_id: str, text: str) -> dict[str, Any]:
    """Build a chat notification with a stable delivery ID."""
    frame = event(
        "notification",
        {
            "event": {
                "broadcaster_user_login": "streamer",
                "chatter_user_login": "viewer",
                "message": {"text": text},
            }
        },
    )
    frame["metadata"].update(
        message_id=event_id,
        message_timestamp="2025-01-02T03:04:05.123456789Z",
        subscription_type="channel.chat.message",
    )
    return frame


@pytest.fixture
async def twitch(monkeypatch: pytest.MonkeyPatch) -> AsyncIterator[TwitchServer]:
    """Start Twitch's local substitute and inject dummy user credentials."""
    twitch = TwitchServer()
    async with twitch.server:
        base_url = twitch.server.make_url("/")
        monkeypatch.setattr(
            TwitchApi, "_VALIDATE_URL", str(base_url / "oauth2/validate")
        )
        monkeypatch.setattr(TwitchApi, "_HELIX_URL", str(base_url / "helix"))
        monkeypatch.setattr(
            TwitchClient, "_EVENTSUB_URL", str((base_url / "ws").with_scheme("ws"))
        )
        monkeypatch.setenv("TWITCH_CLIENT_ID", "test-client")
        monkeypatch.setenv("TWITCH_OAUTH_TOKEN", "usertoken")
        monkeypatch.setenv("TWITCH_CHANNEL", "streamer")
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


async def test_ingests_and_deduplicates_user_chat(twitch: TwitchServer) -> None:
    """Subscribe with the user token and pass chat to the ingestion service once."""
    client = TwitchClient(TwitchSettings())
    repository = MagicMock(spec=ChatMessageRepository)
    published: asyncio.Queue[ChatMessage] = asyncio.Queue()

    async def publish(channel: str, message: ChatMessage) -> None:
        assert channel == "chat:streamer"
        published.put_nowait(message)

    service = ChatIngestionService(client, repository, publish=publish)
    run = asyncio.create_task(service.start())
    try:
        assert client.channel == "streamer"
        subscription = await asyncio.wait_for(twitch.subscribed.get(), timeout=2)
        assert subscription == {
            "type": "channel.chat.message",
            "version": "1",
            "condition": {"broadcaster_user_id": "222", "user_id": "111"},
            "transport": {"method": "websocket", "session_id": "1"},
        }
        assert twitch.logins == ["streamer"]
        assert twitch.headers == [
            (path, "Bearer usertoken", "test-client")
            for path in (
                "/oauth2/validate",
                "/helix/users",
                "/helix/eventsub/subscriptions",
            )
        ]

        socket = await twitch.sockets.get()
        await socket.send_json(event("session_keepalive", {}))
        first = chat("one", "hello")
        await socket.send_json(first)
        await socket.send_json(first)
        await socket.send_json(chat("two", "world"))

        messages = [
            await asyncio.wait_for(published.get(), timeout=2) for _ in range(2)
        ]
        assert [message.content for message in messages] == ["hello", "world"]
        assert [message.author for message in messages] == ["viewer", "viewer"]
        assert [call.args[0] for call in repository.add.await_args_list] == messages
        assert client.is_connected
    finally:
        await service.stop()
        await asyncio.wait_for(run, timeout=2)
    assert not client.is_connected


async def test_reconnect_handoff_keeps_subscription(twitch: TwitchServer) -> None:
    """Keep reading the old socket until the replacement receives its welcome."""
    client = TwitchClient(TwitchSettings())
    messages: asyncio.Queue[ChatMessage] = asyncio.Queue()

    async def receive(message: ChatMessage) -> None:
        messages.put_nowait(message)

    async with running_client(client, receive):
        await asyncio.wait_for(twitch.subscribed.get(), timeout=2)
        old = await twitch.sockets.get()
        url = str(twitch.server.make_url("/migrate?token=handoff").with_scheme("ws"))
        await old.send_json(
            event("session_reconnect", {"session": {"reconnect_url": url}})
        )
        new = await asyncio.wait_for(twitch.sockets.get(), timeout=2)
        await old.send_json(chat("one", "during handoff"))
        assert (
            await asyncio.wait_for(messages.get(), timeout=2)
        ).content == "during handoff"
        await new.send_json(welcome("2"))
        await new.send_json(chat("two", "after handoff"))
        assert (
            await asyncio.wait_for(messages.get(), timeout=2)
        ).content == "after handoff"
        assert await asyncio.wait_for(twitch.closed.get(), timeout=2) is old
        assert twitch.subscribed.empty()


async def test_reconnect_after_socket_loss_resubscribes(twitch: TwitchServer) -> None:
    """Create a fresh subscription after an unexpected disconnect."""
    client = TwitchClient(TwitchSettings(), reconnect_delay=0)
    async with running_client(client, AsyncMock()):
        first = await asyncio.wait_for(twitch.subscribed.get(), timeout=2)
        socket = await twitch.sockets.get()
        await socket.close()
        second = await asyncio.wait_for(twitch.subscribed.get(), timeout=2)
        assert first["transport"]["session_id"] == "1"
        assert second["transport"]["session_id"] == "2"


async def test_retries_transient_subscription_failure(twitch: TwitchServer) -> None:
    """Release a failed socket and retry a transient Helix failure."""
    twitch.subscription_statuses.put_nowait(503)
    client = TwitchClient(TwitchSettings(), reconnect_delay=0)
    async with running_client(client, AsyncMock()):
        first = await asyncio.wait_for(twitch.subscribed.get(), timeout=2)
        second = await asyncio.wait_for(twitch.subscribed.get(), timeout=2)
        assert first["transport"]["session_id"] == "1"
        assert second["transport"]["session_id"] == "2"


async def test_keepalive_timeout_resubscribes(twitch: TwitchServer) -> None:
    """Recreate the connection when Twitch stops sending keepalive frames."""
    twitch.keepalive_seconds = 0.05
    client = TwitchClient(TwitchSettings(), reconnect_delay=0)
    async with running_client(client, AsyncMock()):
        first = await asyncio.wait_for(twitch.subscribed.get(), timeout=2)
        second = await asyncio.wait_for(twitch.subscribed.get(), timeout=2)
        assert first["transport"]["session_id"] == "1"
        assert second["transport"]["session_id"] == "2"


@pytest.mark.parametrize(
    ("token_details", "error"),
    [
        ({"scopes": []}, "user:read:chat"),
        ({"user_id": None}, "user access token"),
        ({"client_id": "another-app"}, "TWITCH_CLIENT_ID"),
    ],
)
async def test_rejects_unsuitable_token(
    twitch: TwitchServer, token_details: dict[str, Any], error: str
) -> None:
    """Fail before opening the socket when the token cannot read chat."""
    twitch.token_details.update(token_details)
    client = TwitchClient(TwitchSettings(), reconnect_delay=0)
    with pytest.raises(ValueError, match=error):
        await asyncio.wait_for(client.run_forever(AsyncMock()), timeout=2)
    assert twitch.sockets.empty()
    assert not client.is_connected


async def test_revalidates_token_while_connected(
    twitch: TwitchServer, monkeypatch: pytest.MonkeyPatch
) -> None:
    """End the chat session when the token is rejected during revalidation."""
    monkeypatch.setattr(TwitchClient, "_TOKEN_VALIDATION_INTERVAL", 0.1)
    client = TwitchClient(TwitchSettings())
    run = asyncio.create_task(client.run_forever(AsyncMock()))
    await asyncio.wait_for(twitch.subscribed.get(), timeout=2)
    twitch.validation_status = 401
    with pytest.raises(ValueError, match="HTTP 401") as error:
        await asyncio.wait_for(run, timeout=2)
    assert "usertoken" not in str(error.value)
    assert not client.is_connected


async def test_reports_revoked_subscription(twitch: TwitchServer) -> None:
    """Surface revocation and stop the socket without resubscribing."""
    client = TwitchClient(TwitchSettings())
    run = asyncio.create_task(client.run_forever(AsyncMock()))
    await asyncio.wait_for(twitch.subscribed.get(), timeout=2)
    socket = await twitch.sockets.get()
    await socket.send_json(
        event("revocation", {"subscription": {"status": "chat_user_banned"}})
    )
    with pytest.raises(RuntimeError, match="chat_user_banned"):
        await asyncio.wait_for(run, timeout=2)
    assert not client.is_connected
