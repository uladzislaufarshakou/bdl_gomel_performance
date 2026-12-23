# Graph Report - bdl_gomel_performance  (2026-12-23)

## Corpus Check
- 77 files · ~15,480 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 9 file(s) not represented in the graph (top: (none) 5, .example 1, .ini 1)

## Summary
- 761 nodes · 1319 edges · 53 communities (31 shown, 22 thin omitted)
- Extraction: 93% EXTRACTED · 7% INFERRED · 0% AMBIGUOUS · INFERRED: 87 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `4b4554bc`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- chat_completion_provider.py
- pytest
- twitch_client.py
- preview_twitch_chat.py
- test_twitch_client.py
- preview_chat_analysis.py
- test_postgres_storage.py
- conftest.py
- postgres_provider.py
- PostgresChatMessageRepository
- ChatMessage
- ILLMProvider
- analysis_result.py
- analysis_provider.py
- repository.py
- ChatMessageRepository
- IClient
- AnalysisProvider
- environment
- PostgresAnalysisResultRepository
- regex_masker.py
- web
- Rules for AI agents — bdl-gomel-performance
- env.py
- healthcheck
- hooks
- domain/__init__.py
- Skill: caveman — Claude Code token-saving skill
- ChatIngestionService
- CLAUDE.md — bdl-gomel-performance
- Implementation Plan — bdl-gomel-performance
- IBadWordMasker
- ToxicityLevel
- Project — bdl-gomel-performance
- Skill: rtk (Rust Token Killer)
- worker
- .create
- Skill: step-develop
- services
- Usage Case 1 — Twitch Chat Analyzer
- AI Agent Documentation — bdl-gomel-performance
- build
- postgres
- bdl_gomel_performance/__init__.py
- skills/README.md
- bdl-gomel-performance

## God Nodes (most connected - your core abstractions)
1. `ChatMessage` - 42 edges
2. `IClient` - 22 edges
3. `ChatMessageRepository` - 22 edges
4. `TwitchClient` - 20 edges
5. `IBadWordMasker` - 17 edges
6. `ILLMProvider` - 17 edges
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

## Communities (53 total, 22 thin omitted)

### Community 0 - "chat_completion_provider.py"
Cohesion: 0.05
Nodes (8): LLMProviderError, ChatCompletionClient, ChatCompletionProvider, _TopicData, _ToxicityData, LLMSettings, OpenAICompatibleProvider, OpenAINemotronProvider

### Community 1 - "pytest"
Cohesion: 0.05
Nodes (21): test_analysis_failure_leaves_message_unchanged(), test_analysis_service(), test_container_selects_hosted_provider(), client(), _completion(), test_invalid_topic_response(), test_invalid_toxicity_response(), test_masking_rejects_spans_missing_from_the_message() (+13 more)

### Community 2 - "twitch_client.py"
Cohesion: 0.06
Nodes (8): Postgres storage, Live masked chat, Raw ingestion preview, Twitch chat preview, MessageHandler, TwitchClient, TwitchMessageMapper, TwitchSettings

### Community 3 - "preview_twitch_chat.py"
Cohesion: 0.07
Nodes (6): main(), _preview(), PreviewProvider, PreviewRepository, _print_message(), test_postgres_preview()

### Community 4 - "test_twitch_client.py"
Cohesion: 0.09
Nodes (8): chat(), running_client(), test_guest_ingestion(), test_rejoins_after_interruption(), test_reports_guest_join_refusal(), test_retries_after_join_timeout(), twitch(), TwitchIrcServer

### Community 5 - "preview_chat_analysis.py"
Cohesion: 0.10
Nodes (7): configure_logging(), get_logger(), LoggingProvider, test_get_logger_returns_bound_logger(), test_injected_logger_emits_json(), test_log_level_filters_messages(), test_logging_provider_accepts_a_mock_override()

### Community 6 - "test_postgres_storage.py"
Cohesion: 0.09
Nodes (8): _alembic(), migrated_postgres(), postgres_port(), repositories(), test_alembic_round_trip(), test_maps_chat_without_usable_tags(), test_maps_tagged_chat(), test_skips_lines_without_chat_text()

### Community 7 - "conftest.py"
Cohesion: 0.10
Nodes (6): isolate_llm_settings(), logger(), _reset_logging(), test_ai_masker_hides_unusable_output(), test_masking_uses_ai_after_local_redaction(), test_regex_masking()

### Community 8 - "postgres_provider.py"
Cohesion: 0.15
Nodes (3): create_postgres_engine(), PostgresProvider, PostgresSettings

### Community 10 - "ChatMessage"
Cohesion: 0.14
Nodes (8): ChatMessage, message(), publish(), repository(), test_handle_message_without_publish(), test_ingestion_persists_and_publishes_client_messages(), test_ingestion_publishes_the_stored_version_on_replay(), test_start_and_stop()

### Community 11 - "ILLMProvider"
Cohesion: 0.12
Nodes (3): Phase 4 — LLM providers + bad-word masking, AnalysisService, ILLMProvider

### Community 12 - "analysis_result.py"
Cohesion: 0.15
Nodes (3): Phase 1 — Domain layer (Clean Architecture), Topic, test_analysis_result_storage()

### Community 13 - "analysis_provider.py"
Cohesion: 0.23
Nodes (3): AIMasker, BadWordMaskerImpl, RegexMasker

