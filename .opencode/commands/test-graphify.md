---
description: Self-run the graphify test — install the CLI if needed, build the graph, verify graphify-out/ was created, and confirm structural questions can be answered from the saved graph without grepping
---
Run a self-contained test of the graphify skill, end to end, in this one response. Run this from inside any real code repo.

1. Check if `graphify` is installed: `which graphify 2>/dev/null || echo NOT_FOUND`. If not found, install it: `uv tool install graphifyy || pip install graphifyy`.
2. Run `graphify .` via bash to build the graph for the current directory.
3. Verify the output: check that `graphify-out/GRAPH_REPORT.md` and `graphify-out/graph.json` both exist and are non-empty.
4. Read `graphify-out/GRAPH_REPORT.md` and answer: "What are the 3 most important modules in this codebase and how do they connect?" — do NOT read any source files to answer; use only the graph.
5. Report a PASS/FAIL table:
   - graphify CLI was available (installed or already present)
   - `graphify .` ran without errors
   - `graphify-out/GRAPH_REPORT.md` exists and is non-empty
   - `graphify-out/graph.json` exists and is non-empty
   - The structural question was answered using only the graph file (no source-file reads)

Show the table and the answer to the structural question.
