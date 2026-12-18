# Graph Report - bdl_gomel_performance  (2026-12-18)

## Corpus Check
- 19 files · ~4,572 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 7 file(s) not represented in the graph (top: (none) 5, .example 1, .lock 1)

## Summary
- 182 nodes · 198 edges · 21 communities (15 shown, 6 thin omitted)
- Extraction: 100% EXTRACTED · 0% INFERRED · 0% AMBIGUOUS
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `3e449160`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- postgres
- logging.py
- web
- environment
- Implementation Plan — bdl-gomel-performance
- Rules for AI agents — bdl-gomel-performance
- healthcheck
- hooks
- Skill: caveman — Claude Code token-saving skill
- CLAUDE.md — bdl-gomel-performance
- Project — bdl-gomel-performance
- Skill: rtk (Rust Token Killer)
- _reset_logging
- Skill: step-develop
- Usage Case 1 — Twitch Chat Analyzer
- AI Agent Documentation — bdl-gomel-performance
- bdl_gomel_performance/__init__.py
- skills/README.md
- bdl-gomel-performance

## God Nodes (most connected - your core abstractions)
1. `environment` - 11 edges
2. `environment` - 11 edges
3. `Implementation Plan — bdl-gomel-performance` - 11 edges
4. `Rules for AI agents — bdl-gomel-performance` - 9 edges
5. `CLAUDE.md — bdl-gomel-performance` - 8 edges
6. `Skill: caveman — Claude Code token-saving skill` - 8 edges
7. `postgres` - 7 edges
8. `get_logger()` - 7 edges
9. `Project — bdl-gomel-performance` - 7 edges
10. `Skill: rtk (Rust Token Killer)` - 7 edges

## Surprising Connections (you probably didn't know these)
- `test_configure_logging_json_output()` --calls--> `configure_logging()`  [EXTRACTED]
  tests/test_logging.py → src/bdl_gomel_performance/logging.py
- `test_log_level_filters_messages()` --calls--> `configure_logging()`  [EXTRACTED]
  tests/test_logging.py → src/bdl_gomel_performance/logging.py
- `test_configure_logging_json_output()` --calls--> `get_logger()`  [EXTRACTED]
  tests/test_logging.py → src/bdl_gomel_performance/logging.py
- `test_get_logger_returns_bound_logger()` --calls--> `get_logger()`  [EXTRACTED]
  tests/test_logging.py → src/bdl_gomel_performance/logging.py
- `test_log_level_filters_messages()` --calls--> `get_logger()`  [EXTRACTED]
  tests/test_logging.py → src/bdl_gomel_performance/logging.py

## Import Cycles
- None detected.

## Communities (21 total, 6 thin omitted)

### Community 0 - "postgres"
Cohesion: 0.11
Nodes (19): container_name, depends_on, ports, postgres, redis, condition, container_name, image (+11 more)

### Community 1 - "logging.py"
Cohesion: 0.15
Nodes (5): configure_logging(), get_logger(), test_configure_logging_json_output(), test_get_logger_returns_bound_logger(), test_log_level_filters_messages()

### Community 2 - "web"
Cohesion: 0.14
Nodes (16): build, condition, context, dockerfile, api, API_BASE_URL, STREAMLIT_SERVER_ADDRESS, STREAMLIT_SERVER_HEADLESS (+8 more)

### Community 3 - "environment"
Cohesion: 0.29
Nodes (13): environment, ENVIRONMENT, LOG_LEVEL, POSTGRES_DB, POSTGRES_HOST, POSTGRES_PASSWORD, POSTGRES_PORT, POSTGRES_USER (+5 more)

### Community 4 - "Implementation Plan — bdl-gomel-performance"
Cohesion: 0.17
Nodes (11): Implementation Plan — bdl-gomel-performance, Phase 0 — Project foundation, Phase 1 — Domain layer (Clean Architecture), Phase 2 — Twitch ingestion, Phase 3 — Storage layer, Phase 4 — LLM providers + bad-word masking, Phase 5 — Application layer: FastAPI + Streamlit, Phase 6 — Orchestration (Airflow) — contingent (+3 more)

### Community 5 - "Rules for AI agents — bdl-gomel-performance"
Cohesion: 0.20
Nodes (9): After each feature branch, Commit messages, General code rules, Git flow, Git hooks, Language & toolchain, Rules for AI agents — bdl-gomel-performance, Testing (+1 more)

### Community 6 - "healthcheck"
Cohesion: 0.27
Nodes (10): interval, retries, test, timeout, healthcheck, container_name, healthcheck, image (+2 more)

### Community 7 - "hooks"
Cohesion: 0.20
Nodes (9): entry, id, language, name, pass_filenames, repos, hooks, repo (+1 more)

### Community 8 - "Skill: caveman — Claude Code token-saving skill"
Cohesion: 0.22
Nodes (8): Install, Real numbers (from the author's benchmarks), Skill: caveman — Claude Code token-saving skill, Source, Variants (same author), What it is, When NOT to use, When to use

### Community 9 - "CLAUDE.md — bdl-gomel-performance"
Cohesion: 0.22
Nodes (8): Agent rules, CLAUDE.md — bdl-gomel-performance, Code graph, Communication Style (caveman / telegraph), How to develop (step-develop skill), Project, RTK, Stack

### Community 10 - "Project — bdl-gomel-performance"
Cohesion: 0.25
Nodes (7): Architecture (Clean Architecture + OOP), Documentation, Git flow, Project — bdl-gomel-performance, Purpose, Tech stack, What the Twitch analyzer does

### Community 11 - "Skill: rtk (Rust Token Killer)"
Cohesion: 0.25
Nodes (7): Caveats (read before relying on it), How to use, Related, Skill: rtk (Rust Token Killer), What it does (filtering strategies), What it is, When to use

### Community 13 - "Skill: step-develop"
Cohesion: 0.29
Nodes (6): How to run (the step-develop flow), Output expected, Purpose, Related, Skill: step-develop, When to invoke

### Community 14 - "Usage Case 1 — Twitch Chat Analyzer"
Cohesion: 0.29
Nodes (6): Functional requirements, Non-functional requirements, Out of scope for this iteration, Project purpose, Requirements — bdl-gomel-performance, Usage Case 1 — Twitch Chat Analyzer

### Community 15 - "AI Agent Documentation — bdl-gomel-performance"
Cohesion: 0.33
Nodes (5): Active phase, AI Agent Documentation — bdl-gomel-performance, Communication style, How to work here, Navigation

## Knowledge Gaps
- **1 isolated node(s):** `bdl-gomel-performance`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 117 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **6 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `services` connect `postgres` to `web`, `healthcheck`?**
  _High betweenness centrality (0.060) - this node is a cross-community bridge._
- **What connects `bdl-gomel-performance` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `postgres` be split into smaller, more focused modules?**
  _Cohesion score 0.11052631578947368 - nodes in this community are weakly interconnected._
- **Why does `web` connect `web` to `postgres`?**
  _High betweenness centrality (0.034) - this node is a cross-community bridge._
- **Should `web` be split into smaller, more focused modules?**
  _Cohesion score 0.14166666666666666 - nodes in this community are weakly interconnected._
- **Why does `api` connect `postgres` to `web`, `environment`?**
  _High betweenness centrality (0.028) - this node is a cross-community bridge._