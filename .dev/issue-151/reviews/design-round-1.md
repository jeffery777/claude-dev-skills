# Design review round 1 — Issue #151

Condensed record by the main agent of two independent reports; written per
ASD-STE100 principles; full conformance not verified.

- Target: the first draft of `.dev/issue-151/plan.md` (with a placeholder for
  the Issue number), SHA-256
  `20c2a996d5d3f0e255fc0acd80c4c2eb2613aa51ffbece8c7cb57f93ac8d6430`, on
  `fd7aa3b2ea1d89e2442212d4be27388a6080a6e6`.
- Before and after: HEAD, status hash and diff hash equal. Reviewer
  acceptance check: `PASS`.
- Read-back (the copy at the base with `--config-base`), deep and security
  each: `PASS model=opus tier=3 effort=xhigh expected=opus/xhigh expected_tier=3 floor=review-scan`,
  exit 0; finish seen after: notification turn.
- Verdicts: deep CHANGES NEEDED (5 SHOULD-FIX, 1 NIT); security BLOCKED
  (6 SHOULD-FIX). No MUST-FIX. The security dispatch also scanned the Issue
  title and body (R-REV-9): PASSED; the same text was posted.

The main agent checked each finding against the sources: all are true. Class:
necessary fix. All fixes are in the plan; the implementation reviews confirm
them.

| ID | Finding | Disposition (planned fix) |
| --- | --- | --- |
| RS-01 | The accepted risk of FU-067 covered the state of `main`, not this release | The texts say that the maintainer keeps the defect; the one question asks for the acceptance for this release |
| RS-02 | "The scans did not change" is not exact; push step 4b sends names to GitHub before the scan | Exact wording; limit L9 |
| RS-03, RD-05 | The list of loosenings and tightenings is not complete | Changes, item 2 has all of them; L8 and L11 are exact |
| RS-04 | The squash commit is not compared before the tag | Step 5 compares the raw commit |
| RS-05, RD-01 | The main session at `medium` is below the work floor, also for commit, push, merge and Release | The user set the session to `high`; decision 6 |
| RS-06 | The defect that #146 fixes matters for security | The notes name it and recommend the update |
| RD-02 | The date and the state are not read again right before the merge | Step 4 |
| RD-03 | The squash text can close the Issue too early | Step 4 |
| RD-04 | "Shorter than the `v0.3.0` notes" has no requirement and works against REQ-031 item 4 | Deleted |
| RD-06 (NIT) | Completeness checks before staging; `events.jsonl` is missing in the list | Step 3; Changes, item 5 |

Also deleted or merged, as the deep review proposed: the limit on the read
margin, the limit on Core #41 and the check of the Core version, the separate
scan of the PR text, and the separate confirmation dispatch.

Lesson candidates: none in both reports.
