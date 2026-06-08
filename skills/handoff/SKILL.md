---
name: handoff
description: Compacts the current session into a structured handoff document so the next session can resume immediately without re-reading conversation history. Invoke with /handoff.
---

# Handoff

When `/handoff` is typed, generate a compact handoff document so the next session can resume without losing context.

## What to produce

Output a markdown block with this structure:

```markdown
## Handoff — <date>

### Goal
<one sentence: what we're trying to accomplish>

### Where we are
<current state — what's done, what's in progress>

### Next step
<the exact next action to take — specific enough to act on immediately>

### Key files
<list only files actively in play — path and one-line purpose>

### Open questions
<decisions not yet made, blockers, unknowns>

### Context that would be lost
<anything not in code or git history: decisions made, things ruled out, why>

### Suggested skills
<skills the next session should invoke, and why>
```

## Rules

- Be specific. No vague summaries.
- "Next step" must be actionable — start with a verb.
- If a file is unchanged and stable, omit it.
- Keep the whole doc under 300 words.
- Don't duplicate content already captured elsewhere (PRDs, plans, issues, commits, diffs) — reference it by path or URL instead.
- Redact secrets, API keys, passwords, tokens, and PII before writing anything to disk.
- Save to the OS temp directory, not the project workspace — then tell the user the path.

## Usage

```
/handoff
```

The agent reads the current conversation, open files, and git status, then fills in the template.

## Install

```bash
# Per-project (native)
mkdir -p .opencode/skills/handoff
cp SKILL.md .opencode/skills/handoff/SKILL.md

# Global (native)
mkdir -p ~/.config/opencode/skills/handoff
cp SKILL.md ~/.config/opencode/skills/handoff/SKILL.md
```

`.claude/skills/handoff/SKILL.md` also works — OpenCode reads Claude-compatible skill paths directly.

For `/handoff` to work as a literal typed command (not just natural-language triggering), also add `.opencode/commands/handoff.md` — see [.opencode/commands/](../../.opencode/commands/).
