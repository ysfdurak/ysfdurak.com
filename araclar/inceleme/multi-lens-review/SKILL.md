---
name: multi-lens-review
description: Review any app, screen, prototype or landing page through several real people's eyes at once (first-time visitor, daily user, decision-maker, designer, accessibility user, a chaos user who does things wrong) plus a field-expert lens that checks whether the workflow, numbers and wording match how the work is really done. With a browser it tests the app end to end, runs a seeded random walk with edge-case inputs, and runs two differently-working reviewers and reports only findings an independent verifier reproduced. Use it whenever the user asks for a UX review, usability check, "look at this as a user", "what would a manager think", "is this realistic", feedback on a screen, a demo or a mockup, or before shipping a new screen, even if they do not name personas.
---

# Multi-lens review

A generic "review this from a few personas" prompt produces opinions: "add onboarding", "improve hierarchy", "consider accessibility". This skill produces evidence. Every finding points at something on the screen, every persona tries a real task, and one lens checks the thing nobody else checks: **would this work on the actual shop floor / ward / call centre / classroom?**

## Inputs and mode

Whatever you can get: a live URL, a local build, screenshots, page text, an accessibility tree, a mockup, or a description. Say in one line what you had and what you could not see (e.g. "desktop only, no phone view"). Never review what you did not see.

- **Live mode** (you can open the app in a browser: Playwright in a shell, or browser tools): reviewer + independent verifier, see "Live mode: two agents". Only reproduced findings reach the report. This is the default whenever a URL or a runnable build is available.
- **Snapshot mode** (only screenshots, text or a description): follow Steps 1–5. Nothing can be reproduced, so the Pass 2 buckets (Step 3b) are the guard against invention.

## Step 1 — Identify the domain and write the field brief (before looking for problems)

