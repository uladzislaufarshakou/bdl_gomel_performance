# Postgres storage

Start Postgres from the project root and apply the initial migration once per database.

```sh
docker compose up -d --wait postgres
docker compose exec -T postgres sh -c '
    psql -v ON_ERROR_STOP=1 -U "$POSTGRES_USER" -d "$POSTGRES_DB"
' < migrations/001_create_chat_storage.sql
```

The `migrations/` directory contains numbered SQL files. Apply new files in order with the same command, once per database. Record the last migration applied for each database. Each migration runs in a transaction. Add a new file for schema changes and update the SQLAlchemy mappings alongside it.

Run the Twitch preview with durable storage.

```sh
uv run python scripts/preview_twitch_chat.py streamer_login --postgres
```

For a host-side preview, the defaults are `127.0.0.1:5432`, database `bdl_gomel`, and the default Compose user and password. Export `POSTGRES_HOST`, `POSTGRES_PORT`, `POSTGRES_USER`, `POSTGRES_PASSWORD`, and `POSTGRES_DB` as needed to match your database.

`chat_messages` stores message text, optional masking and analysis fields, and channel, author, and timestamp metadata. Replaying a Twitch message ID preserves the first stored row. `analysis_results` stores individual analysis runs linked to their original message. The preview ingests chat, and Phase 4 supplies the analysis results.

Run `uv run pytest tests/test_postgres_storage.py` to apply the initial migration and test the repositories against a disposable Postgres container. Docker must be running.
