# Requirements — bdl-gomel-performance

## Project purpose
`bdl-gomel-performance` is a Big Data performance demo for university students, designed to show how cool it is to be a data engineer. It demonstrates 3 distinct Big Data usage cases. This iteration covers **Usage Case 1: Twitch Chat Analyzer**; cases 2 and 3 are planned as future phases.

## Usage Case 1 — Twitch Chat Analyzer

Collect messages from the real-time Twitch chat of any selected streamer, show the live chat in a FastAPI + Streamlit webapp, analyze comments with AI (chat-audience toxicity, main conversation topics), and mask offensive/bad words so the presentation is safe for a university audience.

### Functional requirements

| ID | Requirement |
|----|-------------|
| FR-01 | **Async Twitch ingestion.** Connect to the real-time chat of a configurable Twitch streamer channel via Twitch IRC (`irc.twitch.tv`) and collect chat messages asynchronously. The ingestion layer must support dynamic (re)configuration so the system can adapt and start tracking a different streamer when the user changes the streamer from the UI. |
| FR-02 | **Twitch authentication.** Support Twitch developer app Client ID and bot OAuth token. Credentials are managed through `pydantic-settings`; documentation must include the student-facing registration steps. |
| FR-03 | **Configurable live chat UI.** Streamlet frontend lets the user enter any online streamer nickname or stream link from the UI; the system adapts and starts tracking that streamer's chat dynamically. Real-time messages are pushed via WebSocket; history is available via REST. |
| FR-04 | **Toxicity analysis.** AI analyzes chat comments and computes the toxicity level of the chat audience (aggregate score over time, per-message labels). |
| FR-05 | **Topic extraction.** AI defines the main topics of the chat conversation (keywords / topic clusters) and exposes them for visualization. |
| FR-06 | **Bad-word masking (strongest approach).** A masking layer sits in front of everything shown to students. It uses per-language profanity lists (EN, RU, PL, UKR) with regex matching that also catches ASCII pastes such as `boobs`, and falls back to AI-based masking for nuance. Masked text is what the Streamlit UI renders. |
| FR-07 | **Two LLM implementations.** A pluggable `LLMProvider` interface with two implementations:<br>• Implementation A — OpenAI API + Nvidia Nemotron API (API keys via `pydantic-settings`).<br>• Implementation B — free/open models served behind an OpenAI-compatible endpoint (e.g. vLLM / llama.cpp). |
| FR-08 | **Data storage.** Postgres (async driver `asyncpg`) stores raw messages, masked messages, toxicity scores, topics, streamer, user, and timestamps. |
| FR-09 | **Orchestration.** Airflow DAGs for scheduled jobs (e.g. daily chat aggregation / reports). Airflow runs on Python 3.14 if compatible; otherwise deferred to a later phase. |
| FR-10 | **Deployment.** The whole stack runs in Docker containers via Docker Compose, with structured logging (JSON to stdout) for all services. |

### Non-functional requirements

- **Language:** Python 3.14.
- **Package manager / linting:** `uv` + `Ruff`.
- **Architecture:** Clean Architecture + OOP style (non-Airflow code). Dependency injection via **Dishka**. Approximately 1 class per file in the clean-OOP parts.
- **Documentation style:** Google-format docstrings; type hints everywhere; no `from __future__ import annotations`.
- **Configuration / secrets:** `pydantic-settings` with environment variables and a `.env.example` template.
- **Testing:** `pytest` with coverage; coverage threshold defined in the plan (target 80%).
- **Git flow:** Trunk-based. `master` is the trunk. `feature/...`, `fix/...`, `docs/...` branches are PR'd + squash-merged into `master`. Commit messages are imperative, 1–3 sentences, capitalized, ending with a period.
- **Documentation:** Two separate documentations — one for people (in `/docs/`), one for AI agents (`AGENTS.md` → `/ai/main/`; agent skills in `/ai/skills/`). After each approved feature branch, refresh the code graph with **graphify** under `/ai/main/`.

### Out of scope for this iteration
- Usage cases 2 and 3 (future phases).
- Production cloud deployment (Docker Compose local demo only).
- Airflow if it proves incompatible with Python 3.14 (decision deferred).
