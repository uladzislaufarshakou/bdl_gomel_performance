# Graph Report - bdl_gomel_performance  (2026-12-22)

## Corpus Check
- 58 files · ~11,489 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 9 file(s) not represented in the graph (top: (none) 5, .example 1, .ini 1)

## Summary
- 573 nodes · 937 edges · 40 communities (23 shown, 17 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 78 edges (avg confidence: 0.93)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `52762a50`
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
- TwitchSettings
- PostgresChatMessageRepository
- hooks
- Skill: caveman — Claude Code token-saving skill
- CLAUDE.md — bdl-gomel-performance
- Project — bdl-gomel-performance
- Skill: rtk (Rust Token Killer)
- Usage Case 1 — Twitch Chat Analyzer
- test_chat_ingestion_service.py
- AI Agent Documentation — bdl-gomel-performance
- PostgresAnalysisResultRepository
- .start
- test_start_and_stop
- bdl_gomel_performance/__init__.py
- skills/README.md
- bdl-gomel-performance
- analysis_result_repository.py
- env.py
- PostgresProvider
- healthcheck
- worker
- ChatIngestionService
- services
- build
- postgres
- Twitch chat preview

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
- `Functional requirements` --references--> `LLMProvider`  [INFERRED]
  docs/REQUIREMENTS.md → src/bdl_gomel_performance/domain/services/llm_provider.py
- `How to work here` --references--> `IClient`  [INFERRED]
  AGENTS.md → src/bdl_gomel_performance/application/ports/client.py
- `Architecture (Clean Architecture + OOP)` --references--> `IClient`  [INFERRED]
  ai/main/PROJECT.md → src/bdl_gomel_performance/application/ports/client.py
- `Agent rules` --references--> `IClient`  [INFERRED]
  CLAUDE.md → src/bdl_gomel_performance/application/ports/client.py
- `Phase 3 — Storage layer` --references--> `PostgresChatMessageRepository`  [INFERRED]
  docs/PLAN.md → src/bdl_gomel_performance/infrastructure/postgres/repository.py

## Import Cycles
- None detected.

## Communities (40 total, 17 thin omitted)

### Community 0 - "domain/__init__.py"
Cohesion: 0.07
Nodes (6): Phase 1 — Domain layer (Clean Architecture), AnalysisResult, BadWordMasker, LLMProvider, Topic, ToxicityLevel

### Community 1 - "ChatMessage"
Cohesion: 0.05
Nodes (6): PreviewRepository, ChatMessage, TwitchMessageMapper, test_maps_chat_without_usable_tags(), test_maps_tagged_chat(), test_skips_lines_without_chat_text()

### Community 2 - "logging.py"
Cohesion: 0.08
Nodes (9): configure_logging(), get_logger(), LoggingProvider, logger(), _reset_logging(), test_get_logger_returns_bound_logger(), test_injected_logger_emits_json(), test_log_level_filters_messages() (+1 more)

### Community 3 - "test_postgres_storage.py"
Cohesion: 0.06
Nodes (11): main(), _preview(), PreviewProvider, _print_message(), test_handle_message_without_publish(), _alembic(), migrated_postgres(), postgres_port() (+3 more)

### Community 4 - "test_twitch_client.py"
Cohesion: 0.09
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

### Community 9 - "ChatMessageRepository"
Cohesion: 0.08
Nodes (13): Implementation Plan — bdl-gomel-performance, Phase 0 — Project foundation, Phase 2 — Twitch ingestion, Phase 3 — Storage layer, Phase 4 — LLM providers + bad-word masking, Phase 5 — Application layer: FastAPI + Streamlit, Phase 6 — Orchestration (Airflow) — contingent, Phase 7 — Testing + coverage (+5 more)

### Community 11 - "TwitchSettings"
Cohesion: 0.12
Nodes (4): TwitchSettings, test_settings_from_env(), test_settings_reject_invalid_logins(), test_settings_require_a_channel()

### Community 13 - "hooks"
Cohesion: 0.20
Nodes (9): entry, id, language, name, pass_filenames, repos, hooks, repo (+1 more)

### Community 14 - "Skill: caveman — Claude Code token-saving skill"
Cohesion: 0.22
Nodes (8): Install, Real numbers (from the author's benchmarks), Skill: caveman — Claude Code token-saving skill, Source, Variants (same author), What it is, When NOT to use, When to use

### Community 15 - "CLAUDE.md — bdl-gomel-performance"
Cohesion: 0.22
Nodes (8): Agent rules, CLAUDE.md — bdl-gomel-performance, Code graph, Communication Style (caveman / telegraph), How to develop (step-develop skill), Project, RTK, Stack

### Community 16 - "Project — bdl-gomel-performance"
Cohesion: 0.25
Nodes (7): Architecture (Clean Architecture + OOP), Documentation, Git flow, Project — bdl-gomel-performance, Purpose, Tech stack, What the Twitch analyzer does

### Community 17 - "Skill: rtk (Rust Token Killer)"
Cohesion: 0.25
Nodes (7): Caveats (read before relying on it), How to use, Related, Skill: rtk (Rust Token Killer), What it does (filtering strategies), What it is, When to use

### Community 18 - "Usage Case 1 — Twitch Chat Analyzer"
Cohesion: 0.29
Nodes (6): Functional requirements, Non-functional requirements, Out of scope for this iteration, Project purpose, Requirements — bdl-gomel-performance, Usage Case 1 — Twitch Chat Analyzer

### Community 19 - "test_chat_ingestion_service.py"
Cohesion: 0.43
Nodes (4): client(), message(), publish(), repository()

### Community 20 - "AI Agent Documentation — bdl-gomel-performance"
Cohesion: 0.33
Nodes (5): Active phase, AI Agent Documentation — bdl-gomel-performance, Communication style, How to work here, Navigation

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

- **Why does `ChatMessage` connect `ChatMessage` to `domain/__init__.py`, `test_postgres_storage.py`, `ChatIngestionService`, `test_twitch_client.py`, `ChatMessageRepository`, `IClient`, `PostgresChatMessageRepository`, `test_chat_ingestion_service.py`, `.start`?**
  _High betweenness centrality (0.197) - this node is a cross-community bridge._
- **Are the 12 inferred relationships involving `ChatMessage` (e.g. with `Phase 1 — Domain layer (Clean Architecture)` and `Phase 2 — Twitch ingestion`) actually correct?**
  _`ChatMessage` has 12 INFERRED edges - model-reasoned connections that need verification._
- **What connects `bdl-gomel-performance` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `domain/__init__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.06901960784313725 - nodes in this community are weakly interconnected._
- **Why does `IClient` connect `IClient` to `ChatMessage`, `test_postgres_storage.py`, `ChatIngestionService`, `test_twitch_client.py`, `TwitchClient`, `ChatMessageRepository`, `CLAUDE.md — bdl-gomel-performance`, `Project — bdl-gomel-performance`, `AI Agent Documentation — bdl-gomel-performance`, `.start`, `test_start_and_stop`?**
  _High betweenness centrality (0.135) - this node is a cross-community bridge._
- **Are the 7 inferred relationships involving `ChatMessageRepository` (e.g. with `Phase 1 — Domain layer (Clean Architecture)` and `Phase 2 — Twitch ingestion`) actually correct?**
  _`ChatMessageRepository` has 7 INFERRED edges - model-reasoned connections that need verification._
- **Should `ChatMessage` be split into smaller, more focused modules?**
  _Cohesion score 0.05084745762711865 - nodes in this community are weakly interconnected._