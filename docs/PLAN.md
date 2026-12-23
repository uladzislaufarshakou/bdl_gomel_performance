# Implementation Plan — bdl-gomel-performance

Trunk = `master`. Work is done on `feature/...`, `fix/...`, or `docs/...` branches and squash-merged into `master` after review, testing, and approval.

## Phase 0 — Project foundation
**Goal:** Make the repo buildable, testable, and lintable; set up the docs skeleton.

Deliverables:
- `pyproject.toml`: project metadata, runtime dependencies (fastapi, pydantic, pydantic-settings, asyncpg, sqlalchemy[asyncio], dishka, streamlit, aiohttp, structlog, pandas, etc.), dev dependencies (ruff, pytest, pytest-asyncio, pytest-cov).
- `.env.example` with settings for the Twitch channel, LLM providers, and Postgres/Redis.
- `docker-compose.yml`: base services — Postgres, Redis, API (FastAPI), worker, web (Streamlit). Airflow service added in Phase 6 if 3.14-compatible.
- Dockerfiles for `api`, `worker`, `web` (Python 3.14).
- Logging setup: `structlog` JSON logging to stdout for all services.
- `/ai/main/PROJECT.md`, `/ai/main/RULES.md`, `/ai/skills/README.md`, root `AGENTS.md`, `CLAUDE.md`.
- Git hooks via **pre-commit** (`.pre-commit-config.yaml`): `ruff-check`, `ruff-format`, `graphify-update`. Activate with `uv run pre-commit install`.

Definition of done: `uv sync`, `uv run pre-commit install`, `ruff check`, `ruff format --check`, and `docker compose config` all succeed.

## Phase 1 — Domain layer (Clean Architecture)
**Goal:** Core domain model with no infrastructure dependencies.

Deliverables (1 class per file, Google docstrings, full type hints):
- `domain/entities/chat_message.py` — `ChatMessage` entity.
- `domain/entities/analysis_result.py` — `AnalysisResult` entity.
- `domain/value_objects/toxicity_level.py` — `ToxicityLevel` value object.
- `domain/value_objects/topic.py` — `Topic` value object.
- `domain/repositories/chat_message_repository.py` — `ChatMessageRepository` abstract interface.
- `domain/services/llm_provider.py` — `ILLMProvider` abstract interface (`analyze_toxicity`, `extract_topics`, `mask_bad_words`).
- `domain/services/bad_word_masker.py` — `IBadWordMasker` abstract interface.

Definition of done: domain package imports without infrastructure; `pytest` collection passes (0 tests yet).

## Phase 2 — Twitch ingestion
**Goal** — Receive live chat from a configured public Twitch channel.

