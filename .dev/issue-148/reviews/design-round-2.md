# Design confirmation round 2 — Issue #148 (plan revision 2)

Condensed record by the main agent of two independent reports; written per
ASD-STE100 principles; full conformance not verified.

- Target: the proposed diff, SHA-256
  `6be49ee0dcec0f939d4e86afeb9bf0cc292a20305a7fdb60dd4570b1ab90dc5f`, on
  `1ded6e84b70a1d829f2c28664dcb2e47cdfe5f62`; plan SHA-256
  `e1f729e2a35553f1ddc94f443b3c3d838dca357803b9da057b9d2ac214c3814b`.
- Before and after: HEAD, status hash, diff hash and plan hash equal.
  Reviewer acceptance check: `PASS`.
- Read-back (as in round 1), deep and security each: `PASS model=opus tier=3 effort=xhigh expected=opus/xhigh expected_tier=3 floor=review-scan`,
  exit 0; finish seen after: notification turn.
- Verdicts: deep PASSED (5 NIT); security "changes needed" (1 SHOULD-FIX,
  1 NIT). Both: round 1 is fixed, and no path lets a review or scan count
  without a passing read-back.

| ID | Severity | Finding | Disposition |
| --- | --- | --- | --- |
| S2-01 | SHOULD-FIX | R-REV-4: the split sentence loses the limit "of this pack" | Fixed: one sentence again |
| S2-02, D2-01 | NIT | DL-058 leaves out a limit and does not supersede older rows | Fixed |
| D2-02 | NIT | A headless run no longer ends before the escalation re-run of `dev-review` | Kept, named in DL-058 and on the card; note in D-028 |
| D2-03 | NIT | "a wrong call" stops at once; line 30 says "as for any other outcome" | Fixed |
| D2-04 | NIT | `requirements-wiki.md` loses the sentence for every quote | Fixed: the old sentence stays |
| D2-05 | NIT | DL-047 still names the quote | Fixed |

Also done from the residual items: a redo that the user chooses gets no
automatic redo; `test_each_dispatch_readback.py` keeps pin M28. The
implementation review checks these fixes.

Lesson candidate (security report): when an edit splits a sentence that starts
with a scope, check that each part keeps the scope. L2, one event, keep as is.
