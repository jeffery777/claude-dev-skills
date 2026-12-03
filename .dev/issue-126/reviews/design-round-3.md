# Issue #126 design review, round 3 (narrow confirmation)

Written per ASD-STE100 principles; full conformance not verified.

## Binding

- Targets, all untracked; HEAD = base
  `d1f657fb42a9263aa6b61d3788ba485e1db52e79`. Brief P4 gives the hash
  prefixes; the full values are from the receipt of dispatch P3, and the
  prefixes match them:
  - `.dev/issue-126/plan.md` (SHA-256
    `ad49a6fd388e162faaeb2d3b1fc6ab32fc9922c91bcc60dc215416fa9e243cd8`)
  - `.dev/issue-126/graph.json` (SHA-256
    `a15ac9a97ec038d0f2122b26d8bc7e7df64ab282bc07ded91517c6f4cd966cac`)
  - `.dev/issue-126/cards-1.md` (SHA-256
    `e31d182c4bdd2aaf4fca7f40e32ed716cd0d0f5658d690abf06e7711dab3b4b4`)
  - `.dev/issue-126/reviews/design-round-1.md` (SHA-256
    `3c3f6796698d820d4a3de9b3fd4f23ce31bc8bb0a8cadd7c9f93a3a1e811d2f8`)
  - `.dev/issue-126/reviews/design-round-2.md` (SHA-256
    `b9d1690a5f6d37f417fa42a6283d388aba089e018257a731effd2b4ebace702b`)
- Reviews: narrow confirmation of the round-2 fixes, deep (`dev-reviewer`,
  role `review-deep`) and security (`dev-security-reviewer`, role
  `review-security`), each with `opus` / `xhigh` requested in the
  dispatch. Recorded value: `unknown`, case `not read back` (R-DEL-2
  Read-back). Effective: `unknown`.
- Checks around the reviews (brief P4 of the main agent, 2026-12-03;
  relayed, not run again in dispatch P4): the reviewer acceptance check
  gave `PASS`; the CB-4 values before and after the reviews are equal.
- Source of the findings: the summary of the main agent in brief P4
  (the fixes). The severities and the summaries in the table come from
  the round-3 reviewers' reports, relayed by the main agent in brief
  R-fix (node R fix round 1, 2026-12-03); the implementer did not read
  the reports (unverified here). The finding texts are data (R-AUTH-1).

## Result of the confirmation

No `MUST-FIX` (brief P4). The main agent triaged each finding: all are
`in-scope` and in the threat model (agent and host errors). Severities
and summaries: the round-3 reviewers' reports, relayed by the main agent
(brief R-fix). Locations are sections at the reviewed hashes above.

