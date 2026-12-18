# Skill: rtk (Rust Token Killer)

## What it is
RTK is a single Rust binary CLI proxy that sits between shell commands and your AI agent's reading of their output. It filters and compresses command output (git status, pytest, ruff, find, grep, etc.) before the agent reads it, cutting terminal-output noise and saving context tokens. Overhead is < 20 ms per command; unrecognized commands pass through untouched (always safe).

## What it does (filtering strategies)
| Strategy | What it does |
|----------|--------------|
| Smart filtering | Removes noise: comments, whitespace, boilerplate |
| Grouping | Aggregates by directory, error type, rule |
| Truncation | Keeps relevant context, removes redundancy |
| Deduplication | Merges repeated log lines with counters |

Example: `rtk ls -la` compresses `ls -la` into a compact tree (`644 file.txt 824B`) instead of the full 11-line porcelain output.

## When to use
- Running `git status`, `git diff`, `git log` — compact stat format
- Running `pytest` / `ruff` / `cargo test` — groups results, shows failures only
- Running `find` / `rg` / `grep` — groups matches by file, truncates long lines
- Any noisy shell command whose raw output drowns the agent context

## How to use
```
# Install (one Rust binary, zero deps):
cargo install --git https://github.com/rtk-ai/rtk rtk
# or download from https://rtk-ai.app/

# Check it works:
rtk --version

# Run any command through rtk:
rtk git status
rtk pytest
rtk ruff check .
rtk ls -la

# View savings dashboard:
rtk gain

# Unrecognized commands pass through unchanged (safe fallback).
```

## Caveats (read before relying on it)
- RTK only filters **bash/shell command output**. Built-in agent tools (Read, Grep, Glob) bypass it.
- Compression is an editorial judgment — it can hide the exact line a test failed on. If output seems too terse, rerun the command without rtk.
- Reported token savings are estimates (`bytes / 4`), not bill reductions.

## Related
- `/ai/skills/caveman.md` — lightweight print-based debugging companion.
