# Graph Report - bdl_gomel_performance  (2026-12-23)

## Corpus Check
- 77 files · ~16,223 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 9 file(s) not represented in the graph (top: (none) 5, .example 1, .ini 1)

## Summary
- 782 nodes · 1361 edges · 69 communities (29 shown, 40 thin omitted)
- Extraction: 93% EXTRACTED · 7% INFERRED · 0% AMBIGUOUS · INFERRED: 94 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `0c955e50`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_postgres_storage.py
- test_llm_providers.py
- test_twitch_client.py
- chat_completion_provider.py
- logging.py
- conftest.py
- .create
- PostgresChatMessageRepository
- postgres_provider.py
- TwitchClient
- analysis_provider.py
- domain/__init__.py
- AIMasker
- ChatMessage
- twitch_message_mapper.py
- test_chat_ingestion_service.py
- dataclasses
- ChatMessageRepository
- LLMSettings
- pytest
- environment
- PreviewRepository
- twitch_client.py
- regex_masker.py
- repository.py
- AnalysisResult
- web
- IBadWordMasker
- Rules for AI agents — bdl-gomel-performance
- env.py
- IClient
- healthcheck
- AnalysisProvider
- hooks
- application/__init__.py
- Skill: caveman — Claude Code token-saving skill
- CLAUDE.md — bdl-gomel-performance
- Project — bdl-gomel-performance
- Skill: rtk (Rust Token Killer)
- worker
- Implementation Plan — bdl-gomel-performance
- Skill: step-develop
- services
- Raw ingestion preview
- Usage Case 1 — Twitch Chat Analyzer
- ToxicityLevel
- PostgresProvider
- AI Agent Documentation — bdl-gomel-performance
- analysis_service.py
- build
- postgres
- _TopicData
- bdl_gomel_performance/__init__.py
- skills/README.md
- bdl-gomel-performance

## God Nodes (most connected - your core abstractions)
1. `ChatMessage` - 42 edges
2. `IClient` - 22 edges
3. `ChatMessageRepository` - 22 edges
4. `TwitchClient` - 20 edges
5. `ILLMProvider` - 19 edges
6. `IBadWordMasker` - 18 edges
7. `ChatCompletionProvider` - 15 edges
8. `LLMSettings` - 15 edges
9. `AIMasker` - 14 edges
10. `PostgresChatMessageRepository` - 14 edges

## Surprising Connections (you probably didn't know these)
- `How to work here` --references--> `IClient`  [INFERRED]
  AGENTS.md → src/bdl_gomel_performance/application/ports/client.py
- `Architecture (Clean Architecture + OOP)` --references--> `IClient`  [INFERRED]
  ai/main/PROJECT.md → src/bdl_gomel_performance/application/ports/client.py
- `Agent rules` --references--> `IClient`  [INFERRED]
  CLAUDE.md → src/bdl_gomel_performance/application/ports/client.py
- `General code rules` --references--> `IClient`  [INFERRED]
  ai/main/RULES.md → src/bdl_gomel_performance/application/ports/client.py
- `How to run (the step-develop flow)` --references--> `IClient`  [INFERRED]
  ai/skills/step-develop.md → src/bdl_gomel_performance/application/ports/client.py

## Import Cycles
- None detected.

## Communities (69 total, 40 thin omitted)

### Community 0 - "test_postgres_storage.py"
Cohesion: 0.05
Nodes (13): main(), _preview(), PreviewProvider, _print_message(), _alembic(), migrated_postgres(), postgres_port(), repositories() (+5 more)

### Community 1 - "test_llm_providers.py"
Cohesion: 0.12
Nodes (14): client(), _completion(), test_invalid_topic_response(), test_invalid_toxicity_response(), test_masking_rejects_spans_missing_from_the_message(), test_nemotron_batch_demands_a_separate_valid_result_per_message(), handle(), test_nemotron_masks_exact_spans_without_rewriting() (+6 more)

### Community 2 - "test_twitch_client.py"
Cohesion: 0.09
Nodes (8): chat(), running_client(), test_guest_ingestion(), test_rejoins_after_interruption(), test_reports_guest_join_refusal(), test_retries_after_join_timeout(), twitch(), TwitchIrcServer