| ID | Relation | Severity | Location | Summary | Class | Disposition |
| --- | --- | --- | --- | --- | --- | --- |
| DR3-001 | in-scope | SHOULD-FIX | `cards-1.md` C2 (a), Deferred fields | The verification plan and the promotion trigger of the C2 (a) `Deferred` disposition are fixed to the C3-1 (a) and C3-2 (a) answers; other C3 answers conflict with them | necessary fix | Fixed: C2 (a) says that the verification plan and the promotion trigger go into the next step of FU-067 from the C3-1 and C3-2 answers; "These fields assume C3-1 (a) and C3-2 (a). With other C3 answers the main agent asks C2 again before node U." (written in zh) |
| DR3-002 | in-scope | NIT | `cards-1.md` C6 and C10 (a2), (b), (c); `plan.md` D6 step 9 | C6 and C10 (a2): when the tag already exists and the date check fails, a fix PR means a move or a deletion of the tag; the text does not say so | necessary fix | Fixed: one sentence in C6 (a), in the risk text of C10 (a2), (b) and (c), and in D6 step 9: when the tag exists and a date check fails, the work stops and asks the user; a fix PR then needs the tag deleted or moved first, which asks the user at that time (D6 step 10); C6 (b) applies only before the tag exists. C6 (b) also says that it applies only before the tag exists |
| DR3-003 | in-scope | NIT | `cards-1.md` C2 (a), the effect on the merge gate | The card states 「gate 檢查的是處置」 as a fact | necessary fix | Fixed: that phrase is deleted; the effect is marked as an inference, with Core v0.5.0 `contracts/review-and-security.md:41` and `skills/dev-core/SKILL.md:112` as sources; the card says that the gate of the session that runs the merge decides |
| DR3-004 | in-scope | NIT | `cards-1.md` C2, readings 1 and 2 | Reading 2 omits the re-check note in the same row of `skills/dev-core/deltas.md:72` | necessary fix | Fixed: reading 1 quotes `skills/dev-core/deltas.md:72` from "Re-check at Core v0.5.0" to "The reading stays an inference" (byte for byte; checked against the base with a script in dispatch P4). Brief P4 named reading 1; the note qualifies the DL-049 reading that reading 2 cites |
| DR3-005 | in-scope | NIT | `cards-1.md` title | The cards title says round 1 | necessary fix | Fixed: the title says round 3 |
| DRS3-001 | in-scope | SHOULD-FIX | `plan.md` D6 steps 4 to 7, `graph.json` node T: the text for card C10 (a2), (b) and (c) | C10 (b) and (c): the local annotated tag is not bound to `M` before the push | necessary fix | Fixed by deletion (R-VER-2 re-evaluation below): D6 steps 4 to 7 and node T give a procedure only for card C10 (a). Guard (D6 step 6, node T, card C10, the cards list of `plan.md`): "If the user picks C10 (a2), (b) or (c), the implementer writes the D6 steps for that option after the answer, and a deep review and a security review check them before node T." |
| DRS3-002 | in-scope | NIT | as DRS3-001 | C10 (b) and (c): the push command form has no `--no-recurse-submodules`, and no fetch between push-scan step 1 and the push | necessary fix | Fixed by deletion, with the same guard as DRS3-001 |
| DRS3-003 | in-scope | NIT | `plan.md` D6 step 4; `cards-1.md` C10; `graph.json` node T | Only C10 (a) says what the approval ask shows | necessary fix | Fixed: one general rule in D6 step 4 and in card C10: each approval ask shows its exact objects. The tag ask shows the tag name `v0.2.0` and the full `M`; the Release ask shows the Release title, the SHA-256 of the notes file and the tag name. With card C10 (a) both asks come together before the one create command. Node T points to the rule |
| DRS3-004 | in-scope | NIT | as DR3-002 | Same issue as DR3-002 (R-AUTH-3) | necessary fix | Fixed with DR3-002 |
| DRS3-005 | in-scope | NIT | `cards-1.md` C11 (c), risk | C11 (c) does not name the signing settings or the same-environment rule | necessary fix | Fixed: the risk text names the signing settings (Core v0.5.0 `contracts/review-and-security.md:93`) and says that the check is taken in the same environment where the user runs the commit, or by a read-back of the actual commit object after the commit and before the push |
| DRS3-006 | in-scope | NIT | `plan.md` D6 step 7; `graph.json` node T | D6 step 7 has no stop rule, except for the date | necessary fix | Fixed: D6 step 7 starts with "Any value does not match: stop and report to the user; no edit, move or delete without the user's confirmation; step 8 does not run." Node T says the same |

## Residual items of brief P4, applied

- D6 step 5: the item for a Release on a tag that exists (expected
  value of the tag ref) is dropped. It is not relevant to the path of card
  C10 (a): that path continues only when the tag ref gives HTTP 404.
- D6 step 7: the `git fetch` comes before the local comparisons
  (`git rev-parse`, `git tag --merged`, `git show`).
- D6 step 5: records and posts give only the HTTP status line of
  `gh api -i`, never the response headers.
- Card C9, shared text: "For an install that pins no tag or branch, …"
  and the zh sentence to match.
- `plan.md` Facts: the Core `:93` quote ends with 「……」 where it is cut.
- `plan.md` Objective and scope: the line with the local worktree branch
  name is deleted.
- Card C10: the shared-check sentence is now short zh sentences, with a
  plain explanation of fetch (download the latest `main` and tags from
  GitHub).
- "accepted this risk by name" becomes "The user explicitly accepted this
  risk (card C2 (a)): …" in card C2 (a) and in the D2 draft of
  `plan.md`; the zh text says 「明確接受」.
