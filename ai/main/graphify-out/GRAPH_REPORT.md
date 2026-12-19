# Graph Report - bdl_gomel_performance  (2026-12-19)

## Corpus Check
- 47 files · ~9,992 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 7 file(s) not represented in the graph (top: (none) 5, .example 1, .lock 1)

## Summary
- 469 nodes · 765 edges · 22 communities (16 shown, 6 thin omitted)
- Extraction: 90% EXTRACTED · 10% INFERRED · 0% AMBIGUOUS · INFERRED: 78 edges (avg confidence: 0.92)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `98ccd945`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- ChatMessage
- chat_message.py
- test_twitch_client.py
- environment
- TwitchClient
- IClient
- twitch_client.py
- TwitchSettings
- logging.py
- Implementation Plan — bdl-gomel-performance
- Rules for AI agents — bdl-gomel-performance
- healthcheck
- hooks
- Skill: caveman — Claude Code token-saving skill
- Skill: rtk (Rust Token Killer)
- Usage Case 1 — Twitch Chat Analyzer
- bdl_gomel_performance/__init__.py
- skills/README.md
- bdl-gomel-performance

## God Nodes (most connected - your core abstractions)
1. `ChatMessage` - 33 edges
2. `IClient` - 21 edges
3. `TwitchClient` - 21 edges
4. `ChatMessageRepository` - 17 edges
5. `TwitchServer` - 17 edges
6. `TwitchSettings` - 16 edges
7. `ChatIngestionService` - 15 edges
8. `Topic` - 14 edges
9. `TwitchApi` - 13 edges
10. `TwitchMessageMapper` - 12 edges

## Surprising Connections (you probably didn't know these)
- `Phase 3 — Storage layer` --references--> `ChatMessageRepository`  [INFERRED]
  docs/PLAN.md → src/bdl_gomel_performance/domain/repositories/chat_message_repository.py
- `Functional requirements` --references--> `LLMProvider`  [INFERRED]
  docs/REQUIREMENTS.md → src/bdl_gomel_performance/domain/services/llm_provider.py
- `How to work here` --references--> `IClient`  [INFERRED]
  AGENTS.md → src/bdl_gomel_performance/application/ports/client.py
- `Architecture (Clean Architecture + OOP)` --references--> `IClient`  [INFERRED]
  ai/main/PROJECT.md → src/bdl_gomel_performance/application/ports/client.py
- `General code rules` --references--> `IClient`  [INFERRED]
  ai/main/RULES.md → src/bdl_gomel_performance/application/ports/client.py

## Import Cycles
- None detected.

## Communities (22 total, 6 thin omitted)

### Community 0 - "ChatMessage"
Cohesion: 0.05
Nodes (10): ChatIngestionService, ChatMessage, ChatMessageRepository, client(), message(), publish(), repository(), test_handle_message_without_publish() (+2 more)

### Community 1 - "chat_message.py"
Cohesion: 0.07
Nodes (6): Phase 1 — Domain layer (Clean Architecture), AnalysisResult, BadWordMasker, LLMProvider, Topic, ToxicityLevel

### Community 2 - "test_twitch_client.py"
Cohesion: 0.06
Nodes (14): chat(), event(), running_client(), test_ingests_and_deduplicates_user_chat(), test_keepalive_timeout_resubscribes(), test_reconnect_after_socket_loss_resubscribes(), test_reconnect_handoff_keeps_subscription(), test_rejects_unsuitable_token() (+6 more)

### Community 3 - "environment"
Cohesion: 0.06
Nodes (48): build, condition, container_name, depends_on, environment, ports, context, dockerfile (+40 more)

### Community 4 - "TwitchClient"
Cohesion: 0.09
Nodes (4): TwitchApi, MessageHandler, TwitchClient, open_replacement()

### Community 5 - "IClient"
Cohesion: 0.05
Nodes (27): Active phase, AI Agent Documentation — bdl-gomel-performance, Communication style, How to work here, Navigation, Architecture (Clean Architecture + OOP), Documentation, Git flow (+19 more)

### Community 6 - "twitch_client.py"
Cohesion: 0.11
Nodes (6): TwitchMessageMapper, notification(), test_maps_chat_notification(), test_skips_empty_chat_message(), test_skips_malformed_notification(), test_skips_other_notification_types()

