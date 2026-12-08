# Issue #128 design review, round 2

Written per ASD-STE100 principles; full conformance not verified.

## Binding

- Targets, all untracked; HEAD = base
  `fcea1a8ac1e96a1f7438a635012b5de65fc133dc`: `.dev/issue-128/plan.md`
  revision 2 (SHA-256
  `d34a12783b62384f0cbb3f333d9ae4cb0acb9cd877c2e971a11458e53140e9e7`),
  `cards-1.md` (`6c649a5a…6be3`), `cards-2.md` (`7d5dccb4…bbef`),
  `graph.json` (`6202aa2c…3390`), `reviews/design-round-1.md`
  (`ef02ad29…c1fa`).
- Checks before and after (same Bash command as the CB-4 commands): reviewer
  acceptance check `PASS`, exit 0, both times. CB-4: HEAD `fcea1a8…`, status
  hash `024591b1…1fc1`, diff hash `e3b0c442…b855`, every exit 0, equal before
  and after. The target hashes are equal before and after.
- Deep review: `dev-reviewer`, role `review-deep`, requested `opus`/`xhigh`.
  Read-back (call form of round 1, `--floor review-scan`): `PASS model=opus
  tier=3 effort=xhigh expected=opus/xhigh expected_tier=3
  floor=review-scan`, exit 0. Effective: `unknown`.
- Security review: `dev-security-reviewer`, role `review-security`,
  requested `opus`/`xhigh`. Read-back: `PASS model=opus tier=3 effort=xhigh
  expected=opus/xhigh expected_tier=3 floor=review-scan`, exit 0. Effective:
  `unknown`.
- Both ran in the background; each finish is its task notification, whose
  `<task-id>` equals the agent ID of the harness line of the dispatch result.
- The finding texts below are the main agent's summary of the two reports
  (data, R-AUTH-1).

## Round-1 findings

Security: 10 of 11 fixed, DR1-S-08 partly fixed (DR2-S-04). Deep: 9 of 11
groups fixed, DR1-S-08/D-03 and DR1-D-09 partly fixed (DR2-D-02, the trace
rows below).

## Findings and dispositions

