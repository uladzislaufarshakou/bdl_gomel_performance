# Graph Report - bdl_gomel_performance  (2026-12-23)

## Corpus Check
- 77 files · ~16,602 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 9 file(s) not represented in the graph (top: (none) 5, .example 1, .ini 1)

## Summary
- 795 nodes · 1373 edges · 54 communities (30 shown, 24 thin omitted)
- Extraction: 93% EXTRACTED · 7% INFERRED · 0% AMBIGUOUS · INFERRED: 96 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `ae76a1a9`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- TwitchClient
- logging.py
- test_postgres_storage.py
- test_llm_providers.py
- preview_twitch_chat.py
- ChatCompletionClient
- domain/__init__.py
- AnalysisResult
- regex_masker.py
- test_twitch_client.py
- pytest
- ILLMProvider
- AnalysisProvider
- postgres_provider.py
- PostgresChatMessageRepository
- ChatCompletionProvider
- repository.py
- twitch_client.py
- ChatMessage
- IClient
- environment
- ChatIngestionService
- ChatMessageRepository
- PostgresAnalysisResultRepository
- test_chat_ingestion_service.py
- web
- .analyze
- healthcheck
- hooks
- Skill: caveman — Claude Code token-saving skill
- CLAUDE.md — bdl-gomel-performance
- env.py
- Project — bdl-gomel-performance
- Skill: rtk (Rust Token Killer)
- worker
- Implementation Plan — bdl-gomel-performance
- services
- Usage Case 1 — Twitch Chat Analyzer
- AI Agent Documentation — bdl-gomel-performance
- build
- postgres
- _TopicData
- PLAN.md
- bdl_gomel_performance/__init__.py
- test_ingestion_persists_and_publishes_client_messages
- skills/README.md
- bdl-gomel-performance

## God Nodes (most connected - your core abstractions)
1. `ChatMessage` - 42 edges
2. `IClient` - 22 edges
3. `ChatMessageRepository` - 22 edges
4. `TwitchClient` - 20 edges
5. `ILLMProvider` - 19 edges
6. `IBadWordMasker` - 18 edges
7. `ChatCompletionClient` - 17 edges
8. `ChatCompletionProvider` - 15 edges
9. `LLMSettings` - 15 edges
10. `AIMasker` - 14 edges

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

## Communities (54 total, 24 thin omitted)

### Community 0 - "TwitchClient"
Cohesion: 0.05
Nodes (18): After each feature branch, Commit messages, General code rules, Git flow, Git hooks, Language & toolchain, Rules for AI agents — bdl-gomel-performance, Testing (+10 more)

### Community 1 - "logging.py"
Cohesion: 0.05
Nodes (12): _preview_twitch(), _stream(), configure_logging(), get_logger(), LoggingProvider, isolate_llm_settings(), logger(), _reset_logging() (+4 more)

### Community 2 - "test_postgres_storage.py"
Cohesion: 0.05
Nodes (13): _alembic(), migrated_postgres(), postgres_port(), repositories(), test_alembic_round_trip(), test_analysis_result_storage(), test_chat_message_storage(), test_postgres_preview() (+5 more)

### Community 3 - "test_llm_providers.py"
Cohesion: 0.09
Nodes (16): client(), _completion(), test_batch_requests_wait_after_rate_limit(), test_invalid_topic_response(), test_invalid_toxicity_response(), test_masking_rejects_spans_missing_from_the_message(), test_nemotron_batch_demands_a_separate_valid_result_per_message(), handle() (+8 more)

### Community 4 - "preview_twitch_chat.py"
Cohesion: 0.08
Nodes (5): main(), _preview(), PreviewProvider, PreviewRepository, _print_message()

### Community 5 - "ChatCompletionClient"
Cohesion: 0.11
Nodes (4): ChatCompletionClient, LLMSettings, OpenAICompatibleProvider, OpenAINemotronProvider

### Community 6 - "domain/__init__.py"
Cohesion: 0.13
Nodes (3): AIMasker, BadWordMaskerImpl, RegexMasker

### Community 7 - "AnalysisResult"
Cohesion: 0.10
Nodes (4): Phase 1 — Domain layer (Clean Architecture), AnalysisResult, Topic, ToxicityLevel

### Community 9 - "test_twitch_client.py"
Cohesion: 0.10
Nodes (8): chat(), running_client(), test_guest_ingestion(), test_rejoins_after_interruption(), test_reports_guest_join_refusal(), test_retries_after_join_timeout(), twitch(), TwitchIrcServer

### Community 10 - "pytest"
Cohesion: 0.10
Nodes (7): test_ai_masker_hides_unusable_output(), test_batch_recovers_only_unverified_messages_on_retry(), test_masking_uses_ai_after_local_redaction(), test_regex_masking(), test_settings_from_env(), test_settings_reject_invalid_logins(), test_settings_require_a_channel()

### Community 11 - "ILLMProvider"
Cohesion: 0.12
Nodes (3): IBadWordMasker, LLMProviderError, ILLMProvider

### Community 12 - "AnalysisProvider"
Cohesion: 0.10
Nodes (6): main(), _preview(), AnalysisProvider, test_analysis_failure_leaves_message_unchanged(), test_analysis_service(), test_container_selects_hosted_provider()

### Community 13 - "postgres_provider.py"
Cohesion: 0.15
Nodes (3): create_postgres_engine(), PostgresProvider, PostgresSettings

### Community 20 - "environment"
Cohesion: 0.29
Nodes (13): environment, ENVIRONMENT, LOG_LEVEL, POSTGRES_DB, POSTGRES_HOST, POSTGRES_PASSWORD, POSTGRES_PORT, POSTGRES_USER (+5 more)