### Community 17 - "AnalysisProvider"
Cohesion: 0.15
Nodes (5): main(), _preview(), _preview_twitch(), _stream(), AnalysisProvider

### Community 18 - "environment"
Cohesion: 0.29
Nodes (13): environment, ENVIRONMENT, LOG_LEVEL, POSTGRES_DB, POSTGRES_HOST, POSTGRES_PASSWORD, POSTGRES_PORT, POSTGRES_USER (+5 more)

### Community 21 - "web"
Cohesion: 0.18
Nodes (11): condition, api, API_BASE_URL, STREAMLIT_SERVER_ADDRESS, STREAMLIT_SERVER_HEADLESS, STREAMLIT_SERVER_PORT, web, container_name (+3 more)

### Community 22 - "Rules for AI agents — bdl-gomel-performance"
Cohesion: 0.20
Nodes (9): After each feature branch, Commit messages, General code rules, Git flow, Git hooks, Language & toolchain, Rules for AI agents — bdl-gomel-performance, Testing (+1 more)

### Community 24 - "healthcheck"
Cohesion: 0.27
Nodes (10): interval, retries, test, timeout, healthcheck, container_name, healthcheck, image (+2 more)

### Community 25 - "hooks"
Cohesion: 0.20
Nodes (9): entry, id, language, name, pass_filenames, repos, hooks, repo (+1 more)

### Community 27 - "Skill: caveman — Claude Code token-saving skill"
Cohesion: 0.22
Nodes (8): Install, Real numbers (from the author's benchmarks), Skill: caveman — Claude Code token-saving skill, Source, Variants (same author), What it is, When NOT to use, When to use

### Community 29 - "CLAUDE.md — bdl-gomel-performance"
Cohesion: 0.22
Nodes (8): Agent rules, CLAUDE.md — bdl-gomel-performance, Code graph, Communication Style (caveman / telegraph), How to develop (step-develop skill), Project, RTK, Stack

### Community 30 - "Implementation Plan — bdl-gomel-performance"
Cohesion: 0.22
Nodes (9): Implementation Plan — bdl-gomel-performance, Phase 0 — Project foundation, Phase 2 — Twitch ingestion, Phase 3 — Storage layer, Phase 5 — Application layer: FastAPI + Streamlit, Phase 6 — Orchestration (Airflow) — contingent, Phase 7 — Testing + coverage, Phase 8 — Code graph + agent docs refresh (+1 more)

### Community 33 - "Project — bdl-gomel-performance"
Cohesion: 0.25
Nodes (7): Architecture (Clean Architecture + OOP), Documentation, Git flow, Project — bdl-gomel-performance, Purpose, Tech stack, What the Twitch analyzer does

### Community 34 - "Skill: rtk (Rust Token Killer)"
Cohesion: 0.25
Nodes (7): Caveats (read before relying on it), How to use, Related, Skill: rtk (Rust Token Killer), What it does (filtering strategies), What it is, When to use

### Community 35 - "worker"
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

### Community 41 - "AI Agent Documentation — bdl-gomel-performance"
Cohesion: 0.33
Nodes (5): Active phase, AI Agent Documentation — bdl-gomel-performance, Communication style, How to work here, Navigation

### Community 43 - "build"
Cohesion: 0.60
Nodes (5): build, context, dockerfile, build, build

### Community 44 - "postgres"
Cohesion: 0.40
Nodes (5): container_name, image, ports, volumes, postgres

## Knowledge Gaps
- **1 isolated node(s):** `bdl-gomel-performance`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 391 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **22 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ChatMessage` connect `ChatMessage` to `twitch_client.py`, `preview_twitch_chat.py`, `.create`, `test_twitch_client.py`, `PostgresChatMessageRepository`, `.run_forever`, `ILLMProvider`, `analysis_result.py`, `._handle_message`, `ChatMessageRepository`, `IClient`, `repository.py`, `domain/__init__.py`, `ChatIngestionService`, `Implementation Plan — bdl-gomel-performance`?**
  _High betweenness centrality (0.117) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `ChatMessage` (e.g. with `Phase 1 — Domain layer (Clean Architecture)` and `Phase 2 — Twitch ingestion`) actually correct?**
  _`ChatMessage` has 2 INFERRED edges - model-reasoned connections that need verification._
- **What connects `bdl-gomel-performance` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `chat_completion_provider.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05110809588421529 - nodes in this community are weakly interconnected._
- **Why does `IClient` connect `IClient` to `Project — bdl-gomel-performance`, `twitch_client.py`, `preview_twitch_chat.py`, `test_twitch_client.py`, `Skill: step-develop`, `AI Agent Documentation — bdl-gomel-performance`, `.run_forever`, `.disconnect`, `Rules for AI agents — bdl-gomel-performance`, `ChatIngestionService`, `CLAUDE.md — bdl-gomel-performance`, `Implementation Plan — bdl-gomel-performance`?**
  _High betweenness centrality (0.098) - this node is a cross-community bridge._
- **Are the 6 inferred relationships involving `IClient` (e.g. with `How to work here` and `Architecture (Clean Architecture + OOP)`) actually correct?**
  _`IClient` has 6 INFERRED edges - model-reasoned connections that need verification._
- **Should `pytest` be split into smaller, more focused modules?**
  _Cohesion score 0.053551912568306013 - nodes in this community are weakly interconnected._