### Community 7 - "TwitchSettings"
Cohesion: 0.10
Nodes (6): TwitchSettings, test_accepts_legacy_token_prefix(), test_invalid_settings_raise(), test_settings_defaults(), test_settings_from_env(), test_settings_missing_required_raises()

### Community 8 - "logging.py"
Cohesion: 0.11
Nodes (6): configure_logging(), get_logger(), _reset_logging(), test_configure_logging_json_output(), test_get_logger_returns_bound_logger(), test_log_level_filters_messages()

### Community 9 - "Implementation Plan — bdl-gomel-performance"
Cohesion: 0.14
Nodes (12): Implementation Plan — bdl-gomel-performance, Phase 0 — Project foundation, Phase 2 — Twitch ingestion, Phase 3 — Storage layer, Phase 4 — LLM providers + bad-word masking, Phase 5 — Application layer: FastAPI + Streamlit, Phase 6 — Orchestration (Airflow) — contingent, Phase 7 — Testing + coverage (+4 more)

### Community 10 - "Rules for AI agents — bdl-gomel-performance"
Cohesion: 0.20
Nodes (9): After each feature branch, Commit messages, General code rules, Git flow, Git hooks, Language & toolchain, Rules for AI agents — bdl-gomel-performance, Testing (+1 more)

### Community 11 - "healthcheck"
Cohesion: 0.27
Nodes (10): interval, retries, test, timeout, healthcheck, container_name, healthcheck, image (+2 more)

### Community 12 - "hooks"
Cohesion: 0.20
Nodes (9): entry, id, language, name, pass_filenames, repos, hooks, repo (+1 more)

### Community 13 - "Skill: caveman — Claude Code token-saving skill"
Cohesion: 0.22
Nodes (8): Install, Real numbers (from the author's benchmarks), Skill: caveman — Claude Code token-saving skill, Source, Variants (same author), What it is, When NOT to use, When to use

### Community 14 - "Skill: rtk (Rust Token Killer)"
Cohesion: 0.25
Nodes (7): Caveats (read before relying on it), How to use, Related, Skill: rtk (Rust Token Killer), What it does (filtering strategies), What it is, When to use

### Community 15 - "Usage Case 1 — Twitch Chat Analyzer"
Cohesion: 0.29
Nodes (6): Functional requirements, Non-functional requirements, Out of scope for this iteration, Project purpose, Requirements — bdl-gomel-performance, Usage Case 1 — Twitch Chat Analyzer

## Knowledge Gaps
- **1 isolated node(s):** `bdl-gomel-performance`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 240 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **6 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ChatMessage` connect `ChatMessage` to `chat_message.py`, `test_twitch_client.py`, `IClient`, `twitch_client.py`, `Implementation Plan — bdl-gomel-performance`?**
  _High betweenness centrality (0.193) - this node is a cross-community bridge._
- **Are the 13 inferred relationships involving `ChatMessage` (e.g. with `Phase 1 — Domain layer (Clean Architecture)` and `Phase 2 — Twitch ingestion`) actually correct?**
  _`ChatMessage` has 13 INFERRED edges - model-reasoned connections that need verification._
- **What connects `bdl-gomel-performance` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `ChatMessage` be split into smaller, more focused modules?**
  _Cohesion score 0.051203277009728626 - nodes in this community are weakly interconnected._
- **Why does `IClient` connect `IClient` to `ChatMessage`, `test_twitch_client.py`, `TwitchClient`, `twitch_client.py`, `Implementation Plan — bdl-gomel-performance`, `Rules for AI agents — bdl-gomel-performance`?**
  _High betweenness centrality (0.153) - this node is a cross-community bridge._
- **Are the 7 inferred relationships involving `IClient` (e.g. with `How to work here` and `Architecture (Clean Architecture + OOP)`) actually correct?**
  _`IClient` has 7 INFERRED edges - model-reasoned connections that need verification._
- **Should `chat_message.py` be split into smaller, more focused modules?**
  _Cohesion score 0.06531986531986532 - nodes in this community are weakly interconnected._