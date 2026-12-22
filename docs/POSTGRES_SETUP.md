# Postgres storage

Start Postgres from the project root and apply the Alembic migrations.

```sh
docker compose up -d --wait postgres
uv run alembic upgrade head
```

Alembic records the applied revision in `alembic_version`. Run `uv run alembic current` to see the revision and `uv run alembic check` to compare the live schema with the SQLAlchemy metadata. After editing the mappings, generate a migration with `uv run alembic revision --autogenerate -m "Describe the schema change"` and review it before applying it.

If you already applied the exact `001_create_chat_storage.sql` from the original Phase 3 draft, run `uv run alembic stamp 8c91c9546a21` once before `uv run alembic upgrade head`. Stamping records the initial revision and preserves the existing tables and rows.

Run the Twitch preview with durable storage.

```sh
uv run python scripts/preview_twitch_chat.py streamer_login --postgres
```

Alembic and the preview use the same connection settings. The host defaults are `127.0.0.1:5432`, database `bdl_gomel`, and the default Compose user and password. If you change the settings in `.env`, pass `--env-file .env` to `uv run` or export the same variables before running the host commands. In Compose, `POSTGRES_PORT` controls the published host port. Containers on the Compose network connect to `postgres:5432`.

`chat_messages` stores message text, optional masking and analysis fields, and channel, author, and timestamp metadata. Replaying a Twitch message ID preserves the first stored row. `analysis_results` stores individual analysis runs linked to their original message. The preview ingests chat, and Phase 4 supplies the analysis results.

Run `uv run pytest tests/test_postgres_storage.py` to verify the Alembic upgrade, downgrade, and repository round trips against a disposable Postgres container. Docker must be running.