| ID | Severity | Summary | Class | Disposition |
| --- | --- | --- | --- | --- |
| DR2-D-01 | MUST-FIX | M13 covers "every dispatch that is not a review or a scan", and M27 covers required reviews and R-REV-9 scans; a review that is not required (the deep review of `dev-retro` step 5, `skills/dev-retro/SKILL.md:284`; an extra pass, `skills/dev-review/SKILL.md:116`) is read back but no sentence stops the use of its result when the read-back does not pass | necessary fix; R-VER-2 stop (MUST-FIX) | card I128-R2-C1 |
| DR2-S-02 | REQ-GAP | The session sentence says that the decision is no acceptance of the user of another project, but not what the agent does there; that user confirms a new session (REQ-017) without knowing that the pack does not read its model and effort | needs human decision | card I128-R2-C2 |
| DR2-S-01 | SHOULD-FIX | The non-edit check `git diff <base> -- <files>` compares the working tree, not the index or the head, runs only at the commit, and has no block bounds | necessary fix | rev 3: `git diff --cached --quiet <base> -- <files>` before each commit; `<base> <head>` before the push and the PR; block bounds as `tests/test_reviewer_acceptance.py` gives them; D-032 from its heading to the next heading, both languages |
| DR2-S-03, DR2-D-03 | SHOULD-FIX | The planned negative test hits the planned new text (new sentence 1, O17), the kept history (DL-049) and needs whitespace normalization | necessary fix | rev 3: test only the rule files of Changes 1 and 2 (not `deltas.md`), with the normalized `read()`, and only the exact narrowing phrases; new sentence 1 and O17 reworded; the `#41` and owner-login check covers `skills/**` (except `deltas.md`) and `agents/**` |
| DR2-D-02, DR2-S-04 | SHOULD-FIX / NIT | The unknown kinds miss some causes of `unknown` in the same file; "no path for `<DIR>`" must also say "and documents no default location"; new sentence 4 calls `not read` a case, not a kind | necessary fix | rev 3: catch-all "every other `unknown` outcome of this rule has the kind `read failed or restricted`"; the `<DIR>` wording; "kind `not read`" |
| DR2-D-04 | SHOULD-FIX | DoD 3 names the DL-049 note as a place of the session defect; card I128-R1-C2 (a) keeps the session defect out of the deltas | necessary fix | rev 3: DoD 3 drops "DL-049 note" |
| DR2-D-05 | NIT | M04 and M33 are word-for-word restorations, not "with a change" | necessary fix | rev 3 |
| DR2-D-06 | NIT | `task-brief.md` sentence is at `:23`; M13 to M25 and M42 need their places | necessary fix | rev 3: locators with the sentence start; "after `readback-gate.md:28`, in pre-#104 order"; M42 after M41 |
| DR2-S-05 | NIT | "at the time of the read-back" can freeze the work-floor reading | necessary fix | rev 3: "…, or later, before the node is complete, when this session finds that the work floor applies; the result then does not pass" |
| DR2-S-06 | NIT | M26 names only pack agents; a substitute that CB-4 allows can have Bash too | necessary fix | rev 3 |
| DR2-S-07 | NIT | The `#41` test covers only `SKILL.md` | necessary fix | rev 3 (with DR2-D-03) |
| DR2-S-08 | NIT | The sentence comparison script is outside the repository; most restored sentences have no test | necessary fix | rev 3: the test file holds each restored sentence (M05 to M43 as kept) as data and checks it in the normalized rule text |
| DR2-S-09 | NIT | `graph.json` lacks REQ-007 | necessary fix | rev 3 |
| DR1-D-09 (rest) | SHOULD-FIX | The trace has no rows for M04 to M12, M26, M37, M39 to M43, O7 to O9, O17, and new sentence 3 | necessary fix | rev 3 |

Note (implementation review round 1, IR1-S-02): the session sentence of
the next paragraph ("Residual risks named by the reviews …") was written
before the user answered card I128-R2-C2. The
user's change allows the read with the host's session tool, and card
I128-IR1-C1 (a) keeps "never with another command or tool" (`cards-4.md`).

Residual risks named by the reviews and taken into rev 3: M24 "until … a
recorded decision loosens the floor" becomes "for work at the floor, …"; the
session sentence also says that the main agent does not read a session's
model or effort with another command or tool, or from the host's session
tool output, until FU-067 (DR2-S residual; part of card I128-R2-C2); the
D-031 item 3 lines (`docs/design-proposal.md:1044`, `:4935`) get notes; Core
v0.5.0 `workflow.md:63` alone may already ask for a session read-back
(inference), so new sentence 4 names both.

## R-VER-2 re-evaluation

Trigger: design rounds 1 and 2 each reported a new `MUST-FIX` (DR1-S-01,
DR2-D-01). Both are the same kind: the boundary of the set of dispatches
whose result is stopped. Spec and acceptance: unchanged (cards I128-C2 (a),
I128-R1-C1 (a)). Approach: the plan named the set in two parts with
different words ("not a review or a scan" and "required review"), which left
a gap. Rev 3 names one set ("every subagent dispatch") and gives each part
by its complement. The other findings are wording, locators and tests. The
stop goes to the user because of the `MUST-FIX` (card I128-R2-C1) and the
`REQ-GAP` (card I128-R2-C2); card I128-R2-C3 asks how to check rev 3.

## Lesson candidates (from the reports; not adopted here)

- Locator errors in two rounds (DR1-S-09, DR2-D-06): give the sentence start
  with each line number (two events).
- A set split into two parts with different words leaves a gap (DR2-D-01,
  DR2-D-04): name the complement of each exception (one event).
- A negative test whose phrases appear in the planned new text or kept
  records (DR2-S-03) (one event).
- `git diff <commit> -- <path>` compares the working tree (DR2-S-01) (one
  event).
