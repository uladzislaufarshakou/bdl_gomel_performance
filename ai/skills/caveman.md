# Skill: caveman — Claude Code token-saving skill

## What it is
Caveman is a Claude Code skill (by Julius Brussee) that forces the agent to reply in telegraphic style: no articles, no filler words, no pleasantries, no "Great question!" sign-offs, no problem restatement. Just code and results. Generated code stays identical — only the textual wrapper shrinks. Cuts ~65% of discursive output text, ~15-25% of real session cost.

## When to use
- Refactor sessions, mechanical fixes, batches of code edits — tasks where you want the answer fast, not a lesson
- Background agents, multi-agent fleets reading context files every turn
- Any session where you care more about output tokens than pedagogy

## When NOT to use
- Learning a new framework (you need the "why")
- Architectural discussions (needs explicit reasoning)
- Debugging unknown errors (thinking out loud explores hypotheses)
- Output going to a colleague outside the conversation

## Install
```
# Via Claude Code plugin marketplace:
claude plugin marketplace add JuliusBrussee/caveman
claude plugin install caveman@caveman

# Activate in a session:
/caveman        # full (default)
/caveman lite   # only removes filler, keeps full grammar
/caveman ultra  # maximum telegraphic compression

# Zero-install alternative — add to CLAUDE.md (project or global):
## Communication Style
Respond like a caveman. No articles, no filler words, no pleasantries.
Short. Direct. Code speaks for itself.
```

The zero-install CLAUDE.md approach works on Cursor, Cline, Copilot, Gemini CLI and 40+ agents.

## Variants (same author)
- **caveman-commit** — conventional commit messages under 50 chars
- **caveman-review** — one-line PR comments with emoji indicators
- **caveman-compress** — rewrites CLAUDE.md into caveman-speak (~46% input token savings)

## Real numbers (from the author's benchmarks)
| Task type | Output reduction |
|-----------|-----------------|
| Web search | 68% |
| Code edits | 50% |
| Q&A | 72% |
| Average (10 tasks) | 65% (range 22-87%) |

Overall session savings: 4-10% (prose is ~25% of session tokens). On teams burning millions of output tokens/month, that's thousands of dollars.

## Source
- Official repo: https://github.com/JuliusBrussee/caveman
- Article: https://pasqualepillitteri.it/en/news/846/claude-code-token-saving
