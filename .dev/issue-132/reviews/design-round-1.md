# Issue #132 design review, round 1

Rebuilt 2026-12-09 from the hand-back reports in this session's
transcript. The finding texts are the main agent's summary of the reports
(data, R-AUTH-1).

## Binding

- Target: the planned change (a scratchpad design file, lost on
  2026-12-09; its text became commit `433b09d` with the fixes below).
  Worktree HEAD = base `005f3b88…`, clean.
- Two dispatches in one message, both at `opus`/`xhigh`, in the
  background: `dev-reviewer` (role `review-deep`) and
  `dev-security-reviewer` (role `review-security`). Each was read back
  after its task notification, whose `<task-id>` equalled the harness ID:
  `PASS model=opus tier=3 effort=xhigh expected=opus/xhigh expected_tier=3 floor=review-scan`, exit 0, for both.

## Deep review: PASS with findings

| ID | Severity | Finding | Disposition |
| --- | --- | --- | --- |
| DR132-01 | SHOULD-FIX | "the limits stay" dropped "levels" | Fixed: dispatch levels other than `high`/`xhigh` and desktop session levels other than `medium` are not tested |
| DR132-02 | SHOULD-FIX | `/status` as the Issue #77 version source was stated as a fact, not traced to a decision | Card I132-C2 (a); the text names it the user's decision and says how the Issue #77 desktop version was read is not recorded |
| DR132-03 | NIT | who ran what not stated; "confirmed each test session" | Fixed: "Who did what" sentence |
| DR132-04 | NIT | card ID I-C1 in the Issue vs I132-C1 | Fixed: the source locator says the card shows as I-C1 |

Also noted (not findings): FU-047, FU-056 and FU-060 triggers hold
(SCOPE-CREEP for this design); no CHANGELOG entry; PR #131 touches other
rows only.

## Security design review: PASS with findings

| ID | Severity | Finding | Disposition |
| --- | --- | --- | --- |
| SR132-01 | SHOULD-FIX | `/status` shows account data; the text did not limit what is copied or say that agents do not read it | Fixed: the maintainer copies only the version of the Claude Code row; no other row goes into a record; an agent does not read `/status` |
| SR132-02 | REQ-GAP | the version-source reading was the author's | Card I132-C2 (a) |
| SR132-03 | REQ-GAP | the reads of the re-test vs R-DEL-2 (no host version lookup; session tool only, card I128-IR1-C1) | Card I132-C3 (a) |
| SR132-04 | SHOULD-FIX | "levels" dropped from the limits | Fixed (as DR132-01) |
| SR132-05 | NIT | FU-046 note "newest versions"; strictness not repeated | Fixed in implementation; later narrowed (impl round 2) |
| SR132-06 | NIT | results stated as plain facts; who read the About screen | Fixed: results are the agent session's runs, raw output not kept, no independent re-run |

Residual risks named: recorded is not effective; the field reader is not
in the repository; the background observation is unverified; the trigger
depends on the maintainer noticing a version change (FU-045).
