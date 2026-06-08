# Graphify Skill — Live Test Result

Ran: `opencode run -m openrouter/anthropic/claude-sonnet-4.6 "/graphify skills/"`

## Checklist results

| Check | Result |
|---|---|
| All 4 sections (NODES/EDGES/CLUSTERS/ENTRY POINTS) in one shot | ✅ |
| Edges carry `(EXTRACTED\|INFERRED\|AMBIGUOUS)` confidence tags | ✅ — used both EXTRACTED and INFERRED appropriately (symlinks/loads marked EXTRACTED; a "may suggest" relationship marked INFERRED) |
| Nodes match reality | ✅ spot-checked — every listed file exists at the stated path with an accurate one-line purpose |
| Clusters are sensible groupings | ✅ grouped by *function* (Output-Compression, Context-Preservation, Codebase-Navigation, Code-Generation), not just alphabetically |
| Produced in one command vs. manual exploration | ✅ — would've taken 15+ file reads to assemble this by hand; one `/graphify` call did it |

## Raw output

```
## Knowledge Graph — `skills/`

### NODES
| Node | Purpose |
|---|---|
| skills/caveman/SKILL.md | Compresses AI output ~75% — rules, persistence, exception handling |
| skills/graphify/SKILL.md | Reads codebase and emits NODES/EDGES/CLUSTERS/ENTRY POINTS |
| skills/handoff/SKILL.md | Compacts a session into a structured <300-word handoff doc |
| skills/cli-generator/SKILL.md | Scaffolds bash/Python CLIs with --help, --json, typed exit codes |
| .opencode/commands/*.md | Slash-command stubs — delegate to skills |
| .claude/skills/* | Symlinks → skills/*/  |
| test/caveman_test.py | Automated test: word-count delta w/ vs w/o /caveman |
| test/results.md | Caveman test artifact: 549→196 words, 64% reduction |
| test/handoff_results.md | Live handoff run: 5/6 checks pass |
| README.md | Project overview, skill table, usage, install |

### EDGES (sample — full set tagged EXTRACTED/INFERRED)
.opencode/commands/caveman.md → skills/caveman/SKILL.md   [loads] (EXTRACTED)
.claude/skills/caveman → skills/caveman/SKILL.md          [symlink] (EXTRACTED)
test/caveman_test.py → skills/caveman/SKILL.md            [validates] (EXTRACTED)
skills/handoff/SKILL.md → skills/cli-generator/SKILL.md   [suggests in output] (EXTRACTED)
skills/handoff/SKILL.md → skills/caveman/SKILL.md         [may suggest] (INFERRED)

### CLUSTERS
Output-Compression:    caveman skill, command, test, results
Context-Preservation:  handoff skill, command, test, results
Codebase-Navigation:   graphify skill, command, test
Code-Generation:       cli-generator skill, command, test
Project Infrastructure: README.md

### ENTRY POINTS
skills/*/SKILL.md          — loaded for natural-language triggering
.opencode/commands/*.md    — literal /command triggers
test/caveman_test.py       — only executable; automated validation entry point
```

It also added a "Structural notes" section calling out the two activation paths
(`.claude/skills/` symlinks for NL triggering vs `.opencode/commands/` for typed
`/commands`), that all edges are declarative-markdown relationships (no real
imports/calls), and that test coverage is asymmetric — caveman has an automated
script, the other three only have manual checklists. All three observations are
accurate.

## Verdict

**Works exactly as designed.** One live command produced a structurally complete,
factually accurate map of the repo's current state — including infrastructure
created *during this session* (it picked up `test/handoff_results.md`, which
didn't exist when the skill was written). The EXTRACTED/INFERRED tagging added
to the skill is being used correctly, not just decoratively — it distinguished
directly-observed relationships (symlinks, explicit loads) from a pattern-based
guess (the "may suggest" cross-skill edge).
