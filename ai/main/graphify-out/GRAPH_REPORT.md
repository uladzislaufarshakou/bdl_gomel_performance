# Graph Report - bdl_gomel_performance  (2026-12-18)

## Corpus Check
- 47 files · ~8,696 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 7 file(s) not represented in the graph (top: (none) 5, .example 1, .lock 1)

## Summary
- 424 nodes · 660 edges · 36 communities (19 shown, 17 thin omitted)
- Extraction: 87% EXTRACTED · 13% INFERRED · 0% AMBIGUOUS · INFERRED: 86 edges (avg confidence: 0.92)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `4a3caa94`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- chat_message.py
- postgres
- TwitchSettings
- environment
- logging.py
- TwitchClient
- test_twitch_client.py
- .map
- ChatMessageRepository
- IClient
- Rules for AI agents — bdl-gomel-performance
- Implementation Plan — bdl-gomel-performance
- hooks
- ChatMessage
- FakeWriter
- Skill: caveman — Claude Code token-saving skill
- CLAUDE.md — bdl-gomel-performance
- ChatIngestionService
- Project — bdl-gomel-performance
- Skill: rtk (Rust Token Killer)
- test_chat_ingestion_service.py
- Skill: step-develop
- Usage Case 1 — Twitch Chat Analyzer
- AI Agent Documentation — bdl-gomel-performance
- test_start_and_stop
- .is_connected
- test_ingestion_persists_and_publishes_client_messages
- bdl_gomel_performance/__init__.py
- skills/README.md
- bdl-gomel-performance

## God Nodes (most connected - your core abstractions)
1. `ChatMessage` - 35 edges
2. `TwitchClient` - 23 edges
3. `TwitchAuth` - 17 edges
4. `ChatMessageRepository` - 16 edges
5. `IClient` - 14 edges
6. `ChatIngestionService` - 14 edges
7. `Topic` - 14 edges
8. `TwitchMessageMapper` - 13 edges
9. `environment` - 11 edges
10. `environment` - 11 edges

## Surprising Connections (you probably didn't know these)
- `Phase 3 — Storage layer` --references--> `ChatMessageRepository`  [INFERRED]
  docs/PLAN.md → src/bdl_gomel_performance/domain/repositories/chat_message_repository.py
- `Functional requirements` --references--> `LLMProvider`  [INFERRED]
  docs/REQUIREMENTS.md → src/bdl_gomel_performance/domain/services/llm_provider.py
- `Phase 1 — Domain layer (Clean Architecture)` --references--> `ChatMessage`  [INFERRED]
  docs/PLAN.md → src/bdl_gomel_performance/domain/entities/chat_message.py
- `Phase 2 — Twitch ingestion` --references--> `ChatMessage`  [INFERRED]
  docs/PLAN.md → src/bdl_gomel_performance/domain/entities/chat_message.py
- `Phase 1 — Domain layer (Clean Architecture)` --references--> `ChatMessageRepository`  [INFERRED]
  docs/PLAN.md → src/bdl_gomel_performance/domain/repositories/chat_message_repository.py

## Import Cycles
- None detected.

## Communities (36 total, 17 thin omitted)

### Community 0 - "chat_message.py"
Cohesion: 0.07
Nodes (6): Phase 1 — Domain layer (Clean Architecture), AnalysisResult, BadWordMasker, LLMProvider, Topic, ToxicityLevel

### Community 1 - "postgres"
Cohesion: 0.08
Nodes (29): condition, api, API_BASE_URL, STREAMLIT_SERVER_ADDRESS, STREAMLIT_SERVER_HEADLESS, STREAMLIT_SERVER_PORT, interval, retries (+21 more)

### Community 2 - "TwitchSettings"
Cohesion: 0.09
Nodes (9): TwitchSettings, test_default_nick(), test_invalid_auth_raises(), test_valid_auth(), test_env_prefix_is_twitch(), test_settings_defaults(), test_settings_from_env(), test_settings_missing_required_raises() (+1 more)

### Community 3 - "environment"
Cohesion: 0.11
Nodes (29): build, container_name, depends_on, environment, ports, context, dockerfile, postgres (+21 more)

### Community 4 - "logging.py"
Cohesion: 0.11
Nodes (6): configure_logging(), get_logger(), _reset_logging(), test_configure_logging_json_output(), test_get_logger_returns_bound_logger(), test_log_level_filters_messages()

### Community 5 - "TwitchClient"
Cohesion: 0.14
Nodes (6): Phase 2 — Twitch ingestion, TwitchAuth, TwitchClient, TwitchMessageMapper, auth(), client()

### Community 6 - "test_twitch_client.py"
Cohesion: 0.16
Nodes (6): FakeReader, test_connect_sends_auth_and_join(), test_read_loop_dispatches_and_answers_ping(), test_run_forever_reconnects(), flaky_connect(), test_send_raw_raises_when_not_connected()

