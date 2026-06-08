---
name: graphify
description: Builds a persistent knowledge graph of the codebase using AST parsing — zero LLM tokens during build. Run once, reuse forever. Reads graphify-out/GRAPH_REPORT.md instead of grepping files. Invoke with /graphify.
---

# Graphify

Wraps the `graphify` CLI (`pip install graphifyy`) to build a persistent, AST-based knowledge graph. Code structure is extracted programmatically — zero LLM tokens spent on the build. The saved graph is then read instead of grepping or reading files one-by-one.

## On `/graphify` or when asked about codebase structure

Run these steps via bash tool calls:

### 1. Ensure the tool is installed
```bash
which graphify 2>/dev/null || { which uv 2>/dev/null && uv tool install graphifyy || pip install graphifyy; }
```

### 2. Build or update the graph
```bash
graphify .
```
Replace `.` with a specific path if the user specified one (e.g. `graphify src/auth/`).

The tool writes three files:
- `graphify-out/GRAPH_REPORT.md` — highlights: key concepts, surprising connections, suggested queries — **read this first**
- `graphify-out/graph.json` — the full graph, queryable for specific node/edge/path lookups
- `graphify-out/graph.html` — browser-viewable visualization; tell the user to open it

The tool handles its own incremental cache — safe to re-run; only re-processes files that changed since the last run.

### 3. Read the report and summarize
After the build, read `graphify-out/GRAPH_REPORT.md` and give the user a 2-3 sentence summary of what the graph found — key modules, notable connections, anything surprising. Then tell them they can ask structural questions without further file reads.

## Using the graph instead of grepping

**Before reading multiple source files or running grep to answer a structural or navigational question:**

1. Check if `graphify-out/GRAPH_REPORT.md` exists.
2. If yes — read it and answer from the graph. Do not read individual source files for questions the graph already answers (what imports what, where X is defined, which modules cluster together, entry points).
3. If no — build the graph first, then read the report.

Use `graphify-out/graph.json` for targeted lookups the report doesn't cover (e.g. exact callsites of a specific function, all edges from a specific node).

## Staleness and rebuild

The tool caches internally — just re-run `graphify <path>` and it only re-processes changed files. If the graph looks stale after a large refactor, delete `graphify-out/` and re-run for a clean build.

## Install

**Prerequisite — install the `graphify` CLI once:**
```bash
uv tool install graphifyy    # recommended: handles PATH automatically
# or: pipx install graphifyy
# or: pip install graphifyy  (may need PATH setup on Mac/Linux)
```

**Skill file locations (drop this SKILL.md into one of these):**
```
.opencode/skills/graphify/SKILL.md      (project, OpenCode native)
~/.config/opencode/skills/graphify/SKILL.md  (global)
.claude/skills/graphify/SKILL.md        (Claude-compat path — what this repo symlinks to)
```

For the `/graphify` literal typed command, also add `.opencode/commands/graphify.md` — see [.opencode/commands/](../../.opencode/commands/).

**Tip:** `graphify install --platform opencode` generates an official SKILL.md with a `references/` sidecar for deeper queries — use that for production installs.
