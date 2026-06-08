# Graphify Skill — Test Procedure

One `graphify .` run, then prove the saved graph answers structural questions without any further file reads.

**Requires:** Python 3.10+ and `graphify` CLI installed (`uv tool install graphifyy` / `pipx install graphifyy` / `pip install graphifyy`). Works in any real code repo — targets wherever you are.

## Steps

1. Open OpenCode from inside a code repo (this one or any of your own).
2. Type:
   ```
   /graphify .
   ```
   The agent runs `graphify .` via bash. Watch for the tool to write `graphify-out/`.

3. Confirm the output files exist:
   ```bash
   ls -lh graphify-out/
   ```
   Expect: `GRAPH_REPORT.md`, `graph.json`, `graph.html` — all non-empty.

4. Open `graphify-out/graph.html` in a browser — you get a clickable, filterable visualization of the whole graph.

5. Ask a structural question **without** pointing at any source files:
   ```
   What are the 3 most important modules in this codebase and how do they connect?
   ```
   The agent should answer from `graphify-out/GRAPH_REPORT.md` only — zero additional file reads.

## Checklist — what convinces you this is working

- [ ] `graphify .` ran without errors (non-zero exit or missing output = fail)
- [ ] `graphify-out/GRAPH_REPORT.md` exists and is non-empty
- [ ] `graphify-out/graph.json` exists and is non-empty
- [ ] `graphify-out/graph.html` opens in a browser and shows a real interactive graph
- [ ] The structural question was answered without reading any source files — agent cited the graph report, not individual files
- [ ] Re-running `graphify .` a second time is fast (incremental cache — only re-processes changed files)

## Why this is convincing

Zero LLM tokens were spent building the graph — it's AST parsing all the way down. The graph persists in `graphify-out/` and survives session restarts. Open a new OpenCode session tomorrow and ask a structural question: the agent reads `GRAPH_REPORT.md` and answers immediately, at effectively zero cost. That's "build once, query forever" — the actual mechanism, not a claim.

Compare: the previous pure-LLM version of this skill would re-read every file from scratch on every session. The token cost was the same as manual exploration, just consolidated into one turn. This version's graph build cost is a one-time investment.
