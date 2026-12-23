# AI Agent Documentation — bdl-gomel-performance

## Communication style
Telegraph. Short. Direct. No apologies. No filler. No pleasantries. State facts only.

Entry point for AI agents working on this project.

## Navigation
- Project description & tech stack: `/ai/main/PROJECT.md`
- Mandatory coding conventions: `/ai/main/RULES.md`
- Agent skills: `/ai/skills/` (see `step-develop.md` to start developing the next planned/custom feature).
- People-facing documentation: `/docs/`
- Requirements: `/docs/REQUIREMENTS.md`
- Implementation plan: `/docs/PLAN.md`

## How to work here
1. Read `/ai/main/PROJECT.md` and `/ai/main/RULES.md` before writing code.
2. Implement one feature at a time on a `feature/...`, `fix/...`, or `docs/...` branch (trunk = `master`).
3. Follow the conventions in `RULES.md`: Python 3.14, Clean Architecture + OOP, Dishka DI, ~1 class per file, Google-format docstrings, type hints everywhere, no `from __future__ import annotations`, `uv` + `Ruff`, `pytest` + coverage. Use the `I` prefix on interface classes and the base name for their modules, as in `IClient` in `client.py`. Every `__init__.py` has a package-level Google-format docstring and `__all__: list = []`.
4. Validate before review: run `uv sync`, `uv run ruff check`, `uv run ruff format --check`, `uv run pytest`, `docker compose config`, and `docker compose build`. All must pass.

Note: `docker compose up` app containers error in Phase 0 (entrypoints are Phase 5). `docker compose up` without errors is Phase 5 validation, not Phase 0.
5. Write commit messages in imperative style, 1–3 sentences, capitalized, ending with a period.
6. Push branch and open PR against `master` only after all validation passes.
7. Squash-merge into `master` after review, testing, and approval.
8. After each approved feature branch, refresh the code graph with **graphify** and store it under `/ai/main/`.

## Active phase
See `/docs/PLAN.md` for the current phase and its deliverables. **Phase 3 — Storage layer** is merged into `master`. The active phase is **Phase 4 — LLM providers and bad-word masking**.
