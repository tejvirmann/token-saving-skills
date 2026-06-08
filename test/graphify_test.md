# Graphify Skill — Test Procedure

One live invocation against a directory you can verify by eye. No scripting needed.

**Portability note:** graphify needs an actual codebase to map — it has nothing to show in an empty directory or a non-code project. So this test isn't tied to this repo: run it from inside *any* code repo you have locally (including this one).

## Steps

1. Open OpenCode from inside a code repo (this one works — skills load via `.claude/skills/`, command via `.opencode/commands/graphify.md` — but so does any repo of your own once the skill is installed).
2. Type:
   ```
   /graphify .
   ```
   or, for a smaller/more bounded sample inside this repo specifically:
   ```
   /graphify skills/
   ```
   (4 skill folders, one file each — small enough that the output is easy to eyeball against reality)

## Checklist — what convinces you this is working

- [ ] **All four sections present** in one shot: `NODES`, `EDGES`, `CLUSTERS`, `ENTRY POINTS` — no follow-up turns needed to fill gaps.
- [ ] **Confidence tags on edges** — each edge line ends in `(EXTRACTED|INFERRED|AMBIGUOUS)`, and EXTRACTED edges correspond to things you can verify directly (e.g. an actual reference between two files), not guesses dressed up as facts.
- [ ] **Nodes match reality** — spot-check 2-3 listed nodes against the actual files in `skills/` (`caveman/SKILL.md`, `handoff/SKILL.md`, etc.) and confirm the one-line purpose is accurate.
- [ ] **Clusters are sensible groupings**, not just an alphabetical re-listing of the same four files.

## Why this is convincing

Count the turns: mapping `skills/` manually would take at minimum 4 file reads plus a turn to synthesize relationships — 5+ round trips. `/graphify skills/` does it in one. Time or token-count that single command against how long the same map would take you to assemble by hand with `grep`/`Read`, and the savings are the whole pitch — made concrete with a directory small enough that you can verify every claim in the output yourself.
