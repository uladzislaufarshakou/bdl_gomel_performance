# Graph Report - bdl_gomel_performance  (2026-12-18)

## Corpus Check
- 47 files · ~8,831 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 7 file(s) not represented in the graph (top: (none) 5, .example 1, .lock 1)

## Summary
- 424 nodes · 668 edges · 22 communities (16 shown, 6 thin omitted)
- Extraction: 86% EXTRACTED · 14% INFERRED · 0% AMBIGUOUS · INFERRED: 94 edges (avg confidence: 0.92)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `efc1ab53`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- TwitchClient
- chat_message.py
- ChatMessage
- environment
- IClient
- TwitchSettings
- logging.py
- .map
- Implementation Plan — bdl-gomel-performance
- Rules for AI agents — bdl-gomel-performance
- healthcheck
- hooks
- Skill: caveman — Claude Code token-saving skill
- Project — bdl-gomel-performance
- Skill: rtk (Rust Token Killer)
- Usage Case 1 — Twitch Chat Analyzer
- bdl_gomel_performance/__init__.py
- skills/README.md
- bdl-gomel-performance

## God Nodes (most connected - your core abstractions)
1. `ChatMessage` - 35 edges
2. `TwitchClient` - 25 edges
3. `IClient` - 20 edges
4. `TwitchAuth` - 17 edges
5. `ChatMessageRepository` - 16 edges
6. `ChatIngestionService` - 14 edges
7. `Topic` - 14 edges
8. `TwitchMessageMapper` - 13 edges
9. `environment` - 11 edges
10. `environment` - 11 edges

## Surprising Connections (you probably didn't know these)
- `Architecture (Clean Architecture + OOP)` --references--> `IClient`  [INFERRED]
  ai/main/PROJECT.md → src/bdl_gomel_performance/application/ports/client.py
- `Phase 3 — Storage layer` --references--> `ChatMessageRepository`  [INFERRED]
  docs/PLAN.md → src/bdl_gomel_performance/domain/repositories/chat_message_repository.py
- `Functional requirements` --references--> `LLMProvider`  [INFERRED]
  docs/REQUIREMENTS.md → src/bdl_gomel_performance/domain/services/llm_provider.py
- `How to work here` --references--> `IClient`  [INFERRED]
  AGENTS.md → src/bdl_gomel_performance/application/ports/client.py
- `General code rules` --references--> `IClient`  [INFERRED]
  ai/main/RULES.md → src/bdl_gomel_performance/application/ports/client.py

## Import Cycles
- None detected.

## Communities (22 total, 6 thin omitted)

### Community 0 - "TwitchClient"
Cohesion: 0.06
Nodes (14): TwitchAuth, TwitchClient, TwitchMessageMapper, auth(), client(), FakeReader, FakeWriter, test_connect_sends_auth_and_join() (+6 more)

### Community 1 - "chat_message.py"
Cohesion: 0.07
Nodes (6): Phase 1 — Domain layer (Clean Architecture), AnalysisResult, BadWordMasker, LLMProvider, Topic, ToxicityLevel

### Community 2 - "ChatMessage"
Cohesion: 0.06
Nodes (10): ChatIngestionService, ChatMessage, ChatMessageRepository, client(), message(), publish(), repository(), test_handle_message_without_publish() (+2 more)

### Community 3 - "environment"
Cohesion: 0.06
Nodes (48): build, condition, container_name, depends_on, environment, ports, context, dockerfile (+40 more)

### Community 4 - "IClient"
Cohesion: 0.06
Nodes (20): Active phase, AI Agent Documentation — bdl-gomel-performance, Communication style, How to work here, Navigation, How to run (the step-develop flow), Output expected, Purpose (+12 more)

### Community 5 - "TwitchSettings"
Cohesion: 0.08
Nodes (9): TwitchSettings, test_default_nick(), test_invalid_auth_raises(), test_valid_auth(), test_env_prefix_is_twitch(), test_settings_defaults(), test_settings_from_env(), test_settings_missing_required_raises() (+1 more)

### Community 6 - "logging.py"
Cohesion: 0.11
Nodes (6): configure_logging(), get_logger(), _reset_logging(), test_configure_logging_json_output(), test_get_logger_returns_bound_logger(), test_log_level_filters_messages()

