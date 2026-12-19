# Graph Report - bdl_gomel_performance  (2026-12-19)

## Corpus Check
- 45 files · ~8,672 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 7 file(s) not represented in the graph (top: (none) 5, .example 1, .lock 1)

## Summary
- 411 nodes · 646 edges · 21 communities (15 shown, 6 thin omitted)
- Extraction: 87% EXTRACTED · 13% INFERRED · 0% AMBIGUOUS · INFERRED: 86 edges (avg confidence: 0.92)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `6546510e`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- ChatMessage
- domain/__init__.py
- twitch_client.py
- environment
- TwitchClient
- IClient
- logging.py
- Rules for AI agents — bdl-gomel-performance
- healthcheck
- Implementation Plan — bdl-gomel-performance
- hooks
- Skill: caveman — Claude Code token-saving skill
- CLAUDE.md — bdl-gomel-performance
- Skill: rtk (Rust Token Killer)
- Usage Case 1 — Twitch Chat Analyzer
- bdl_gomel_performance/__init__.py
- skills/README.md
- bdl-gomel-performance

## God Nodes (most connected - your core abstractions)
1. `ChatMessage` - 35 edges
2. `TwitchClient` - 25 edges
3. `IClient` - 20 edges
4. `ChatMessageRepository` - 16 edges
5. `ChatIngestionService` - 14 edges
6. `Topic` - 14 edges
7. `TwitchSettings` - 14 edges
8. `TwitchMessageMapper` - 13 edges
9. `environment` - 11 edges
10. `environment` - 11 edges

## Surprising Connections (you probably didn't know these)
- `Agent rules` --references--> `IClient`  [INFERRED]
  CLAUDE.md → src/bdl_gomel_performance/application/ports/client.py
- `Phase 3 — Storage layer` --references--> `ChatMessageRepository`  [INFERRED]
  docs/PLAN.md → src/bdl_gomel_performance/domain/repositories/chat_message_repository.py
- `Functional requirements` --references--> `LLMProvider`  [INFERRED]
  docs/REQUIREMENTS.md → src/bdl_gomel_performance/domain/services/llm_provider.py
- `How to work here` --references--> `IClient`  [INFERRED]
  AGENTS.md → src/bdl_gomel_performance/application/ports/client.py
- `Architecture (Clean Architecture + OOP)` --references--> `IClient`  [INFERRED]
  ai/main/PROJECT.md → src/bdl_gomel_performance/application/ports/client.py

## Import Cycles
- None detected.

## Communities (21 total, 6 thin omitted)

### Community 0 - "ChatMessage"
Cohesion: 0.06
Nodes (10): ChatIngestionService, ChatMessage, ChatMessageRepository, client(), message(), publish(), repository(), test_handle_message_without_publish() (+2 more)

### Community 1 - "domain/__init__.py"
Cohesion: 0.07
Nodes (6): Phase 1 — Domain layer (Clean Architecture), AnalysisResult, BadWordMasker, LLMProvider, Topic, ToxicityLevel

### Community 2 - "twitch_client.py"
Cohesion: 0.06
Nodes (11): Phase 2 — Twitch ingestion, TwitchMessageMapper, TwitchSettings, test_map_non_privmsg_returns_none(), test_map_privmsg_with_tags(), test_map_privmsg_without_tags_falls_back_to_now(), test_map_unparseable_privmsg_returns_none(), test_invalid_credentials_raise() (+3 more)

### Community 3 - "environment"
Cohesion: 0.06
Nodes (48): build, condition, container_name, depends_on, environment, ports, context, dockerfile (+40 more)

### Community 4 - "TwitchClient"
Cohesion: 0.07
Nodes (11): TwitchClient, client(), FakeReader, FakeWriter, test_connect_sends_credentials_from_settings(), test_defaults(), test_disconnect_closes_writer(), test_read_loop_dispatches_and_answers_ping() (+3 more)

### Community 5 - "IClient"
Cohesion: 0.06
Nodes (19): Active phase, AI Agent Documentation — bdl-gomel-performance, Communication style, How to work here, Navigation, Architecture (Clean Architecture + OOP), Documentation, Git flow (+11 more)

