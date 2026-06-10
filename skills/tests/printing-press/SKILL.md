---
name: test-printing-press
description: Self-run the printing-press test — build a CLI once, execute it, and measure the before/after token cost for a repeated task. Invoke with /test-printing-press.
---

# Test: Printing Press

## Before you start

Tell the user in 1-2 sentences: this test scaffolds a small CLI once, then measures the token cost of reading SKILL.md files vs. reading the CLI's `--json` output for the same query, plus the breakeven point. Results land in `skills/tests/results/printing-press.md`.

Run end-to-end in one response. You MUST use the skill named exactly `printing-press`.

**The task under test:** "list all skills in this repo with their names and trigger commands" — a realistic repeated query.

## Self-run (one response, this session)

1. **Measure BEFORE cost:** run `wc -c skills/*/SKILL.md` and sum the totals. That's how many chars an LLM reads from disk per call to answer this without a CLI. Divide by 4 for an estimated token count.

2. **Build the CLI once:** use `printing-press` to scaffold a CLI named `skills-list` with one command — `list` — that reads `skills/*/SKILL.md` and outputs `[{name, trigger}]` as `--json`. No clarifying questions, sensible defaults.

3. **Run and verify it:**
   ```bash
   ./skills-list/skills-list.sh --help
   ./skills-list/skills-list.sh list --json | python3 -m json.tool
   echo $?
   ```
   (swap `.sh` for `.py` if Python was generated)

4. **Measure AFTER cost:** pipe the `--json` output through `wc -c`. Divide by 4 for tokens.

5. Report a PASS/FAIL table:
   - Scaffolded in one shot — file tree printed, then files written, no back-and-forth beyond setup
   - `--help` works and documents every command
   - `--json` produces valid, parseable JSON
   - Exit codes correct — `0` on success, `1` on a deliberate error
   - No unnecessary dependencies — runs with what's already on the machine (bash/stdlib Python)

   Plus the cost table:

   | | Chars | Est. tokens |
   |---|---|---|
   | Reading SKILL.md files (per call, no CLI) | X | X÷4 |
   | Reading CLI output (per call, with CLI) | Y | Y÷4 |
   | CLI build cost (one-time) | — | ~1,500 |
   | **Breakeven** | | **1,500 ÷ (before−after) calls** |

## Save results

Write both tables to `skills/tests/results/printing-press.md` (create the dir if it doesn't exist).

## Why this is convincing

Don't just read the generated code — execute it and measure it. A working `--help`, valid `--json`, correct exit codes, and a concrete breakeven number prove the skill produces something an *agent* can call cheaply in future turns, not just a plausible-looking stub.

## Cleanup after testing

Remove the scaffolded test tool: `rm -rf skills-list/`.
