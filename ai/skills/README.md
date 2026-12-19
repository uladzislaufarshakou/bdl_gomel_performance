# Agent skills — bdl-gomel-performance

This directory stores skills (custom instructions/tooling guidance) for AI agents working on this project.

Add skill files here as needed. Each skill should be a self-contained `.md` file describing a capability, convention, or procedure relevant to this codebase (e.g. "Twitch EventSub client skill", "Dishka provider skill", "Streamlit UI skill").

The root `AGENTS.md` points to `/ai/main/` for project description and rules; `/ai/skills/` holds the skills inventory.

Available skills:
- `step-develop.md` — triggers development of any feature (custom or planned, next part of `/docs/PLAN.md`) and runs the full step-develop flow, ending with a graphify graph refresh under `/ai/main/` and `/ai/main/graphify-out/`.
- `rtk.md` — Rust Token Killer: compress shell command output to save AI agent context tokens.
- `caveman.md` — Claude Code skill: forces telegraphic agent responses (no filler, no pleasantries) to cut output tokens.
