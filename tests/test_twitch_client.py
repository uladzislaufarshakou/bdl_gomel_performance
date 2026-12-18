"""Tests for :mod:`bdl_gomel_performance.infrastructure.twitch.twitch_client`."""

import asyncio
from unittest.mock import AsyncMock, MagicMock, patch

import pytest

from bdl_gomel_performance.domain.entities.chat_message import ChatMessage
from bdl_gomel_performance.infrastructure.twitch.twitch_auth import TwitchAuth
from bdl_gomel_performance.infrastructure.twitch.twitch_client import TwitchClient


class FakeReader:
    """Fake :class:`asyncio.StreamReader` feeding lines from a list."""

    def __init__(self, lines: list[bytes]) -> None:
        self._lines = list(lines)

    async def readline(self) -> bytes:
        if not self._lines:
            return b""
        return self._lines.pop(0)


class FakeWriter:
    """Fake :class:`asyncio.StreamWriter` recording written lines."""

    def __init__(self) -> None:
        self.written: list[str] = []
        self.closed = False

    def write(self, data: bytes) -> None:
        self.written.append(data.decode("utf-8"))

    def close(self) -> None:
        self.closed = True

    async def wait_closed(self) -> None:
        return None


@pytest.fixture
def auth() -> TwitchAuth:
    return TwitchAuth(client_id="cid", oauth_token="oauth:tok", nick="testbot")


@pytest.fixture
def client(auth: TwitchAuth) -> TwitchClient:
    return TwitchClient(auth, channel="streamer1", port=6667)


def test_defaults(client: TwitchClient) -> None:
    """A fresh client is not connected and holds the configured channel."""
    assert client.channel == "streamer1"
    assert client.is_connected is False


@pytest.mark.asyncio
async def test_connect_sends_auth_and_join(
    client: TwitchClient, auth: TwitchAuth
) -> None:
    """connect opens a socket and sends PASS, NICK, USER, JOIN."""
    reader = FakeReader([])
    writer = FakeWriter()
    with patch(
        "bdl_gomel_performance.infrastructure.twitch.twitch_client.asyncio.open_connection",
        new=AsyncMock(return_value=(reader, writer)),
    ):
        await client.connect()

    assert client.is_connected is True
    assert f"PASS {auth.oauth_token}\r\n" in writer.written
    assert f"NICK {auth.nick}\r\n" in writer.written
    assert f"USER {auth.nick} 0 * :{auth.nick}\r\n" in writer.written
    assert "JOIN #streamer1\r\n" in writer.written


@pytest.mark.asyncio
async def test_send_raw_raises_when_not_connected(client: TwitchClient) -> None:
    """_send_raw raises :class:`RuntimeError` before connecting."""
    with pytest.raises(RuntimeError):
        client._send_raw("PONG :tmi.twitch.tv")


@pytest.mark.asyncio
async def test_read_loop_dispatches_and_answers_ping(client: TwitchClient) -> None:
    """The client emits chat messages, skips notices, and answers pings."""
    reader = FakeReader(
        [
            b"PING :tmi.twitch.tv\r\n",
            b":tmi.twitch.tv NOTICE #streamer1 :a notice\r\n",
            b":user!user@user.tmi.twitch.tv PRIVMSG #streamer1 :hi there\r\n",
            b"",  # connection closed
        ]
    )
    writer = FakeWriter()
    client._reader = reader
    client._writer = writer
    client._running = True

    received: list[ChatMessage] = []

    async def on_message(message: ChatMessage) -> None:
        received.append(message)

    await client._read_loop(on_message)

    assert "PONG :tmi.twitch.tv" in [line.strip() for line in writer.written]
    assert len(received) == 1
    message = received[0]
    assert message.streamer == "streamer1"
    assert message.author == "user"
    assert message.content == "hi there"


@pytest.mark.asyncio
async def test_disconnect_closes_writer(client: TwitchClient) -> None:
    """disconnect closes the writer and clears the connection state."""
    writer = FakeWriter()
    client._writer = writer
    client._reader = MagicMock()
    client._running = True

    await client.disconnect()

    assert client.is_connected is False
    assert writer.closed is True
    assert client._running is False


@pytest.mark.asyncio
async def test_run_forever_reconnects(client: TwitchClient) -> None:
    """run_forever retries connect after a failure and stops on cancel."""
    connect_calls = {"n": 0}

    async def flaky_connect() -> None:
        connect_calls["n"] += 1
        if connect_calls["n"] == 1:
            raise OSError("boom")
        reader = FakeReader([])
        writer = FakeWriter()
        client._reader = reader
        client._writer = writer

    async def read_once(*args: object) -> None:
        # Stop the loop after the first successful read loop.
        client._running = False

    client.connect = flaky_connect  # type: ignore[method-assign]
    client._read_loop = read_once  # type: ignore[method-assign]
    client._reconnect_delay = 0

    task = asyncio.create_task(client.run_forever(lambda message: asyncio.sleep(0)))
    await task

    assert connect_calls["n"] == 2
