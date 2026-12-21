"""Dishka bindings for Postgres storage."""

from collections.abc import AsyncIterator

from dishka import Provider, Scope, provide
from sqlalchemy.ext.asyncio import AsyncEngine

from bdl_gomel_performance.domain.repositories.chat_message_repository import (
    ChatMessageRepository,
)
from bdl_gomel_performance.infrastructure.postgres.analysis_result_repository import (
    PostgresAnalysisResultRepository,
)
from bdl_gomel_performance.infrastructure.postgres.database import (
    create_postgres_engine,
)
from bdl_gomel_performance.infrastructure.postgres.postgres_settings import (
    PostgresSettings,
)
from bdl_gomel_performance.infrastructure.postgres.repository import (
    PostgresChatMessageRepository,
)


class PostgresProvider(Provider):
    """Share one connection pool across the application's repositories."""

    scope = Scope.APP

    chat_messages = provide(
        PostgresChatMessageRepository, provides=ChatMessageRepository
    )
    analysis_results = provide(PostgresAnalysisResultRepository)

    @provide
    async def engine(self) -> AsyncIterator[AsyncEngine]:
        """Open a shared engine and dispose it when the container closes."""
        engine = create_postgres_engine(PostgresSettings())
        try:
            yield engine
        finally:
            await engine.dispose()
