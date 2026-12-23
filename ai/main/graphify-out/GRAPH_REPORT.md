# Graph Report - bdl_gomel_performance  (2026-12-22)

## Corpus Check
- 58 files · ~11,572 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 9 file(s) not represented in the graph (top: (none) 5, .example 1, .ini 1)

## Summary
- 575 nodes · 895 edges · 39 communities (22 shown, 17 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 39 edges (avg confidence: 0.93)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `c1fb283b`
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
- PostgresChatMessageRepository
- ChatMessage
- IClient
- ChatMessageRepository
- pytest
- hooks
- Skill: caveman — Claude Code token-saving skill
- CLAUDE.md — bdl-gomel-performance
- domain/__init__.py
- Skill: rtk (Rust Token Killer)
- Phase 1 — Domain layer (Clean Architecture)
- Usage Case 1 — Twitch Chat Analyzer
- repository.py
- PostgresAnalysisResultRepository
- postgres_provider.py
- ToxicityLevel
- bdl_gomel_performance/__init__.py
- skills/README.md
- bdl-gomel-performance
- Implementation Plan — bdl-gomel-performance
- env.py
- .create
- PostgresProvider
- healthcheck
- worker
- services
- build
- postgres

## God Nodes (most connected - your core abstractions)
1. `ChatMessage` - 38 edges
2. `IClient` - 21 edges
3. `ChatMessageRepository` - 19 edges
4. `TwitchClient` - 18 edges
5. `PostgresChatMessageRepository` - 14 edges
6. `ChatIngestionService` - 12 edges
7. `PostgresAnalysisResultRepository` - 12 edges
8. `environment` - 11 edges
9. `environment` - 11 edges
10. `Phase 1 — Domain layer (Clean Architecture)` - 11 edges

## Surprising Connections (you probably didn't know these)
- `Agent rules` --references--> `IClient`  [INFERRED]
  CLAUDE.md → src/bdl_gomel_performance/application/ports/client.py
- `Functional requirements` --references--> `LLMProvider`  [INFERRED]
  docs/REQUIREMENTS.md → src/bdl_gomel_performance/domain/services/llm_provider.py
- `Twitch chat preview` --references--> `ChatIngestionService`  [INFERRED]
  docs/TWITCH_SETUP.md → src/bdl_gomel_performance/application/services/chat_ingestion_service.py
- `Phase 3 — Storage layer` --references--> `PostgresChatMessageRepository`  [INFERRED]
  docs/PLAN.md → src/bdl_gomel_performance/infrastructure/postgres/repository.py
- `How to work here` --references--> `IClient`  [INFERRED]
  AGENTS.md → src/bdl_gomel_performance/application/ports/client.py

## Import Cycles
- None detected.

## Communities (39 total, 17 thin omitted)

### Community 1 - "ChatMessage"
Cohesion: 0.08
Nodes (4): Postgres storage, Twitch chat preview, TwitchMessageMapper, TwitchSettings

### Community 2 - "logging.py"
Cohesion: 0.08
Nodes (9): configure_logging(), get_logger(), LoggingProvider, logger(), _reset_logging(), test_get_logger_returns_bound_logger(), test_injected_logger_emits_json(), test_log_level_filters_messages() (+1 more)

### Community 3 - "test_postgres_storage.py"
Cohesion: 0.07
Nodes (11): main(), _preview(), PreviewProvider, _print_message(), _alembic(), migrated_postgres(), postgres_port(), repositories() (+3 more)

### Community 4 - "test_twitch_client.py"
Cohesion: 0.08
Nodes (8): chat(), running_client(), test_guest_ingestion(), test_rejoins_after_interruption(), test_reports_guest_join_refusal(), test_retries_after_join_timeout(), twitch(), TwitchIrcServer

### Community 5 - "web"
Cohesion: 0.18
Nodes (11): condition, api, API_BASE_URL, STREAMLIT_SERVER_ADDRESS, STREAMLIT_SERVER_HEADLESS, STREAMLIT_SERVER_PORT, web, container_name (+3 more)

### Community 6 - "TwitchClient"
Cohesion: 0.07
Nodes (17): After each feature branch, Commit messages, General code rules, Git flow, Git hooks, Language & toolchain, Rules for AI agents — bdl-gomel-performance, Testing (+9 more)

### Community 7 - "environment"
Cohesion: 0.29
Nodes (13): environment, ENVIRONMENT, LOG_LEVEL, POSTGRES_DB, POSTGRES_HOST, POSTGRES_PASSWORD, POSTGRES_PORT, POSTGRES_USER (+5 more)

### Community 9 - "ChatMessage"
Cohesion: 0.06
Nodes (10): PreviewRepository, ChatMessage, client(), message(), publish(), repository(), test_handle_message_without_publish(), test_ingestion_persists_and_publishes_client_messages() (+2 more)

### Community 10 - "IClient"
Cohesion: 0.05
Nodes (14): Active phase, AI Agent Documentation — bdl-gomel-performance, Communication style, How to work here, Navigation, Architecture (Clean Architecture + OOP), Documentation, Git flow (+6 more)

### Community 11 - "ChatMessageRepository"
Cohesion: 0.13
Nodes (3): Phase 2 — Twitch ingestion, Phase 3 — Storage layer, ChatMessageRepository

### Community 12 - "pytest"
Cohesion: 0.10
Nodes (6): test_maps_chat_without_usable_tags(), test_maps_tagged_chat(), test_skips_lines_without_chat_text(), test_settings_from_env(), test_settings_reject_invalid_logins(), test_settings_require_a_channel()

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

### Community 19 - "Usage Case 1 — Twitch Chat Analyzer"
Cohesion: 0.29
Nodes (6): Functional requirements, Non-functional requirements, Out of scope for this iteration, Project purpose, Requirements — bdl-gomel-performance, Usage Case 1 — Twitch Chat Analyzer

### Community 30 - "Implementation Plan — bdl-gomel-performance"
Cohesion: 0.25
Nodes (8): Implementation Plan — bdl-gomel-performance, Phase 0 — Project foundation, Phase 4 — LLM providers + bad-word masking, Phase 5 — Application layer: FastAPI + Streamlit, Phase 6 — Orchestration (Airflow) — contingent, Phase 7 — Testing + coverage, Phase 8 — Code graph + agent docs refresh, Phase 9 — People documentation

### Community 34 - "healthcheck"
Cohesion: 0.27
Nodes (10): interval, retries, test, timeout, healthcheck, container_name, healthcheck, image (+2 more)

### Community 35 - "worker"
Cohesion: 0.29
Nodes (8): depends_on, postgres, redis, condition, condition, worker, container_name, depends_on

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
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 291 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **17 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ChatMessage` connect `ChatMessage` to `.create`, `domain/__init__.py`, `ChatMessage`, `test_postgres_storage.py`, `test_twitch_client.py`, `PostgresChatMessageRepository`, `IClient`, `ChatMessageRepository`, `Phase 1 — Domain layer (Clean Architecture)`, `ToxicityLevel`?**
  _High betweenness centrality (0.150) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `ChatMessage` (e.g. with `Phase 1 — Domain layer (Clean Architecture)` and `Phase 2 — Twitch ingestion`) actually correct?**
  _`ChatMessage` has 2 INFERRED edges - model-reasoned connections that need verification._
- **What connects `bdl-gomel-performance` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `ChatMessage` be split into smaller, more focused modules?**
  _Cohesion score 0.07507507507507508 - nodes in this community are weakly interconnected._
- **Why does `IClient` connect `IClient` to `ChatMessage`, `test_twitch_client.py`, `TwitchClient`, `ChatMessage`, `ChatMessageRepository`, `CLAUDE.md — bdl-gomel-performance`?**
  _High betweenness centrality (0.126) - this node is a cross-community bridge._
- **Are the 6 inferred relationships involving `IClient` (e.g. with `How to work here` and `Architecture (Clean Architecture + OOP)`) actually correct?**
  _`IClient` has 6 INFERRED edges - model-reasoned connections that need verification._
- **Should `logging.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07539118065433854 - nodes in this community are weakly interconnected._