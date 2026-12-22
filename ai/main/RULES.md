# Rules for AI agents — bdl-gomel-performance

Mandatory conventions. Read before writing or modifying code.

## Language & toolchain
- Python 3.14 (`.python-version`).
- Dependency management: `uv`.
- Linting/formatting: `Ruff` (`ruff check`, `ruff format`).
- Testing: `pytest` + `pytest-cov` (coverage threshold 80%).
- Secrets: `pydantic-settings` via environment variables (`.env.example` template).

## General code rules
- **Do not** use `from __future__ import annotations`.
- Non-Airflow code follows **Clean Architecture + OOP style**.
- Dependency injection via **Dishka**.
- **~1 class per file** in Clean OOP parts (`domain/`, `infrastructure/`, `application/`).
- Prefix interface class names with `I`. Name the module after the base name in snake_case. For example, define `IClient` in `application/ports/client.py` and name the concrete adapter `TwitchClient`.
- Document every public module/class/function with **Google-format docstrings**.
- Every `__init__.py` must have a package-level Google-format docstring and `__all__: list = []` populated with exported names.
- Use public package exports for imports across layers and in entry points. Use short relative imports between modules and subpackages within a layer.
- Use **type hints everywhere** (functions, methods, attributes, return types).

## Commit messages
- Imperative style, 1–3 sentences.
- Start with a capital letter, end with a period.
- Example: `Add Twitch IRC client with reconnection handling.`

## Git flow
- Trunk = `master`.
- Work on `feature/...`, `fix/...`, or `docs/...` branches.
- PR + squash merge into `master` after review, testing, and approval.

## Testing
- Unit tests for domain, masking, LLM providers (mocks).
- Integration tests for repository + ingestion against test containers.
- `pytest` must pass; coverage >= 80%.

## Validate before review
Before pushing a branch or opening a PR, the agent must run and pass all of the following:
- `uv sync`
- `uv run ruff check`
- `uv run ruff format --check`
- `uv run pytest`
- `docker compose config`
- `docker compose build` — all service images must build successfully

Note: `docker compose up` app containers (api, worker, web) will error in Phase 0 because their CMD entrypoints (`presentation.fastapi_app.main`, `streamlit_app/app.py`, `worker`) are Phase 5 deliverables. Infra (postgres, redis) is healthy. `docker compose up` without errors is a Phase 5 validation, not Phase 0.

Only after all validation passes may the branch be pushed and a PR opened.

## Git hooks
Hooks are managed by **pre-commit** (config in `.pre-commit-config.yaml`). Activate them once per clone:

```
uv sync              # ensures .venv exists
uv run pre-commit install
```

- `pre-commit`: runs `ruff check`, `ruff format`, and `graphify update` (refreshes code graph under `ai/main/graphify-out/`). Blocks the commit on failure.

## After each feature branch
- Run **graphify** on the code; store the graph under `/ai/main/graphify-out/`. **This is the very last step of every developed feature**, after tests pass and the branch is approved/merged (also handled by the `pre-push` hook).
- Refresh `/ai/main/PROJECT.md` and `/ai/main/RULES.md` if conventions changed.
