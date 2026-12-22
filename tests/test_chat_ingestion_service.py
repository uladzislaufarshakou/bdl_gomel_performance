"""Tests for :mod:`bdl_gomel_performance.application.services.chat_ingestion_service`."""

from collections.abc import Awaitable, Callable
from dataclasses import replace
from datetime import UTC, datetime
from unittest.mock import AsyncMock, MagicMock, Mock

import pytest

from bdl_gomel_performance.application import ChatIngestionService, IClient
from bdl_gomel_performance.domain import ChatMessage, ChatMessageRepository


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
    return MagicMock(spec=IClient, channel="streamer1")


@pytest.fixture
def repository(message: ChatMessage) -> MagicMock:
    repository = MagicMock(spec=ChatMessageRepository)
    repository.add.return_value = message
    return repository


@pytest.fixture
def publish() -> AsyncMock:
    return AsyncMock()


@pytest.mark.asyncio
async def test_ingestion_persists_and_publishes_client_messages(
    client: MagicMock,
    repository: MagicMock,
    publish: AsyncMock,
    message: ChatMessage,
    logger: Mock,
) -> None:
    """The service saves and publishes domain messages from the chat client."""

    async def receive_message(
        on_message: Callable[[ChatMessage], Awaitable[None]],
    ) -> None:
        await on_message(message)

    client.run_forever.side_effect = receive_message
    service = ChatIngestionService(client, repository, publish=publish, logger=logger)
    await service.start()

    repository.add.assert_awaited_once_with(message)
    publish.assert_awaited_once_with("chat:streamer1", message)


async def test_ingestion_publishes_the_stored_version_on_replay(
    client: MagicMock,
    repository: MagicMock,
    publish: AsyncMock,
    message: ChatMessage,
    logger: Mock,
) -> None:
    """Publish the existing row when the repository receives the same ID again."""
    replay = replace(message, content="replayed payload")
    service = ChatIngestionService(client, repository, publish=publish, logger=logger)

    await service._handle_message(replay)

    repository.add.assert_awaited_once_with(replay)
    publish.assert_awaited_once_with("chat:streamer1", message)


@pytest.mark.asyncio
async def test_handle_message_without_publish(
    client: MagicMock,
    repository: MagicMock,
    message: ChatMessage,
    logger: Mock,
) -> None:
    """The service saves the message when publishing is disabled."""
    service = ChatIngestionService(client, repository, logger=logger)
    await service._handle_message(message)

    repository.add.assert_awaited_once_with(message)


@pytest.mark.asyncio
async def test_start_and_stop(
    client: MagicMock,
    repository: MagicMock,
    logger: Mock,
) -> None:
    """Starting runs the client loop and stopping disconnects the client."""
    service = ChatIngestionService(client, repository, logger=logger)

    await service.start()
    client.run_forever.assert_awaited_once_with(service._handle_message)
    logger.info.assert_any_call("ingestion_starting", streamer="streamer1")

    await service.stop()
    client.disconnect.assert_awaited_once()