### Community 21 - "ChatIngestionService"
Cohesion: 0.15
Nodes (4): Live masked chat, Raw ingestion preview, Twitch chat preview, ChatIngestionService

### Community 24 - "test_chat_ingestion_service.py"
Cohesion: 0.20
Nodes (6): message(), publish(), repository(), test_handle_message_without_publish(), test_ingestion_publishes_the_stored_version_on_replay(), test_start_and_stop()

### Community 25 - "web"
Cohesion: 0.18
Nodes (11): condition, api, API_BASE_URL, STREAMLIT_SERVER_ADDRESS, STREAMLIT_SERVER_HEADLESS, STREAMLIT_SERVER_PORT, web, container_name (+3 more)

### Community 27 - "healthcheck"
Cohesion: 0.27
Nodes (10): interval, retries, test, timeout, healthcheck, container_name, healthcheck, image (+2 more)

### Community 28 - "hooks"
Cohesion: 0.20
Nodes (9): entry, id, language, name, pass_filenames, repos, hooks, repo (+1 more)

### Community 29 - "Skill: caveman — Claude Code token-saving skill"
Cohesion: 0.22
Nodes (8): Install, Real numbers (from the author's benchmarks), Skill: caveman — Claude Code token-saving skill, Source, Variants (same author), What it is, When NOT to use, When to use

### Community 30 - "CLAUDE.md — bdl-gomel-performance"
Cohesion: 0.22
Nodes (8): Agent rules, CLAUDE.md — bdl-gomel-performance, Code graph, Communication Style (caveman / telegraph), How to develop (step-develop skill), Project, RTK, Stack

### Community 32 - "Project — bdl-gomel-performance"
Cohesion: 0.25
Nodes (7): Architecture (Clean Architecture + OOP), Documentation, Git flow, Project — bdl-gomel-performance, Purpose, Tech stack, What the Twitch analyzer does

### Community 33 - "Skill: rtk (Rust Token Killer)"
Cohesion: 0.25
Nodes (7): Caveats (read before relying on it), How to use, Related, Skill: rtk (Rust Token Killer), What it does (filtering strategies), What it is, When to use

### Community 34 - "worker"
Cohesion: 0.29
Nodes (8): depends_on, postgres, redis, condition, condition, worker, container_name, depends_on

### Community 35 - "Implementation Plan — bdl-gomel-performance"
Cohesion: 0.25
Nodes (8): Implementation Plan — bdl-gomel-performance, Phase 0 — Project foundation, Phase 3 — Storage layer, Phase 5 — Application layer: FastAPI + Streamlit, Phase 6 — Orchestration (Airflow) — contingent, Phase 7 — Testing + coverage, Phase 8 — Code graph + agent docs refresh, Phase 9 — People documentation

### Community 36 - "services"
Cohesion: 0.29
Nodes (6): container_name, ports, services, api, volumes, postgres_data

### Community 37 - "Usage Case 1 — Twitch Chat Analyzer"
Cohesion: 0.29
Nodes (6): Functional requirements, Non-functional requirements, Out of scope for this iteration, Project purpose, Requirements — bdl-gomel-performance, Usage Case 1 — Twitch Chat Analyzer

### Community 38 - "AI Agent Documentation — bdl-gomel-performance"
Cohesion: 0.33
Nodes (5): Active phase, AI Agent Documentation — bdl-gomel-performance, Communication style, How to work here, Navigation

### Community 40 - "build"
Cohesion: 0.60
Nodes (5): build, context, dockerfile, build, build

### Community 41 - "postgres"
Cohesion: 0.40
Nodes (5): container_name, image, ports, volumes, postgres

## Knowledge Gaps
- **1 isolated node(s):** `bdl-gomel-performance`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 407 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **24 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ChatMessage` connect `ChatMessage` to `TwitchClient`, `test_postgres_storage.py`, `preview_twitch_chat.py`, `domain/__init__.py`, `.run_forever`, `AnalysisResult`, `test_twitch_client.py`, `PostgresChatMessageRepository`, `repository.py`, `twitch_client.py`, `test_ingestion_persists_and_publishes_client_messages`, `IClient`, `ChatIngestionService`, `ChatMessageRepository`, `test_chat_ingestion_service.py`, `.analyze`?**
  _High betweenness centrality (0.113) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `ChatMessage` (e.g. with `Phase 1 — Domain layer (Clean Architecture)` and `Phase 2 — Twitch ingestion`) actually correct?**
  _`ChatMessage` has 2 INFERRED edges - model-reasoned connections that need verification._
- **What connects `bdl-gomel-performance` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `TwitchClient` be split into smaller, more focused modules?**
  _Cohesion score 0.05101327742837177 - nodes in this community are weakly interconnected._
- **Why does `IClient` connect `IClient` to `Project — bdl-gomel-performance`, `TwitchClient`, `preview_twitch_chat.py`, `AI Agent Documentation — bdl-gomel-performance`, `.run_forever`, `test_twitch_client.py`, `twitch_client.py`, `ChatMessage`, `ChatIngestionService`, `CLAUDE.md — bdl-gomel-performance`?**
  _High betweenness centrality (0.094) - this node is a cross-community bridge._
- **Are the 6 inferred relationships involving `IClient` (e.g. with `How to work here` and `Architecture (Clean Architecture + OOP)`) actually correct?**
  _`IClient` has 6 INFERRED edges - model-reasoned connections that need verification._
- **Should `logging.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05203619909502263 - nodes in this community are weakly interconnected._