# Bug patterns that real reviews keep finding

Distilled from 102 findings that an independent verifier reproduced in two production apps (an ergonomics assessment tool and a time-study tool), plus earlier blind tests on five more apps. Each pattern says what goes wrong, why it hides, and exactly how to test it. Run through all of them in live mode; in snapshot mode, turn the ones you cannot test into questions.

Patterns marked **[auto]** are probed by `scripts/explore.py`; still look at its output and confirm by hand.

---

## A. Values that do not travel

**A1 · A change does not reach every screen that uses it.** A value updated in one place (a re-measurement, an edited record, a new status) still shows the old value on a map, a summary table, a score, a PDF or an export. *Why it hides:* each screen is tested alone. *Test:* change one value, then visit every screen, report and export that shows it; reload and check again.

**A2 · Before/after compares different things.** An improvement is computed across different methods, units, periods or populations ("OWAS AC3 → RULA 2 improved"). *Test:* for every before → after, delta, % change or "improved" label, check both sides use the same method, unit and basis.

**A3 · The same number differs between screens.** One count or score shown in two places is computed twice and drifts ("2 insufficient" in a list, "1 insufficient + 1 not computable" on the detail page). *Test:* write down every number that appears on more than one screen; compare.

**A4 · Written rule ≠ applied rule.** Help text says one rule ("≥120 min → continuous") and the code applies another. *Test:* take each rule stated in help, tooltips or method notes, build one case that sits on the boundary, check the result.

**A5 · A record moved elsewhere leaves its references behind.** Archiving, moving to another store or soft-deleting a record hides everything linked to it (a blocker on an archived task disappears) or makes validation fail for every later save ("blocker task must be in the same project" after the first save). *Why it hides:* the first save after load works; only the second one fails. *Test:* create or wait for data old enough for the archive/expiry rule, then save three unrelated changes in a row and reload; check linked items (blockers, dependencies, comments) still show.

**A6 · A derived result is not recomputed when an upstream switch changes.** Turning a step off, changing a parameter or a mode keeps the old cached summary, still marked OK, and exports it. *Test:* disable each upstream step or change its setting; every dependent summary must change or show an error, never stay green with old values.

**A7 · Undo works from appearance, not from a record.** A tool that reverses its own change (unmask, restore, revert) decides by how a value looks, so it also changes values it never touched and misses small ones. *Test:* reverse the untouched output and compare it with the whole source, including parts nobody selected; then add a phone number, a quantity, a year, a percentage, a small amount and a total, and reverse again.

**A8 · Availability is recorded but nobody asks it.** Leave, resignation, scrapped or closed records live in one screen while the planner, router or rota in another keeps assigning them. *Why it hides:* each screen is right on its own. *Test:* record a leave and a leaving date, then look for that person in every schedule, suggestion and back-up list for those days.

**A9 · Deactivating rewrites the past.** Retiring a person, device or topic removes its history from totals, demand rates and earlier points of a trend. *Test:* note totals and the trend table, deactivate the busiest record, compare: past values must not move.

## B. Numbers that do not add up

**B1 · Result cannot be rebuilt from its inputs.** The headline result does not equal what the screen's own inputs give (mean × factors ≠ standard; parts ≠ total). Often caused by hidden overlaps, double counting or a different formula convention. *Test:* recompute every result from the inputs shown; write the arithmetic. If it does not reconcile, look for overlapping records, partial periods, hidden items.

**B2 · Partial items counted as whole.** An incomplete cycle, week, batch or order is included in averages, variation and flags as if complete. *Test:* stop a recording or entry mid-way; see whether statistics change as if a full item was added.

**B3 · Overlaps counted twice.** Records or intervals that overlap in time are summed. *Test:* create two overlapping records; check totals and whether the app warns.

**B4 · Formula convention not stated.** Percent of what? (allowance ×(1+p) vs ÷(1−p); share of visitors vs of pageviews; ratio vs excess). *Test:* for every percentage, find the denominator on screen; if it is not stated and two conventions are plausible, it is a finding.

**B5 · Rounding and display drift.** Same value shows 6.65 in an export and 6.6 on screen; payback 2.5 months shown as "3 months". *Test:* compare displayed values with exported raw values.

**B6 · A placeholder value merges different things.** Unmatched lookups filled with one constant ("Not in list", "Unknown", "Other") become one group, so two unknown people read as one person in a ranking. *Test:* make two keys fail the lookup; check that grouped and exported results keep them apart.

**B7 · Unknown shown as zero or "none".** Missing input gives "0", "no overruns", "no problems found", or a partial total presented as the result. *Why it hides:* the screen looks better than the truth. *Test:* blank one cell, then delete one source file; read every "0", "none" and "OK" on screen and in the report. Also compare the warning counter on clean and damaged data: if it goes down when data gets worse, it counts the wrong thing.

**B8 · Rounding at a limit contradicts the verdict.** "LI = 1.00" beside "risk increased". *Test:* for each threshold, enter a value just above and just below it; the number shown must explain the verdict.

**B9 · The "rest" group has a wrong name.** A count computed as a difference ("12 text boxes and images") hides items that could not be read. *Test:* put one broken item in the file and see where it is counted.

