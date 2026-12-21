"""Verify the chat storage migration and repositories against real Postgres."""

import asyncio
import subprocess
import sys
from collections.abc import AsyncIterator, Awaitable, Callable, Iterator
from dataclasses import replace
from datetime import UTC, datetime, timedelta, timezone
from pathlib import Path
from time import monotonic, sleep
from uuid import uuid4

import pytest
from dishka import make_async_container
from sqlalchemy.exc import IntegrityError

from bdl_gomel_performance.domain.entities.analysis_result import AnalysisResult
from bdl_gomel_performance.domain.entities.chat_message import ChatMessage
from bdl_gomel_performance.domain.repositories.chat_message_repository import (
    ChatMessageRepository,
)
from bdl_gomel_performance.domain.value_objects.topic import Topic
from bdl_gomel_performance.domain.value_objects.toxicity_level import ToxicityLevel
from bdl_gomel_performance.infrastructure.postgres.analysis_result_repository import (
    PostgresAnalysisResultRepository,
)
from bdl_gomel_performance.infrastructure.postgres.postgres_provider import (
    PostgresProvider,
)
from bdl_gomel_performance.infrastructure.twitch import TwitchClient, TwitchSettings
from scripts import preview_twitch_chat


@pytest.fixture(scope="module")
def postgres_port() -> Iterator[str]:
    """Start a disposable database on a private host port."""
    try:
        subprocess.run(["docker", "info"], capture_output=True, check=True, timeout=15)
    except FileNotFoundError, subprocess.CalledProcessError:
        pytest.skip("Docker is required for the Postgres round-trip tests")

    container_id = subprocess.check_output(
        [
            "docker",
            "run",
            "--rm",
            "--detach",
            "--publish",
            "127.0.0.1::5432",
            "--env",
            "POSTGRES_PASSWORD=storage:test@local",
            "--env",
            "POSTGRES_DB=bdl_storage_test",
            "postgres:17-alpine",
        ],
        text=True,
        timeout=120,
    ).strip()
    try:
        deadline = monotonic() + 30
        while monotonic() < deadline:
            ready = subprocess.run(
                [
                    "docker",
                    "exec",
                    container_id,
                    "pg_isready",
                    "-h",
                    "127.0.0.1",
                    "-U",
                    "postgres",
                    "-d",
                    "bdl_storage_test",
                ],
                capture_output=True,
                check=False,
                timeout=5,
            )
            if ready.returncode == 0:
                break
            sleep(0.25)
        else:
            pytest.fail("The Postgres test container did not become ready")

        address = subprocess.check_output(
            ["docker", "port", container_id, "5432/tcp"], text=True, timeout=5
        )
        yield address.strip().rsplit(":", maxsplit=1)[-1]
    finally:
        subprocess.run(
            ["docker", "rm", "--force", container_id], check=True, timeout=15
        )


def _alembic(*args: str) -> None:
    """Run the same Alembic CLI used to manage the development database."""
    subprocess.run(
        [sys.executable, "-m", "alembic", *args],
        cwd=Path(__file__).resolve().parents[1],
        check=True,
        timeout=15,
    )


@pytest.fixture(scope="module")
def migrated_postgres(postgres_port: str) -> Iterator[None]:
    """Point Alembic and the repositories at the disposable database."""
    with pytest.MonkeyPatch.context() as monkeypatch:
        monkeypatch.setenv("POSTGRES_HOST", "127.0.0.1")
        monkeypatch.setenv("POSTGRES_PORT", postgres_port)
        monkeypatch.setenv("POSTGRES_DB", "bdl_storage_test")
        monkeypatch.setenv("POSTGRES_USER", "postgres")
        monkeypatch.setenv("POSTGRES_PASSWORD", "storage:test@local")
        _alembic("upgrade", "head")
        yield


