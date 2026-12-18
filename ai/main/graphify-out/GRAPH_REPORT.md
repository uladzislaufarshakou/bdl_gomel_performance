# Graph Report - bdl_gomel_performance  (2026-12-18)

## Corpus Check
- 43 files · ~8,410 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 7 file(s) not represented in the graph (top: (none) 5, .example 1, .lock 1)

## Summary
- 391 nodes · 600 edges · 24 communities (17 shown, 7 thin omitted)
- Extraction: 86% EXTRACTED · 14% INFERRED · 0% AMBIGUOUS · INFERRED: 81 edges (avg confidence: 0.92)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `15ed2910`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- domain/__init__.py
- ChatMessage
- test_twitch_client.py
- TwitchClient
- postgres
- environment
- logging.py
- test_chat_ingestion_service.py
- Rules for AI agents — bdl-gomel-performance
- hooks
- Skill: caveman — Claude Code token-saving skill
- CLAUDE.md — bdl-gomel-performance
- Project — bdl-gomel-performance
- Skill: rtk (Rust Token Killer)
- Skill: step-develop
- Usage Case 1 — Twitch Chat Analyzer
- AI Agent Documentation — bdl-gomel-performance
- bdl_gomel_performance/__init__.py
- skills/README.md
- bdl-gomel-performance

## God Nodes (most connected - your core abstractions)
1. `ChatMessage` - 26 edges
2. `TwitchClient` - 25 edges
3. `ChatIngestionService` - 17 edges
4. `ChatMessageRepository` - 16 edges
5. `Topic` - 14 edges
6. `TwitchAuth` - 14 edges
7. `TwitchMessageMapper` - 14 edges
8. `environment` - 11 edges
9. `environment` - 11 edges
10. `LLMProvider` - 11 edges

## Surprising Connections (you probably didn't know these)
- `Functional requirements` --references--> `LLMProvider`  [INFERRED]
  docs/REQUIREMENTS.md → src/bdl_gomel_performance/domain/services/llm_provider.py
- `Phase 1 — Domain layer (Clean Architecture)` --references--> `ChatMessage`  [INFERRED]
  docs/PLAN.md → src/bdl_gomel_performance/domain/entities/chat_message.py
- `Phase 2 — Twitch ingestion` --references--> `ChatMessage`  [INFERRED]
  docs/PLAN.md → src/bdl_gomel_performance/domain/entities/chat_message.py
- `Phase 1 — Domain layer (Clean Architecture)` --references--> `ChatMessageRepository`  [INFERRED]
  docs/PLAN.md → src/bdl_gomel_performance/domain/repositories/chat_message_repository.py
- `Phase 3 — Storage layer` --references--> `ChatMessageRepository`  [INFERRED]
  docs/PLAN.md → src/bdl_gomel_performance/domain/repositories/chat_message_repository.py

## Import Cycles
- None detected.

## Communities (24 total, 7 thin omitted)

### Community 0 - "domain/__init__.py"
Cohesion: 0.07
Nodes (6): Phase 1 — Domain layer (Clean Architecture), AnalysisResult, BadWordMasker, LLMProvider, Topic, ToxicityLevel

### Community 1 - "ChatMessage"
Cohesion: 0.05
Nodes (15): Implementation Plan — bdl-gomel-performance, Phase 0 — Project foundation, Phase 3 — Storage layer, Phase 4 — LLM providers + bad-word masking, Phase 5 — Application layer: FastAPI + Streamlit, Phase 6 — Orchestration (Airflow) — contingent, Phase 7 — Testing + coverage, Phase 8 — Code graph + agent docs refresh (+7 more)

### Community 2 - "test_twitch_client.py"
Cohesion: 0.06
Nodes (12): test_default_nick(), test_invalid_auth_raises(), test_valid_auth(), FakeReader, FakeWriter, test_connect_sends_auth_and_join(), test_defaults(), test_disconnect_closes_writer() (+4 more)

### Community 3 - "TwitchClient"
Cohesion: 0.08
Nodes (7): Phase 2 — Twitch ingestion, ChatIngestionService, TwitchAuth, TwitchClient, TwitchMessageMapper, auth(), client()

### Community 4 - "postgres"
Cohesion: 0.08
Nodes (29): condition, api, API_BASE_URL, STREAMLIT_SERVER_ADDRESS, STREAMLIT_SERVER_HEADLESS, STREAMLIT_SERVER_PORT, interval, retries (+21 more)

