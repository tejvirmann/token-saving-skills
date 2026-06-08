---
description: Self-run the graphify test against the current directory — works in any code repo, not just this one
---
Run a self-contained test of the graphify skill against the CURRENT directory (`.`). This command is portable — it targets wherever you are, so run it from inside any real code repo (this one or your own).

1. Load and follow the graphify skill to map `.`.
2. Self-check and report a PASS/FAIL table against:
   - All four sections appear in one shot: NODES, EDGES, CLUSTERS, ENTRY POINTS
   - Every edge ends in a confidence tag: (EXTRACTED|INFERRED|AMBIGUOUS)
   - Spot-check at least 3 listed nodes — actually read or glob those paths and confirm they exist with the stated purpose
   - Clusters group by function/purpose, not alphabetically

Show the table, then the raw graph output.
