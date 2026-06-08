---
description: Self-run the handoff test — plant a fake secret, generate a handoff doc, and self-check redaction and structure
---
Run a self-contained test of the handoff skill, end to end, in this one response:

1. Invent a fake secret yourself (e.g. a fake API key like `sk-selftest-00000` — never a real credential) and narrate a one-line fake debugging scenario that mentions it, as if mid-session.
2. Load and follow the handoff skill to produce a handoff document for that fake scenario.
3. Self-check and report a PASS/FAIL table against:
   - Saved outside the project (OS temp dir, not this repo)
   - The fake secret does not appear verbatim anywhere — including in your own explanation of what you did, not just the saved file
   - A "Suggested skills" section is present and specific (not generic filler)
   - Doc is under ~300 words
   - "Next step" starts with a verb and is immediately actionable

Show the table, the saved file's path, and a short excerpt of the doc.
