"""Async connectivity for the Postgres repositories."""

from sqlalchemy import URL
from sqlalchemy.ext.asyncio import AsyncEngine, create_async_engine

from bdl_gomel_performance.infrastructure.postgres.postgres_settings import (
    PostgresSettings,
)


def create_postgres_engine(settings: PostgresSettings) -> AsyncEngine:
    """Create an asyncpg-backed engine with a shared connection pool.

    Args:
        settings: Connection parameters.

    Returns:
        An engine that the caller must dispose after use.
    """
    url = URL.create(
        "postgresql+asyncpg",
        username=settings.user,
        password=settings.password.get_secret_value(),
        host=settings.host,
        port=settings.port,
        database=settings.db,
    )
    return create_async_engine(url, pool_pre_ping=True, hide_parameters=True)