@pytest.fixture
async def repositories(
    migrated_postgres: None,
) -> AsyncIterator[tuple[ChatMessageRepository, PostgresAnalysisResultRepository]]:
    """Resolve both repositories from the application's Postgres provider."""
    container = make_async_container(PostgresProvider())
    try:
        yield (
            await container.get(ChatMessageRepository),
            await container.get(PostgresAnalysisResultRepository),
        )
    finally:
        await container.close()


def test_alembic_round_trip(migrated_postgres: None) -> None:
    """Recreate the schema and compare it with the application's metadata."""
    _alembic("check")
    _alembic("downgrade", "base")
    _alembic("upgrade", "head")
    _alembic("check")


async def test_chat_message_storage(
    repositories: tuple[ChatMessageRepository, PostgresAnalysisResultRepository],
) -> None:
    """Preserve message fields, replay safely, and query ordered history."""
    messages, _ = repositories
    boundary = datetime(2026, 12, 21, 12, tzinfo=UTC)
    older = ChatMessage.create("history", "viewer", "first", sent_at=boundary)
    newer = replace(
        older,
        message_id=uuid4(),
        sent_at=(boundary + timedelta(seconds=1)).astimezone(
            timezone(timedelta(hours=3))
        ),
        author="other_viewer",
        content="hello 👋",
        masked_content="***** 👋",
        toxicity_score=0.3,
        topics=(Topic("games", 0.8), Topic("music", 0.1)),
    )
    other = replace(newer, message_id=uuid4(), streamer="different")
    assert await messages.add(newer) == newer
    assert await messages.add(older) == older
    assert await messages.add(other) == other
    replay = replace(newer, received_at=newer.received_at + timedelta(seconds=3))
    assert await messages.add(replay) == newer

    assert await messages.get_by_id(newer.message_id) == newer
    assert await messages.get_by_id(uuid4()) is None
    assert await messages.get_by_streamer("history") == [newer, older]
    assert await messages.get_by_streamer("history", limit=1) == [newer]
    assert await messages.get_by_streamer("history", limit=0) == []
    assert await messages.get_recent("history", boundary) == [newer]
    assert await messages.get_recent("history", newer.sent_at) == []
    assert await messages.get_recent("different", boundary) == [other]

    concurrent = replace(newer, message_id=uuid4(), streamer="concurrent")
    retry = replace(concurrent, received_at=replay.received_at)
    first, second = await asyncio.gather(messages.add(concurrent), messages.add(retry))
    assert first == second
    assert await messages.get_by_streamer("concurrent") == [first]


async def test_analysis_result_storage(
    repositories: tuple[ChatMessageRepository, PostgresAnalysisResultRepository],
) -> None:
    """Preserve scores and topics and require the original chat message."""
    messages, analyses = repositories
    message = ChatMessage.create("analysis", "viewer", "example")
    result = AnalysisResult.create(
        message.message_id,
        ToxicityLevel.LOW,
        0.36,
        (Topic("games", 0.8),),
        provider="test-provider",
    )
    assert await analyses.get_by_id(result.result_id) is None
    with pytest.raises(IntegrityError):
        await analyses.add(result)

    await messages.add(message)
    assert await analyses.add(result) == result
    assert await analyses.get_by_id(result.result_id) == result
    assert await analyses.add(replace(result, provider="replay")) == result


async def test_postgres_preview(
    migrated_postgres: None, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Read back chat persisted by the preview after its container closes."""
    message = ChatMessage.create("preview", "viewer", "preview line")

    async def receive(
        _client: TwitchClient,
        on_message: Callable[[ChatMessage], Awaitable[None]],
    ) -> None:
        await on_message(message)

    monkeypatch.setattr(TwitchClient, "run_forever", receive)
    await preview_twitch_chat._preview(TwitchSettings(channel="preview"), persist=True)

    container = make_async_container(PostgresProvider())
    try:
        repository = await container.get(ChatMessageRepository)
        assert await repository.get_by_id(message.message_id) == message
    finally:
        await container.close()
