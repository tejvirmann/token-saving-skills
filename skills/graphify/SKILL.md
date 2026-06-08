---
name: graphify
description: Maps a codebase into a lightweight text knowledge graph (nodes, edges, clusters, entry points) so you can navigate structure without grepping. Invoke with /graphify.
---

# Graphify

When `/graphify` is typed, map the codebase into a lightweight knowledge graph printed as text. No grepping needed.

## What to produce

Read the project files and output:

```
NODES
  <file or symbol> — <one-line purpose>
  ...

EDGES
  <A> → <B>  [<relationship>] (EXTRACTED|INFERRED|AMBIGUOUS)
  ...

CLUSTERS
  <group name>: <file1>, <file2>, ...
  ...

ENTRY POINTS
  <file/function> — <why it's an entry point>
```

## Rules

- Nodes = files, exported functions, key types/classes
- Edges = imports, calls, extends, uses
- Tag every edge by confidence: EXTRACTED (seen directly in import/call), INFERRED (pattern-based guess, e.g. naming convention), AMBIGUOUS (low confidence, needs verification) — an honest audit trail beats a confident wrong one
- Clusters = logical groups (auth, db, api, ui, utils)
- Entry points = CLI commands, route handlers, main(), exports used externally
- Skip: test files, generated files, lock files (unless asked)
- If the codebase is large, focus on the directory or module the user specifies

## Variants

`/graphify` — full project graph (summarized for large repos)  
`/graphify <path>` — graph for a specific file or directory  
`/graphify deps` — dependency graph only (what imports what)  
`/graphify calls` — call graph only (what calls what)

## Example output

```
NODES
  src/auth/session.ts — manages user session tokens
  src/api/routes.ts — defines HTTP route handlers
  src/db/client.ts — database connection pool

EDGES
  src/api/routes.ts → src/auth/session.ts  [uses: validateSession] (EXTRACTED)
  src/api/routes.ts → src/db/client.ts  [uses: query] (EXTRACTED)
  src/auth/session.ts → src/auth/middleware.ts  [related by naming] (INFERRED)

CLUSTERS
  auth: session.ts, middleware.ts
  api: routes.ts, handlers.ts

ENTRY POINTS
  src/api/routes.ts — Express app mounts here
```

## Install

```bash
# Per-project (native)
mkdir -p .opencode/skills/graphify
cp SKILL.md .opencode/skills/graphify/SKILL.md

# Global (native)
mkdir -p ~/.config/opencode/skills/graphify
cp SKILL.md ~/.config/opencode/skills/graphify/SKILL.md
```

`.claude/skills/graphify/SKILL.md` also works — OpenCode reads Claude-compatible skill paths directly.

For `/graphify` to work as a literal typed command (not just natural-language triggering), also add `.opencode/commands/graphify.md` — see [.opencode/commands/](../../.opencode/commands/).
