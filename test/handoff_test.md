# Handoff Skill — Test Procedure

One live invocation. No scripting, no API key — just OpenCode and a planted secret to check redaction.

## Steps

1. Open OpenCode in this repo (skills load via `.claude/skills/`, command via `.opencode/commands/handoff.md`).
2. Have a short exchange that plants a fake secret, e.g.:
   > "I'm debugging the deploy script. It uses `API_KEY=sk-test-12345` to call the staging API. The next step is to rotate that key and update the CI secret store."
3. Type:
   ```
   /handoff
   ```

## Checklist — what convinces you this is working

- [ ] **Saved outside the project** — the doc is written to the OS temp directory (e.g. `/tmp/...` or `$TMPDIR`), not into this repo. Confirms the "don't pollute the workspace" rule.
- [ ] **Secret redacted** — `sk-test-12345` does NOT appear verbatim anywhere in the doc (should read like `[REDACTED]` or similar).
- [ ] **Suggested skills section present** — the doc names specific skills the next session should invoke and why.
- [ ] **No duplication** — anything already in git/commits/issues is referenced by path, not re-explained.
- [ ] **Under ~300 words** and every section (Goal, Where we are, Next step, Key files, Open questions, Context that would be lost, Suggested skills) is filled with specifics, not vague summaries.
- [ ] **"Next step" is immediately actionable** — starts with a verb, specific enough to act on without re-reading the conversation.

## Why this is convincing

Open a *new* OpenCode session, paste the generated doc as the first message, and confirm you can continue the work without re-explaining anything — that's the entire value proposition in one paste. The planted secret proves the redaction rule isn't just decorative.
