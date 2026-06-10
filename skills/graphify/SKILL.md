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

1. Check if `graphify-out/graph.json` exists.
2. If yes — answer from the graph using the CLI below. Do not read individual source files for questions the graph already answers.
3. If no — build the graph first (see above), then answer from it.

All of these are local, instant, zero-LLM-cost lookups against `graphify-out/graph.json` — no file reads needed:

- `graphify query "<question>"` — natural-language structural question. BFS traversal from the best-matching node(s), returns the relevant subgraph (nodes + edges), capped at `--budget` tokens (default 2000). Use `--dfs` to trace one path deeply instead of broadly.
- `graphify explain "<name>"` — what is this thing and what's directly connected to it (source location, type, community, all in/out edges with relation labels).
- `graphify path "<A>" "<B>"` — is there a connection between A and B, and how (shortest-path chain of edges)?
- `graphify affected "<name>"` — what depends on / would break if this changes (reverse traversal; `--relation` and `--depth` to tune scope).

For a first read of the whole codebase (overview, key modules, surprising connections), read `graphify-out/GRAPH_REPORT.md` instead — it's a pre-written summary of the same graph.

## Staleness and rebuild

The tool caches internally — just re-run `graphify <path>` and it only re-processes changed files. If the graph looks stale after a large refactor, delete `graphify-out/` and re-run for a clean build.

## Cleanup

`graphify-out/` is generated output (gitignore it). To remove it entirely:
```bash
rm -rf graphify-out/
```
Re-running `/graphify .` afterward does a fresh full build (no cache to resume from).

To also remove the installed `graphify` skill files from any agent platforms, use `graphify uninstall --purge` instead — this deletes `graphify-out/` too.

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
