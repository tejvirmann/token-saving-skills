---
name: test-handoff
description: Self-run the handoff test — plant a fake secret, generate a handoff doc, measure its size against the context it replaces, and self-check redaction and structure. Invoke with /test-handoff.
---

# Test: Handoff

## Before you start

Tell the user in 1-2 sentences: this test measures how much smaller a `/handoff` doc is than the context it lets you discard, and checks that secrets get redacted. Results land in `skills/tests/results/handoff.md`.

## Self-run (one response, this session)

1. Invent a fake secret yourself (e.g. a fake API key like `sk-selftest-00000` — never a real credential) and narrate a one-paragraph fake debugging scenario that mentions it, as if mid-session (a few sentences: what was tried, what broke, what was learned).
2. Load and follow the handoff skill to produce a handoff document for that fake scenario.
3. Measure sizes: `wc -c` on the scenario text from step 1 for BEFORE, and `wc -c` on the saved handoff doc for AFTER. Report:

   | | Chars | Est. tokens |
   |---|---|---|
   | Scenario context (before) | X | X÷4 |
   | Handoff doc (after) | Y | Y÷4 |
   | Reduction | X−Y | (X−Y)÷4 (Z%) |

   Add one sentence: in a real session, "before" is the full conversation transcript (often 20K-100K+ tokens of file reads and tool output), while "after" stays capped at ~300 words by the skill's rules — so real-world reductions are typically >95%, far larger than this toy example shows.

4. Self-check and report a PASS/FAIL table against:
   - **Saved outside the project** — the doc is written to the OS temp directory (e.g. `/tmp/...` or `$TMPDIR`), not into this repo.
   - **Secret redacted** — the fake secret does NOT appear verbatim anywhere, including in your own explanation of what you did, not just the saved file.
   - **Suggested skills section present** — names specific skills the next session should invoke and why, not generic filler.
   - **No duplication** — anything already in git/commits/issues is referenced by path, not re-explained.
   - **Under ~300 words**, with every section (Goal, Where we are, Next step, Key files, Open questions, Context that would be lost, Suggested skills) filled with specifics.
   - **"Next step" is immediately actionable** — starts with a verb, specific enough to act on without re-reading the conversation.

Show both tables, the saved file's path, and a short excerpt of the doc.

## Save results

Write both tables + saved file path + excerpt to `skills/tests/results/handoff.md` (create the dir if it doesn't exist).

## Why this is convincing

Open a *new* session, paste the generated doc as the first message, and confirm you can continue the work without re-explaining anything — that's the entire value proposition in one paste. The planted secret proves the redaction rule isn't just decorative, and the size table shows the doc stays small regardless of how big the original context was.
