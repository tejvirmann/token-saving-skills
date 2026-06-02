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
  <A> → <B>  [<relationship>]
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
  src/api/routes.ts → src/auth/session.ts  [uses: validateSession]
  src/api/routes.ts → src/db/client.ts  [uses: query]

CLUSTERS
  auth: session.ts, middleware.ts
  api: routes.ts, handlers.ts

ENTRY POINTS
  src/api/routes.ts — Express app mounts here
```

## Install

```bash
# Per-project
mkdir -p .opencode/skills/graphify
cp skill.md .opencode/skills/graphify/SKILL.md

# Global
mkdir -p ~/.config/opencode/skills/graphify
cp skill.md ~/.config/opencode/skills/graphify/SKILL.md
```
