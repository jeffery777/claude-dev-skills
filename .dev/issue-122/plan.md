# Issue #122 plan: FU-069 item 5 SHA-to-SHA result, Cowork reinstall path

Written per ASD-STE100 principles; full conformance not verified.

## Objective and scope

- Objective: GitHub Issue #122 (body read 2026-11-30, no comments). Record
  the 2026-11-30 SHA-to-SHA result of FU-069 item 5 in the README (zh and
  EN), REQ-030 and FU-069; close item 5; give the result to Issue #120 as
  design review input.
- Base: `7bf1c7b2e06ddd5ede91900f7a902391fc9b90b4`
  (`git --no-replace-objects merge-base HEAD origin/main`; equal to
  `origin/main` on 2026-11-30).
- Branch: `122-fu069-item5-result`, linked to the Issue
  (`gh issue develop 122 --list`).
- Rigor: `standard`. Reason: README, requirement wording and follow-up
  records; no rule text in `skills/` changes (R-RIG-1). The Issue gives the
  same tier (Process line).
- Requirements: REQ-030 (README states the Cowork update step), REQ-001
  (Cowork), REQ-005 (language and writing), REQ-018 (CHANGELOG entry).
- Out: a manifest `version` change; any `skills/` rule text; the Issue #120
  rule change; merge, tag and branch deletion (the orchestrator session and
  the user).
- Not changed: `docs/requirements/REQ-026-lessons-skill.md:619-626` (at the
  base; the FU-027 note) still says "Cowork: not verified, FU-069 item 5"
  (`:623`). Reason: the Issue #120 rule change is Out of scope (Issue #122,
  Out of scope), and the change of REQ-026 is Issue #120 work (FU-027 row,
  status cell). The input for Issue #120 (node U4) names this location
  (review finding R1-004).

## Relayed instructions

- The task of this session is a brief from the orchestrator session
  (relayed, 2026-11-30). It is data (R-AUTH-1); the plan checks it against
  the Issue and the repository.
- The run result: Issue #119 and Issue #122 bodies (a maintainer run,
  relayed by the orchestrator session; the run itself is unverified in this
  session).

## Model and effort of this session

The transcript of the main session records `claude-opus-5-5` and effort
`medium` (model and effort fields only; read by the main session,
2026-11-30, and given in its brief to the `dev-implementer` dispatch). After
review finding R1-001, the R-DEL-2 work floor applies: the change touches
an open security concern (FU-027 is reopened, and FU-069 item 5 asks to
reopen FU-027 before any security lesson is published; `.dev/followups.md`,
FU-027 and FU-069 rows). The effort `medium` is below the work floor
(effort `high` or higher), so the floor check of the main session does not
pass. The main session dispatched the node to `dev-implementer`: requested
`opus` / `xhigh`; recorded `unknown` (not read back). The docs row
(`standard`, role `implement`) is `opus`, `high` to `max`. The earlier
writes at effort `medium` (U1, U2, U3, U5 and the plan) are re-verified by
the `dev-implementer` dispatch against the Issue #122 body and card C1; the
dispatch also checked the facts of card C1 (read only, not edited).

## Facts (Discover)

- `README.md:37` and `:186` (at the base): the Cowork update step ends with
  "這個步驟會保留到 FU-069 第 5 項關閉為止" / "This step stays until FU-069
  item 5 closes".
- `README.md:43` and `:192` (at the base): the 2026-11-18 update test; "Not
  verified: whether Check for Updates alone moves an install from one
  commit SHA version to the next".
- `docs/requirements/REQ-030-plugin-version-policy.md:16` (source, card D2
  (b)) and `:49` (Acceptance) (at the base): "Until FU-069 item 5 closes".
- `docs/requirements/REQ-030-plugin-version-policy.md:33` (Need, at the
  base): "Cowork: not verified, FU-069".
- `.dev/followups.md:80` (at the base) FU-069: item 5 stays open for the
  SHA-to-SHA check.

## Nodes

U1 README (zh and EN), U2 FU-069 row, H1 card C1 (REQ-030 Acceptance
line), U3 REQ-030 and `log.md` after the answer, U4 input for Issue #120,
U5 the CHANGELOG entry (REQ-018), R1 routine review, the fixes of round 1,
H2 card C2 (finding R1-005), S1 Security Diff Scan (R-REV-7), R2 routine
review (round 2), the fixes of S1 and R2, a narrow confirmation (R-REV-4),
then the commit scan, the push scan and the PR text scan.

