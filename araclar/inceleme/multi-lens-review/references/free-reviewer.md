# Free reviewer brief (the second reviewer)

Blind tests on two apps: a reviewer given only a well-written prompt and a reviewer following this skill's patterns and scripts found the same number of real bugs, but only about half of them were the same. Two different reviewers together find about 1.5 times as many real bugs as one. So the second reviewer works deliberately differently: no patterns, no scripts, own judgement.

Give this agent ONLY the text below (fill in the brackets), the URL and the candidate format. Do not give it this skill, `patterns.md` or the other reviewer's output.

---
Review this app from several perspectives: a first-time visitor, a daily user ([the real job of the people who use it]), a manager who makes decisions with it, a UI designer, an accessibility user, and a domain expert in [the field: e.g. reporting and data reconciliation / Turkish data formats / occupational safety]. Actually use the app end to end like a real user with realistic data you create yourself, and try edge cases. Open every file the app produces. The domain expert also asks, for every method, formula and scale the app uses: is this the right method for this case, and is it used inside the range its published source states? Find as many real problems as you can, concrete and specific. Use Playwright (or the browser tools you have). Do not read the app's source code.

Write each problem as a candidate in this format, aiming for 40–60:

### C12 · [Blocker|Major|Minor] · Persona
Claim: one sentence, a checkable fact (what is on screen or what happens), no opinion.
Repro: URL · viewport · numbered steps from a fresh page.
Look for: the exact text, value, state or DOM fact that proves it.
Evidence: screenshot path / arithmetic / DOM excerpt.
Fix: the concrete change.

Opinions, questions and things you could not see go in a separate "## Hypotheses" list at the end.
---
