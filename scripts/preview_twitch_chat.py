"""Preview live Twitch chat through the ingestion service."""

import argparse
import asyncio
from collections import deque
from datetime import datetime
from uuid import UUID

from dishka import Provider, Scope, make_async_container, provide
from sqlalchemy.exc import SQLAlchemyError
from structlog.typing import FilteringBoundLogger

from bdl_gomel_performance.application.ports import IClient
from bdl_gomel_performance.application.services.chat_ingestion_service import (
    ChatIngestionService,
)
from bdl_gomel_performance.domain.entities.chat_message import ChatMessage
from bdl_gomel_performance.domain.repositories.chat_message_repository import (
    ChatMessageRepository,
)
from bdl_gomel_performance.infrastructure.postgres.postgres_provider import (
    PostgresProvider,
)
from bdl_gomel_performance.infrastructure.twitch import TwitchClient, TwitchSettings
from bdl_gomel_performance.logging import LoggingProvider, configure_logging


class PreviewRepository(ChatMessageRepository):
    """Keep up to 100 recent chat messages in memory for the terminal preview."""

    def __init__(self) -> None:
        self._messages: deque[ChatMessage] = deque(maxlen=100)

    async def add(self, message: ChatMessage) -> ChatMessage:
        """Store the message in the preview's buffer."""
        self._messages.append(message)
        return message

    async def get_by_id(self, message_id: UUID) -> ChatMessage | None:
        """Find a buffered message by ID."""
        return next(
            (message for message in self._messages if message.message_id == message_id),
            None,
        )

    async def get_by_streamer(
        self, streamer: str, limit: int = 100
    ) -> list[ChatMessage]:
        """Return buffered messages for the channel in descending send order."""
        messages = (
            message for message in self._messages if message.streamer == streamer
        )
        return sorted(messages, key=lambda message: message.sent_at, reverse=True)[
            :limit
        ]

    async def get_recent(
        self, streamer: str, since: datetime, limit: int = 100
    ) -> list[ChatMessage]:
        """Return buffered channel messages sent after the given time."""
        messages = await self.get_by_streamer(streamer, limit)
        return [message for message in messages if message.sent_at > since]


async def _print_message(channel: str, message: ChatMessage) -> None:
    """Print a published message with terminal control characters escaped."""
    print(
        f"[{message.sent_at:%H:%M:%S}] {channel} {message.author}: {message.content!r}",
        flush=True,
    )


class PreviewProvider(Provider):
    """Provide the service and its adapters for a terminal preview."""

    scope = Scope.APP

    @provide
    def client(self, settings: TwitchSettings, logger: FilteringBoundLogger) -> IClient:
        """Create the guest Twitch client for the selected channel."""
        return TwitchClient(settings, logger=logger)

    @provide
    def ingestion_service(
        self,
        client: IClient,
        repository: ChatMessageRepository,
        logger: FilteringBoundLogger,
    ) -> ChatIngestionService:
        """Wire the service to the preview's terminal publisher."""
        return ChatIngestionService(
            client, repository, publish=_print_message, logger=logger
        )


async def _preview(settings: TwitchSettings, *, persist: bool = False) -> None:
    """Resolve and run the preview within its application container."""
    preview_provider = PreviewProvider()
    providers = [LoggingProvider(), preview_provider]
    if persist:
        providers.append(PostgresProvider())
    else:
        preview_provider.provide(PreviewRepository, provides=ChatMessageRepository)
    container = make_async_container(*providers, context={TwitchSettings: settings})
    try:
        service = await container.get(ChatIngestionService)
        await service.start()
    finally:
        await container.close()


def main() -> None:
    """Run the preview for a channel login supplied at the command line."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("channel", help="Twitch channel login")
    parser.add_argument(
        "--postgres", action="store_true", help="persist chat in Postgres"
    )
    args = parser.parse_args()
    configure_logging()
    try:
        asyncio.run(
            _preview(TwitchSettings(channel=args.channel), persist=args.postgres)
        )
    except KeyboardInterrupt:
        pass
    except (ValueError, RuntimeError, OSError, SQLAlchemyError) as exc:
        parser.exit(status=1, message=f"{exc}\n")


if __name__ == "__main__":
    main()