## C. Input that is silently changed

**C1 · Out-of-range values are clamped or dropped without a message.** −90° becomes 0, −300 cost becomes nothing, 30-hour shift accepted. *Why it hides:* the screen looks calm. **[auto]** *Test:* for every numeric field try −1, 0, a value just above the plausible maximum, a huge value, a decimal with the "other" separator; check the field value after blur and the result.

**C2 · Impossible combinations accepted.** Task time longer than the shift, more workers than the station, a due date in the past, a cycle number 99999. *Test:* combine two fields so that each is valid alone but the pair is impossible.

**C3 · Invalid setting keeps the old result silently.** The field shows the new bad value while results still use the previous one. *Test:* enter an invalid setting; compare the field, the summary line and the result.

**C4 · Example values saved as real data.** Forms open pre-filled with sample values and can be saved untouched; hand-offs from another screen fill some fields and leave sample values in the rest. *Test:* open each form and save without typing; follow each "analyse this" hand-off and check which fields really came from the source.

**C5 · Duplicates and collisions accepted.** Same name, same code, same import twice, overlapping time ranges. *Test:* create the same thing twice; import the same file twice.

**C5 · Date order and number separators guessed wrong.** ISO text "2026-11-02" read day-first as 11 February; "1,000" in an English UI read as 1.0; the screen shows a calm, wrong value. *Test:* in each UI language type and import ISO dates, dd.mm.yyyy dates, "1,000", "1.000" and "1,5"; check the parsed value shown back and the filter result count.

**C6 · Template sample rows can overwrite real data.** A download template carries sample rows with real-looking IDs and today's date; uploading it unchanged silently replaces real records. *Test:* download every import template and upload it untouched into a workspace with data; nothing real may change.

**C7 · Untouched fields change.** Opening and saving alters data nobody selected (durations +24 h, long integers losing digits, wrong encoding). *Test:* select nothing or one field, export, and diff everything else against the source.

**C8 · A harmless name on a destructive action.** "Load example" wipes a filled form without asking while "Clear" does ask. *Test:* fill the form, then press every button that could replace content, including examples, imports and language or page refresh.

**C9 · Sample data leaks into the user's work.** After loading your own data, settings, ledgers, answers or warnings still come from the sample. *Test:* start on the sample, load your own file, then search every panel and export for sample values.

**C10 · A hint spreads to its neighbour.** A unit, currency or heading hint also changes the next number. *Test:* put an unrelated number (list index, year, quantity) on the same line and on the next one.

**C11 · State from the previous file stays in the next output.** *Test:* open a file with a marker text, process a different file, and search all parts of the output for the marker.

## D. Language and wording

**D1 · Text in the wrong language.** Untranslated labels, toasts, status lines after switching language, and most often in **exports**: CSV headers, Excel sheet text, PDF footnotes, file names. **[auto]** *Test:* switch to the second language, visit every screen, download every file and search its text.

**D2 · Language switch loses place or data.** Switching language returns to the home page or clears a half-filled form. **[auto, partial]** *Test:* switch language in the middle of a task.

**D3 · Same thing, different names.** One method, step, status or action has two names across screens or between UI and export. *Test:* list the nouns per screen; look for synonyms.

**D4 · Internal notes shown to users.** Developer notes, "until X is available", TODO-style limitations in reports. *Test:* read every help line and report footnote as a customer would.

**D5 · Claims the screen cannot back.** "Reviewed by the assessor" with no assessor; "11 most used methods" counting one method twice. *Test:* for every claim in copy, check what on screen supports it.

**D6 · Pluralisation and number formats.** "1 actions", "%75" in English, dd/mm/yyyy for a US reader, comma decimals in one place and dots in another.

**D7 · The text describes an older picture.** A screenshot or chart was replaced but the caption and nearby paragraphs still explain the old one. *Test:* read each figure's caption and the paragraphs around it against the figure, number by number.

**D8 · The number depends on the language.** A measure is empty or different in the other language because the code searches stored text with a translated word, or a default (start point, unit, sort) is picked by label. *Test:* open the same screen in both languages and compare every number, not just the words. **[auto: sablonlar/ekran-testleri, `dil`]**

## E. Dialogs, focus and keyboard

**E1 · Escape does not close dialogs; focus does not return.** **[auto]** *Test:* open every dialog, press Escape, check it closed and where focus went.

**E2 · Dialogs without accessible names, or hidden under sticky headers at phone width.** *Test:* read the accessibility tree; open each dialog at 390 px.

**E3 · Focus lost on re-render.** Leaving a field re-renders the block and the next click or keystroke is lost. *Test:* type in a field, press Tab, type again; click the next field right after editing one.

**E4 · Actions that do not change their state.** "+ Add" stays "+ Add" after adding, so the same thing is added twice. *Test:* do each action twice.

## F. Status and workflow rules

**F1 · Approval without the conditions approval needs.** Approved with no approver, with insufficient data, or still editable after approval. *Test:* try to approve in the worst state.

**F2 · Comparisons of unrelated things.** "Compare before/after" accepts two studies with nothing in common and headlines a % change. *Test:* compare two unrelated items.

