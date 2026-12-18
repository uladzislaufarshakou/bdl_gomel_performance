# Project — bdl-gomel-performance

## Purpose
Big Data performance demo for university students showing 3 distinct Big Data usage cases. This repo implements **Usage Case 1: Twitch Chat Analyzer**; cases 2 and 3 are future phases.

## What the Twitch analyzer does
1. Collects messages from the real-time Twitch chat of any selected streamer (Twitch IRC, async).
2. Shows the live chat in a FastAPI + Streamlit webapp (WebSocket for live feed, REST for history).
3. Analyzes comments with AI: chat-audience toxicity level + main conversation topics.
4. Masks offensive/bad words before anything is rendered to students (strongest approach: per-language regex lists for EN/RU/PL/UKR that also catch ASCII pastes such as `boobs`, plus an AI-based fallback).
5. Stores raw + masked messages, toxicity scores, and topics in Postgres (`asyncpg`).
6. Offers two pluggable LLM implementations: OpenAI API + Nvidia Nemotron API (API keys), and free/open models behind an OpenAI-compatible endpoint.
7. Optionally orchestrates scheduled jobs with Airflow (contingent on Python 3.14 compatibility).
8. Runs entirely in Docker via Docker Compose, with structured JSON logging.

## Tech stack
Python 3.14, uv, Ruff, FastAPI, Pydantic, pydantic-settings, Dishka (DI), Streamlit, Postgres + asyncpg, Redis (pub/sub / caching), Airflow (optional), SQLAlchemy (asyncio), structlog, pytest + pytest-cov, Docker, Docker Compose, graphify (code graph).

## Architecture (Clean Architecture + OOP)
- `domain/` — entities, value objects, repository and service interfaces (no infrastructure).
- `infrastructure/` — Twitch IRC client, Postgres repository, LLM providers, bad-word maskers.
- `application/` — use-case services (ingestion, analysis) and ports such as `IClient` in `application/ports/client.py`.
- `presentation/` — FastAPI routers/WebSocket, Streamlit UI.
- ~1 class per file; dependency injection via Dishka.
- Interface classes use the `I` prefix. Their modules use the base name in snake_case.

## Documentation
- People docs: `/docs/` (REQUIREMENTS.md, PLAN.md, plus per-feature guides after approval).
- AI agent docs: this file, `/ai/main/RULES.md`, `/ai/skills/`.
- Code graph (refreshed after each approved feature branch via graphify): `/ai/main/graphify-out/`.

## Git flow
Trunk-based. Trunk = `master`. `feature/...`, `fix/...`, `docs/...` → PR + squash merge into `master`. Commit messages: imperative, 1–3 sentences, capitalized, ending with a period.
