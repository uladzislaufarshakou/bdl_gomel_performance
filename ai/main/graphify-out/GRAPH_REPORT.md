# Graph Report - bdl_gomel_performance  (2026-12-18)

## Corpus Check
- 31 files · ~6,071 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 7 file(s) not represented in the graph (top: (none) 5, .example 1, .lock 1)

## Summary
- 261 nodes · 343 edges · 22 communities (15 shown, 7 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 18 edges (avg confidence: 0.95)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `c4265837`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- ChatMessage
- logging.py
- api
- postgres
- ChatMessageRepository
- environment
- Implementation Plan — bdl-gomel-performance
- Rules for AI agents — bdl-gomel-performance
- hooks
- Skill: caveman — Claude Code token-saving skill
- CLAUDE.md — bdl-gomel-performance
- BadWordMasker
- Project — bdl-gomel-performance
- Skill: rtk (Rust Token Killer)
- Skill: step-develop
- Usage Case 1 — Twitch Chat Analyzer
- AI Agent Documentation — bdl-gomel-performance
- bdl_gomel_performance/__init__.py
- skills/README.md
- bdl-gomel-performance

## God Nodes (most connected - your core abstractions)
1. `ChatMessage` - 15 edges
2. `Topic` - 14 edges
3. `ChatMessageRepository` - 12 edges
4. `environment` - 11 edges
5. `environment` - 11 edges
6. `LLMProvider` - 11 edges
7. `ToxicityLevel` - 11 edges
8. `Implementation Plan — bdl-gomel-performance` - 11 edges
9. `Phase 1 — Domain layer (Clean Architecture)` - 11 edges
10. `AnalysisResult` - 9 edges

## Surprising Connections (you probably didn't know these)
- `Phase 2 — Twitch ingestion` --references--> `ChatMessage`  [INFERRED]
  docs/PLAN.md → src/bdl_gomel_performance/domain/entities/chat_message.py
- `Phase 3 — Storage layer` --references--> `ChatMessageRepository`  [INFERRED]
  docs/PLAN.md → src/bdl_gomel_performance/domain/repositories/chat_message_repository.py
- `Functional requirements` --references--> `LLMProvider`  [INFERRED]
  docs/REQUIREMENTS.md → src/bdl_gomel_performance/domain/services/llm_provider.py
- `Phase 1 — Domain layer (Clean Architecture)` --references--> `ChatMessageRepository`  [INFERRED]
  docs/PLAN.md → src/bdl_gomel_performance/domain/repositories/chat_message_repository.py
- `Phase 1 — Domain layer (Clean Architecture)` --references--> `BadWordMasker`  [INFERRED]
  docs/PLAN.md → src/bdl_gomel_performance/domain/services/bad_word_masker.py

## Import Cycles
- None detected.

## Communities (22 total, 7 thin omitted)

### Community 0 - "ChatMessage"
Cohesion: 0.07
Nodes (6): Phase 1 — Domain layer (Clean Architecture), AnalysisResult, ChatMessage, LLMProvider, Topic, ToxicityLevel

### Community 1 - "logging.py"
Cohesion: 0.10
Nodes (6): configure_logging(), get_logger(), _reset_logging(), test_configure_logging_json_output(), test_get_logger_returns_bound_logger(), test_log_level_filters_messages()

### Community 2 - "api"
Cohesion: 0.09
Nodes (27): build, condition, container_name, depends_on, ports, context, dockerfile, api (+19 more)

### Community 3 - "postgres"
Cohesion: 0.13
Nodes (18): interval, retries, test, timeout, container_name, healthcheck, image, ports (+10 more)

### Community 5 - "environment"
Cohesion: 0.29
Nodes (13): environment, ENVIRONMENT, LOG_LEVEL, POSTGRES_DB, POSTGRES_HOST, POSTGRES_PASSWORD, POSTGRES_PORT, POSTGRES_USER (+5 more)

### Community 6 - "Implementation Plan — bdl-gomel-performance"
Cohesion: 0.18
Nodes (10): Implementation Plan — bdl-gomel-performance, Phase 0 — Project foundation, Phase 2 — Twitch ingestion, Phase 3 — Storage layer, Phase 4 — LLM providers + bad-word masking, Phase 5 — Application layer: FastAPI + Streamlit, Phase 6 — Orchestration (Airflow) — contingent, Phase 7 — Testing + coverage (+2 more)

### Community 7 - "Rules for AI agents — bdl-gomel-performance"
Cohesion: 0.20
Nodes (9): After each feature branch, Commit messages, General code rules, Git flow, Git hooks, Language & toolchain, Rules for AI agents — bdl-gomel-performance, Testing (+1 more)

### Community 8 - "hooks"
Cohesion: 0.20
Nodes (9): entry, id, language, name, pass_filenames, repos, hooks, repo (+1 more)

### Community 9 - "Skill: caveman — Claude Code token-saving skill"
Cohesion: 0.22
Nodes (8): Install, Real numbers (from the author's benchmarks), Skill: caveman — Claude Code token-saving skill, Source, Variants (same author), What it is, When NOT to use, When to use

### Community 10 - "CLAUDE.md — bdl-gomel-performance"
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
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 146 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **7 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Phase 1 — Domain layer (Clean Architecture)` connect `ChatMessage` to `BadWordMasker`, `ChatMessageRepository`, `Implementation Plan — bdl-gomel-performance`?**
  _High betweenness centrality (0.048) - this node is a cross-community bridge._
- **Are the 4 inferred relationships involving `ChatMessage` (e.g. with `Phase 1 — Domain layer (Clean Architecture)` and `Phase 2 — Twitch ingestion`) actually correct?**
  _`ChatMessage` has 4 INFERRED edges - model-reasoned connections that need verification._
- **What connects `bdl-gomel-performance` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `ChatMessage` be split into smaller, more focused modules?**
  _Cohesion score 0.06708595387840671 - nodes in this community are weakly interconnected._
- **Why does `ChatMessage` connect `ChatMessage` to `ChatMessageRepository`, `Implementation Plan — bdl-gomel-performance`?**
  _High betweenness centrality (0.040) - this node is a cross-community bridge._
- **Are the 4 inferred relationships involving `Topic` (e.g. with `Phase 1 — Domain layer (Clean Architecture)` and `AnalysisResult`) actually correct?**
  _`Topic` has 4 INFERRED edges - model-reasoned connections that need verification._
- **Should `logging.py` be split into smaller, more focused modules?**
  _Cohesion score 0.10256410256410256 - nodes in this community are weakly interconnected._