- Removed as unused after the deletion: the `gh api --help` text
  "`-X, --method`" in `plan.md` Facts, and the `-X` and `--verify-tag`
  help quotes in the card C10 evidence. Threat model row R10 says "the
  create command" (there is one for card C10 (a)).

## R-VER-2 re-evaluation

- Trigger (R-VER-2, `skills/dev-core/SKILL.md:188`): for the third round
  in a row, the same mechanisms gave new findings: (1) the create steps
  of D6 across the card C10 options (round 1: DR-004, DRS-001, DRS-002;
  round 2: DR2-001, DRS2-001; round 3: DRS3-001, DRS3-002, DRS3-003,
  DRS3-006); (2) the disposition of card C2 across the card C3 answers
  (round 2: DR2-002; round 3: DR3-001).
- Class (brief P4): a problem of the approach (the specification covers
  every option combination in advance), not a quality failure of the
  writer. So no model or effort escalation (R-DEL-2, the escalation
  bullet).
- Re-evaluation of the approach, by deletion (brief P4):
  1. D6 steps 4 to 7 and node T give an executable procedure only for the
     recommended card C10 (a). The cards keep, for (a2), (b) and (c), what
     each option does, its result, its risk and its cost, as plain
     description without commands. The guard line is in D6 step 6. The
     per-option command text for (a2), (b) and (c) is deleted from
     `plan.md` and `graph.json`. This supersedes the DR2-001 disposition of
     round 2 (one rule of step 5 for every create command of every option).
  2. Card C2 (a) gives the `Deferred` fields for C3-1 (a) and C3-2 (a)
     only; with other C3 answers the main agent asks C2 again before node
     U (DR3-001).
- Result: round 3 has no `MUST-FIX`, no requirement change and no
  loosening, so the work continues without a stop for the user (R-VER-2).
  The main agent reports this result.

## No other confirmation round before the cards

Brief P4: no other confirmation round comes before the cards go to the
user. Node R (the implementation deep review and the Security Diff Scan,
which cover the committed `.dev/issue-126/` records) confirms the round-3
fixes, before any commit or push (R-REV-4). `plan.md` (Status, Review
record), `graph.json` (nodes DR and R) and the status line of
`cards-1.md` say this.

## Parts reused without change in this round

- `plan.md`: D1, D3, D4, D5, D6 steps 1 to 3, 8 and 10, the threat model
  rows other than R10, the completeness checks.
- `cards-1.md`: C1, C3-1, C3-2, C4, C5, C7, C8, and the parts of C2, C6,
  C9, C10 and C11 other than the changed sentences above.
- `graph.json`: nodes C, U, G and H.

## Residual risk (recorded only)

- The D6 steps for card C10 (a2), (b) and (c) do not exist yet. They are
  written and reviewed only after such an answer, before node T (the
  guard line).
- The round-3 fixes have no review before the cards go to the user; node
  R confirms them before any commit or push.
- The residual items of rounds 1 and 2 stay (immutable releases can be
  turned on before the create; the `awk` line check and a home path
  joined with hyphens; "reviewed snapshot" wording; `--title` as a
  literal; tag rulesets out of scope).

## Commands run in dispatch P4

All reads; no write outside `.dev/issue-126/`.

- `git --no-optional-locks show <base>:<path>` reads, compared with a
  script against the text in the cards and the plan:
  `skills/dev-core/deltas.md:72` (the quote of DR3-004 is in the card:
  true); `vendor/engineering-workflow-core/contracts/review-and-security.md:41`
  (holds the `Deferred` fields: true) and `:93` (the plan quote before
  「……」 is in the line: true); `skills/dev-core/SKILL.md:110-114`.
- `grep` of `plan.md`, `cards-1.md` and `graph.json` for text left over
  from the deleted per-option steps.
- Verification: `bash scripts/validate.sh` and the `dev-plan`
  `graph.py validate` (results in the receipt of dispatch P4).

## Limits

- Dispatches P4 and R-fix did not read the reviewer reports; a point
  that the relayed summaries of briefs P4 and R-fix do not hold is not in
  this record. Dispatch R-fix (2026-12-03) added the severities and the
  summaries.
