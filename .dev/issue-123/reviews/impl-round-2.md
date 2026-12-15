# Implementation review round 2 (narrow confirmation) — Issue #123

Condensed record by the main agent of two independent reports; written per
ASD-STE100 principles; full conformance not verified.

- Target: staged diff on `ee629a9e2ac251ed206b0ec899b4ac2894a20540`, SHA-256 of
  `git diff --cached --binary`
  `91c69529f4f21c881682d89ed94c7e9d8367efb2b55a1b1bcc358eeb04e81443`; the fix
  delta of round 1.
- Before and after: HEAD, the status hash, the diff hash and the object
  directory hash were equal. Reviewer acceptance check: `PASS`.
- Read-back (call form of round 1, `--floor review-scan`):
  - security (`dev-security-reviewer`): `PASS model=opus tier=3 effort=xhigh expected=opus/xhigh expected_tier=3 floor=review-scan`, exit 0; finish seen after: notification turn.
  - deep (`dev-reviewer`): `PASS model=opus tier=3 effort=xhigh expected=opus/xhigh expected_tier=3 floor=review-scan`, exit 0; finish seen after: notification turn.
- Verdicts: no blocker in either; security 0 MUST-FIX, 0 SHOULD-FIX, 2 NIT, scan
  PASSED; deep 0 MUST-FIX, 0 SHOULD-FIX, 4 NIT. The round 1 findings are fixed
  at the places that they name; no fix opens a path.

The main agent checked each finding against the files named; all are true.
Class of each: necessary fix.

| ID | Severity | Finding | Disposition |
| --- | --- | --- | --- |
| IR2-D-01, IR2-S-01 | NIT | Section 4 (zh and en) still says that reviewers keep the table | Fixed: deleted in both; the record of round 1 corrected |
| IR2-D-02 | NIT | `readback-gate.md`: "required reviews at their table values" (M25) | Fixed: words deleted, also in the pin |
| IR2-D-03, IR2-S-02 | NIT | D-038 names only the `max` part of card C3a; the plan table lacks the words that round 1 removed | Fixed: both parts named (zh and en); plan rows extended |
| IR2-D-04 | NIT | A test comment names only M21 and M28 | Fixed: M21, M25, M28 and M29 |

Also done: D-038 residual risk 3 marks "only the review can find" as an
inference. Left as they are (below the thresholds): the README sentence on the
lowest effort of a role (the default, older than this change) and the dated
note in REQ-026 (D-038 applies).

Re-evaluation (R-VER-2: the same mechanism a third time, NIT only). The search
for the meaning had no recorded rows, so nobody could check it. Now the string
`table value` is K14 of the search list, and the two phrases of section 4 have
no hit left. The requirement and the approach do not change; there is no
MUST-FIX, no requirement change and no new loosening, so there is no stop.

Lesson candidate (one event, the same as round 1): record the hits of a search
for the meaning as rows. Judgment: keep as is.

These fixes get one more narrow confirmation before the commit, together with
the commit scan; its record is outside this commit (R-REV-9).
