# Graph Report - bdl_gomel_performance  (2026-12-22)

## Corpus Check
- 58 files · ~11,471 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 9 file(s) not represented in the graph (top: (none) 5, .example 1, .ini 1)

## Summary
- 572 nodes · 937 edges · 41 communities (23 shown, 18 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 78 edges (avg confidence: 0.93)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `4dc6aa5f`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- domain/__init__.py
- ChatMessage
- logging.py
- test_postgres_storage.py
- test_twitch_client.py
- web
- TwitchClient
- environment
- postgres_provider.py
- ChatMessageRepository
- IClient
- preview_twitch_chat.py
- PostgresChatMessageRepository
- hooks
- Skill: caveman — Claude Code token-saving skill
- CLAUDE.md — bdl-gomel-performance
- PreviewRepository
- Skill: rtk (Rust Token Killer)
- LLMProvider
- Implementation Plan — bdl-gomel-performance
- PostgresAnalysisResultRepository
- .create
- ToxicityLevel
- bdl_gomel_performance/__init__.py
- skills/README.md
- bdl-gomel-performance
- analysis_result_repository.py
- test_chat_ingestion_service.py
- test_postgres_preview
- healthcheck
- worker
- ChatMessage
- services
- build
- postgres

## God Nodes (most connected - your core abstractions)
1. `ChatMessage` - 43 edges
2. `ChatMessageRepository` - 24 edges
3. `IClient` - 23 edges
4. `TwitchClient` - 19 edges
5. `ChatIngestionService` - 17 edges
6. `PostgresChatMessageRepository` - 14 edges
7. `Topic` - 14 edges
8. `TwitchMessageMapper` - 13 edges
9. `TwitchSettings` - 13 edges
10. `PostgresAnalysisResultRepository` - 12 edges

## Surprising Connections (you probably didn't know these)
- `Agent rules` --references--> `IClient`  [INFERRED]
  CLAUDE.md → src/bdl_gomel_performance/application/ports/client.py
- `Phase 1 — Domain layer (Clean Architecture)` --references--> `AnalysisResult`  [INFERRED]
  docs/PLAN.md → src/bdl_gomel_performance/domain/entities/analysis_result.py
- `Phase 1 — Domain layer (Clean Architecture)` --references--> `BadWordMasker`  [INFERRED]
  docs/PLAN.md → src/bdl_gomel_performance/domain/services/bad_word_masker.py
- `Phase 1 — Domain layer (Clean Architecture)` --references--> `LLMProvider`  [INFERRED]
  docs/PLAN.md → src/bdl_gomel_performance/domain/services/llm_provider.py
- `Functional requirements` --references--> `LLMProvider`  [INFERRED]
  docs/REQUIREMENTS.md → src/bdl_gomel_performance/domain/services/llm_provider.py

## Import Cycles
- None detected.

## Communities (41 total, 18 thin omitted)

### Community 1 - "ChatMessage"
Cohesion: 0.06
Nodes (8): TwitchMessageMapper, TwitchSettings, test_maps_chat_without_usable_tags(), test_maps_tagged_chat(), test_skips_lines_without_chat_text(), test_settings_from_env(), test_settings_reject_invalid_logins(), test_settings_require_a_channel()

### Community 2 - "logging.py"
Cohesion: 0.08
Nodes (9): configure_logging(), get_logger(), LoggingProvider, logger(), _reset_logging(), test_get_logger_returns_bound_logger(), test_injected_logger_emits_json(), test_log_level_filters_messages() (+1 more)

### Community 3 - "test_postgres_storage.py"
Cohesion: 0.15
Nodes (5): _alembic(), migrated_postgres(), postgres_port(), repositories(), test_alembic_round_trip()

### Community 4 - "test_twitch_client.py"
Cohesion: 0.08
Nodes (8): chat(), running_client(), test_guest_ingestion(), test_rejoins_after_interruption(), test_reports_guest_join_refusal(), test_retries_after_join_timeout(), twitch(), TwitchIrcServer

### Community 5 - "web"
Cohesion: 0.18
Nodes (11): condition, api, API_BASE_URL, STREAMLIT_SERVER_ADDRESS, STREAMLIT_SERVER_HEADLESS, STREAMLIT_SERVER_PORT, web, container_name (+3 more)

### Community 6 - "TwitchClient"
Cohesion: 0.08
Nodes (13): After each feature branch, Commit messages, General code rules, Git flow, Git hooks, Language & toolchain, Rules for AI agents — bdl-gomel-performance, Testing (+5 more)

### Community 7 - "environment"
Cohesion: 0.29
Nodes (13): environment, ENVIRONMENT, LOG_LEVEL, POSTGRES_DB, POSTGRES_HOST, POSTGRES_PASSWORD, POSTGRES_PORT, POSTGRES_USER (+5 more)

### Community 8 - "postgres_provider.py"
Cohesion: 0.16
Nodes (3): create_postgres_engine(), PostgresProvider, PostgresSettings

### Community 10 - "IClient"
Cohesion: 0.06
Nodes (19): Active phase, AI Agent Documentation — bdl-gomel-performance, Communication style, How to work here, Navigation, Architecture (Clean Architecture + OOP), Documentation, Git flow (+11 more)

### Community 11 - "preview_twitch_chat.py"
Cohesion: 0.15
Nodes (4): main(), _preview(), PreviewProvider, _print_message()

### Community 13 - "hooks"
Cohesion: 0.20
Nodes (9): entry, id, language, name, pass_filenames, repos, hooks, repo (+1 more)

### Community 14 - "Skill: caveman — Claude Code token-saving skill"
Cohesion: 0.22
Nodes (8): Install, Real numbers (from the author's benchmarks), Skill: caveman — Claude Code token-saving skill, Source, Variants (same author), What it is, When NOT to use, When to use

### Community 15 - "CLAUDE.md — bdl-gomel-performance"
Cohesion: 0.22
Nodes (8): Agent rules, CLAUDE.md — bdl-gomel-performance, Code graph, Communication Style (caveman / telegraph), How to develop (step-develop skill), Project, RTK, Stack

### Community 17 - "Skill: rtk (Rust Token Killer)"
Cohesion: 0.25
Nodes (7): Caveats (read before relying on it), How to use, Related, Skill: rtk (Rust Token Killer), What it does (filtering strategies), What it is, When to use

### Community 18 - "LLMProvider"
Cohesion: 0.09
Nodes (8): Functional requirements, Non-functional requirements, Out of scope for this iteration, Project purpose, Requirements — bdl-gomel-performance, Usage Case 1 — Twitch Chat Analyzer, BadWordMasker, LLMProvider

### Community 19 - "Implementation Plan — bdl-gomel-performance"
Cohesion: 0.22
Nodes (9): Implementation Plan — bdl-gomel-performance, Phase 0 — Project foundation, Phase 2 — Twitch ingestion, Phase 4 — LLM providers + bad-word masking, Phase 5 — Application layer: FastAPI + Streamlit, Phase 6 — Orchestration (Airflow) — contingent, Phase 7 — Testing + coverage, Phase 8 — Code graph + agent docs refresh (+1 more)

### Community 31 - "test_chat_ingestion_service.py"
Cohesion: 0.08
Nodes (8): _run_migrations(), _run_online(), client(), message(), publish(), repository(), test_ingestion_persists_and_publishes_client_messages(), test_start_and_stop()

### Community 34 - "healthcheck"
Cohesion: 0.27
Nodes (10): interval, retries, test, timeout, healthcheck, container_name, healthcheck, image (+2 more)

### Community 35 - "worker"
Cohesion: 0.29
Nodes (8): depends_on, postgres, redis, condition, condition, worker, container_name, depends_on

### Community 36 - "ChatMessage"
Cohesion: 0.14
Nodes (3): ChatIngestionService, ChatMessage, test_handle_message_without_publish()

### Community 37 - "services"
Cohesion: 0.29
Nodes (6): container_name, ports, services, api, volumes, postgres_data

### Community 41 - "build"
Cohesion: 0.60
Nodes (5): build, context, dockerfile, build, build

### Community 42 - "postgres"
Cohesion: 0.40
Nodes (5): container_name, image, ports, volumes, postgres

## Knowledge Gaps
- **1 isolated node(s):** `bdl-gomel-performance`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 290 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **18 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ChatMessage` connect `ChatMessage` to `chat_ingestion_service.py`, `domain/__init__.py`, `ChatMessage`, `test_twitch_client.py`, `ChatMessageRepository`, `IClient`, `preview_twitch_chat.py`, `PostgresChatMessageRepository`, `PreviewRepository`, `Implementation Plan — bdl-gomel-performance`, `._read_history`, `.create`, `test_chat_ingestion_service.py`?**
  _High betweenness centrality (0.197) - this node is a cross-community bridge._
- **Are the 12 inferred relationships involving `ChatMessage` (e.g. with `Phase 1 — Domain layer (Clean Architecture)` and `Phase 2 — Twitch ingestion`) actually correct?**
  _`ChatMessage` has 12 INFERRED edges - model-reasoned connections that need verification._
- **What connects `bdl-gomel-performance` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `domain/__init__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.14 - nodes in this community are weakly interconnected._
- **Why does `IClient` connect `IClient` to `chat_ingestion_service.py`, `ChatMessage`, `test_twitch_client.py`, `ChatMessage`, `TwitchClient`, `CLAUDE.md — bdl-gomel-performance`, `Implementation Plan — bdl-gomel-performance`, `test_chat_ingestion_service.py`?**
  _High betweenness centrality (0.135) - this node is a cross-community bridge._
- **Are the 7 inferred relationships involving `ChatMessageRepository` (e.g. with `Phase 1 — Domain layer (Clean Architecture)` and `Phase 2 — Twitch ingestion`) actually correct?**
  _`ChatMessageRepository` has 7 INFERRED edges - model-reasoned connections that need verification._
- **Should `ChatMessage` be split into smaller, more focused modules?**
  _Cohesion score 0.05878084179970972 - nodes in this community are weakly interconnected._