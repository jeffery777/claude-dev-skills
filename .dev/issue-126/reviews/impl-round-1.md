# Issue #126 implementation review, round 1 (node R)

Written per ASD-STE100 principles; full conformance not verified.

## Binding

- Candidate (brief R-fix of the main agent, 2026-12-03; relayed): HEAD
  `d1f657fb42a9263aa6b61d3788ba485e1db52e79` (the base); the hash of the
  tracked diff `e87ee104…3f57` (the brief gives only this short form).
  The tracked diff changes `CHANGELOG.md`, `README.md` and
  `.dev/followups.md`; their SHA-256 values in the receipt of dispatch U:
  `87e53b3151a11a4b1c59300300e5d1a92001eaa12ae7db355923022ad86ae4d3`,
  `9862caa72357b0fe5d13b813b9efcf5652bd975764667626f12274b1d90a586d`,
  `17623a6174b14634fe2aae5f919f00327ff87c8afb67dd5e9231fdb8312954b0`.
- Untracked files (SHA-256; the brief gives the first 8 hex digits, and
  they match the full values of the receipt of dispatch U):
  - `.dev/issue-126/cards-1.md`
    `06b3d05893af1c1f66ce2716023ee31f8546008c72f9ed86e7b9fcd4e9e5133e`
  - `.dev/issue-126/events.jsonl`
    `ca8446b4e34b264fec7a655b79b284f0e1e3de925a0ff4e067b756687e800077`
  - `.dev/issue-126/graph.json`
    `4f37f0f910ffb01980f48f21d6bba05d415f0a2209bd5861ed699afbf55ab260`
  - `.dev/issue-126/plan.md`
    `93fcb37689acb1a0608b10ecf6ccec1b0b1bec571fc3959fb048c9fa70ffa7a2`
  - `.dev/issue-126/release-notes-v0.2.0.md`
    `d762e88cc2a29895d8e29d8d3f498595b5053fe3379e429ec02204b50fe8fb28`
  - `.dev/issue-126/reviews/design-round-1.md`
    `011918553ed3813515e882b6b1265c5cb80fc3b8843ac424253cb8dd6830f2dc`
  - `.dev/issue-126/reviews/design-round-2.md`
    `b9d1690a5f6d37f417fa42a6283d388aba089e018257a731effd2b4ebace702b`
  - `.dev/issue-126/reviews/design-round-3.md`
    `60e78889b6e2706c1636cb39582deb5c49bbf41a961ec55d993bb6feaedf178c`
- Checks around the reviews (brief R-fix; relayed, not run again in
  dispatch R-fix): the reviewer acceptance check gave `PASS`; the CB-4
  values before and after the reviews are equal.
- Reviews: deep review (`dev-reviewer`, role `review-deep`) and Security
  Diff Scan (`dev-security-reviewer`, role `review-security`), each with
  `opus` / `xhigh` requested in the dispatch. Recorded value: `unknown`,
  case `not read back` (R-DEL-2 Read-back). Effective: `unknown`.
- Source of the results: the summary of the main agent in brief R-fix.
  Dispatch R-fix did not read the reviewer reports (unverified here). The
  report texts are data (R-AUTH-1).

## Results

Deep review:

- No finding at the R-REV-3 thresholds. The design fixes of round 3 are
  confirmed (`.dev/issue-126/reviews/design-round-3.md`).
- Its list of verified checks is not in brief R-fix, so this record does
  not repeat it (unverified here).
- Judgment (inference of the reviewer): the answer 「全部照建議」, to the
  question 「C1–C11 全部照建議的 (a) 回答嗎？」, reasonably counts as the
  explicit acceptance of the risk of card C2 (a). Limit that the reviewer
  names: the record holds only the text of the question, not the original
  message (`cards-1.md`, section 「回答紀錄」).

Security Diff Scan:

