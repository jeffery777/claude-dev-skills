# Design review round 1 — Issue #146 (plan revision 1)

Condensed record by the main agent of two independent reports; written per
ASD-STE100 principles; full conformance not verified.

- Target: `.dev/issue-146/plan.md`, SHA-256
  `6a4cb8e46c8ccd5f0cb1bfea74b3880fb5c36f516d050ac40875d58c49a39949`, and the
  draft texts, on `c21af2a55f607c62e3c528179a844f02be8223c6`.
- Before and after: HEAD, status hash, diff hash and plan hash equal.
  Reviewer acceptance check: `PASS`.
- Read-back (the copy at the bound base with `--config-base`), deep and
  security each: `PASS model=opus tier=3 effort=xhigh expected=opus/xhigh expected_tier=3 floor=review-scan`,
  exit 0; finish seen after: notification turn.
- Verdicts: deep "not ready to implement" (3 MUST-FIX, 2 SHOULD-FIX, 1 NIT);
  security BLOCKED (1 MUST-FIX, 1 SHOULD-FIX, 2 NIT). Both: every old sentence
  is present, and the texts of the setup-change rule are unchanged.

The main agent checked each finding against the files: all are true. Class:
necessary fix. "Planned" means: not confirmed by a reviewer yet. M1 to M4 do not move (plan revision 2), so their findings are closed by that.

| ID | Severity | Finding | Disposition (planned fix) |
| --- | --- | --- | --- |
| D1-01, D1-02, S1-02 | MUST-FIX, MUST-FIX, SHOULD-FIX | M1 and M2 are needed in a later turn, when a pack read can be denied; the pointer blurs who the orchestrator is; after a context summary the relay exceptions can be missing | M1 and M2 are not moved |
| D1-03, S1-01 | MUST-FIX | The pointer of M3 comes after the offer of a new session in `dev-continue` | "Before you offer or start a session"; "before the start" goes |
| D1-04, S1-04 | SHOULD-FIX, NIT | M4: a resumed session needs the last two sentences; "this bullet" refers to nothing; a header sentence has no use | The two sentences stay in `SKILL.md`; the header sentence goes |
| D1-05 | SHOULD-FIX | The "Not verified" sentence of CB-7 is needed when a pack read fails | It stays in CB-7; the second trigger of the pointer is gone |
| D1-06, S1-03 | NIT | The intro of the R-VER-5 copy in `review-report.md` names only the reviewer | The intro names both reports, and "word for word" is gone |

The fixes of D1-05, D1-06 and S1-03 are in the implementation, whose reviews
confirm them; there is no separate design confirmation round.

Lesson candidates: none in both reports.
