# Design review round 1 — Issue #148 (plan revision 1)

Condensed record by the main agent of two independent reports; written per
ASD-STE100 principles; full conformance not verified.

- Target: `1ded6e84b70a1d829f2c28664dcb2e47cdfe5f62` plus the untracked plan,
  SHA-256 `2de45888266b9fbac0e994b44de82b4866a43f323d8bc040f039bb5f6913cc04`.
- Before and after: HEAD, status hash, diff hash and plan hash equal.
  Reviewer acceptance check: `PASS`.
- Read-back (script of the base, `--config-base` the same ID, `--floor
  review-scan`), deep (`dev-reviewer`) and security (`dev-security-reviewer`)
  each: `PASS model=opus tier=3 effort=xhigh expected=opus/xhigh expected_tier=3 floor=review-scan`,
  exit 0; finish seen after: notification turn.
- Verdicts: deep "changes needed" (2 MUST-FIX, 4 SHOULD-FIX, 2 NIT); security
  BLOCKED (1 MUST-FIX, 6 SHOULD-FIX). The setup-change rule is not touched.

Each finding was checked against the named files; all are true. Class of each:
necessary fix.

| ID | Severity | Finding | Disposition |
| --- | --- | --- | --- |
| D-01 | MUST-FIX | The texts make the pack larger | Fixed: measured on a copy, smaller than the base |
| D-02, S-06 | MUST-FIX / SHOULD-FIX | T2: a closed list for `gap` moves a decision of the user to the agent | Fixed: T2 deleted |
| S-01, D-03 | MUST-FIX / SHOULD-FIX | T3 lets an agent defer a finding of an R-REV-9 scan | Fixed: deleted; R-REV-3 already allows `Deferred` for a `NIT` |
| S-02 to S-04, D-04 | SHOULD-FIX | T6: "knows of no change" passes unseen; cases without an action; headless sentences contradict; a clean redo can hide findings | Fixed: new paragraph; the old sentences are changed or deleted. `not observable` stays a cause for a stop at once (direction of the orchestrator), against D-04 (e) |
| S-05 | SHOULD-FIX | T1: "security finding" is not defined; host errors missing; scope too wide | Fixed |
| S-07, D-05 | SHOULD-FIX | T8: "one place" conflicts with records that must hold a quote | Fixed: exception for a record that a rule asks for the quote; `deltas.md` keeps its sentence |
| D-06 | SHOULD-FIX | `agents/dev-implementer.md` keeps the old R-RIG-3 | Fixed |
| D-07, D-08 | NIT | Section 4 and R-EVD-3 restate old text; DL-049 is a loosening | Fixed in the edit list |

Residual risk: the main agent that wrote a change can judge a wording edge
itself; the reason is in the record, and findings of a security review or scan
and Core blockers are out of its reach.

Lesson candidates of both reports: none. Nobody reviewed the records, which did
not exist yet.
