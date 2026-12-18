"""Tests for :mod:`bdl_gomel_performance.application.services.chat_ingestion_service`."""

from datetime import UTC, datetime
from unittest.mock import AsyncMock, MagicMock

import pytest

from bdl_gomel_performance.application.ports.twitch_client_port import (
    TwitchClientPort,
)
from bdl_gomel_performance.application.services.chat_ingestion_service import (
    ChatIngestionService,
)
from bdl_gomel_performance.domain.entities.chat_message import ChatMessage
from bdl_gomel_performance.domain.repositories.chat_message_repository import (
    ChatMessageRepository,
)
from bdl_gomel_performance.infrastructure.twitch.twitch_message_mapper import (
    TwitchMessageMapper,
)


@pytest.fixture
def message() -> ChatMessage:
    return ChatMessage.create(
        streamer="streamer1",
        author="viewer1",
        content="hello world",
        sent_at=datetime(2024, 1, 1, 12, 0, 0, tzinfo=UTC),
    )


@pytest.fixture
def client() -> MagicMock:
    return MagicMock(spec=TwitchClientPort)


@pytest.fixture
def repository() -> MagicMock:
    return MagicMock(spec=ChatMessageRepository)


@pytest.fixture
def mapper() -> MagicMock:
    return MagicMock(spec=TwitchMessageMapper)


@pytest.fixture
def publish() -> AsyncMock:
    return AsyncMock()


@pytest.mark.asyncio
async def test_handle_message_maps_persists_and_publishes(
    client: MagicMock,
    repository: MagicMock,
    mapper: MagicMock,
    publish: AsyncMock,
    message: ChatMessage,
) -> None:
    """A PRIVMSG line is mapped, saved, and published to Redis."""
    client.channel = "streamer1"
    mapper.map.return_value = message

    service = ChatIngestionService(client, repository, mapper, publish=publish)
    await service._handle_message(":user!u@u.tmi.twitch.tv PRIVMSG #streamer1 :hello")

    mapper.map.assert_called_once_with(
        ":user!u@u.tmi.twitch.tv PRIVMSG #streamer1 :hello", "streamer1"
    )
    repository.add.assert_awaited_once_with(message)
    publish.assert_awaited_once()

    channel, msg = publish.await_args.args
    assert channel == "chat:streamer1"
    assert msg is message


@pytest.mark.asyncio
async def test_handle_message_ignores_non_privmsg(
    client: MagicMock,
    repository: MagicMock,
    mapper: MagicMock,
    publish: AsyncMock,
) -> None:
    """Non-PRIVMSG lines are neither persisted nor published."""
    client.channel = "streamer1"
    mapper.map.return_value = None

    service = ChatIngestionService(client, repository, mapper, publish=publish)
    await service._handle_message("PING :tmi.twitch.tv")

    repository.add.assert_not_awaited()
    publish.assert_not_awaited()


@pytest.mark.asyncio
async def test_handle_message_without_publish(
    client: MagicMock,
    repository: MagicMock,
    mapper: MagicMock,
    message: ChatMessage,
) -> None:
    """Without a publish callback the message is still mapped and saved."""
    client.channel = "streamer1"
    mapper.map.return_value = message

    service = ChatIngestionService(client, repository, mapper, publish=None)
    await service._handle_message(":user!u@u.tmi.twitch.tv PRIVMSG #streamer1 :hello")

    repository.add.assert_awaited_once_with(message)


@pytest.mark.asyncio
async def test_start_and_stop(
    client: MagicMock,
    repository: MagicMock,
    mapper: MagicMock,
) -> None:
    """start runs the client loop; stop disconnects the client."""
    service = ChatIngestionService(client, repository, mapper)
    client.run_forever = AsyncMock()  # type: ignore[method-assign]

    await service.start()
    client.run_forever.assert_awaited_once_with(service._handle_message)

    await service.stop()
    client.disconnect.assert_awaited_once()
