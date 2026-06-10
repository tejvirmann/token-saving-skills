---
name: test-graphify
description: Self-run the graphify test — install the CLI if needed, build the graph, verify graphify-out/ was created, and measure the before/after cost of answering a structural question via graphify query/explain/path instead of grepping. Invoke with /test-graphify.
---

# Test: Graphify

Run from inside any real code repo (this one or any of your own).

## Before you start

Tell the user in 1-2 sentences: this test builds the graph (zero LLM tokens), then measures how many chars you'd normally read/grep to answer a structural question vs. the chars returned by `graphify query`/`explain`/`path` for the same question. Results land in `skills/tests/results/graphify.md`.

## Self-run (one response, this session)

1. Check if `graphify` is installed: `which graphify 2>/dev/null || echo NOT_FOUND`. If not found, install it: `uv tool install graphifyy || pip install graphifyy`.
2. Run `graphify .` via bash to build the graph for the current directory.
3. Verify the output: `graphify-out/GRAPH_REPORT.md`, `graph.json`, and `graph.html` all exist and are non-empty.
4. Pick a real node from the report's "God Nodes" list and run:
   - `graphify explain "<that node>"` — confirm it returns source location, type, community, and edges.
   - `graphify query "<a real structural question about this codebase>"` — confirm it returns a relevant subgraph.
   - `graphify path "<node A>" "<node B>"` — confirm it returns a path or a clear "no path found".
5. **Measure BEFORE/AFTER for the query in step 4:**
   - BEFORE: identify the file(s) you'd have to open/grep to answer that same question without graphify (the file containing the node, plus files containing its direct edges from `explain`'s output). `wc -c` those files and sum.
   - AFTER: `wc -c` the `graphify query`/`explain` output from step 4.
   - Report:

     | | Chars | Est. tokens |
     |---|---|---|
     | Reading source files (before) | X | X÷4 |
     | `graphify query`/`explain` output (after) | Y | Y÷4 |
     | Reduction | X−Y | (X−Y)÷4 (Z%) |
     | Graph build cost (one-time) | — | 0 (AST-only, `Token cost: 0 input · 0 output`) |

6. Report a PASS/FAIL table:
   - graphify CLI was available (installed or already present)
   - `graphify .` ran without errors
   - `graphify-out/GRAPH_REPORT.md`, `graph.json`, `graph.html` all exist and are non-empty
   - `graphify explain` returned node details with no source-file reads
   - `graphify query` returned a relevant subgraph with no source-file reads
   - `graphify path` ran and returned a result (path or "no path found")

Show both tables plus the actual `explain`/`query`/`path` output.

## Save results

Write both tables + CLI output to `skills/tests/results/graphify.md` (create the dir if it doesn't exist).

## Why this is convincing

Zero LLM tokens were spent building the graph — it's AST parsing all the way down (`Token cost: 0 input · 0 output` in the report). The graph persists in `graphify-out/` and survives session restarts. Every follow-up question after the build is a local, instant CLI lookup against `graph.json` — no grepping, no re-reading files, no LLM cost, as the before/after table shows.

## Cleanup after testing

If `graphify-out/` didn't exist before this test (i.e. you only ran it to verify the skill, not because you wanted a graph for this repo), remove it: `rm -rf graphify-out/` (see [skills/graphify/SKILL.md](../../graphify/SKILL.md#cleanup)).