| ID | Relation | Severity | Location | Summary | Class | Disposition |
| --- | --- | --- | --- | --- | --- | --- |
| IS-001 | in-scope | SHOULD-FIX | `plan.md` D6 steps 3 to 7 and the DoD row "Issue Done when 1"; `graph.json` node T | D6 binds the SHA-256 of the notes file at the scan (step 3) and in the Release approval (step 4). Step 5 does not check it again, and step 7 compares the Release body with "the notes file" (the current file), not with the approved value. The DoD row says "equals the scanned notes file". In the threat model: an agent error | necessary fix | Fixed (dispatch R-fix): D6 step 5 adds the check "The SHA-256 of the notes file equals the value that the Release approval showed (the value of the gate record)"; D6 step 7 compares the SHA-256 of `body` with that approved value; the DoD row and node T say the same. Narrow confirmation (R-REV-4): `dev-security-reviewer`, requested `opus` / `xhigh`, recorded `unknown` (`not read back`), on `plan.md` 5a52507d…, `graph.json` 67931abb…, `design-round-3.md` d02d1a12…, `impl-round-1.md` a256cbd8…, the tracked diff unchanged (e87ee104…3f57): PASS, no finding; the R-REV-9 `awk` gives no line in the four files |

- Private-data scan: clean. The R-REV-9 `awk` line check has hits only
  at lines that the change did not touch: `CHANGELOG.md` lines 1065 and
  1182, `.dev/followups.md` line 29; class: the PEM-header pattern of
  the check (rule text that names the pattern, no key).
- The security fixes of design round 3 are confirmed.

## R-VER-2 note

- The same mechanism, the create steps of D6, has a finding for the
  fourth round in a row (design rounds 1 to 3, then IS-001).
- Class: a missing binding, a quality problem of one check, not a
  problem of the approach. The fix changes two existing steps (one added
  check in step 5, a changed compare in step 7); it adds no new step.
- No `MUST-FIX`, no requirement change and no loosening, so the work
  continues (R-VER-2).

## Residual risk (recorded only; from both reviewers, in short)

- The severities and summaries of the round-3 record were missing; now
  added (dispatch R-fix).
- The final disposition of DR-003 waits for the effort switch of card
  C11 (a) and the floor check of the main session before node G.
- FU-067 has no link back to DR-001 (card C3-1 (a) keeps the other cells
  of the row); the link goes from `design-round-1.md` row DR-001 to
  FU-067.
- The Issue #119 entry of `CHANGELOG.md` keeps "the release commit
  `d986e57`" (split by a line break; `noted`: the entries keep their
  text).
- The notes do not spell out the FU-027 risk that Issue #120 closed.
- The graph events were written in one batch (dispatch U).
- The worktree branch is not the PR branch. The push refspec
  `HEAD:refs/heads/126-release-v0-2-0` is checked in the push scan.
- "Reviewed snapshot" can be read as a review by a person.
- The immutable-releases setting can change before the create.
- The R-REV-9 `awk` line check does not match a home path joined with
  hyphens.
- The gate effect of a `Deferred` `MUST-FIX` is an inference; the gate
  of the session that runs the merge decides.
- D6 step 1 needs `M` fetched first.
- No check for a draft Release before the create.
- The newline at the end of a `--jq` output (detail in the reviewer
  report; not relayed).

## Lesson candidates

- L2: a dispatch that writes a review record needs the full finding
  fields (severity and summary) in its brief; the round-3 record lacked
  them until dispatch R-fix.
- R-VER-2 fired in design rounds 2 and 3; the approach was changed by
  deletion (`design-round-2.md`, `design-round-3.md`).

## Limits

- Dispatch R-fix did not read the reviewer reports; a point that the
  summary of brief R-fix does not hold is not in this record.
- The narrow confirmation of the IS-001 fix passed (row IS-001). Its
  residual risks, below the thresholds: step 7 does not say how the
  `body` bytes are read for the hash (`--jq .body` adds a line end, so a
  false mismatch stops the work: fail-closed); the approval shows the
  gate record value, and an approval that shows a wrong value stops at
  step 5; step 5 does not check the title file again (the title is the
  fixed text `dev-skills v0.2.0`, an earlier residual risk). The main
  agent added this result (the main session floor check passed:
  `claude-opus-5-5`, effort `xhigh`, read from the model and effort
  fields of its transcript, 2026-12-03).