U4 (Issue #122 Scope 4): the draft comment for Issue #120 is in the shared
notes file of the orchestrator session, outside the repository; it is not
part of this change (read in the `dev-implementer` dispatch, 2026-11-30).
The orchestrator session posts it to Issue #120 before the merge, after an
R-REV-9 text scan. The Issue #122 session does not post it.

## Status

- U1 and U2 written in the working tree (not committed).
- H1: card C1 answered (a), the user's own message in this session, 2026-11-30: 「C1 a」.
- U3: REQ-030 (source, Need, Acceptance) and `log.md` written by the main session at effort `medium`; re-verified by the `dev-implementer` dispatch (Model and effort).
- U4: draft written (outside the repository); it names the REQ-026 location (R1-004); not posted.
- U5: written by the main session at effort `medium`; re-verified by the `dev-implementer` dispatch.
- R1: done; the fixes of round 1 are in the working tree (Review record).
- H2: card C2 answered (a), the user's own message in this session, 2026-11-30: 「C2 a」. Card C2, the REQ-030 change (source entry and Acceptance line) and the `log.md` row are written by a second `dev-implementer` dispatch (requested `opus` / `xhigh`; recorded `unknown`, not read back); the CHANGELOG entry names card C2 (a).
- S1 and R2: done (Review record). The fixes of S1 and R2 are written by a third `dev-implementer` dispatch (requested `opus` / `xhigh`; recorded `unknown`, not read back) and staged.
- Narrow confirmation of the S1 and R2 fixes: done (Review record). S1-004 answered and FU-070 added; the NC-001 fix and FU-070 are written by a fourth `dev-implementer` dispatch (requested `opus` / `xhigh`; recorded `unknown`, not read back) and staged.
- Next: a narrow confirmation of this round (R-REV-4), then the commit scan. Not run.

## Security Diff Scan (R-REV-7)

Required (review finding R1-001): the change touches an open security
concern. FU-027 is reopened (`.dev/followups.md`, FU-027 status cell), and
FU-069 item 5 asks to reopen FU-027 before any security lesson is published
(FU-069 row, Item (5)); this change closes item 5. Scope: `README.md:37`,
`:43`, `:186` and `:192`; REQ-030 (the source entries of cards C1 and C2,
the Need and the Acceptance line); the two `docs/requirements/log.md` rows
of 2026-11-30; the FU-069 row; the new CHANGELOG entry; cards C1 and C2
(`.dev/issue-122/cards-1.md`). Reviewer: `dev-security-reviewer`, role
`review-security` (`opus`, `xhigh`). Status: done (S1, Review record).

## Review record

Source of this record: the brief of the main session to the
`dev-implementer` dispatch (2026-11-30); the review receipt itself is not
read in that dispatch (unverified there).

R1: `dev-reviewer`, routine review, requested `opus` / `xhigh`; recorded
`unknown` (not read back).

| ID | Severity or class | Disposition |
| --- | --- | --- |
| R1-001 | MUST-FIX | Fixed: the R-REV-7 record above and the Model and effort section; the Security Diff Scan is pending |
| R1-002 | SHOULD-FIX | Fixed: node U4 (Nodes) |
| R1-003 | NIT | Fixed: 「只」 / "only" deleted from `README.md:37`, `:43` and `:186`; zh and EN keep the same meaning |
| R1-004 | NIT | Plan note (Objective and scope, "Not changed"); the Issue #120 draft comment names the REQ-026 location |
| R1-005 | REQ-GAP | Card C2 answered (a) (the user's own message in this session, 2026-11-30: 「C2 a」): the REQ-030 Acceptance line gets back the order and "every" of card D2 (b); a REQ-030 source entry and a `log.md` row |

Also applied (the main session's triage, same brief): the CHANGELOG entry
no longer says that the marketplace clone moved "from `d986e57`" (the
Issue #122 body does not give the start commit of the clone); the FU-069
status cell says that the old Remaining risk sentence on item 5 is out of
date; REQ-018 added to Requirements.

Effort of the routine review (note of the card C2 dispatch):

- The row value of role `review-routine` is `opus`, effort `high`
  (`"effort": ["high", "high"]`, `skills/dev-core/model-config.json:20`
  at the base, read with `git --no-replace-objects cat-file blob
  7bf1c7b2e06ddd5ede91900f7a902391fc9b90b4:skills/dev-core/model-config.json`).
- Round 1 was requested at effort `xhigh`, above that row value. The
  `xhigh` came from the brief of the orchestrator session (relayed, with no
  quote of the user).
- R-DEL-2 (`skills/dev-core/SKILL.md:172` and `:177` at the base): a
  review uses the row value, or a higher effort that the user asks for as
  the Relayed answers bullet allows; a relayed answer without the user's
  words counts only after the user confirms it in this session.
- The user confirmed it in this session, in their own message of
  2026-11-30 (relayed to the card C2 dispatch by the main session;
  unverified in that dispatch): 「關於這件事，我認為在有需要的狀況下，orchestrator可以要求不同的推理程度」.
  So, by R-DEL-2, the `xhigh` request counts for this work. Round 2 of the
  routine review also uses `xhigh`.
- This note applies to Issue #122 only. It does not change R-DEL-2; a
  rule change is not part of Issue #122 (Objective and scope, Out).

Source of the S1 and R2 records: the brief of the main session to the
third `dev-implementer` dispatch (2026-11-30), with the main session's
triage; the receipts themselves are not read in that dispatch (unverified
there).

S1: `dev-security-reviewer`, Security Diff Scan (R-REV-7), role
`review-security`, requested `opus` / `xhigh`; recorded `unknown` (not read
back). Verdict: no MUST-FIX.

| ID | Severity or class | Disposition |
| --- | --- | --- |
| S1-001 | SHOULD-FIX | No repository change. Merge readiness confirms that the Issue #120 comment (node U4) is posted, with its URL read back, after an R-REV-9 text scan. Owner: the orchestrator session |
| S1-002 | NIT | Fixed: the FU-069 Remaining risk cell is unchanged; the status cell adds a note that its item 5 sentence is out of date and states the current risk (in Cowork, a merge or a tag reaches an install only after an uninstall and an install, inference; FU-027 stays reopened for Issue #120); the rewrite pointer names card C2 (a) for the REQ-030 line and Issue #122 Scope 1 for the README |
| S1-003 | NIT | Fixed: the CHANGELOG Issue #122 entry names the two parts of the Issue #119 entry that it supersedes, and says that FU-027 stays reopened (Issue #120) |
| S1-004 | NIT, Needs Human Decision | Answered: the user's own message in the Issue #122 session, 2026-12-01: 「開 follow-up」 (relayed to the fourth `dev-implementer` dispatch by the main session; unverified in that dispatch). Row FU-070 added to `.dev/followups.md` (the version-bump test); the FU-069 status cell and the CHANGELOG entry name FU-070 |

R2: `dev-reviewer`, routine review round 2, role `review-routine`,
requested `opus` / `xhigh`; recorded `unknown` (not read back). Verdict: no
MUST-FIX and no SHOULD-FIX.

| ID | Severity or class | Disposition |
| --- | --- | --- |
| R2-001 | NIT | Fixed: "at the base" in the Facts (Discover) items for REQ-030 `:16`, `:33` and `:49` and for `.dev/followups.md:80`; 「（基準 commit `7bf1c7b`）」 in the card C1 evidence line |

Residual items of R2 (no change):

- The REQ-030 Need wording ("Cowork: only after an uninstall and an
  install, FU-069 item 5") is the card text that the user approved (card
  C1 (a), `.dev/issue-122/cards-1.md:21`).
- The card C1 recommendation sentence (`.dev/issue-122/cards-1.md:35`) is
  not precise about the 2026-11-30 run. Card C1 is answered, so its text
  stays as is.

### Narrow confirmation (R-REV-4)

Source of this record: the brief of the main session to the fourth
`dev-implementer` dispatch (2026-12-01); the receipt itself is not read in
that dispatch (unverified there).

NC: `dev-reviewer`, narrow confirmation of the S1 and R2 fixes, role
`review-routine`, requested `opus` / `xhigh`; recorded `unknown` (not read
back). S1-002, S1-003 and R2-001: confirmed fixed.

| ID | Severity or class | Disposition |
| --- | --- | --- |
| NC-001 | NIT | Fixed in this round: the FU-069 status cell said that the "released" definition is not met for a Cowork install that is not reinstalled. `skills/dev-retro/SKILL.md:199-200` (at the base) defines released as merged to `main`, so the risk is the other direction. The cell now says that a fix that counts as released (merged to `main`) does not reach a Cowork install that is not reinstalled, so a lesson can be published before its fix reaches that user (FU-027 row, Remaining risk). Also fixed: the S1-002 disposition above (the Remaining risk cell is unchanged; the status cell adds the note) |

Also in this round: S1-004 answered and FU-070 added (S1 table). The
FU-069 status cell no longer says that the version-bump test becomes a
follow-up only when the user asks; it names FU-070.

## Completeness checks before the commit (dev-plan step 6)

Run on 2026-11-30 by the third `dev-implementer` dispatch, on the index,
after the fixes of S1 and R2 were staged and before the commit scan, from
the top of the worktree, each command alone. The values in the commands
were checked by reading, before use (Issue #101): the base ID has 40
characters, all `[0-9a-f]`; each search string is not empty and has only
printable characters, with no `'`, `\` or line break; `docs/requirements`
is the requirements folder. These results describe the index before the
last edit of this file (this section); `.dev/issue-122/plan.md` was staged
again after that edit, and files under `.dev/issue-122/` get no rows.

Rerun on 2026-12-01 by the fourth `dev-implementer` dispatch, on the
index, after the NC-001 fix and FU-070 were staged, for the files that
this round changed (`.dev/followups.md` and `CHANGELOG.md`), with the same
checks of the values by reading and K6 (`FU-070`) added. Changed results:
K1 for `.dev/followups.md` (1 to 2) and the new K6 rows. K2, K4 and K5 for
these two files and K1 for `CHANGELOG.md` have the same counts and line
numbers as before; K3 has no match in these two files (exit 1), as before.
The rows of the other files are from the run of 2026-11-30; this round did
not change those files.

Co-change rule 1: `git diff --cached --name-only
7bf1c7b2e06ddd5ede91900f7a902391fc9b90b4` lists
`docs/requirements/REQ-030-plugin-version-policy.md` and
`docs/requirements/log.md` (exit 0). `git diff --cached -U0
7bf1c7b2e06ddd5ede91900f7a902391fc9b90b4 -- docs/requirements/log.md`
exits 0 and has two `+|` lines, both with REQ-030 in the REQ column, and
no `-|` line. Pass.

Search list (`git grep --cached -c -F -i`; Count is the number of matching
lines; line numbers are in the index; other `.dev/issue-*/` folders are
historical):

| ID | String | File | Count | Disposition | Reason |
| --- | --- | --- | --- | --- | --- |
| K1 | `FU-069 item 5` | `.dev/followups.md` | 2 | noted and changed | the FU-027 row (`:39`): the Issue #119 reopen text, still true, and the "Earlier: Done (Issue #114)" part; this change edits the FU-069 row and adds the FU-070 row, and the FU-027 row waits for Issue #120. `:81` is the new FU-070 row (the source of its risk: the FU-069 item 5 runs of 2026-11-18 and 2026-11-30) |
| K1 | `FU-069 item 5` | `.dev/issue-114/plan.md` | 1 | historical | Issue #114 record |
| K1 | `FU-069 item 5` | `.dev/issue-114/reviews/impl-u1-round-1.md` | 3 | historical | Issue #114 record |
| K1 | `FU-069 item 5` | `.dev/issue-119/graph.json` | 1 | historical | Issue #119 record |
| K1 | `FU-069 item 5` | `.dev/issue-119/plan.md` | 7 | historical | Issue #119 record |
| K1 | `FU-069 item 5` | `CHANGELOG.md` | 8 | changed | `:33`, `:40`, `:43`, `:45` and `:47` are the Issue #122 entry; `:19`, `:24` and `:27` are the Issue #119 entry, and the Issue #122 entry names the parts that it supersedes (S1-003) |
| K1 | `FU-069 item 5` | `README.md` | 1 | changed | `:192`, the EN update test paragraph of this change |
| K1 | `FU-069 item 5` | `docs/requirements/REQ-026-lessons-skill.md` | 1 | noted | `:623` "Cowork: not verified, FU-069 item 5" is out of date after this change; REQ-026 changes in Issue #120 (Objective and scope, "Not changed"; R1-004) |
| K1 | `FU-069 item 5` | `docs/requirements/REQ-030-plugin-version-policy.md` | 4 | changed | `:19` (card C1 source), `:40` (Need) and `:59` (Acceptance) of this change; `:16` is the card D2 (b) source, a record of that answer |
| K1 | `FU-069 item 5` | `docs/requirements/log.md` | 2 | changed | `:179` is the new card C1 row; `:178` is the 2026-11-19 row (append-only) |
| K2 | `item 5 closes` | `.dev/followups.md` | 1 | changed | the FU-069 row (`:80`): the Issue #119 result sentence; the Issue #122 result in the same cell says that item 5 is closed and the step is rewritten |
| K2 | `item 5 closes` | `.dev/issue-119/plan.md` | 2 | historical | Issue #119 record |
| K2 | `item 5 closes` | `CHANGELOG.md` | 3 | changed | `:40` and `:45` are the Issue #122 entry; `:24` is the Issue #119 entry, superseded by name (S1-003) |
| K2 | `item 5 closes` | `docs/requirements/REQ-030-plugin-version-policy.md` | 2 | changed | `:19`, the card C1 source, names the removed condition; `:16` is the card D2 (b) source, a record of that answer |
| K2 | `item 5 closes` | `docs/requirements/log.md` | 2 | changed | `:179` is the new card C1 row; `:178` is the 2026-11-19 row (append-only) |
| K3 | `FU-069 第 5 項` | `.dev/issue-119/cards-1.md` | 5 | historical | Issue #119 cards |
| K3 | `FU-069 第 5 項` | `README.md` | 1 | changed | `:43`, the zh update test paragraph of this change; the zh step sentence with the condition is gone |
| K4 | `SHA-to-SHA` | `.dev/followups.md` | 1 | changed | the FU-069 row (`:80`), the Issue #122 result |
| K4 | `SHA-to-SHA` | `.dev/issue-119/cards-1.md` | 11 | historical | Issue #119 cards |
| K4 | `SHA-to-SHA` | `.dev/issue-119/graph.json` | 1 | historical | Issue #119 record |
| K4 | `SHA-to-SHA` | `.dev/issue-119/plan.md` | 7 | historical | Issue #119 record |
| K4 | `SHA-to-SHA` | `CHANGELOG.md` | 1 | changed | `:33`, the Issue #122 entry |
| K4 | `SHA-to-SHA` | `docs/requirements/REQ-030-plugin-version-policy.md` | 1 | changed | `:19`, the card C1 source |
| K5 | `not verified, FU-069` | `.dev/followups.md` | 1 | noted | the FU-027 row (`:39`), the "Earlier: Done (Issue #114)" part; the FU-027 row waits for Issue #120 |
| K5 | `not verified, FU-069` | `.dev/issue-119/plan.md` | 1 | historical | Issue #119 record |
| K5 | `not verified, FU-069` | `CHANGELOG.md` | 1 | historical | `:949`, the `[0.1.0]` release notes |
| K5 | `not verified, FU-069` | `docs/requirements/REQ-026-lessons-skill.md` | 1 | noted | `:623`, as in K1 |
| K5 | `not verified, FU-069` | `docs/requirements/log.md` | 2 | historical | `:172` and `:173`, rows of 2026-11-14 (append-only) |
| K6 | `FU-070` | `.dev/followups.md` | 2 | changed | `:80`, the end of the FU-069 status cell ("the version-bump test is FU-070"); `:81`, the new FU-070 row |
| K6 | `FU-070` | `CHANGELOG.md` | 1 | changed | `:49`, the "Not verified" sentence of the Issue #122 entry |

REQ-030 has no `not verified, FU-069` line now (the Need changed; K5 has
no REQ-030 row). Limit: the search finds only these strings; a line break
inside a phrase or another wording is found only by reading.
`bash scripts/validate.sh`: exit 0 (warnings: no `version` in the
manifests, as REQ-030 decides, and no plugin icon; the Issue #119 plan
records the same two warnings at its base). `git diff --cached --check`:
exit 0.
