"""Run Alembic with the application's Postgres settings and SQLAlchemy metadata."""

import asyncio
from logging.config import fileConfig

from alembic import context
from sqlalchemy.engine import Connection

from bdl_gomel_performance.infrastructure.postgres.database import (
    create_postgres_engine,
)
from bdl_gomel_performance.infrastructure.postgres.models import metadata
from bdl_gomel_performance.infrastructure.postgres.postgres_settings import (
    PostgresSettings,
)

if context.config.config_file_name is not None:
    fileConfig(context.config.config_file_name, disable_existing_loggers=False)


def _run_migrations(connection: Connection) -> None:
    """Run migrations through the synchronous side of the async connection."""
    context.configure(connection=connection, target_metadata=metadata)
    with context.begin_transaction():
        context.run_migrations()


async def _run_online() -> None:
    """Connect to Postgres using the same settings as the repositories."""
    engine = create_postgres_engine(PostgresSettings())
    try:
        async with engine.connect() as connection:
            await connection.run_sync(_run_migrations)
    finally:
        await engine.dispose()


if context.is_offline_mode():
    context.configure(
        dialect_name="postgresql", target_metadata=metadata, literal_binds=True
    )
    with context.begin_transaction():
        context.run_migrations()
else:
    asyncio.run(_run_online())
