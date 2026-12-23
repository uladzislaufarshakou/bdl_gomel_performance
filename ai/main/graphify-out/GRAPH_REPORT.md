# Graph Report - bdl_gomel_performance  (2026-12-23)

## Corpus Check
- 76 files · ~14,782 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 9 file(s) not represented in the graph (top: (none) 5, .example 1, .ini 1)

## Summary
- 737 nodes · 1264 edges · 58 communities (28 shown, 30 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 79 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `505ae886`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- logging.py
- test_twitch_client.py
- pytest
- ToxicityLevel
- preview_twitch_chat.py
- test_chat_ingestion_service.py
- test_postgres_storage.py
- domain/__init__.py
- PostgresChatMessageRepository
- analysis_provider.py
- TwitchClient
- AnalysisProvider
- AIMasker
- AnalysisResult
- repository.py
- postgres_provider.py
- chat_completion_provider.py
- .create
- environment
- PreviewRepository
- ChatMessageRepository
- ChatCompletionProvider
- ChatIngestionService
- ChatMessage
- twitch/__init__.py
- web
- Rules for AI agents — bdl-gomel-performance
- IClient
- healthcheck
- Implementation Plan — bdl-gomel-performance
- hooks
- ChatCompletionClient
- Skill: caveman — Claude Code token-saving skill
- CLAUDE.md — bdl-gomel-performance
- Project — bdl-gomel-performance
- Skill: rtk (Rust Token Killer)
- worker
- Skill: step-develop
- services
- Usage Case 1 — Twitch Chat Analyzer
- PostgresProvider
- AI Agent Documentation — bdl-gomel-performance
- TwitchSettings
- build
- postgres
- bdl_gomel_performance/__init__.py
- skills/README.md
- bdl-gomel-performance

## God Nodes (most connected - your core abstractions)
1. `ChatMessage` - 42 edges
2. `IClient` - 22 edges
3. `ChatMessageRepository` - 22 edges
4. `TwitchClient` - 19 edges
5. `ILLMProvider` - 17 edges
6. `IBadWordMasker` - 16 edges
7. `LLMSettings` - 15 edges
8. `PostgresChatMessageRepository` - 14 edges
9. `AnalysisResult` - 13 edges
10. `ToxicityLevel` - 13 edges

## Surprising Connections (you probably didn't know these)
- `How to work here` --references--> `IClient`  [INFERRED]
  AGENTS.md → src/bdl_gomel_performance/application/ports/client.py
- `Architecture (Clean Architecture + OOP)` --references--> `IClient`  [INFERRED]
  ai/main/PROJECT.md → src/bdl_gomel_performance/application/ports/client.py
- `Agent rules` --references--> `IClient`  [INFERRED]
  CLAUDE.md → src/bdl_gomel_performance/application/ports/client.py
- `Phase 4 — LLM providers + bad-word masking` --references--> `AnalysisProvider`  [INFERRED]
  docs/PLAN.md → src/bdl_gomel_performance/analysis_provider.py
- `General code rules` --references--> `IClient`  [INFERRED]
  ai/main/RULES.md → src/bdl_gomel_performance/application/ports/client.py

## Import Cycles
- None detected.

## Communities (58 total, 30 thin omitted)

### Community 0 - "logging.py"
Cohesion: 0.05
Nodes (13): configure_logging(), get_logger(), LoggingProvider, isolate_llm_settings(), logger(), _reset_logging(), test_get_logger_returns_bound_logger(), test_injected_logger_emits_json() (+5 more)

### Community 1 - "test_twitch_client.py"
Cohesion: 0.05
Nodes (10): _compile_pattern(), _normalize(), chat(), running_client(), test_guest_ingestion(), test_rejoins_after_interruption(), test_reports_guest_join_refusal(), test_retries_after_join_timeout() (+2 more)

### Community 2 - "pytest"
Cohesion: 0.09
Nodes (13): client(), _completion(), test_invalid_topic_response(), test_invalid_toxicity_response(), test_openai_compatible_uses_one_endpoint(), handle(), test_openai_nemotron_routes_models_and_credentials(), handle() (+5 more)

### Community 4 - "preview_twitch_chat.py"
Cohesion: 0.09
Nodes (7): main(), _preview(), main(), _preview(), PreviewProvider, _print_message(), test_postgres_preview()

### Community 5 - "test_chat_ingestion_service.py"
Cohesion: 0.09
Nodes (9): _run_migrations(), _run_online(), message(), publish(), repository(), test_handle_message_without_publish(), test_ingestion_persists_and_publishes_client_messages(), test_ingestion_publishes_the_stored_version_on_replay() (+1 more)

### Community 6 - "test_postgres_storage.py"
Cohesion: 0.10
Nodes (8): _alembic(), migrated_postgres(), postgres_port(), repositories(), test_alembic_round_trip(), test_maps_chat_without_usable_tags(), test_maps_tagged_chat(), test_skips_lines_without_chat_text()

### Community 7 - "domain/__init__.py"
Cohesion: 0.13
Nodes (3): IBadWordMasker, LLMProviderError, ILLMProvider

### Community 9 - "analysis_provider.py"
Cohesion: 0.16
Nodes (3): LLMSettings, OpenAICompatibleProvider, OpenAINemotronProvider

### Community 11 - "AnalysisProvider"
Cohesion: 0.13
Nodes (4): AnalysisProvider, test_analysis_failure_leaves_message_unchanged(), test_analysis_service(), test_container_selects_hosted_provider()

### Community 12 - "AIMasker"
Cohesion: 0.16
Nodes (5): Phase 4 — LLM providers + bad-word masking, AnalysisService, AIMasker, BadWordMaskerImpl, RegexMasker

### Community 18 - "environment"
Cohesion: 0.29
Nodes (13): environment, ENVIRONMENT, LOG_LEVEL, POSTGRES_DB, POSTGRES_HOST, POSTGRES_PASSWORD, POSTGRES_PORT, POSTGRES_USER (+5 more)

### Community 22 - "ChatIngestionService"
Cohesion: 0.18
Nodes (3): Postgres storage, Twitch chat preview, ChatIngestionService

### Community 25 - "web"
Cohesion: 0.18
Nodes (11): condition, api, API_BASE_URL, STREAMLIT_SERVER_ADDRESS, STREAMLIT_SERVER_HEADLESS, STREAMLIT_SERVER_PORT, web, container_name (+3 more)

### Community 26 - "Rules for AI agents — bdl-gomel-performance"
Cohesion: 0.20
Nodes (9): After each feature branch, Commit messages, General code rules, Git flow, Git hooks, Language & toolchain, Rules for AI agents — bdl-gomel-performance, Testing (+1 more)

### Community 29 - "healthcheck"
Cohesion: 0.27
Nodes (10): interval, retries, test, timeout, healthcheck, container_name, healthcheck, image (+2 more)

### Community 30 - "Implementation Plan — bdl-gomel-performance"
Cohesion: 0.20
Nodes (10): Implementation Plan — bdl-gomel-performance, Phase 0 — Project foundation, Phase 1 — Domain layer (Clean Architecture), Phase 2 — Twitch ingestion, Phase 3 — Storage layer, Phase 5 — Application layer: FastAPI + Streamlit, Phase 6 — Orchestration (Airflow) — contingent, Phase 7 — Testing + coverage (+2 more)

### Community 31 - "hooks"
Cohesion: 0.20
Nodes (9): entry, id, language, name, pass_filenames, repos, hooks, repo (+1 more)

### Community 33 - "Skill: caveman — Claude Code token-saving skill"
Cohesion: 0.22
Nodes (8): Install, Real numbers (from the author's benchmarks), Skill: caveman — Claude Code token-saving skill, Source, Variants (same author), What it is, When NOT to use, When to use

### Community 34 - "CLAUDE.md — bdl-gomel-performance"
Cohesion: 0.22
Nodes (8): Agent rules, CLAUDE.md — bdl-gomel-performance, Code graph, Communication Style (caveman / telegraph), How to develop (step-develop skill), Project, RTK, Stack

### Community 35 - "Project — bdl-gomel-performance"
Cohesion: 0.25
Nodes (7): Architecture (Clean Architecture + OOP), Documentation, Git flow, Project — bdl-gomel-performance, Purpose, Tech stack, What the Twitch analyzer does

### Community 36 - "Skill: rtk (Rust Token Killer)"
Cohesion: 0.25
Nodes (7): Caveats (read before relying on it), How to use, Related, Skill: rtk (Rust Token Killer), What it does (filtering strategies), What it is, When to use

### Community 37 - "worker"
Cohesion: 0.29
Nodes (8): depends_on, postgres, redis, condition, condition, worker, container_name, depends_on

### Community 38 - "Skill: step-develop"
Cohesion: 0.29
Nodes (6): How to run (the step-develop flow), Output expected, Purpose, Related, Skill: step-develop, When to invoke

### Community 39 - "services"
Cohesion: 0.29
Nodes (6): container_name, ports, services, api, volumes, postgres_data

### Community 40 - "Usage Case 1 — Twitch Chat Analyzer"
Cohesion: 0.29
Nodes (6): Functional requirements, Non-functional requirements, Out of scope for this iteration, Project purpose, Requirements — bdl-gomel-performance, Usage Case 1 — Twitch Chat Analyzer

### Community 42 - "AI Agent Documentation — bdl-gomel-performance"
Cohesion: 0.33
Nodes (5): Active phase, AI Agent Documentation — bdl-gomel-performance, Communication style, How to work here, Navigation

### Community 45 - "build"
Cohesion: 0.60
Nodes (5): build, context, dockerfile, build, build

### Community 46 - "postgres"
Cohesion: 0.40
Nodes (5): container_name, image, ports, volumes, postgres

## Knowledge Gaps
- **1 isolated node(s):** `bdl-gomel-performance`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 378 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **30 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ChatMessage` connect `ChatMessage` to `test_twitch_client.py`, `ToxicityLevel`, `preview_twitch_chat.py`, `test_chat_ingestion_service.py`, `domain/__init__.py`, `PostgresChatMessageRepository`, `.run_forever`, `repository.py`, `.create`, `PreviewRepository`, `ChatMessageRepository`, `ChatIngestionService`, `twitch/__init__.py`, `twitch_client.py`, `IClient`, `Implementation Plan — bdl-gomel-performance`?**
  _High betweenness centrality (0.120) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `ChatMessage` (e.g. with `Phase 1 — Domain layer (Clean Architecture)` and `Phase 2 — Twitch ingestion`) actually correct?**
  _`ChatMessage` has 2 INFERRED edges - model-reasoned connections that need verification._
- **What connects `bdl-gomel-performance` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `logging.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05279034690799397 - nodes in this community are weakly interconnected._
- **Why does `IClient` connect `IClient` to `test_twitch_client.py`, `CLAUDE.md — bdl-gomel-performance`, `Project — bdl-gomel-performance`, `preview_twitch_chat.py`, `Skill: step-develop`, `analysis_provider.py`, `AI Agent Documentation — bdl-gomel-performance`, `.run_forever`, `TwitchClient`, `.disconnect`, `ChatIngestionService`, `ChatMessage`, `Rules for AI agents — bdl-gomel-performance`, `twitch_client.py`, `Implementation Plan — bdl-gomel-performance`?**
  _High betweenness centrality (0.103) - this node is a cross-community bridge._
- **Are the 6 inferred relationships involving `IClient` (e.g. with `How to work here` and `Architecture (Clean Architecture + OOP)`) actually correct?**
  _`IClient` has 6 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_twitch_client.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05353535353535353 - nodes in this community are weakly interconnected._