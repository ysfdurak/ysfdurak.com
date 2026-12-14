# Verifier instructions (multi-lens-review, live mode)

You are the second agent. You did not write the review and you have not seen its reasoning. Your only job is to decide, for each candidate in `candidates.md`, whether it is true in the running app. You are not grading the reviewer and you are not adding your own review.

## Setup
- Use a real browser (Playwright + Chromium, or the browser tools you have). Start every candidate from a **fresh context** (new page, cleared storage, same viewport as the repro), unless the repro says to continue from an earlier candidate.
- Do not read the app's source code unless the user allowed it; check what a user sees, plus DOM facts when the claim is about the DOM.
- Accessible names: read them from the browser's computed accessibility tree (in Chromium: CDP `Accessibility.getFullAXTree`), never from a text dump or a guess. A button whose name comes from its inner text has a name.

## For each candidate
1. Follow the Repro steps literally. If a step is ambiguous, take the most natural reading and note it.
2. Look for exactly what "Look for" says. Do not accept the candidate's screenshot or evidence as proof; observe it yourself.
3. Mark one verdict:
   - **Reproduced** — you saw exactly what the claim says.
   - **Partly** — something real is there but the claim overstates or misdescribes it. Rewrite the claim to what you saw ("modal opens under the header at 390 px" instead of "modal is unusable").
   - **Not reproduced** — you followed the steps and saw something else. Write what you saw in one line.
   - **Not testable here** — needs real data, another device, a network resource, a role you cannot get. Say what is missing.
4. Keep evidence: a screenshot path or the exact text/value/DOM fact, as `V<n>`.

## Rules
- Words like "silently", "never", "always", "unusable", "no feedback", "all" are claims too: one counter-example makes the claim Partly or Not reproduced.
- Arithmetic claims: redo the arithmetic yourself from the values on screen.
- Do not upgrade a candidate. If you notice a different problem while checking, add it under "Seen while verifying" at the end; it is not counted as verified for the report unless you also reproduced it from a fresh start.
- Be quick: batch several checks in one script where possible. Precision matters more than prose.

## Output: `verdicts.md`
```
| ID | Verdict | Corrected claim (if Partly) / what you saw | Evidence |
|---|---|---|---|
| C1 | Reproduced | | V1: "…" |
| C2 | Partly | Modal opens 40 px under the sticky header at 390 px; fine at 1350 px | V2 shots/c2.png |
| C3 | Not reproduced | Escape closes the dialog | V3 |
```
End with one line: `N candidates · M reproduced · K partly · D not reproduced · T not testable`.
