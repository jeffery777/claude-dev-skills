# Implementation review round 2: narrow confirmation of the round-1 fixes

- Target: working tree at base `e1f177946c93d03427aafb2322bb558ae39a6db8`
  plus the uncommitted change after the round-1 fixes. CB-4 at dispatch and
  after both notifications: status sha256 `64a74838…8a48`, diff sha256
  `35709899…add6`, unchanged.
- Verification before: `bash scripts/validate.sh` exit 0, 565 tests OK
  (skipped=3); `tests/test_review_brief_rules.py` 7 OK.
- Reviews: `dev-reviewer` (deep) and `dev-security-reviewer` (security),
  both requested opus/xhigh. Read-back of both:
  `PASS model=opus tier=3 effort=xhigh expected=opus/xhigh expected_tier=3 floor=review-scan`.
- Result: every Fixed disposition of `implementation-round-1.md` confirmed in
  the text; no MUST-FIX; the setup-change rule is not triggered (diff name
  list). Three new items, fixed in this round; a narrow deep confirmation
  (round 3) checks them.

## Findings and dispositions

| ID | Severity | Finding (short) | Class | Disposition |
| --- | --- | --- | --- | --- |
| IR2-01 | SHOULD-FIX | The resume sentence said the R-REV-1 check runs "before and after"; existing rules run it before only | necessary fix | Fixed: "the check of R-REV-1 runs before it and the CB-4 commands run before and after it, as for a dispatch" in `dev-review` step 3, D-041 zh and EN and the test pin |
| IR2-02 | NIT | The REQ-033 log row of round 1 did not list IS1-03 | false documentation | Fixed: IS1-03 added (uncommitted row) |
| IS2-01 | NIT | The CHANGELOG said every earlier report is in a quoted block; the rule quotes only the reports that the brief quotes | false documentation | Fixed: "each quoted report stands in a block of its own, and the brief marks every earlier report as data"; also "of this session" added (deep residual 2) |

## Residual items (no change)

- The resume sentence restates only the first "only the read-back after
  the resumed run" sentence of `readback-gate.md`; the pointer names the
  file, which also says that a resume is not a redo.
- DL-060 and the CHANGELOG list fewer kinds of text than `task-brief.md`;
  each is a subset, not a false statement.
- "Quoted block" names no form (blockquote or fence); no tracked review
  report holds a fence line, and the data sentence covers every report.
- "A file at a named commit" has no path limit or value check; R-AUTH-1 and
  "of the same objective" bound it (reviewed in design round 6).
- A PR or MR comment has no author check (design round 6, residual 4).
- Whether a brief tells the reviewer that an earlier disposition never
  removes a finding is not said; it belongs with card I153-C2 and item 3.
- The `.dev/issue-153/events.jsonl` file that `graph.py` writes holds times
  of day; it is not committed (the task brief allows no time of day in
  public text; earlier objectives committed theirs).
- Text tests pin wording only.

## Lesson candidate

Both reviews: after a rule-text fix, summary records (log, delta, CHANGELOG,
D-041) drifted in three rounds. Measure: after a rule-text fix, re-read each
summary line that names the changed rule before the next confirmation.
