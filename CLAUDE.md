# CLAUDE.md — bdl-gomel-performance

## Communication Style (caveman zero-install alternative)
Respond like a caveman. No articles, no filler words, no pleasantries.
Short. Direct. Code speaks for itself.

## Project
Big Data performance demo for university students — Usage Case 1: Twitch Chat Analyzer.
Collects real-time Twitch chat, shows it in FastAPI + Streamlit webapp, analyzes comments with AI (toxicity + topics), masks bad words (EN/RU/PL/UKR), stores in Postgres.

## Stack
Python 3.14, uv, Ruff, FastAPI, Pydantic, pydantic-settings, Dishka, Streamlit, Postgres + asyncpg, Redis, Airflow (optional), structlog, pytest, Docker Compose, graphify.

## Agent rules
Read `/ai/main/RULES.md` before writing code:
- No `from __future__ import annotations`
- Clean Architecture + OOP, ~1 class per file, Dishka DI
- Google-format docstrings, type hints everywhere
- Commit messages: imperative, 1–3 sentences, capitalized, ending with period
- Trunk = `master`, `feature/...` branches → PR + squash merge

## How to develop (step-develop skill)
See `/ai/skills/step-develop.md`. Full flow: read plan → create branch → implement → lint (Ruff) → test (pytest) → commit → PR → squash merge → graphify graph refresh.

## Code graph
Stored under `/ai/main/graphify-out/`. Refreshed via `pre-push` git hook (`graphify update .`).

## RTK
Installed globally (`rtk 0.49.0`). Compresses shell command output to save agent tokens.
