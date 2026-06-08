---
description: Token-saving test for printing-press — build once, measure the before/after input cost for a repeated task
---
Run this end-to-end in one response. You MUST use the skill named exactly `printing-press`.

**The task under test:** "list all skills in this repo with their names and trigger commands" — a realistic repeated query.

1. **Measure BEFORE cost:** Run `wc -c skills/*/SKILL.md` and sum the totals. That's how many chars an LLM reads from disk per call to answer this task without a CLI. Divide by 4 for an estimated token count.

2. **Build the CLI once:** Use `printing-press` to scaffold a CLI named `skills-list` with one command — `list` — that reads `skills/*/SKILL.md` and outputs `[{name, trigger}]` as `--json`. No clarifying questions, sensible defaults.

3. **Measure AFTER cost:** Run `./skills-list/skills-list.sh list --json` (or `.py`). Run `echo "$output" | wc -c` on the result. That's how many chars the LLM needs to read per call going forward. Divide by 4 for tokens.

4. **Report:**

| | Chars | Est. tokens |
|---|---|---|
| Reading SKILL.md files (per call, no CLI) | X | X÷4 |
| Reading CLI output (per call, with CLI) | Y | Y÷4 |
| CLI build cost (one-time) | — | ~1,500 |
| **Breakeven** | | **1,500 ÷ (before−after) calls** |