### Community 7 - ".map"
Cohesion: 0.14
Nodes (4): test_map_non_privmsg_returns_none(), test_map_privmsg_with_tags(), test_map_privmsg_without_tags_falls_back_to_now(), test_map_unparseable_privmsg_returns_none()

### Community 10 - "Rules for AI agents — bdl-gomel-performance"
Cohesion: 0.20
Nodes (9): After each feature branch, Commit messages, General code rules, Git flow, Git hooks, Language & toolchain, Rules for AI agents — bdl-gomel-performance, Testing (+1 more)

### Community 11 - "Implementation Plan — bdl-gomel-performance"
Cohesion: 0.20
Nodes (9): Implementation Plan — bdl-gomel-performance, Phase 0 — Project foundation, Phase 3 — Storage layer, Phase 4 — LLM providers + bad-word masking, Phase 5 — Application layer: FastAPI + Streamlit, Phase 6 — Orchestration (Airflow) — contingent, Phase 7 — Testing + coverage, Phase 8 — Code graph + agent docs refresh (+1 more)

### Community 12 - "hooks"
Cohesion: 0.20
Nodes (9): entry, id, language, name, pass_filenames, repos, hooks, repo (+1 more)

### Community 15 - "Skill: caveman — Claude Code token-saving skill"
Cohesion: 0.22
Nodes (8): Install, Real numbers (from the author's benchmarks), Skill: caveman — Claude Code token-saving skill, Source, Variants (same author), What it is, When NOT to use, When to use

### Community 16 - "CLAUDE.md — bdl-gomel-performance"
Cohesion: 0.22
Nodes (8): Agent rules, CLAUDE.md — bdl-gomel-performance, Code graph, Communication Style (caveman / telegraph), How to develop (step-develop skill), Project, RTK, Stack

### Community 18 - "Project — bdl-gomel-performance"
Cohesion: 0.25
Nodes (7): Architecture (Clean Architecture + OOP), Documentation, Git flow, Project — bdl-gomel-performance, Purpose, Tech stack, What the Twitch analyzer does

### Community 19 - "Skill: rtk (Rust Token Killer)"
Cohesion: 0.25
Nodes (7): Caveats (read before relying on it), How to use, Related, Skill: rtk (Rust Token Killer), What it does (filtering strategies), What it is, When to use

### Community 21 - "test_chat_ingestion_service.py"
Cohesion: 0.36
Nodes (4): client(), message(), publish(), repository()

### Community 22 - "Skill: step-develop"
Cohesion: 0.29
Nodes (6): How to run (the step-develop flow), Output expected, Purpose, Related, Skill: step-develop, When to invoke

### Community 23 - "Usage Case 1 — Twitch Chat Analyzer"
Cohesion: 0.29
Nodes (6): Functional requirements, Non-functional requirements, Out of scope for this iteration, Project purpose, Requirements — bdl-gomel-performance, Usage Case 1 — Twitch Chat Analyzer

### Community 24 - "AI Agent Documentation — bdl-gomel-performance"
Cohesion: 0.33
Nodes (5): Active phase, AI Agent Documentation — bdl-gomel-performance, Communication style, How to work here, Navigation

## Knowledge Gaps
- **1 isolated node(s):** `bdl-gomel-performance`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 226 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **17 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ChatMessage` connect `ChatMessage` to `chat_message.py`, `TwitchClient`, `test_twitch_client.py`, `.map`, `ChatMessageRepository`, `IClient`, `ChatIngestionService`, `._read_loop`, `test_chat_ingestion_service.py`, `twitch_message_mapper.py`, `.start`, `test_ingestion_persists_and_publishes_client_messages`?**
  _High betweenness centrality (0.166) - this node is a cross-community bridge._
- **Are the 13 inferred relationships involving `ChatMessage` (e.g. with `Phase 1 — Domain layer (Clean Architecture)` and `Phase 2 — Twitch ingestion`) actually correct?**
  _`ChatMessage` has 13 INFERRED edges - model-reasoned connections that need verification._
- **What connects `bdl-gomel-performance` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `chat_message.py` be split into smaller, more focused modules?**
  _Cohesion score 0.06531986531986532 - nodes in this community are weakly interconnected._
- **Why does `TwitchClient` connect `TwitchClient` to `test_twitch_client.py`, `IClient`, `ChatMessage`, `FakeWriter`, `._read_loop`, `.is_connected`?**
  _High betweenness centrality (0.068) - this node is a cross-community bridge._
- **Are the 11 inferred relationships involving `TwitchClient` (e.g. with `Phase 2 — Twitch ingestion` and `ChatMessage`) actually correct?**
  _`TwitchClient` has 11 INFERRED edges - model-reasoned connections that need verification._
- **Should `postgres` be split into smaller, more focused modules?**
  _Cohesion score 0.07586206896551724 - nodes in this community are weakly interconnected._