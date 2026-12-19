# Skill: step-develop

## Purpose
Trigger the development of any feature — whether it is the next planned item from `/docs/PLAN.md` or a custom feature requested by the user. This is the entry skill for starting implementation work on this project.

## When to invoke
- The user says "implement the next part of the plan", "start Phase N", "build <feature>", or asks to develop anything custom.
- A PR has been approved and merged into `master`, and the next feature branch needs to be started.

## How to run (the step-develop flow)
1. **Read the plan.** Open `/docs/PLAN.md` and identify the current phase and its next undone deliverable. If the user requested a custom feature, clarify its scope and record it as a new item (or a new phase) before proceeding.
2. **Create a branch.** From `master` (trunk), create a `feature/...` branch for the work. Name it descriptively, e.g. `feature/twitch-ingestion`, `feature/streamlit-ui`.
3. **Implement.** Follow `/ai/main/RULES.md`: Python 3.14, Clean Architecture + OOP, Dishka DI, ~1 class per file, Google-format docstrings, type hints everywhere, no `from __future__ import annotations`. Every `__init__.py` has a package-level Google-format docstring and `__all__: list = []`.
   Prefix interface class names with `I` and use the snake_case base name for their modules. Define `IClient` in `application/ports/client.py` and place implementations such as `TwitchClient` in infrastructure.
4. **Lint & format.** Run `ruff check` and `ruff format --check` (or `ruff format` to fix). Fix all findings. Verify new and renamed interfaces follow the class and module naming rule.
5. **Test.** Write/extend tests under `tests/`. Run `pytest` with coverage (`pytest-cov`); enforce the 80% coverage threshold.
6. **Validate before review.** Run `uv sync`, `ruff check`, `ruff format --check`, `pytest`, `docker compose config`, and `docker compose build`. All must pass before proceeding.

Note: `docker compose up` app containers error in Phase 0 (entrypoints are Phase 5). `docker compose up` without errors is Phase 5 validation.
7. **Commit.** Commit on the feature branch with an imperative message in 1–3 sentences. Capitalize the first word and end with a period. Example `Add Twitch EventSub client with reconnection handling.`
8. **Push & PR.** Push the branch and open a PR against `master` using `gh pr create`. Request review.
8. **After approval + squash merge into master.** The work is done.
9. **At the very end: refresh the graph.** Run **graphify** on the updated code and store the graph artifact under `/ai/main/`. Refresh `/ai/main/PROJECT.md` and `/ai/main/RULES.md` if conventions changed. This is the final step of every developed feature.

## Output expected
A reviewed, tested, squash-merged feature on `master`, with the code graph refreshed under `/ai/main/`.

## Related
- `/docs/PLAN.md` — the phased implementation plan (source of planned features).
- `/ai/main/RULES.md` — mandatory coding conventions.
- `/ai/main/PROJECT.md` — project description.
