# Implementation review round 1 — Issue #123

Condensed record by the main agent of two independent reports; written per
ASD-STE100 principles; full conformance not verified.

- Target: staged diff on `ee629a9e2ac251ed206b0ec899b4ac2894a20540`, SHA-256 of
  `git diff --cached --binary`
  `e25ce1f93d48a8c88ede1db6e232dc80e44b065ef2638c563a9ee743d5d74584`.
- Before and after: HEAD, the status hash, the diff hash and the object
  directory hash were equal. Reviewer acceptance check: `PASS`.
- Read-back call: the script of the base, `subagent --config-base ee629a9e2ac251ed206b0ec899b4ac2894a20540 --floor review-scan … --expect-model opus --expect-effort xhigh`
  - security (`dev-security-reviewer`): `PASS model=opus tier=3 effort=xhigh expected=opus/xhigh expected_tier=3 floor=review-scan`, exit 0; finish seen after: notification turn.
    The first call did not run: the shell changed the object name. The second call is the read-back.
  - deep (`dev-reviewer`): `PASS model=opus tier=3 effort=xhigh expected=opus/xhigh expected_tier=3 floor=review-scan`, exit 0; finish seen after: notification turn.
- Verdicts: both "changes needed"; each 0 MUST-FIX, 1 SHOULD-FIX, 2 NIT. Neither
  found a path below a floor, a lowered escalated setting, or a failed review
  or scan that counts. The setup-change rule does not apply.
- Design findings: all fixed, except the rests that the table names.

The main agent checked each finding against the files named; all are true, in
the threat model and in the scope of the Issue. Class of each: necessary fix.

| ID | Severity | Finding | Disposition |
| --- | --- | --- | --- |
| IR1-S-01 | SHOULD-FIX | `readback-gate.md`: a message of another session is "no authority", also a relay of the orchestrator | Fixed: the words are deleted, and in the pin of `tests/test_wait_line.py` |
| IR1-D-01, IR1-S-02 | SHOULD-FIX / NIT | "of the mode table" (`dev-review` step 3) and "Reviewers keep the table values" (R-DEL-2) still bind a review to the table value; the FU-042 note named one sentence only | Fixed: both deleted, also the clause with the same words in `readback-gate.md` (M29); FU-042 note corrected |
| IR1-S-03 | NIT | DL-057: the read-back and the floors "catch a wrong setting" | Fixed: clause deleted; D-038 residual risk 3 names work that no floor covers |
| IR1-D-02 | NIT | D-038 does not name card C3a (`max`); the list in REQ-009 is incomplete; no search string for "own message" | Fixed: card added (zh and en); list deleted; strings K12 and K13 added |
| IR1-D-03 | NIT | Section 4 gives the orchestrator every value above the row | Fixed: the main agent's own higher effort is named (zh and en) |

Two residual items of the deep report are also done: the tests pin the binding
to a message of the orchestrator and "Only the host … shows who the sender is".

Re-evaluation (R-VER-2: the same mechanism needed fixes in two rounds). Cause:
the search list held only the deleted phrases, not other sentences with the
same meaning. Method change: a search of the living texts for the meaning
(another session, authority, table value, row value, own message, relay). It
found one more sentence, the clause of `readback-gate.md` above, and missed
two (round 2, IR2-D-01 and IR2-D-02). The
requirement and the approach do not change.

Lesson candidates of both reports: the same one, L2, judgment "keep as is":
when a general rule replaces a narrow one, search also for the meaning, and
start with the follow-up rows that the change closes. One event.

Not reviewed: runtime behavior of a host; how the host shows a message of a
sibling session; the complete `validate.sh` (the main agent ran it: exit 0).
