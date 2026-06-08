# CLI Generator Skill — Live Test Result

Ran (in a scratch dir, `/tmp/cli-gen-test`):
```
opencode run -m openrouter/anthropic/claude-sonnet-4.6 \
  "/generate-cli testtool — it manages a list of TODOs. Commands: list, add, search. \
   Don't ask me clarifying questions, just scaffold it now with sensible defaults using bash."
```

## ⚠️ Finding: the wrong skill loaded

The output shows:
```
→ Skill "customize-opencode"
```
**Not** `cli-generator`. Despite typing the literal `/generate-cli` trigger (which should hit `.opencode/commands/generate-cli.md` → "load the cli-generator skill"), the agent loaded a different skill — likely a built-in OpenCode skill matched by natural-language description rather than the typed-command path. This is exactly the ambiguity the plan flagged as a risk: OpenCode's skill system resolves by description-matching, and a generic phrase like "scaffold ... using bash" can out-compete a project-local skill's description for the agent's attention even when a literal `/command` was typed.

## What got built vs. what the skill specifies

| Spec requirement (from `skills/cli-generator/SKILL.md`) | What was actually produced |
|---|---|
| `<name>/<name>.sh` or `.py` + `README.md` + `commands/` if >3 cmds | ❌ single file `testtool/testtool`, no extension, no README |
| `--help` flag | ✅ works (prints usage) |
| `--json` output when passed | ❌ ignored — `list --json` printed plain text, not JSON |
| Exit codes 0 = success, 1 = error | ⚠️ untested by the agent itself; spot check below |
| Commands named as verbs (`list`, `add`, `search`) | ✅ matches |

## Smoke test (run by the agent itself, then verified independently)

```
$ ./testtool help            → usage text, exit 0
$ ./testtool list            → "No TODOs yet..."
$ ./testtool add "Buy groceries"  → "Added TODO #1: Buy groceries"
$ ./testtool list            → table of 4 TODOs
$ ./testtool search bug      → finds "Fix the login bug"
$ ./testtool search UNIT     → case-insensitive match works
$ ./testtool --help          → exit=0, prints usage (lucky alias, not the spec'd flag)
$ ./testtool list --json     → exit=0, but prints plain text — NOT valid JSON
```

The CLI that got built is *functional and well-made* — working subcommands, case-insensitive search, sensible storage via `$TESTTOOL_FILE` — it's just not the agent-native, `--json`/exit-code-typed CLI our skill defines. It reads like a perfectly good generic "scaffold me a bash CLI" result, not a `cli-generator`-skill result.

## Verdict

**Inconclusive on the skill itself — conclusive on a triggering gap.** We can't say whether `cli-generator`'s actual rules produce a good CLI, because they never ran. What we *can* say: the `.opencode/commands/generate-cli.md` thin wrapper did not reliably route to the `cli-generator` skill in this run — natural-language description-matching picked a different skill instead. To make this skill (and its test) trustworthy, the trigger path needs hardening — e.g. making the command body more forceful ("You MUST invoke the skill named exactly `cli-generator` — do not substitute any other skill"), or renaming to avoid colliding with OpenCode's own `customize-opencode` skill's matching territory.