### Community 5 - "environment"
Cohesion: 0.11
Nodes (29): build, container_name, depends_on, environment, ports, context, dockerfile, postgres (+21 more)

### Community 6 - "logging.py"
Cohesion: 0.11
Nodes (6): configure_logging(), get_logger(), _reset_logging(), test_configure_logging_json_output(), test_get_logger_returns_bound_logger(), test_log_level_filters_messages()

### Community 7 - "test_chat_ingestion_service.py"
Cohesion: 0.13
Nodes (9): client(), mapper(), message(), publish(), repository(), test_handle_message_ignores_non_privmsg(), test_handle_message_maps_persists_and_publishes(), test_handle_message_without_publish() (+1 more)

### Community 8 - "Rules for AI agents — bdl-gomel-performance"
Cohesion: 0.20
Nodes (9): After each feature branch, Commit messages, General code rules, Git flow, Git hooks, Language & toolchain, Rules for AI agents — bdl-gomel-performance, Testing (+1 more)

### Community 9 - "hooks"
Cohesion: 0.20
Nodes (9): entry, id, language, name, pass_filenames, repos, hooks, repo (+1 more)

### Community 10 - "Skill: caveman — Claude Code token-saving skill"
Cohesion: 0.22
Nodes (8): Install, Real numbers (from the author's benchmarks), Skill: caveman — Claude Code token-saving skill, Source, Variants (same author), What it is, When NOT to use, When to use

### Community 11 - "CLAUDE.md — bdl-gomel-performance"
Cohesion: 0.22
Nodes (8): Agent rules, CLAUDE.md — bdl-gomel-performance, Code graph, Communication Style (caveman / telegraph), How to develop (step-develop skill), Project, RTK, Stack

### Community 12 - "Project — bdl-gomel-performance"
Cohesion: 0.25
Nodes (7): Architecture (Clean Architecture + OOP), Documentation, Git flow, Project — bdl-gomel-performance, Purpose, Tech stack, What the Twitch analyzer does

### Community 13 - "Skill: rtk (Rust Token Killer)"
Cohesion: 0.25
Nodes (7): Caveats (read before relying on it), How to use, Related, Skill: rtk (Rust Token Killer), What it does (filtering strategies), What it is, When to use

### Community 14 - "Skill: step-develop"
Cohesion: 0.29
Nodes (6): How to run (the step-develop flow), Output expected, Purpose, Related, Skill: step-develop, When to invoke

### Community 15 - "Usage Case 1 — Twitch Chat Analyzer"
Cohesion: 0.29
Nodes (6): Functional requirements, Non-functional requirements, Out of scope for this iteration, Project purpose, Requirements — bdl-gomel-performance, Usage Case 1 — Twitch Chat Analyzer

### Community 16 - "AI Agent Documentation — bdl-gomel-performance"
Cohesion: 0.33
Nodes (5): Active phase, AI Agent Documentation — bdl-gomel-performance, Communication style, How to work here, Navigation

## Knowledge Gaps
- **1 isolated node(s):** `bdl-gomel-performance`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 209 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **7 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ChatMessage` connect `ChatMessage` to `domain/__init__.py`, `TwitchClient`, `test_chat_ingestion_service.py`?**
  _High betweenness centrality (0.102) - this node is a cross-community bridge._
- **Are the 10 inferred relationships involving `ChatMessage` (e.g. with `Phase 1 — Domain layer (Clean Architecture)` and `Phase 2 — Twitch ingestion`) actually correct?**
  _`ChatMessage` has 10 INFERRED edges - model-reasoned connections that need verification._
- **What connects `bdl-gomel-performance` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `domain/__init__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.0660377358490566 - nodes in this community are weakly interconnected._
- **Why does `TwitchClient` connect `TwitchClient` to `test_twitch_client.py`, `test_chat_ingestion_service.py`?**
  _High betweenness centrality (0.098) - this node is a cross-community bridge._
- **Are the 11 inferred relationships involving `TwitchClient` (e.g. with `Phase 2 — Twitch ingestion` and `ChatIngestionService`) actually correct?**
  _`TwitchClient` has 11 INFERRED edges - model-reasoned connections that need verification._
- **Should `ChatMessage` be split into smaller, more focused modules?**
  _Cohesion score 0.05079825834542816 - nodes in this community are weakly interconnected._