### Community 3 - "chat_completion_provider.py"
Cohesion: 0.12
Nodes (4): ChatCompletionClient, ChatCompletionProvider, OpenAICompatibleProvider, OpenAINemotronProvider

### Community 4 - "logging.py"
Cohesion: 0.11
Nodes (7): configure_logging(), get_logger(), LoggingProvider, test_get_logger_returns_bound_logger(), test_injected_logger_emits_json(), test_log_level_filters_messages(), test_logging_provider_accepts_a_mock_override()

### Community 5 - "conftest.py"
Cohesion: 0.09
Nodes (7): isolate_llm_settings(), logger(), _reset_logging(), test_ai_masker_hides_unusable_output(), test_batch_recovers_only_unverified_messages_on_retry(), test_masking_uses_ai_after_local_redaction(), test_regex_masking()

### Community 6 - ".create"
Cohesion: 0.09
Nodes (7): test_analysis_failure_leaves_message_unchanged(), test_analysis_service(), test_container_selects_hosted_provider(), test_analysis_result_storage(), test_chat_message_storage(), test_live_preview_masks_regex_and_ai_messages(), receive()

### Community 8 - "postgres_provider.py"
Cohesion: 0.19
Nodes (3): PostgresAnalysisResultRepository, create_postgres_engine(), PostgresSettings

### Community 16 - "test_chat_ingestion_service.py"
Cohesion: 0.19
Nodes (6): message(), publish(), repository(), test_handle_message_without_publish(), test_ingestion_persists_and_publishes_client_messages(), test_start_and_stop()

### Community 20 - "pytest"
Cohesion: 0.18
Nodes (4): test_settings_load_dotenv_and_require_active_fields(), test_settings_from_env(), test_settings_reject_invalid_logins(), test_settings_require_a_channel()

### Community 21 - "environment"
Cohesion: 0.29
Nodes (13): environment, ENVIRONMENT, LOG_LEVEL, POSTGRES_DB, POSTGRES_HOST, POSTGRES_PASSWORD, POSTGRES_PORT, POSTGRES_USER (+5 more)

### Community 27 - "web"
Cohesion: 0.18
Nodes (11): condition, api, API_BASE_URL, STREAMLIT_SERVER_ADDRESS, STREAMLIT_SERVER_HEADLESS, STREAMLIT_SERVER_PORT, web, container_name (+3 more)

### Community 29 - "Rules for AI agents — bdl-gomel-performance"
Cohesion: 0.20
Nodes (9): After each feature branch, Commit messages, General code rules, Git flow, Git hooks, Language & toolchain, Rules for AI agents — bdl-gomel-performance, Testing (+1 more)

### Community 32 - "healthcheck"
Cohesion: 0.27
Nodes (10): interval, retries, test, timeout, healthcheck, container_name, healthcheck, image (+2 more)

### Community 33 - "AnalysisProvider"
Cohesion: 0.22
Nodes (5): Phase 4 — LLM providers + bad-word masking, main(), _preview(), _preview_twitch(), AnalysisProvider

### Community 34 - "hooks"
Cohesion: 0.20
Nodes (9): entry, id, language, name, pass_filenames, repos, hooks, repo (+1 more)