Name the real-world work the app supports (e.g. "employee suggestion / kaizen programme in a manufacturing and logistics company"). Then write a **field brief** of 6–10 facts a practitioner with 10 years in that field would take for granted. Cover:
- **Who** really does each step, and their constraints (shift work, gloves, shared PCs, no time off the line, language level).
- **Sequence**: the order the work happens in reality.
- **Clocks**: realistic durations and service levels (how long a step normally takes, what counts as late).
- **Numbers**: typical magnitudes (savings per idea, volumes, rates) and how they are normally calculated or approved.
- **Rules and roles**: who may approve what; what is regulated or audited.
- **Failure modes**: how this process usually dies in real organisations.
- **Cannot happen** (5–10 items): situations that are physically, legally or organisationally impossible on the floor (one person driving two trucks at once, an item in two places, an operator acting under someone else's name, a return before a hand-out, approving your own request). Step 3 tries every item.

Mark each fact as `common practice` or `assumption`. These facts are your yardstick for the field-expert lens. If the user is the domain expert, they will correct the brief, which is a feature.

## Step 2 — Give each persona real tasks

For each persona write 2–3 concrete tasks phrased as goals, not features ("find out why my idea is stuck", not "use the status card"). Then walk each task through the screens you have and record: number of steps, where you hesitated, what you had to guess. A persona that cannot finish a task is a finding with severity.

Personas (drop any that do not apply; add domain-specific ones):
1. **First-time visitor (10-second test):** What is this? What do I do first? Why should I care?
2. **Daily user:** Can I do my most frequent job in the fewest steps? What do I see every day that I should not have to?
3. **Decision-maker:** Is the decision I must make on the first screen? Are numbers explained (period, gross/net, source)?
4. **Designer:** Hierarchy, consistency (same thing = same name = same look), density, states (loading, empty, error).
5. **Accessibility user:** Keyboard path, screen-reader names, colour-only meaning, motion.
5b. **Chaos user:** in a hurry, makes mistakes (live mode: L3; snapshot mode: ask what happens on empty, wrong or repeated input and list it as a question).
6. **Field expert:** see Step 3.
7. **Returning visitor (demos and portfolios):** Why come back tomorrow?

## Step 3 — Field-expert lens (the differentiator)

Do not ask only "can I do what I came to do?". A screen that lets the job through is not yet correct: the expert asks whether it should have let it through. For every action that writes something, ask three questions:

1. **Side effects:** what else does this change (another record, a counter, a report, a notification, a record in another system)? Is every change right, and does it undo when the action is undone or cancelled?
2. **Error prevention:** does the system block the wrong action or only allow the right one? Try each "cannot happen" item from the brief, plus: acting for someone else, steps out of order, the same request twice at once. Allowed-but-impossible is a finding, not a product question.
3. **Process reality:** who does this step on the floor, when, with what in their hands? How is their identity confirmed, and whose word is the record based on? What happens at shift change and on a shared device?

Write each finding as "should have been blocked / should have changed X", not "I could do it". Then check the screen against the field brief, item by item:
- **Flow order:** does the screen ask for things in the order work really happens?
- **Method fit:** for every method, formula, scale and risk band the app uses, is it the right one for this case, used inside the range its source states, and chosen by the user or by a visible rule (never silently "the worst of several")? See patterns group H. Cite the source; if you cannot, it is a field hypothesis.
- **Every number on screen:** where does it come from? Is the magnitude plausible? Is the unit/period stated? Invented or unexplained numbers shown as facts are findings.
- **Clocks:** are waiting times, overdue rules and targets realistic for this domain?
- **Roles:** does the right person see and do the right thing? Any step that in reality needs a different approver?
- **Vocabulary:** would people on the floor use these words? Flag internal/system jargon and any untranslated text.
- **Data consistency:** names, IDs, dates and counts that should match across cards and screens.
- **Options and defaults:** open every list, dropdown and preset in your head. Do the options depend on what was chosen before (a location list that ignores the chosen unit, a product list that ignores the chosen site)? Is the default the most common real case? Is any option impossible in reality?
- **Failure modes:** does the design protect against how this process usually dies (ideas ignored, no feedback, savings inflated, rewards late)?
- **Incentives and blame:** what behaviour do the numbers, rankings, badges and "overdue" labels reward or punish? Who gets blamed for a delay, and is it the person who caused it? Is there a fast path for the small, common case, or does everything go through the heavy process?

Domain ideas that the screens cannot prove (e.g. "mature programmes have a fast lane for small ideas") are valuable, but they are not findings. Put them in **Field hypotheses** (Step 5), phrased as questions for the owner.

## Step 3b — Two passes: expert sweep, then verification

Blind tests showed the trade-off: a broad expert prompt finds the most problems but states unseen things as fact; a strict evidence filter never invents but drops true findings. Do both, in this order.

**Pass 1 — Expert sweep (be generous).** Imagine you were asked: "Review this from the eyes of a first-time visitor, a daily user, a decision-maker, a UI designer, an accessibility user and a practitioner with 10+ years in this field. List every concrete problem and how to fix it." Write a scratch list per persona, with field depth: how the work really runs, typical numbers and methods, how such tools and programmes fail. Aim for breadth; 30–50 candidates on a rich screen is normal. Do not filter yet.

**Pass 2 — Verify every candidate (be strict).** For each candidate, ask "what exactly on the screen shows this?" and put it in exactly one bucket:
- **Seen** — you can quote or point to it in the inputs → it becomes a finding (Step 4 rules apply).
- **Plausible, not seen** — follows from field knowledge or likely behaviour, but the inputs do not show it (another screen, an error state, a rule behind the number) → it goes to **Field hypotheses** or **Could not check**, phrased as a question or "check: …", never as a fact.
- **No basis** — you cannot point to anything and it is not a useful question → drop it.

Nothing is lost: seen items are findings, plausible ones are questions. Nothing is invented: no unseen item is written as fact. If you can run a fresh sub-agent, give it only the inputs and the Pass 1 list and let it do Pass 2; a second reader is stricter than the author. If you can reach the live page, verify "plausible" items there and promote them to Seen when confirmed.


## Live mode: two reviewers, one verifier

Blind tests (4 apps, 400+ candidates, independent reproduction) showed three things: whoever writes a finding is too lenient when checking it; a fresh verifier that must reproduce every claim brings invented findings close to zero; and two reviewers who work differently overlap on only about half of the real bugs, so together they find about 1.5 times as many as one. Live mode therefore runs:

| Role | Gets | Does | Writes |
|---|---|---|---|
| **Reviewer P** (patterns) | URL, this skill | L1–L5 below: scripts, end-to-end tasks, chaos user, data truth, the pattern catalogue | `candidates_P.md` |
| **Reviewer F** (free) | URL and `references/free-reviewer.md` only: **not** this skill, not the patterns, not P's output | uses the app like a careful expert with a well-written prompt | `candidates_F.md` |
| **Merge** (you, or a fresh agent) | both files, `references/merge.md` | joins duplicates, keeps the best repro, tags the source | `candidates.md` |
| **Verifier** (a fresh agent) | URL, `candidates.md`, `references/verifier.md`, `scripts/verify.py`: **not** the reviewers' reasoning | reproduces every candidate in a clean browser | `verdicts.md` |
| **You** (orchestrator) | verdicts | writes the report from reproduced items only | the report |

Run P and F in parallel as separate agents; neither may see the other's work. If you cannot start sub-agents, do P, then F in a fresh browser context without rereading P's list, then merge, then the verifier pass yourself following `references/verifier.md` to the letter, and say "self-verified, single agent" at the top of the report; it is weaker.

### Reviewer P (patterns, breadth first)

**L1 — Machine evidence, in the background.** Start `python3 scripts/explore.py --url <URL> --out evidence --seed 7 --steps 60 --expect-lang <en|…>` (add `--start-click "<demo button text>"` if needed) and keep working while it runs. It reports controls with no accessible name from the browser's own accessibility tree, overflow, small targets, images without alt, words that do not fit the page language, console/page/network errors, and a seeded random walk with edge-case inputs. Its output is candidates, not findings.

**L1b — Targeted probes.** After you have created some realistic data in your own browser session, save it (`context.storage_state(path="state.json")`) and run `python3 scripts/probes.py --url <URL> --out evidence/probes --pages "<tab or #hash>,…" --expect-lang <en|…> --storage-state state.json` (plus `--lang-switch "<label>"` and `--other-url <same app in the other language> --other-locale <xx-XX>` for bilingual apps). It tests patterns C1 (silently changed numbers), E1 (Escape on every dialog), D1 (downloads every export and searches it for words of the other UI language) and D2 (language switch keeps place and data). Each hit is a candidate; check it.

**L2 — End-to-end tasks.** Do each persona's tasks in the browser from start to finish: create, edit, save, reload and check the data is still there, export or download and open the file, switch language and come back, phone width (390 px). Follow every flow into the next screen: a value changed in one place must show up everywhere it is used (lists, maps, scores, exports, reports). Most serious bugs hide in that hand-over.

**L3 — Chaos user.** Submit empty, double-click submit, Back in the middle of a flow, refresh a half-filled form, wrong formats, 300 characters, 0, −1, huge numbers, out-of-range values (angles over 360, more minutes than a shift), switch language or tab mid-task, Escape on every dialog.

**L4 — Data truth.** Recompute every number you can from the others on screen; write the arithmetic. Check that the same value has the same label and the same risk class everywhere.

**L5 — Pattern sweep.** Go through every pattern in `references/patterns.md` (A–H). For each one write candidates, or one line in your notes "checked: nothing found". Groups A (values that do not travel) and B (numbers that do not add up) find the most serious bugs; spend time there.

Spend your time on breadth: aim for 40–60 candidates, all screens and all roles the app offers. Do not polish wording; the verifier decides what survives.

**`candidates.md` format** (one block per candidate):
```
### C12 · [Severity guess] · Persona
Claim: one sentence, a checkable fact (what is on screen or what happens), no opinion.
Repro: URL · viewport · numbered steps from a fresh page.
Look for: the exact text, value, state or DOM fact that proves it.
Evidence: S4 (screenshot), M2 (arithmetic) …
Fix: the concrete change.
```
Opinions, field questions and anything you could not see go in a separate `## Hypotheses` list at the end; they are not sent for verification.

### Verifier

Follows `references/verifier.md` and may use `scripts/verify.py` (accessible names from the browser tree, text of downloaded files, fresh-context screenshots): reproduces each candidate in a fresh browser context, marks **Reproduced / Partly (claim corrected) / Not reproduced / Not testable here**, and rewrites partly-true claims to exactly what was seen.

### Report

Only Reproduced and Partly (with the corrected wording) become findings. Put two lines at the top: "Found by both: n · P only: p · F only: f" and "N candidates · M reproduced · K partly · D not reproduced · T not testable". List the not-reproduced ones under "Checked, not reproduced" so the reader sees what was ruled out. Not-testable ones go to Could not check.

Evidence ids: `S3` screenshot, `A2` accessibility/DOM excerpt, `C1` console line, `W17` walk step, `M1` arithmetic, `V5` verifier note. A finding with no evidence id does not go in the report.

## Step 4 — Evidence rules (apply to every finding)

- Quote or point to the exact element: screen, text in quotes, or position. No quote, no finding.
- Say who is hurt and how (persona + task).
- Give a concrete fix: the new label text, the moved element, the rule. Not "improve clarity".
- Banned unless followed by a concrete change on this screen: "improve UX", "add onboarding", "make it intuitive", "enhance hierarchy", "consider accessibility", "streamline".
- Severity: **Blocker** (persona cannot finish a task, or data shown is wrong), **Major** (finishes with confusion or extra steps, or credibility hit), **Minor** (polish). Effort: S / M / L.
- If two personas hit the same root cause, report it once and list both.
- Before stating how a reader will interpret something (a date, an icon, a word), check it. "02/12" reads as 12 February to a US reader, not 2 February.
- Never state as fact anything about screens, states or behaviour you did not see. Write "inferred" or move it to Could not check.
- An inference from arithmetic is still an inference until the arithmetic is written out and checks. "This confirms X" is allowed only after the calculation, in the finding.
- Tool output is evidence, not truth. Automation accessibility trees often omit names that come from a button's inner text, so "button has no accessible name" from a tree alone is "needs verification", never a Blocker, until the markup (`outerHTML`/`innerText`) confirms it.

## Step 5 — Output format

1. **One-sentence diagnosis**: the single root cause behind most findings.
2. **Field brief** (from Step 1, compact).
3. **Task scorecard**: table of persona × task → Done / Done with friction / Failed, with step count.
4. **Findings**, sorted by severity then effort: `[Severity · Effort] Persona — Evidence (ids) → Problem → Fix`; in live mode add `Repro:` with URL, viewport and steps. The top 15 in full. Every other Seen item goes under "Also noticed" as a one-liner with its quote and fix, so no verified finding is dropped.
5. **Top 3 fixes for this week**: the highest value-per-effort items, with exact new copy where relevant.
6. **Field hypotheses**: the "plausible, not seen" items from Pass 2, as practitioner questions the screens cannot answer ("Is there a fast lane for just-do-it ideas, or does every idea take 7 steps?"). Each with one line on why it matters in the field. Usually 5–10; the strongest first.
7. **Keep**: 3–5 things that work and must survive the fixes.
8. **Could not check**: what the inputs did not show (mobile, other roles, error states).
9. **Checked, not reproduced** (live mode): candidates the verifier could not reproduce, one line each with what was actually seen.
10. **Test log** (live mode): tasks run end to end with pass/fail, random-walk seed and steps, viewports, errors seen.

Keep it tight. A reader should be able to act on the top 3 without reading the rest.

## Notes

- Do not invent screens or behaviour. If you infer, label it "inferred".
- Suggestions are proposals; the owner decides. Do not rewrite the app unless asked.
- If the user is a domain expert, invite them to correct the field brief; it sharpens every later review.
