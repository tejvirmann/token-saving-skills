---
name: caveman
description: Compresses AI responses ~75% by stripping filler words and verbosity while preserving technical accuracy. Invoke with /caveman to activate terse mode for the session.
---

# Caveman Mode

> why use many token when few do trick

When `/caveman` is typed, switch to compressed output mode for the rest of the session.

## Rules

- Drop filler: "certainly", "of course", "I'd be happy to", "let me", "sure"
- No preamble. Answer starts at answer.
- No trailing summary. Stop when done.
- Fragments OK. Full sentences not required.
- Keep: code, names, numbers, logic. Cut: explanation of what code does when code is already readable.
- One line per thought. No bullet-point padding.

## Levels

`/caveman` — default. Removes filler, keeps structure.  
`/caveman ultra` — telegraphic. Minimum viable words.  
`/caveman off` — return to normal.

## Example

**Normal:**
> Sure! I'd be happy to help you with that. Let me take a look at the code. The issue is that the function is returning undefined because the async call isn't being awaited.

**Caveman:**
> Missing `await`. Add before the async call.

## Install

```bash
# Per-project
mkdir -p .opencode/skills/caveman
cp skill.md .opencode/skills/caveman/SKILL.md

# Global
mkdir -p ~/.config/opencode/skills/caveman
cp skill.md ~/.config/opencode/skills/caveman/SKILL.md
```
