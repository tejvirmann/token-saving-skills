---
name: test-caveman
description: Self-run the caveman A/B test — answer one question normally, then in caveman mode, and report the word-count delta. Invoke with /test-caveman.
---

# Test: Caveman

## Before you start

Tell the user in 1-2 sentences: this test measures output-token reduction from `/caveman` mode by comparing word counts for the same prompt answered normally vs. in caveman mode. Results land in `skills/tests/results/caveman.md`.

## Self-run (one response, this session)

1. Answer this question in your normal style: "Explain what a React hook is and when you'd use useState vs useReducer."
2. Load and follow the caveman skill, and answer the SAME question again in caveman mode.
3. Count words in each answer and report a table: words before, words after, percent reduction, plus one sentence on whether the caveman answer lost any meaningful information.

The word count is the entire point — don't skip it or eyeball it.

## Save results

Write the table + the one-line verdict to `skills/tests/results/caveman.md` (create the dir if it doesn't exist).

## What "passing" looks like

- Caveman response is meaningfully shorter (>40% word reduction is a good sign).
- No loss of code, names, numbers, or logic — only filler/preamble/trailing-summary cut.

## Automated alternative (multi-session, no API key)

`skills/tests/caveman/caveman_test.py` runs 2 prompts twice each via `opencode run` (a fresh session each time — plain vs `/caveman <prompt>`) and writes the same comparison to `skills/tests/results/caveman.md`:

```bash
python3 skills/tests/caveman/caveman_test.py

# If your default OpenCode model doesn't support tool use (needed to load skills):
OPENCODE_TEST_MODEL=openrouter/anthropic/claude-sonnet-4.6 python3 skills/tests/caveman/caveman_test.py
```

`skills/tests/results/caveman.md` contains the full word-count table plus the actual response text for each side — read them side by side and judge for yourself.