**F3 · Fresh-start states.** Buttons for "selected item" shown when nothing exists; demo or tour text pointing to controls with another name. *Test:* clear storage and walk through as a first-time visitor.

**F4 · Time-based rules run only when someone acts.** Automatic approval, archiving or expiry runs on a scheduler that skips some stores (demo workspaces) or only on the next save, so items sit "deadline passed" for ever and counts jump after an unrelated click. *Test:* find or create an item past its deadline; reload without pressing anything and check its state, then check whether the first unrelated save changes totals.

**F5 · The check shares the blind spot of the work.** "Verified" or "nothing left open" uses the same rule as the step it checks, so it cannot see what that step missed. *Why it hides:* the green message is reassuring. *Test:* open the output outside the app and check it another way; or damage it on purpose and see whether the approval goes away.

**F6 · An "unused / not found" list ignores places the tool does not read.** *Test:* list the places a use can hide, put one use in each, and see whether the item still lands on the list. After the fix, check the opposite: really unused items must still be found.

**F7 · Secrets in a file meant for sharing.** *Test:* plant fake passwords, keys and tokens in every text field of the input; search the screen, every download, the clipboard and any API or MCP output.

**F8 · The fix breaks its neighbour.** A new helper assumes one value type, or a word list silences everything it does not know. *Test:* after a fix, run the touched function with input the fix was not about (null, true, empty, nested) and the same data under 15–20 different headers; an unknown case must be handled or announced, never skipped in silence.

**F9 · One person (or thing) can be in two places at once.** The rule looks at one type only, so an operator takes a forklift and a reach truck, or one person gets two overlapping shifts. *Why it hides:* every single record is valid. *Test:* as the same person take two things that cannot be used together, in every pair of types; ask "can this really happen on the floor?".

**F10 · The doer's identity is picked, not proven.** A worker chooses a name from a list, so anyone can act as anyone; also in demo mode, because the visitor judges the product by what the demo lets them do. A long list is the second half of the same problem: the person searches for themselves. *Test:* as a worker, try to take, return, approve or read something as someone else, on screen and with another id in the request. Ask how many people are really in the list (200, not 14).

## G. Layout at phone width

**G1 · Navigation or tables wider than the screen.** Tabs or table columns off-screen with no scroll cue; long unbroken names stretching the page. **[auto]** *Test:* 390 px, every tab; paste a 300-character name without spaces.

**G2 · Small targets.** Links and checkboxes below 24 × 24 px. **[auto]**

## H. Method fit (found by a domain expert, missed by 102 verified findings)

The app can be perfectly consistent and still answer with the wrong method. Reviewers who check consistency do not see it; only someone who knows when each method applies does. Source: Duruş, December 2026. An OHS expert's first comment ("RULA is for seated work, the app uses it on standing work too") led to a result-changing bug. The app scored every frame with REBA, RULA and OWAS and kept the worst, so a box-lifting example got Fine-Kinney 540 ("intolerable") instead of 126 with the right method.

**H1 · The method is chosen silently.** The app runs several methods and keeps the worst, the first or an average, without asking what kind of work or case this is. *Test:* find every place where more than one method, formula or scale could apply. Does the app ask (task type, posture, material, sector) or does it decide? If it decides, by what rule, and is that rule shown?

**H2 · A method used outside its validity range.** Each published method states what it is for: body posture, load range, frequency, duration, population, sector. *Test:* for every method, write its stated scope from the original source (author, year, form). Then make an input outside that scope (seated job in a standing method, 40 kg in a method valid to 25 kg, a 2-hour task in an 8-hour method). Does the app refuse, warn, or quietly give a number?

**H3 · Scales and bands mixed across methods.** A score from one method is read with another method's bands, or mapped to a risk matrix (Fine-Kinney, 5×5, colours) by a rule the app invented. *Test:* list every mapping from a method score to a risk level or colour. For each, is it from the method's source, from a named workplace rule, or from nowhere? "From nowhere" is a finding; "the app's own rule" must be labelled so on screen and in reports.

**H4 · Hidden defaults inside the method.** Allowances, frequency multipliers, coupling factors, rounding, cycle definitions or weightings are fixed in code with no source and no place to change them. *Test:* change the case so the hidden default matters (long task, poor grip, many repetitions) and compare with a hand calculation from the published method.

**H5 · The written method and the computed method differ.** The guide, tooltip or report says one thing (for example the guide names three methods but the score comes from one, or it says "allowance on the normal time" while the formula divides by 1 − p); the code does another. *Test:* for each method, read what the app says it does, then recompute one example by hand.

How to run H without inventing: cite the source of every "valid for" claim (author, year, official form). If you cannot reach the source, write the item as a **Field hypothesis** ("ask an expert: is X valid for Y?"), not as a finding.

---

## How to use this list

- Reviewer: after the persona tasks, go through A–H. For each pattern either write a candidate with a repro, or note "checked, nothing found" in the test log. Patterns A, B and H find the most serious bugs; spend time there.
- Verifier: the patterns tell you what "Look for" means; they never replace reproducing the candidate yourself.
