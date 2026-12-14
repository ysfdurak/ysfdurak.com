# Bug patterns that real reviews keep finding

Distilled from 102 findings that an independent verifier reproduced in two production apps (an ergonomics assessment tool and a time-study tool), plus earlier blind tests on five more apps. Each pattern says what goes wrong, why it hides, and exactly how to test it. Run through all of them in live mode; in snapshot mode, turn the ones you cannot test into questions.

Patterns marked **[auto]** are probed by `scripts/explore.py`; still look at its output and confirm by hand.

---

## A. Values that do not travel

**A1 · A change does not reach every screen that uses it.** A value updated in one place (a re-measurement, an edited record, a new status) still shows the old value on a map, a summary table, a score, a PDF or an export. *Why it hides:* each screen is tested alone. *Test:* change one value, then visit every screen, report and export that shows it; reload and check again.

**A2 · Before/after compares different things.** An improvement is computed across different methods, units, periods or populations ("OWAS AC3 → RULA 2 improved"). *Test:* for every before → after, delta, % change or "improved" label, check both sides use the same method, unit and basis.

**A3 · The same number differs between screens.** One count or score shown in two places is computed twice and drifts ("2 insufficient" in a list, "1 insufficient + 1 not computable" on the detail page). *Test:* write down every number that appears on more than one screen; compare.

**A4 · Written rule ≠ applied rule.** Help text says one rule ("≥120 min → continuous") and the code applies another. *Test:* take each rule stated in help, tooltips or method notes, build one case that sits on the boundary, check the result.

## B. Numbers that do not add up

**B1 · Result cannot be rebuilt from its inputs.** The headline result does not equal what the screen's own inputs give (mean × factors ≠ standard; parts ≠ total). Often caused by hidden overlaps, double counting or a different formula convention. *Test:* recompute every result from the inputs shown; write the arithmetic. If it does not reconcile, look for overlapping records, partial periods, hidden items.

**B2 · Partial items counted as whole.** An incomplete cycle, week, batch or order is included in averages, variation and flags as if complete. *Test:* stop a recording or entry mid-way; see whether statistics change as if a full item was added.

**B3 · Overlaps counted twice.** Records or intervals that overlap in time are summed. *Test:* create two overlapping records; check totals and whether the app warns.

**B4 · Formula convention not stated.** Percent of what? (allowance ×(1+p) vs ÷(1−p); share of visitors vs of pageviews; ratio vs excess). *Test:* for every percentage, find the denominator on screen; if it is not stated and two conventions are plausible, it is a finding.

**B5 · Rounding and display drift.** Same value shows 6.65 in an export and 6.6 on screen; payback 2.5 months shown as "3 months". *Test:* compare displayed values with exported raw values.

## C. Input that is silently changed

**C1 · Out-of-range values are clamped or dropped without a message.** −90° becomes 0, −300 cost becomes nothing, 30-hour shift accepted. *Why it hides:* the screen looks calm. **[auto]** *Test:* for every numeric field try −1, 0, a value just above the plausible maximum, a huge value, a decimal with the "other" separator; check the field value after blur and the result.

**C2 · Impossible combinations accepted.** Task time longer than the shift, more workers than the station, a due date in the past, a cycle number 99999. *Test:* combine two fields so that each is valid alone but the pair is impossible.

**C3 · Invalid setting keeps the old result silently.** The field shows the new bad value while results still use the previous one. *Test:* enter an invalid setting; compare the field, the summary line and the result.

**C4 · Example values saved as real data.** Forms open pre-filled with sample values and can be saved untouched; hand-offs from another screen fill some fields and leave sample values in the rest. *Test:* open each form and save without typing; follow each "analyse this" hand-off and check which fields really came from the source.

**C5 · Duplicates and collisions accepted.** Same name, same code, same import twice, overlapping time ranges. *Test:* create the same thing twice; import the same file twice.

## D. Language and wording

**D1 · Text in the wrong language.** Untranslated labels, toasts, status lines after switching language, and most often in **exports**: CSV headers, Excel sheet text, PDF footnotes, file names. **[auto]** *Test:* switch to the second language, visit every screen, download every file and search its text.

**D2 · Language switch loses place or data.** Switching language returns to the home page or clears a half-filled form. **[auto, partial]** *Test:* switch language in the middle of a task.

**D3 · Same thing, different names.** One method, step, status or action has two names across screens or between UI and export. *Test:* list the nouns per screen; look for synonyms.

**D4 · Internal notes shown to users.** Developer notes, "until X is available", TODO-style limitations in reports. *Test:* read every help line and report footnote as a customer would.

**D5 · Claims the screen cannot back.** "Reviewed by the assessor" with no assessor; "11 most used methods" counting one method twice. *Test:* for every claim in copy, check what on screen supports it.

**D6 · Pluralisation and number formats.** "1 actions", "%75" in English, dd/mm/yyyy for a US reader, comma decimals in one place and dots in another.

## E. Dialogs, focus and keyboard

**E1 · Escape does not close dialogs; focus does not return.** **[auto]** *Test:* open every dialog, press Escape, check it closed and where focus went.

**E2 · Dialogs without accessible names, or hidden under sticky headers at phone width.** *Test:* read the accessibility tree; open each dialog at 390 px.

**E3 · Focus lost on re-render.** Leaving a field re-renders the block and the next click or keystroke is lost. *Test:* type in a field, press Tab, type again; click the next field right after editing one.

**E4 · Actions that do not change their state.** "+ Add" stays "+ Add" after adding, so the same thing is added twice. *Test:* do each action twice.

## F. Status and workflow rules

**F1 · Approval without the conditions approval needs.** Approved with no approver, with insufficient data, or still editable after approval. *Test:* try to approve in the worst state.

**F2 · Comparisons of unrelated things.** "Compare before/after" accepts two studies with nothing in common and headlines a % change. *Test:* compare two unrelated items.

**F3 · Fresh-start states.** Buttons for "selected item" shown when nothing exists; demo or tour text pointing to controls with another name. *Test:* clear storage and walk through as a first-time visitor.

## G. Layout at phone width

**G1 · Navigation or tables wider than the screen.** Tabs or table columns off-screen with no scroll cue; long unbroken names stretching the page. **[auto]** *Test:* 390 px, every tab; paste a 300-character name without spaces.

**G2 · Small targets.** Links and checkboxes below 24 × 24 px. **[auto]**

---

## How to use this list

- Reviewer: after the persona tasks, go through A–G. For each pattern either write a candidate with a repro, or note "checked, nothing found" in the test log. Patterns A and B find the most serious bugs; spend time there.
- Verifier: the patterns tell you what "Look for" means; they never replace reproducing the candidate yourself.
