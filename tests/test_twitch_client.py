"""Tests for :mod:`bdl_gomel_performance.infrastructure.twitch.twitch_client`."""

import asyncio
from unittest.mock import AsyncMock, MagicMock, patch

import pytest

from bdl_gomel_performance.domain.entities.chat_message import ChatMessage
from bdl_gomel_performance.infrastructure.twitch.twitch_client import TwitchClient
from bdl_gomel_performance.infrastructure.twitch.twitch_settings import TwitchSettings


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
def client(monkeypatch: pytest.MonkeyPatch) -> TwitchClient:
    """Build a client from dummy credentials and connection settings."""
    monkeypatch.setenv("TWITCH_CLIENT_ID", "cid")
    monkeypatch.setenv("TWITCH_OAUTH_TOKEN", "oauth:tok")
    monkeypatch.setenv("TWITCH_NICK", "testbot")
    monkeypatch.setenv("TWITCH_CHANNEL", "streamer1")
    monkeypatch.setenv("TWITCH_HOST", "irc.local")
    monkeypatch.setenv("TWITCH_PORT", "16667")
    return TwitchClient(TwitchSettings())


def test_defaults(client: TwitchClient) -> None:
    """A fresh client is not connected and holds the configured channel."""
    assert client.channel == "streamer1"
    assert client.is_connected is False


@pytest.mark.asyncio
async def test_connect_sends_credentials_from_settings(client: TwitchClient) -> None:
    """The client uses the configured endpoint and IRC credentials."""
    reader = FakeReader([])
    writer = FakeWriter()
    with patch(
        "bdl_gomel_performance.infrastructure.twitch.twitch_client.asyncio.open_connection",
        new=AsyncMock(return_value=(reader, writer)),
    ) as open_connection:
        await client.connect()

    open_connection.assert_awaited_once_with("irc.local", 16667)
    assert client.is_connected is True
    assert writer.written == [
        "PASS oauth:tok\r\n",
        "NICK testbot\r\n",
        "USER testbot 0 * :testbot\r\n",
        "JOIN #streamer1\r\n",
    ]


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
