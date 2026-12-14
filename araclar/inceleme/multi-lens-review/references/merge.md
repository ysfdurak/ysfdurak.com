# Merging the two reviewers' candidates (before verification)

Input: `candidates_P.md` (pattern reviewer) and `candidates_F.md` (free reviewer). Output: `candidates.md`, the single list the verifier gets.

1. Group candidates that describe the SAME underlying defect: same root cause, same fix. Different symptoms of one cause are one group (e.g. "chip count wrong" and "list shows unchanged rows" when both come from one rounding rule). Same screen is not enough; same fix is the test.
2. For each group keep one candidate: the clearest claim and the most exact repro. If the two have different details (one says TR, the other EN; one gives the arithmetic), merge the details into it.
3. Renumber M1, M2 … and add a line `Source: P C12, F C7` (or only P / only F).
4. Do not drop anything because it looks minor or unlikely: the verifier decides. Drop only exact duplicates.
5. Hypotheses from both files go to one "## Hypotheses" list, deduplicated, not verified.

Doing this before verification halves the verifier's work: in the tests about 40% of candidates were shared.

At the end of the report, add one line: "Found by both: n · pattern reviewer only: p · free reviewer only: f" (verified items only). If one reviewer keeps finding almost nothing the other did not, say so; it is a signal to change that reviewer, not to drop it.
