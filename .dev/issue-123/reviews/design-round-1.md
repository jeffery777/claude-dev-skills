# Design review round 1 — Issue #123 (plan revision 1)

Condensed record by the main agent of two independent reports; written per
ASD-STE100 principles; full conformance not verified.

- Target: working tree at `ee629a9e2ac251ed206b0ec899b4ac2894a20540` plus the
  untracked plan (SHA-256 `ceff8a5a0630f9a09fccddd3b89c0b39f792f0c99f42e80ea6ab8d8ab4e14b1f`).
- Before and after: HEAD, the status hash and the diff hash were equal.
  Reviewer acceptance check: `PASS`.
- Read-back call: `git --no-replace-objects cat-file blob ee629a9e2ac251ed206b0ec899b4ac2894a20540:skills/dev-core/scripts/model_effort_readback.py | python3 -I - subagent --config-base ee629a9e2ac251ed206b0ec899b4ac2894a20540 --floor review-scan … --expect-model opus --expect-effort xhigh`
  - security (`dev-security-reviewer`): `PASS model=opus tier=3 effort=xhigh expected=opus/xhigh expected_tier=3 floor=review-scan`, exit 0; finish seen after: notification turn.
  - deep (`dev-reviewer`): `PASS model=opus tier=3 effort=xhigh expected=opus/xhigh expected_tier=3 floor=review-scan`, exit 0; finish seen after: notification turn.
- Verdicts: security BLOCKED (1 MUST-FIX, 5 SHOULD-FIX, 1 NIT); deep changes
  needed (2 MUST-FIX, 4 SHOULD-FIX, 1 NIT, 1 SCOPE-CREEP). Neither found a
  path of a setting below a floor, and both found that the setup-change rule
  does not apply.

The main agent checked each finding against the files named; all are true and
in the threat model (agent or host errors). Class of each: necessary fix,
except where the table says otherwise. "Fixed" means fixed in revision 2 and
in the rule text; the implementation review confirms it.

| ID | Severity | Finding | Disposition |
| --- | --- | --- | --- |
| S1-01, D1-03 (b) | MUST-FIX | No default for a message whose sender the session cannot tell; "scheduled" lost | Fixed: T1, one clause and one word |
| D1-01 | MUST-FIX | "Reviews and scans get their table values." contradicts T3 | Fixed: deleted, also in section 4 (zh and en) |
| D1-02, S1-05 | MUST-FIX / SHOULD-FIX | The `dev-retro` confirmation is a named user decision (Issue #120, card V2 (a)) | Fixed: left out; the orchestrator agreed (2026-12-15) |
| S1-02, D1-03 (a) | SHOULD-FIX | The host premise has no source | Fixed: observation in the plan and D-038 residual risk 5; FU-041 item (2) stays open |
| S1-03 | SHOULD-FIX | T1 has no exception for a decision that loosens a floor | Fixed: T1 |
| S1-04 | SHOULD-FIX | T4 is not bound to a message of the orchestrator | Fixed: T4, and "in its own message" in T1 |
| S1-06 | SHOULD-FIX | Residual risks incomplete; two statements without support | Fixed: D-038 |
| D1-04 | SHOULD-FIX | A raise became a new minimum; no node named | Fixed: "A lower setting … for the node that it names"; the T8 insertions are gone |
| D1-05 | SHOULD-FIX | An escalated setting could be lost when another session runs the node | Fixed: T6 |
| D1-06 | SHOULD-FIX | Living texts and loosened cards incomplete | Fixed: records of the plan, DL-057, D-038. REQ-029 stays: its sentence is still true |
| S1-07 | NIT | "question or options" | Fixed: "the question that they answer with its options" |
| D1-07 | NIT | A false pointer; M13 | Fixed: pointer changed; M13 needs no change |
| D1-08 | SCOPE-CREEP | A missing part led to a question to the user | Fixed: only unclear words do |

Lesson candidates of both reports: one each, L2, judgment "keep as is": trace
each deleted fail-closed sentence and the card behind it when a general rule
replaces a narrow one. One event.

Not reviewed: how the host shows a message of a sibling session.
