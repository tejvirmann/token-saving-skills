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
```

## Rules

- Be specific. No vague summaries.
- "Next step" must be actionable — start with a verb.
- If a file is unchanged and stable, omit it.
- Keep the whole doc under 300 words.
- After generating, offer to save it as `HANDOFF.md` in the project root.

## Usage

```
/handoff
```

The agent reads the current conversation, open files, and git status, then fills in the template.

## Install

```bash
# Per-project
mkdir -p .opencode/skills/handoff
cp skill.md .opencode/skills/handoff/SKILL.md

# Global
mkdir -p ~/.config/opencode/skills/handoff
cp skill.md ~/.config/opencode/skills/handoff/SKILL.md
```