### Community 7 - ".map"
Cohesion: 0.10
Nodes (4): test_map_non_privmsg_returns_none(), test_map_privmsg_with_tags(), test_map_privmsg_without_tags_falls_back_to_now(), test_map_unparseable_privmsg_returns_none()

### Community 8 - "Implementation Plan — bdl-gomel-performance"
Cohesion: 0.18
Nodes (10): Implementation Plan — bdl-gomel-performance, Phase 0 — Project foundation, Phase 2 — Twitch ingestion, Phase 3 — Storage layer, Phase 4 — LLM providers + bad-word masking, Phase 5 — Application layer: FastAPI + Streamlit, Phase 6 — Orchestration (Airflow) — contingent, Phase 7 — Testing + coverage (+2 more)

### Community 9 - "Rules for AI agents — bdl-gomel-performance"
Cohesion: 0.20
Nodes (9): After each feature branch, Commit messages, General code rules, Git flow, Git hooks, Language & toolchain, Rules for AI agents — bdl-gomel-performance, Testing (+1 more)

### Community 10 - "healthcheck"
Cohesion: 0.27
Nodes (10): interval, retries, test, timeout, healthcheck, container_name, healthcheck, image (+2 more)

### Community 11 - "hooks"
Cohesion: 0.20
Nodes (9): entry, id, language, name, pass_filenames, repos, hooks, repo (+1 more)

### Community 12 - "Skill: caveman — Claude Code token-saving skill"
Cohesion: 0.22
Nodes (8): Install, Real numbers (from the author's benchmarks), Skill: caveman — Claude Code token-saving skill, Source, Variants (same author), What it is, When NOT to use, When to use

### Community 13 - "Project — bdl-gomel-performance"
Cohesion: 0.25
Nodes (7): Architecture (Clean Architecture + OOP), Documentation, Git flow, Project — bdl-gomel-performance, Purpose, Tech stack, What the Twitch analyzer does

### Community 14 - "Skill: rtk (Rust Token Killer)"
Cohesion: 0.25
Nodes (7): Caveats (read before relying on it), How to use, Related, Skill: rtk (Rust Token Killer), What it does (filtering strategies), What it is, When to use

### Community 15 - "Usage Case 1 — Twitch Chat Analyzer"
Cohesion: 0.29
Nodes (6): Functional requirements, Non-functional requirements, Out of scope for this iteration, Project purpose, Requirements — bdl-gomel-performance, Usage Case 1 — Twitch Chat Analyzer

## Knowledge Gaps
- **1 isolated node(s):** `bdl-gomel-performance`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 221 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **6 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ChatMessage` connect `ChatMessage` to `TwitchClient`, `chat_message.py`, `IClient`, `.map`, `Implementation Plan — bdl-gomel-performance`?**
  _High betweenness centrality (0.210) - this node is a cross-community bridge._
- **Are the 13 inferred relationships involving `ChatMessage` (e.g. with `Phase 1 — Domain layer (Clean Architecture)` and `Phase 2 — Twitch ingestion`) actually correct?**
  _`ChatMessage` has 13 INFERRED edges - model-reasoned connections that need verification._
- **What connects `bdl-gomel-performance` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `TwitchClient` be split into smaller, more focused modules?**
  _Cohesion score 0.05658381808566896 - nodes in this community are weakly interconnected._
- **Why does `IClient` connect `IClient` to `TwitchClient`, `ChatMessage`, `Implementation Plan — bdl-gomel-performance`, `Rules for AI agents — bdl-gomel-performance`, `Project — bdl-gomel-performance`?**
  _High betweenness centrality (0.133) - this node is a cross-community bridge._
- **Are the 13 inferred relationships involving `TwitchClient` (e.g. with `General code rules` and `How to run (the step-develop flow)`) actually correct?**
  _`TwitchClient` has 13 INFERRED edges - model-reasoned connections that need verification._
- **Should `chat_message.py` be split into smaller, more focused modules?**
  _Cohesion score 0.06531986531986532 - nodes in this community are weakly interconnected._