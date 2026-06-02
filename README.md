# Token-Saving Skills for OpenCode

Lightweight OpenCode skills that reduce token usage, improve context efficiency, and keep sessions sharp.

Each skill is a single `SKILL.md` file. Drop it in and use it — no build step, no dependencies.

---

## Skills

| Skill | Trigger | What it does | How it saves tokens | Source |
|-------|---------|-------------|-------------------|--------|
| [caveman](skills/caveman/SKILL.md) | `/caveman` | Switches the agent to terse, fragment-based output for the session | Strips filler, preamble, and trailing summaries — ~75% output reduction | [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) · [mattpocock/skills](https://github.com/mattpocock/skills/tree/main/skills/productivity/caveman) |
| [handoff](skills/handoff/SKILL.md) | `/handoff` | Compresses the current session into a structured <300 word doc to resume in a new session | Eliminates re-reading long conversation history — one doc replaces the entire context window | [mattpocock/skills](https://github.com/mattpocock/skills/tree/main/skills/productivity/handoff) · [video](https://youtu.be/dtAJ2dOd3ko) |
| [graphify](skills/graphify/SKILL.md) | `/graphify` | Maps the codebase into a text knowledge graph (nodes, edges, clusters, entry points) | Replaces repeated grep/file-read turns with one structured read | [safishamsi/graphify](https://github.com/safishamsi/graphify) |
| [cli-generator](skills/cli-generator/SKILL.md) | `/generate-cli <name>` | Scaffolds a minimal agent-native CLI with `--json` output and typed exit codes | Agent-parseable CLI output is cheaper than prose explanations across many turns | [printingpress.dev](https://printingpress.dev) · [mvanhorn/cli-printing-press](https://github.com/mvanhorn/cli-printing-press) |

---

## How to use each skill

**caveman**
```
/caveman          # terse mode on
/caveman ultra    # telegraphic — absolute minimum words
/caveman off      # back to normal
```
Before: *"Sure! I'd be happy to help. Let me take a look at the code. The issue is that the function returns undefined because the async call isn't awaited."*
After: *"Missing `await`. Add before the async call."*

---

**handoff**
```
/handoff
```
Generates a structured doc: Goal → Where we are → Next step → Key files → Open questions → Context that would be lost. Offers to save as `HANDOFF.md`. Paste it at the top of your next session.

---

**graphify**
```
/graphify                # full project graph
/graphify src/auth/      # graph for a specific directory
/graphify deps           # dependency graph only
/graphify calls          # call graph only
```
Output shows nodes (files/symbols), edges (imports/calls), clusters (logical groups), and entry points — without reading every file individually.

---

**cli-generator**
```
/generate-cli notes                        # interactive scaffolding
/generate-cli notes from https://api.example.com/docs   # reverse-engineer from API docs
/generate-cli notes --dry-run              # preview plan only
```
Produces a bash or Python CLI with `--help`, `--json`, and typed exit codes so agents can parse output efficiently in future turns.

---

## Install

### Per-project
```bash
mkdir -p .opencode/skills/<skill-name>
cp skills/<skill-name>/SKILL.md .opencode/skills/<skill-name>/SKILL.md
```

### Global
```bash
mkdir -p ~/.config/opencode/skills/<skill-name>
cp skills/<skill-name>/SKILL.md ~/.config/opencode/skills/<skill-name>/SKILL.md
```

Replace `<skill-name>` with `caveman`, `handoff`, `graphify`, or `cli-generator`.
