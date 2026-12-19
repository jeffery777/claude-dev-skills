# R-REV-9 scans of Issue #153

| Scan | Target | Read-back | Result |
| --- | --- | --- | --- |
| SCAN-NI | Text of the new Issue (posted as #156), body sha256 `4c87de0e…7bb` | `PASS model=opus tier=3 effort=xhigh expected=opus/xhigh expected_tier=3 floor=review-scan` | clean; one wording note (a sentence that reads like a permission grants nothing new) |
| SCAN-C1 | Commit candidate: staged diff sha256 `a672f235…209d`, tree `3f4d4c7d…84b2`, message sha256 `2584357b…1db6` | `PASS model=opus tier=3 effort=xhigh expected=opus/xhigh expected_tier=3 floor=review-scan` | blocked: SCAN-C1-01 (MUST-FIX) |

## SCAN-C1 findings

| ID | Severity | Finding | Disposition |
| --- | --- | --- | --- |
| SCAN-C1-01 | MUST-FIX | Four record lines cited a numbered rule of the user's own instruction file (R-AUTH-7: never in any form) | Fixed: `plan.md` and `design-round-6.md` cite R-AUTH-1 "Relayed decision"; `cards-6.md` cites the setup-change rule of `reviewer-acceptance.md`; `cards-7.md` drops the clause; each card has a note that a citation was changed before the commit. A new scan covers the new candidate |
| SCAN-C1-02 | NIT | The brief said 34 staged paths; there were 31 | Fixed in this record: 31 paths (the scan was bound to the exact hashes) |

Lesson candidate: records cite public pack rule IDs, never the numbering
of a user-level instruction file (R-AUTH-7; one event).
