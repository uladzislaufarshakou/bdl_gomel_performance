# Graph Report - bdl_gomel_performance  (2026-12-21)

## Corpus Check
- 47 files · ~9,415 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 7 file(s) not represented in the graph (top: (none) 5, .example 1, .lock 1)

## Summary
- 462 nodes · 740 edges · 31 communities (19 shown, 12 thin omitted)
- Extraction: 90% EXTRACTED · 10% INFERRED · 0% AMBIGUOUS · INFERRED: 77 edges (avg confidence: 0.93)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `3bc6c31b`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- domain/__init__.py
- ChatMessage
- logging.py
- preview_twitch_chat.py
- test_twitch_client.py
- postgres
- TwitchClient
- environment
- TwitchSettings
- ChatMessageRepository
- Implementation Plan — bdl-gomel-performance
- IClient
- ChatIngestionService
- Rules for AI agents — bdl-gomel-performance
- hooks
- Skill: caveman — Claude Code token-saving skill
- CLAUDE.md — bdl-gomel-performance
- Project — bdl-gomel-performance
- Skill: rtk (Rust Token Killer)
- Usage Case 1 — Twitch Chat Analyzer
- test_chat_ingestion_service.py
- AI Agent Documentation — bdl-gomel-performance
- test_ingestion_persists_and_publishes_client_messages
- test_start_and_stop
- bdl_gomel_performance/__init__.py
- skills/README.md
- bdl-gomel-performance

## God Nodes (most connected - your core abstractions)
1. `ChatMessage` - 38 edges
2. `IClient` - 23 edges
3. `ChatMessageRepository` - 20 edges
4. `ChatIngestionService` - 19 edges
5. `TwitchClient` - 19 edges
6. `Topic` - 14 edges
7. `TwitchMessageMapper` - 13 edges
8. `TwitchSettings` - 13 edges
9. `environment` - 11 edges
10. `environment` - 11 edges

## Surprising Connections (you probably didn't know these)
- `How to work here` --references--> `IClient`  [INFERRED]
  AGENTS.md → src/bdl_gomel_performance/application/ports/client.py
- `Architecture (Clean Architecture + OOP)` --references--> `IClient`  [INFERRED]
  ai/main/PROJECT.md → src/bdl_gomel_performance/application/ports/client.py
- `Agent rules` --references--> `IClient`  [INFERRED]
  CLAUDE.md → src/bdl_gomel_performance/application/ports/client.py
- `Phase 3 — Storage layer` --references--> `ChatMessageRepository`  [INFERRED]
  docs/PLAN.md → src/bdl_gomel_performance/domain/repositories/chat_message_repository.py
- `Functional requirements` --references--> `LLMProvider`  [INFERRED]
  docs/REQUIREMENTS.md → src/bdl_gomel_performance/domain/services/llm_provider.py

## Import Cycles
- None detected.

## Communities (31 total, 12 thin omitted)

### Community 0 - "domain/__init__.py"
Cohesion: 0.07
Nodes (6): Phase 1 — Domain layer (Clean Architecture), AnalysisResult, BadWordMasker, LLMProvider, Topic, ToxicityLevel

### Community 1 - "ChatMessage"
Cohesion: 0.08
Nodes (5): ChatMessage, TwitchMessageMapper, test_maps_chat_without_usable_tags(), test_maps_tagged_chat(), test_skips_lines_without_chat_text()

### Community 2 - "logging.py"
Cohesion: 0.08
Nodes (9): configure_logging(), get_logger(), LoggingProvider, logger(), _reset_logging(), test_get_logger_returns_bound_logger(), test_injected_logger_emits_json(), test_log_level_filters_messages() (+1 more)

### Community 3 - "preview_twitch_chat.py"
Cohesion: 0.08
Nodes (5): main(), _preview(), PreviewProvider, PreviewRepository, _print_message()

### Community 4 - "test_twitch_client.py"
Cohesion: 0.09
Nodes (8): chat(), running_client(), test_guest_ingestion(), test_rejoins_after_interruption(), test_reports_guest_join_refusal(), test_retries_after_join_timeout(), twitch(), TwitchIrcServer

### Community 5 - "postgres"
Cohesion: 0.08
Nodes (29): condition, api, API_BASE_URL, STREAMLIT_SERVER_ADDRESS, STREAMLIT_SERVER_HEADLESS, STREAMLIT_SERVER_PORT, interval, retries (+21 more)

### Community 6 - "TwitchClient"
Cohesion: 0.10
Nodes (8): How to run (the step-develop flow), Output expected, Purpose, Related, Skill: step-develop, When to invoke, MessageHandler, TwitchClient

### Community 7 - "environment"
Cohesion: 0.11
Nodes (29): build, container_name, depends_on, environment, ports, context, dockerfile, postgres (+21 more)