### Community 36 - "Skill: caveman — Claude Code token-saving skill"
Cohesion: 0.22
Nodes (8): Install, Real numbers (from the author's benchmarks), Skill: caveman — Claude Code token-saving skill, Source, Variants (same author), What it is, When NOT to use, When to use

### Community 37 - "CLAUDE.md — bdl-gomel-performance"
Cohesion: 0.22
Nodes (8): Agent rules, CLAUDE.md — bdl-gomel-performance, Code graph, Communication Style (caveman / telegraph), How to develop (step-develop skill), Project, RTK, Stack

### Community 38 - "Project — bdl-gomel-performance"
Cohesion: 0.25
Nodes (7): Architecture (Clean Architecture + OOP), Documentation, Git flow, Project — bdl-gomel-performance, Purpose, Tech stack, What the Twitch analyzer does

### Community 39 - "Skill: rtk (Rust Token Killer)"
Cohesion: 0.25
Nodes (7): Caveats (read before relying on it), How to use, Related, Skill: rtk (Rust Token Killer), What it does (filtering strategies), What it is, When to use

### Community 40 - "worker"
Cohesion: 0.29
Nodes (8): depends_on, postgres, redis, condition, condition, worker, container_name, depends_on

### Community 41 - "Implementation Plan — bdl-gomel-performance"
Cohesion: 0.25
Nodes (8): Implementation Plan — bdl-gomel-performance, Phase 0 — Project foundation, Phase 2 — Twitch ingestion, Phase 5 — Application layer: FastAPI + Streamlit, Phase 6 — Orchestration (Airflow) — contingent, Phase 7 — Testing + coverage, Phase 8 — Code graph + agent docs refresh, Phase 9 — People documentation

### Community 43 - "Skill: step-develop"
Cohesion: 0.29
Nodes (6): How to run (the step-develop flow), Output expected, Purpose, Related, Skill: step-develop, When to invoke

### Community 44 - "services"
Cohesion: 0.29
Nodes (6): container_name, ports, services, api, volumes, postgres_data

### Community 45 - "Raw ingestion preview"
Cohesion: 0.33
Nodes (4): Postgres storage, Live masked chat, Raw ingestion preview, Twitch chat preview

### Community 46 - "Usage Case 1 — Twitch Chat Analyzer"
Cohesion: 0.29
Nodes (6): Functional requirements, Non-functional requirements, Out of scope for this iteration, Project purpose, Requirements — bdl-gomel-performance, Usage Case 1 — Twitch Chat Analyzer

### Community 49 - "AI Agent Documentation — bdl-gomel-performance"
Cohesion: 0.33
Nodes (5): Active phase, AI Agent Documentation — bdl-gomel-performance, Communication style, How to work here, Navigation

### Community 53 - "build"
Cohesion: 0.60
Nodes (5): build, context, dockerfile, build, build

### Community 54 - "postgres"
Cohesion: 0.40
Nodes (5): container_name, image, ports, volumes, postgres

## Knowledge Gaps
- **1 isolated node(s):** `bdl-gomel-performance`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 400 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **40 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ChatMessage` connect `ChatMessage` to `test_postgres_storage.py`, `test_twitch_client.py`, `.create`, `PostgresChatMessageRepository`, `domain/__init__.py`, `twitch_message_mapper.py`, `test_chat_ingestion_service.py`, `dataclasses`, `ChatMessageRepository`, `PreviewRepository`, `twitch_client.py`, `repository.py`, `IClient`, `application/__init__.py`, `Implementation Plan — bdl-gomel-performance`, `analysis_result.py`, `.run_forever`, `analysis_service.py`, `.analyze`?**
  _High betweenness centrality (0.114) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `ChatMessage` (e.g. with `Phase 1 — Domain layer (Clean Architecture)` and `Phase 2 — Twitch ingestion`) actually correct?**
  _`ChatMessage` has 2 INFERRED edges - model-reasoned connections that need verification._
- **What connects `bdl-gomel-performance` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `test_postgres_storage.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05019607843137255 - nodes in this community are weakly interconnected._
- **Why does `IClient` connect `IClient` to `test_postgres_storage.py`, `test_twitch_client.py`, `application/__init__.py`, `CLAUDE.md — bdl-gomel-performance`, `Project — bdl-gomel-performance`, `Implementation Plan — bdl-gomel-performance`, `TwitchClient`, `Skill: step-develop`, `AI Agent Documentation — bdl-gomel-performance`, `.run_forever`, `twitch_client.py`, `.disconnect`, `Rules for AI agents — bdl-gomel-performance`?**
  _High betweenness centrality (0.095) - this node is a cross-community bridge._
- **Are the 6 inferred relationships involving `IClient` (e.g. with `How to work here` and `Architecture (Clean Architecture + OOP)`) actually correct?**
  _`IClient` has 6 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_llm_providers.py` be split into smaller, more focused modules?**
  _Cohesion score 0.11895161290322581 - nodes in this community are weakly interconnected._