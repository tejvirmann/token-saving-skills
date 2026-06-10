---
name: printing-press
description: Scaffolds a minimal agent-native CLI tool from a name or API description. Produces bash or Python with --help, exit codes, and --json output. Invoke with /printing-press <name>.
---

# Printing Press

When `/printing-press <name>` is typed, scaffold a minimal, agent-native CLI tool.

## What to produce

Generate a CLI with this structure:

```
<name>/
  <name>.sh       # main CLI entrypoint (bash) or <name>.py (python)
  README.md       # usage, install, commands
  commands/       # one file per subcommand (if > 3 commands)
```

Default to **bash** for simple tools, **Python** for tools needing JSON, HTTP, or structured data.

## Rules

- Start with the smallest useful thing. One command is fine.
- Every command must have: `--help`, exit codes (0 = success, 1 = error), and JSON output when `--json` is passed.
- No dependencies unless unavoidable. Prefer stdlib.
- Output is readable by humans AND parseable by agents.
- Name commands as verbs: `list`, `get`, `create`, `delete`, `search`.

## Workflow

1. Ask: what does this CLI do? (one sentence)
2. Ask: what are the 2-3 most common operations?
3. Scaffold those commands. Stop there — don't generate speculative extras.
4. Print the file tree, then write the files.

## Example

```
/printing-press notes
```

Generates a `notes` CLI with `list`, `add`, `search` commands backed by a local text file.

## Variants

`/printing-press <name>` — interactive, asks clarifying questions first  
`/printing-press <name> from <url>` — reverse-engineer a CLI from an API docs URL  
`/printing-press <name> --dry-run` — print the plan without writing files

## Install

```bash
# Per-project (native)
mkdir -p .opencode/skills/printing-press
cp SKILL.md .opencode/skills/printing-press/SKILL.md

# Global (native)
mkdir -p ~/.config/opencode/skills/printing-press
cp SKILL.md ~/.config/opencode/skills/printing-press/SKILL.md
```

`.claude/skills/printing-press/SKILL.md` also works — OpenCode reads Claude-compatible skill paths directly.

For `/printing-press` to work as a literal typed command (not just natural-language triggering), also add `.opencode/commands/printing-press.md` — see [.opencode/commands/](../../.opencode/commands/).