### Community 8 - "TwitchSettings"
Cohesion: 0.12
Nodes (4): TwitchSettings, test_settings_from_env(), test_settings_reject_invalid_logins(), test_settings_require_a_channel()

### Community 10 - "Implementation Plan — bdl-gomel-performance"
Cohesion: 0.15
Nodes (11): Implementation Plan — bdl-gomel-performance, Phase 0 — Project foundation, Phase 2 — Twitch ingestion, Phase 3 — Storage layer, Phase 4 — LLM providers + bad-word masking, Phase 5 — Application layer: FastAPI + Streamlit, Phase 6 — Orchestration (Airflow) — contingent, Phase 7 — Testing + coverage (+3 more)

### Community 13 - "Rules for AI agents — bdl-gomel-performance"
Cohesion: 0.20
Nodes (9): After each feature branch, Commit messages, General code rules, Git flow, Git hooks, Language & toolchain, Rules for AI agents — bdl-gomel-performance, Testing (+1 more)

### Community 14 - "hooks"
Cohesion: 0.20
Nodes (9): entry, id, language, name, pass_filenames, repos, hooks, repo (+1 more)

### Community 15 - "Skill: caveman — Claude Code token-saving skill"
Cohesion: 0.22
Nodes (8): Install, Real numbers (from the author's benchmarks), Skill: caveman — Claude Code token-saving skill, Source, Variants (same author), What it is, When NOT to use, When to use

### Community 16 - "CLAUDE.md — bdl-gomel-performance"
Cohesion: 0.22
Nodes (8): Agent rules, CLAUDE.md — bdl-gomel-performance, Code graph, Communication Style (caveman / telegraph), How to develop (step-develop skill), Project, RTK, Stack

### Community 17 - "Project — bdl-gomel-performance"
Cohesion: 0.25
Nodes (7): Architecture (Clean Architecture + OOP), Documentation, Git flow, Project — bdl-gomel-performance, Purpose, Tech stack, What the Twitch analyzer does

### Community 18 - "Skill: rtk (Rust Token Killer)"
Cohesion: 0.25
Nodes (7): Caveats (read before relying on it), How to use, Related, Skill: rtk (Rust Token Killer), What it does (filtering strategies), What it is, When to use

### Community 19 - "Usage Case 1 — Twitch Chat Analyzer"
Cohesion: 0.29
Nodes (6): Functional requirements, Non-functional requirements, Out of scope for this iteration, Project purpose, Requirements — bdl-gomel-performance, Usage Case 1 — Twitch Chat Analyzer

### Community 20 - "test_chat_ingestion_service.py"
Cohesion: 0.43
Nodes (4): client(), message(), publish(), repository()

### Community 21 - "AI Agent Documentation — bdl-gomel-performance"
Cohesion: 0.33
Nodes (5): Active phase, AI Agent Documentation — bdl-gomel-performance, Communication style, How to work here, Navigation

## Knowledge Gaps
- **1 isolated node(s):** `bdl-gomel-performance`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 234 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **12 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ChatMessage` connect `ChatMessage` to `domain/__init__.py`, `preview_twitch_chat.py`, `test_twitch_client.py`, `ChatMessageRepository`, `Implementation Plan — bdl-gomel-performance`, `IClient`, `ChatIngestionService`, `test_chat_ingestion_service.py`, `test_ingestion_persists_and_publishes_client_messages`, `.start`?**
  _High betweenness centrality (0.200) - this node is a cross-community bridge._
- **Are the 14 inferred relationships involving `ChatMessage` (e.g. with `Phase 1 — Domain layer (Clean Architecture)` and `Phase 2 — Twitch ingestion`) actually correct?**
  _`ChatMessage` has 14 INFERRED edges - model-reasoned connections that need verification._
- **What connects `bdl-gomel-performance` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `domain/__init__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.06901960784313725 - nodes in this community are weakly interconnected._
- **Why does `IClient` connect `IClient` to `ChatMessage`, `preview_twitch_chat.py`, `test_twitch_client.py`, `TwitchClient`, `Implementation Plan — bdl-gomel-performance`, `ChatIngestionService`, `Rules for AI agents — bdl-gomel-performance`, `CLAUDE.md — bdl-gomel-performance`, `Project — bdl-gomel-performance`, `AI Agent Documentation — bdl-gomel-performance`, `.start`, `test_start_and_stop`?**
  _High betweenness centrality (0.156) - this node is a cross-community bridge._
- **Are the 7 inferred relationships involving `IClient` (e.g. with `How to work here` and `Architecture (Clean Architecture + OOP)`) actually correct?**
  _`IClient` has 7 INFERRED edges - model-reasoned connections that need verification._
- **Should `ChatMessage` be split into smaller, more focused modules?**
  _Cohesion score 0.07549361207897794 - nodes in this community are weakly interconnected._