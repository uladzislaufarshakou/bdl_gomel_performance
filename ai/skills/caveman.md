# Skill: caveman debugging

## What it is
"Caveman debugging" (a.k.a. `printf` debugging) is the practice of inserting temporary `print()` statements into code to observe runtime values and execution flow, then removing them once the issue is found. Kernighan's classic: *"The most effective debugging tool is still careful thought, coupled with judiciously placed print statements."*

## When to use
- A test fails and you can't see the intermediate values
- You need to confirm a hypothesis about where data goes wrong
- You're in an environment without a working debugger
- Quick sanity checks during development (FastAPI endpoints, Streamlit callbacks, analysis services)

## How to use (manual — the "caveman" way)
```python
# 1. Label your output (never print bare values)
print(f"DEBUG analysis_service: streamer={streamer}, message_count={len(messages)}")

# 2. Print before and after transformations
print(f"DEBUG masking: input={raw_text[:50]}...")
masked = masker.mask(raw_text)
print(f"DEBUG masking: output={masked[:50]}...")

# 3. Binary search on the code path — put one print in the middle
# 4. Clean up: remove all prints once the bug is fixed
```

## How to use (semi-automated — Wilma, DataDog)
Instead of editing source, define probes in a `wilma.toml` config file; Wilma injects them into bytecode at runtime:

```toml
# wilma.toml
[probes]
"application/services/analysis_service.py:12" = "print(f'DEBUG: streamer={streamer}')"
```

Then run:
```
wilma python -m pytest
```

Probes live outside source files, so there's no risk of leaving debug prints in production — just delete/comment the `wilma.toml` entry when done.

## How to use (production-grade — structlog)
This project uses `structlog` JSON logging to stdout for all services (see Phase 0). Prefer structured log statements over raw `print()` for anything that might persist:

```python
import structlog

log = structlog.get_logger()
log.debug("analysis_service.processing", streamer=streamer, count=len(messages))
```

## Related
- `/ai/skills/rtk.md` — compresses shell output so caveman/print debugging sessions cost fewer tokens.