### Community 6 - "logging.py"
Cohesion: 0.11
Nodes (6): configure_logging(), get_logger(), _reset_logging(), test_configure_logging_json_output(), test_get_logger_returns_bound_logger(), test_log_level_filters_messages()

### Community 7 - "Rules for AI agents — bdl-gomel-performance"
Cohesion: 0.20
Nodes (9): After each feature branch, Commit messages, General code rules, Git flow, Git hooks, Language & toolchain, Rules for AI agents — bdl-gomel-performance, Testing (+1 more)

### Community 8 - "healthcheck"
Cohesion: 0.27
Nodes (10): interval, retries, test, timeout, healthcheck, container_name, healthcheck, image (+2 more)

### Community 9 - "Implementation Plan — bdl-gomel-performance"
Cohesion: 0.20
Nodes (9): Implementation Plan — bdl-gomel-performance, Phase 0 — Project foundation, Phase 3 — Storage layer, Phase 4 — LLM providers + bad-word masking, Phase 5 — Application layer: FastAPI + Streamlit, Phase 6 — Orchestration (Airflow) — contingent, Phase 7 — Testing + coverage, Phase 8 — Code graph + agent docs refresh (+1 more)

### Community 10 - "hooks"
Cohesion: 0.20
Nodes (9): entry, id, language, name, pass_filenames, repos, hooks, repo (+1 more)

### Community 11 - "Skill: caveman — Claude Code token-saving skill"
Cohesion: 0.22
Nodes (8): Install, Real numbers (from the author's benchmarks), Skill: caveman — Claude Code token-saving skill, Source, Variants (same author), What it is, When NOT to use, When to use

### Community 12 - "CLAUDE.md — bdl-gomel-performance"
Cohesion: 0.22
Nodes (8): Agent rules, CLAUDE.md — bdl-gomel-performance, Code graph, Communication Style (caveman / telegraph), How to develop (step-develop skill), Project, RTK, Stack

### Community 13 - "Skill: rtk (Rust Token Killer)"
Cohesion: 0.25
Nodes (7): Caveats (read before relying on it), How to use, Related, Skill: rtk (Rust Token Killer), What it does (filtering strategies), What it is, When to use

### Community 14 - "Usage Case 1 — Twitch Chat Analyzer"
Cohesion: 0.29
Nodes (6): Functional requirements, Non-functional requirements, Out of scope for this iteration, Project purpose, Requirements — bdl-gomel-performance, Usage Case 1 — Twitch Chat Analyzer

## Knowledge Gaps
- **1 isolated node(s):** `bdl-gomel-performance`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 217 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **6 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ChatMessage` connect `ChatMessage` to `domain/__init__.py`, `twitch_client.py`, `TwitchClient`, `IClient`?**
  _High betweenness centrality (0.219) - this node is a cross-community bridge._
- **Are the 13 inferred relationships involving `ChatMessage` (e.g. with `Phase 1 — Domain layer (Clean Architecture)` and `Phase 2 — Twitch ingestion`) actually correct?**
  _`ChatMessage` has 13 INFERRED edges - model-reasoned connections that need verification._
- **What connects `bdl-gomel-performance` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `ChatMessage` be split into smaller, more focused modules?**
  _Cohesion score 0.05573770491803279 - nodes in this community are weakly interconnected._
- **Why does `IClient` connect `IClient` to `ChatMessage`, `twitch_client.py`, `TwitchClient`, `Rules for AI agents — bdl-gomel-performance`, `CLAUDE.md — bdl-gomel-performance`?**
  _High betweenness centrality (0.136) - this node is a cross-community bridge._
- **Are the 13 inferred relationships involving `TwitchClient` (e.g. with `General code rules` and `How to run (the step-develop flow)`) actually correct?**
  _`TwitchClient` has 13 INFERRED edges - model-reasoned connections that need verification._
- **Should `domain/__init__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.0660377358490566 - nodes in this community are weakly interconnected._