---
description: Self-run the cli-generator test — scaffold a CLI, execute it, and verify --help, --json, and exit codes
---
Run a self-contained test of the cli-generator skill, end to end, in this one response. You MUST invoke the skill named exactly `cli-generator` — do not substitute `customize-opencode` or any other skill.

1. Load the `cli-generator` skill and scaffold a CLI named `selftest` that manages a TODO list with `list`, `add`, and `search` commands. Use sensible defaults, don't ask clarifying questions.
2. Actually RUN what you built (don't just read the code):
   - `<tool> --help`
   - `<tool> add "test item"` then `<tool> list`
   - `<tool> list --json` piped through `python3 -m json.tool` to confirm valid JSON
   - `echo $?` after a success and after a deliberate failure (e.g. search for something absent)
3. Report a PASS/FAIL table: scaffolded in one shot, `--help` documents every command, `--json` is valid JSON, exit codes correct (0 success / 1 error), no extra dependencies needed beyond what's already on the machine.

Show the table and the raw command output with exit codes.
