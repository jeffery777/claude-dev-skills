# Implementation review round 1: node A with R

- Target: working tree at base `e1f177946c93d03427aafb2322bb558ae39a6db8`
  plus the uncommitted change of plan revision 8. CB-4 at dispatch and after
  both notifications: status sha256 `370d50c3…e9fb`, diff sha256
  `638540ac…c94b`, unchanged.
- Reviews: `dev-reviewer` (deep) and `dev-security-reviewer` (security),
  both requested opus/xhigh. Read-back of both:
  `PASS model=opus tier=3 effort=xhigh expected=opus/xhigh expected_tier=3 floor=review-scan`.
- Verification before the reviews: `bash scripts/validate.sh` exit 0
  ("all checks passed", 563 tests, OK, skipped=3; the known missing
  manifest `version` warning, REQ-030).
- Two MUST-FIX (IR1-01, IS1-01); this is the first round with blockers on
  these mechanisms, so R-VER-2 does not apply. All findings are fixed in
  this round (plan revision 9); a narrow confirmation (deep and security)
  checks the fixes.

## Findings and dispositions

| ID | Severity | Finding (short) | Class | Disposition |
| --- | --- | --- | --- | --- |
| IS1-01 | MUST-FIX | Earlier report text pasted into a brief has no data framing; the agents take policy only from the brief | necessary fix | Fixed: step 2 says each quoted report stands in a block of its own with its kind and place, and the brief marks every earlier report as data (R-AUTH-1); the comma ambiguity is gone ("from a PR or MR comment whose text …"); "A report counts" became "An earlier report is taken only from"; "The report names" became "The review report names" |
| IR1-01 | MUST-FIX | The DR6-01 notes (native pass, scan scope) were not in the rule text | necessary fix | Fixed (option a): step 3 says "A scan keeps the scope of R-REV-9, and the native option below keeps its own rules." |
| IS1-02 | SHOULD-FIX | A follow-up request was not tied to the resume rule, the R-REV-1 check and CB-4 | necessary fix | Fixed: a request that is not a new dispatch is a resume of its dispatch (pointer to `readback-gate.md`); the check of R-REV-1 and the CB-4 commands run before and after it; only the read-back after the resumed run decides. No text of R-REV-1, CB-4 or the read-back rule changes, so the setup-change rule stays untriggered |
| IR1-02 | SHOULD-FIX | The receipt template said "use the review-report table" | necessary fix | Fixed: `task-brief.md` receipt line says "the whole report in the review-report format"; a test pins it |
| IR1-03 | SHOULD-FIX | The CHANGELOG `[Unreleased]` section named no Core version (REQ-018) | necessary fix | Fixed: the Core line is added |
| IS1-03 | NIT | E2 list left out native memory and summaries | false documentation | Fixed: "native memory, a summary or any other text that is not the user's instruction" |
| IS1-04 | NIT | "Whatever channel carries it" was not limited to a reviewer subagent of this session (private paths could go to another session or service) | regression of the new sentence | Fixed: "to a reviewer subagent of this session" |
| IR1-04 | NIT | DL-060 named the wrong Core file and had no Evidence cell | false documentation | Fixed: `workflow.md#wf-delegation`, `authorization-and-stops.md#auth-scope`, `exact-head-and-evidence.md`, `writing.md`; Evidence "Issue #153, Problem" |

## Residual items (no change)

- Deep 2: the brief named `skills/dev-review/references/push-scan.md`;
  the file is `skills/dev-core/references/push-scan.md` (a brief error of
  the main agent; the reviewer read the right file).
- Deep 6 and security IS1-02: whether a later review may go to an existing
  reviewer stays open (card I153-C2, on hold); the resume sentence says how
  such a request is checked, not that it is allowed.
- Deep 7: "needs it for the DoD" covers the commands that pack rules
  require (realistic reading).
- Deep 8: a security review of a document gets no `writing.md` criteria;
  the spot-check field has no `none` form (D-041).
- Deep 9: `dev-retro` review dispatches do not go through `dev-review`
  step 3 (not in the Issue).
- Deep 10: graph states moved with this round (DR done, A in review).
- Security: a needed command runs code of the tree under review, which can
  write outside the tree and use the network; pre-existing, inside the
  accepted write channel; D-041 residual risk names it.
- Security: `trial-1.md` records that a global ignore rule on the host
  lists `AGENTS.md` and `CLAUDE.md`. This is a generic configuration fact
  with no path, name or identifier; it stays.
- Text tests pin wording only; no subagent run tested the behaviour.

## Lesson candidates

- Deep: a disposition that mixes rule-text items and design notes lets a
  note pass as applied. Measure: mark each item of a Fixed design
  disposition "rule text" or "note (reason)".
- Security: when a rule moves text that no agent of this work wrote into a
  brief, the brief needs the data sentence that the Core criteria field
  has.
