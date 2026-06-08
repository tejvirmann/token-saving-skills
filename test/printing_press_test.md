# Printing Press Skill — Test Procedure

One live invocation, then you actually run what it built. The proof is in execution, not in reading the scaffold.

## Steps

1. Open OpenCode in this repo (skills load via `.claude/skills/`, command via `.opencode/commands/generate-cli.md`).
2. Type:
   ```
   /generate-cli testtool
   ```
   Answer its 1-2 clarifying questions briefly (e.g. "manages a list of TODOs" / "list, add, search").
3. Once it's scaffolded, run the generated tool yourself:
   ```bash
   ./testtool/testtool.sh --help
   ./testtool/testtool.sh list --json
   ```
   (swap `.sh` for `.py` if it generated Python)

## Checklist — what convinces you this is working

- [ ] **Scaffolded in one shot** — file tree printed, then files written, no back-and-forth beyond the 1-2 setup questions.
- [ ] **`--help` works** and documents every command.
- [ ] **`--json` produces valid, parseable JSON** — pipe it through `| python3 -m json.tool` (or `jq`) and confirm it doesn't error.
- [ ] **Exit codes are correct** — `echo $?` after a success returns `0`, after a deliberate error (e.g. searching for something that doesn't exist) returns `1`.
- [ ] **No unnecessary dependencies** — check the generated file/README; it should run with what's already on your machine (bash/stdlib Python), nothing to `pip install`/`npm install` for the basic commands.

## Why this is convincing

Don't just read the generated code — execute it. A working `--help`, valid `--json` output, and correct exit codes prove the skill produced something an *agent* could call in a future session and parse reliably, not just a plausible-looking stub. That's the entire pitch: agent-native output beats prose explanations turn after turn.