Implemented and validated in [PR #6](https://github.com/uladzislaufarshakou/bdl_gomel_performance/pull/6).

Deliverables:
- `application/ports/client.py` — `IClient` interface for receiving chat messages from a configured channel.
- `infrastructure/twitch/twitch_client.py` — reads public chat as an IRC guest over a secure WebSocket and rejoins after a disconnect.
- `infrastructure/twitch/twitch_settings.py` — requires an explicit channel login. See the [Twitch preview guide](TWITCH_SETUP.md).
- `infrastructure/twitch/twitch_message_mapper.py` — maps IRC chat messages to `ChatMessage` entities.
- `application/services/chat_ingestion_service.py` — saves messages through `ChatMessageRepository` and forwards them to the configured publish callback.
- `logging.py` — supplies a shared app-scoped JSON logger through Dishka.
- `scripts/preview_twitch_chat.py` — wires the ingestion service, in-memory repository, and terminal publisher through Dishka.

The terminal preview received live messages from `#summit1g`. Loopback tests covered guest connection, reconnection, duplicate handling, and delivery to the repository and publisher.

## Phase 3 — Storage layer
**Goal:** Persist messages and analysis results in Postgres.

The Postgres adapter implements the repository interface used by Phase 2. Run the Twitch preview with `--postgres` to persist messages.

Deliverables:
- `infrastructure/postgres/database.py` — async SQLAlchemy engine backed by `asyncpg`.
- `infrastructure/postgres/models.py` — SQLAlchemy Core mappings for `chat_messages` and `analysis_results`.
- `infrastructure/postgres/repository.py` — `PostgresChatMessageRepository` implementing `ChatMessageRepository`.
- `infrastructure/postgres/analysis_result_repository.py` — stores individual runs linked to their original messages.
- `alembic.ini` and `migrations/` — Alembic configuration and initial schema revision. See the [Postgres setup and migration guide](POSTGRES_SETUP.md).

Definition of done: repository round-trip test (insert + query) passes against a test Postgres container.

## Phase 4 — LLM providers + bad-word masking
**Goal:** Pluggable AI analysis and the strongest masking layer (EN/RU/PL/UKR, ASCII-paste safe).

Deliverables:
- `infrastructure/llm/openai_nemotron_provider.py` — `OpenAINemotronProvider` (OpenAI API + Nvidia Nemotron API keys via `pydantic-settings`).
- `infrastructure/llm/openai_compatible_provider.py` — `OpenAICompatibleProvider` (free/open models behind an OpenAI-compatible endpoint).
- `infrastructure/masking/regex_masker.py` — `RegexMasker` with per-language word lists (EN/RU/PL/UKR) catching ASCII pastes such as `boobs`.
- `infrastructure/masking/ai_masker.py` — `AIMasker` fallback via LLM.
- `infrastructure/masking/bad_word_masker.py` — `BadWordMaskerImpl` combining regex + AI fallback.
- `application/services/analysis_service.py` — `AnalysisService` coordinating toxicity + topic extraction.

Set `LLM_PROVIDER=openai_compatible` and configure `OPENAI_COMPATIBLE_BASE_URL` and `OPENAI_COMPATIBLE_MODEL` for a self-hosted model. Set `LLM_PROVIDER=openai_nemotron` and supply both API keys for hosted analysis. OpenAI scores toxicity and masks offensive words. Nemotron extracts topics. The model IDs and timeout are configurable in `.env.example`.

`AnalysisProvider` wires the selected adapter into Dishka. `AnalysisService.analyze` returns the enriched message and an analysis result for the caller to persist. The regex pass checks all four languages on each chat line. The AI pass receives the locally redacted text and hides the message if it cannot return a valid redaction.

Run `uv run scripts/preview_chat_analysis.py --channel streamer_login` for [live masked Twitch chat](TWITCH_SETUP.md). Run without a channel to analyze a sample, or pass a quoted chat message to try your own text. Add `--regex-only` to check local masking without an endpoint or API key.

Definition of done: unit tests with mocked LLM clients; masking unit tests covering EN/RU/PL/UKR and ASCII-paste evasion attempts.

## Phase 5 — Application layer: FastAPI + Streamlit
**Goal:** Live chat webapp with masked, analyzed output.

Deliverables:
- `presentation/fastapi_app/main.py` — FastAPI app with Dishka container setup.
- `presentation/fastapi_app/routers/chat.py` — WebSocket `/ws/chat/{streamer}` for live messages; REST `GET /messages`, `GET /stats`.
- `presentation/fastapi_app/dependencies.py` — Dishka providers.
- `presentation/streamlit_app/app.py` — Streamlit UI: input field to enter any online streamer nickname/stream link, dynamic streamer (re)tracking so the system adapts to a new streamer, live chat feed, toxicity gauge, topics word cloud. Renders only masked text.
- Docker Compose wiring: `api`, `worker`, `web` services; Redis for pub/sub message distribution.

Definition of done: `docker compose up` brings up the stack; Streamlit lets the user enter any streamer nickname/link, the system adapts and tracks that streamer, and shows live (masked) chat, toxicity score, and topics.

## Phase 6 — Orchestration (Airflow) — contingent
**Goal:** Scheduled aggregation/reporting DAGs, only if Airflow works on Python 3.14.

Deliverables (if compatible):
- `airflow/dags/chat_aggregation.py` — daily chat stats aggregation DAG.
- Airflow service in `docker-compose.yml` (own container, compatible Python version if needed).

Decision gate: if Airflow fails on 3.14, skip this phase and revisit later; document the outcome in `/docs/`.

Definition of done: DAG parses and can be triggered manually (if included).

## Phase 7 — Testing + coverage
**Goal:** Verify correctness and maintain coverage.

Deliverables:
- Unit tests for domain, masking, providers (mocks).
- Integration tests for repository + ingestion against test containers.
- `pytest` + `pytest-cov` configured; coverage threshold 80% enforced in CI/test step.
- Test service in Docker Compose for local runs.

Definition of done: `pytest` passes; coverage report >= 80%.

## Phase 8 — Code graph + agent docs refresh
**Goal:** Keep AI agent documentation in sync with the code.

Deliverables:
- Run **graphify** on the implemented code; store the graph under `/ai/main/`.
- Refresh `/ai/main/PROJECT.md` and `/ai/main/RULES.md` if conventions changed.

Definition of done: graph artifact present under `/ai/main/`; `AGENTS.md` still points correctly.

## Phase 9 — People documentation
**Goal:** Human-readable docs for students and presenters (after approval of each phase).

Deliverables (in `/docs/`, per feature branch after review+test+approve):
- Setup guide (clone, `.env`, choose a Twitch channel, `docker compose up`).
- Architecture overview.
- How to run the demo / presentation script.
- Troubleshooting.

Definition of done: docs reviewed and approved.
