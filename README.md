# Token-Saving Skills for OpenCode

Lightweight OpenCode skills that reduce token usage, improve context efficiency, and keep sessions sharp.

Each skill is a single `SKILL.md` file. Drop it in and use it — no build step, no dependencies.

---

## Skills

| Skill | Trigger | What it does | How it saves tokens | Source |
|-------|---------|-------------|-------------------|--------|
| [caveman](skills/caveman/SKILL.md) | `/caveman` | Switches the agent to terse, fragment-based output for the session | Strips filler, preamble, and trailing summaries — ~75% output reduction | [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman/blob/main/skills/caveman/SKILL.md) · [mattpocock/skills](https://github.com/mattpocock/skills/blob/main/skills/productivity/caveman/SKILL.md) |
| [handoff](skills/handoff/SKILL.md) | `/handoff` | Compresses the current session into a structured <300 word doc to resume in a new session | Eliminates re-reading long conversation history — one doc replaces the entire context window | [mattpocock/skills](https://github.com/mattpocock/skills/blob/main/skills/productivity/handoff/SKILL.md) · [video](https://youtu.be/dtAJ2dOd3ko) |
| [graphify](skills/graphify/SKILL.md) | `/graphify` | Maps the codebase into a text knowledge graph (nodes, edges, clusters, entry points) | Replaces repeated grep/file-read turns with one structured read | [safishamsi/graphify](https://github.com/safishamsi/graphify/blob/main/graphify/skill.md) |
| [cli-generator](skills/cli-generator/SKILL.md) | `/generate-cli <name>` | Scaffolds a minimal agent-native CLI with `--json` output and typed exit codes | Agent-parseable CLI output is cheaper than prose explanations across many turns | [printingpress.dev](https://printingpress.dev) · [mvanhorn/cli-printing-press](https://github.com/mvanhorn/cli-printing-press/blob/main/skills/printing-press/SKILL.md) (upstream skill is named `printing-press`) |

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

## Testing

Each skill gets one cheap, single-purpose test — designed so anyone with OpenCode can run it, see the result for themselves, and be convinced without burning many tokens. No multi-run suites; one comparison or one live invocation is enough to "see the power."

### Fastest path — type it and get a self-report

Each skill ships a paired self-test command — type it into OpenCode's prompt line and the agent runs the whole procedure itself, then reports a PASS/FAIL table inline. No script, no manual checklist-following:

```
/test-caveman         # runs the A/B itself, reports the word-count delta
/test-handoff         # plants a fake secret, generates the doc, self-checks redaction
/test-graphify        # maps the CURRENT directory — run it from any code repo, not just this one
/test-cli-generator   # scaffolds a CLI, then actually executes it and checks --help/--json/exit codes
```

These are the same checks described below, just packaged so you don't have to drive them by hand. The detailed procedures and checklists (`test/*_test.md`) remain useful if you want to verify a step yourself or understand exactly what "convincing" means for each skill.

### caveman — automated before/after ([test/caveman_test.py](test/caveman_test.py))

Measures word-count reduction across 2 prompts. Runs each one twice via `opencode run` (plain vs `/caveman <prompt>`) in fresh sessions, then writes a side-by-side comparison. No API key — uses your existing OpenCode auth.

```bash
python3 test/caveman_test.py

# If your default OpenCode model doesn't support tool use (needed to load skills):
OPENCODE_TEST_MODEL=openrouter/anthropic/claude-sonnet-4.6 python3 test/caveman_test.py
```

```
[1/2] Explain what a React hook is...
  normal... 283 words
  caveman... 120 words
  saved=58%
...
Total: 549 → 196 words  (64% reduction)

Results saved to test/results.md
```

`test/results.md` contains the full word-count table plus the actual response text for each side — read them side by side and judge for yourself.

### handoff — single invocation + checklist ([test/handoff_test.md](test/handoff_test.md))

Plant a fake secret in conversation, run `/handoff`, then check: did it save outside the project, redact the secret, and include a "suggested skills" section? Open the doc in a fresh session and confirm it resumes the work with zero re-explaining.

### graphify — single invocation + checklist ([test/graphify_test.md](test/graphify_test.md))

Run `/graphify skills/` against this repo's small `skills/` directory — four folders, one file each, easy to verify by eye. Check that NODES/EDGES/CLUSTERS/ENTRY POINTS all appear in one shot, with every edge tagged EXTRACTED/INFERRED/AMBIGUOUS, and spot-check a few nodes against the real files.

### cli-generator — single invocation + run-it ([test/cli_generator_test.md](test/cli_generator_test.md))

Run `/generate-cli testtool`, then actually execute what it built: `--help`, `--json` (pipe through `jq`/`json.tool` to confirm it parses), and check exit codes. The proof is running the output, not reading it.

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
