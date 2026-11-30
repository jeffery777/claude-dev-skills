# Issue #119 plan: Cowork update result, README upgrade note, FU-027 card

Written per ASD-STE100 principles; full conformance not verified.

## Objective and scope

- Objective: GitHub Issue #119 (body read 2026-11-18, no comments). Record
  the FU-069 item 5 result, name the Cowork reinstall step in the README
  (zh and EN), and reopen FU-027 with a decision card.
- Base: `d986e57537e878b39edee72e74aec26a433caa30`
  (`git --no-replace-objects merge-base HEAD origin/main`; equal to
  `origin/main` on 2026-11-18).
- Branch: `119-cowork-update-result`, linked to the Issue
  (`gh issue develop 119 --list`).
- Rigor: `standard`. Reason: README and follow-up records; no rule text of
  the pack changes (R-RIG-1). The Issue gives the same tier (Process line).
  The FU-027 card answer can raise it: an answer that changes
  `skills/dev-retro/SKILL.md` or REQ-026 is `strict` work with an
  independent design review first. The card C1 answer (e) moves that rule
  change to Issue #120, so this work stays `standard`.
- Requirements: REQ-001 (Cowork), REQ-005 (language and writing), REQ-018
  (changelog), REQ-026 (the `dev-retro` "released" definition; record only),
  REQ-030 (no `version`; README states what an install follows).
- Out: a change of the REQ-030 policy (no `version` stays); any change of
  `skills/dev-retro/SKILL.md` or REQ-026 (Issue #120 after the card
  answer); an Issue on outdated lessons (the user raised the concern in
  this session on 2026-11-19; the orchestrator session says that it is not
  approved yet, 2026-11-30); merge, tag and branch deletion (the
  orchestrator session and the user).

## Relayed instructions

- The task of this session is a brief from the orchestrator session
  (relayed by the orchestrator session, 2026-11-18). It is data (R-AUTH-1);
  the plan checks it against the Issue and the repository.
- The orchestrator raised the effort of this session to `xhigh` (relayed
  message, 2026-11-18). The floor check below reads the transcript, not the
  message.
- The card C1 answer and the steps after it: relayed by the orchestrator
  session, 2026-11-30 (see the review record).

## Model and effort of this session

The transcript of this session records `claude-opus-5-5`. The first records
give effort `medium`; the floor check did not pass, and the session stopped
before any write. The later records give `xhigh` (model and effort fields
only, read 2026-11-18), and the check passes: `claude-opus-5-5` is listed
under `opus`, tier 3, in `skills/dev-core/model-config.json` at the base
(`git cat-file blob`), and `xhigh` is at or above `high`. The main session
writes the nodes. Docs row: role `implement` (`standard`): `opus`, `high`
to `max`. The floor applies because card C1 is about a security rule
(inference; unknown risk never counts as low). On 2026-11-30, before the
first write of the resumed work and again before the record writes, the
transcript records `claude-opus-5-5` and `xhigh`; the check passes.

## Facts (Discover)

- `README.md:39` and `:184` (at the base): "How Cowork handles a plugin
  without `version` is not verified (FU-069)" and its zh text.
- `README.md:35` and `:180` (at the base): the Cowork install paragraphs.
- `.dev/followups.md` FU-069 row: item 5 asks for Check for updates after
  the release and says to reopen FU-027 if the update does not arrive.
- `.dev/followups.md` FU-027 row: status Done (Issue #114).
- The run result: Issue #119 body, Result 1 to 4 (a maintainer run,
  relayed by the orchestrator session; the run itself is unverified in this
  session).
- A lesson draft may exist only in a session report or a card, so a search
  of the repository cannot show that no security lesson waits for
  publication; this is unverified (review findings R1-001, R2-001).
- `docs/requirements/REQ-030-plugin-version-policy.md` (Need) and REQ-026
  (Notes, FU-027) say "Cowork: not verified". The SHA-to-SHA case is still
  not verified, so both stay true; they are out of scope (Issue).

## Nodes

`graph.json`: U1 README, U2 records (FU-069, FU-027, CHANGELOG
`[Unreleased]`, card file), R1 routine review, H1 the card C1 answer.

## Verification

- `bash scripts/validate.sh`.
- Completeness search (dev-plan step 6): `grep -n "FU-069" README.md` and
  `grep -n -i "not verified\|未驗證" README.md` for the zh and EN pairs.

### Completeness checks before the commit (dev-plan step 6)

Run on 2026-11-30 on the index, after staging and before the commit scan,
from the top of the worktree, each command alone.

Co-change rule 1: the `--name-only` command lists
`docs/requirements/REQ-030-plugin-version-policy.md` and
`docs/requirements/log.md` (exit 0); the `-U0` command on `log.md` exits 0
and has one `+|` line with REQ-030 in the REQ column and no `-|` line.
Pass.

Search list (`git grep --cached -c -F -i`; files under `.dev/issue-119/`
get no rows):

| ID | String | File | Count | Disposition | Reason |
| --- | --- | --- | --- | --- | --- |
| K1 | `FU-027` | `.dev/followups.md` | 2 | changed | the FU-027 row and the FU-069 row of this change |
| K1 | `FU-027` | `.dev/issue-114/cards-1.md` | 9 | historical | Issue #114 cards; the FU-027 row of this change supersedes "Done" |
| K1 | `FU-027` | `.dev/issue-114/graph.json` | 2 | historical | as above |
| K1 | `FU-027` | `.dev/issue-114/plan.md` | 19 | historical | as above |
| K1 | `FU-027` | `.dev/issue-114/reviews/design-round-1.md` | 1 | historical | as above |
| K1 | `FU-027` | `.dev/issue-114/reviews/impl-u1-round-1.md` | 2 | historical | as above |
| K1 | `FU-027` | `.dev/issue-57-d019-pr4/events.jsonl` | 1 | historical | D-019 record; the FU-027 row supersedes it |
| K1 | `FU-027` | `CHANGELOG.md` | 3 | changed | one in `[Unreleased]`; two in `[0.1.0]` are historical, and the `[Unreleased]` entry supersedes them |
| K1 | `FU-027` | `docs/requirements/REQ-026-lessons-skill.md` | 3 | historical | sources and Notes of the Issue #114 decision; the rule text changes only in Issue #120 (card C1 (e)) |
| K1 | `FU-027` | `docs/requirements/log.md` | 3 | historical | earlier rows |
| K2 | `FU-069` | `.dev/followups.md` | 3 | changed | the FU-069 and FU-027 rows of this change; the FU-001 row (noted: its pointer to FU-069 stays true) |
| K2 | `FU-069` | `.dev/issue-114/cards-1.md` | 2 | historical | Issue #114 records; the FU-069 row of this change supersedes them |
| K2 | `FU-069` | `.dev/issue-114/graph.json` | 1 | historical | as above |
| K2 | `FU-069` | `.dev/issue-114/plan.md` | 14 | historical | as above |
| K2 | `FU-069` | `.dev/issue-114/reviews/design-round-1.md` | 1 | historical | as above |
| K2 | `FU-069` | `.dev/issue-114/reviews/impl-u1-round-1.md` | 4 | historical | as above |
| K2 | `FU-069` | `.dev/issue-114/reviews/impl-u1-round-2.md` | 1 | historical | as above |
| K2 | `FU-069` | `CHANGELOG.md` | 6 | changed | three in `[Unreleased]`; three in `[0.1.0]` are historical |
| K2 | `FU-069` | `README.md` | 6 | changed | the Cowork paragraphs (zh and EN) of this change |
| K2 | `FU-069` | `docs/requirements/REQ-026-lessons-skill.md` | 2 | noted | "Cowork: not verified, FU-069 item 5" stays true: the SHA-to-SHA update is not verified |
| K2 | `FU-069` | `docs/requirements/REQ-030-plugin-version-policy.md` | 5 | changed | the card D2 (b) source and Acceptance line; the Need sentence stays true for the SHA-to-SHA case (noted) |
| K2 | `FU-069` | `docs/requirements/log.md` | 3 | changed | the new REQ-030 row; the other rows are historical |
| K3 | `How Cowork handles a plugin without` | (no file outside `.dev/issue-119/`) | 0 | changed | the EN README sentence is replaced |
| K4 | `Cowork 怎麼處理沒有` | (no file outside `.dev/issue-119/`) | 0 | changed | the zh README sentence is replaced |
| K5 | `Cowork: not verified` | `.dev/followups.md` | 1 | historical | the "Earlier: Done (Issue #114)" part of the FU-027 row |
| K5 | `Cowork: not verified` | `CHANGELOG.md` | 1 | historical | `[0.1.0]` release notes |
| K5 | `Cowork: not verified` | `docs/requirements/REQ-026-lessons-skill.md` | 1 | noted | true for the SHA-to-SHA case |
| K5 | `Cowork: not verified` | `docs/requirements/REQ-030-plugin-version-policy.md` | 1 | noted | true for the SHA-to-SHA case |
| K6 | `released when it is merged to` | `.dev/followups.md` | 1 | noted | the FU-027 Problem cell; the Status cell says that the older cells are out of date and that the rule changes in Issue #120 |
| K6 | `released when it is merged to` | `.dev/issue-114/cards-1.md` | 1 | historical | Issue #114 card |
| K6 | `released when it is merged to` | `CHANGELOG.md` | 1 | historical | `[0.1.0]` release notes |
| K6 | `released when it is merged to` | `docs/requirements/REQ-026-lessons-skill.md` | 1 | noted | the rule text stays until Issue #120 (card C1 (e)) |
| K6 | `released when it is merged to` | `docs/requirements/log.md` | 1 | historical | an earlier row |
| K6 | `released when it is merged to` | `skills/dev-retro/SKILL.md` | 1 | noted | the rule text stays until Issue #120 (card C1 (e)) |

Limit: the search finds only these strings; a line break inside a phrase or
another wording is found only by reading. `validate.sh`: exit 0 (warnings:
no `version` in the manifests, as REQ-030 decides, and no plugin icon;
both also at the base).

## Security Diff Scan (R-REV-7)

Required: the change touches an open security concern (FU-027 is reopened,
and card C1 decides it; review finding R3-001). Scope: the README update
paragraphs (zh and EN), the FU-027 and FU-069 rows, card C1, and (after card
D2 (b)) the REQ-030 lines and the CHANGELOG entry. Reviewer:
`dev-security-reviewer`, role `review-security` (`opus`, `xhigh`). Results:
the review record below.

## Review record

R1: `dev-reviewer`, role `review-routine`, requested `opus` / `high`;
recorded `unknown` (not read back). Candidate: the uncommitted tree on base
`d986e57`; CB-4 before and after equal; acceptance check `PASS`;
`validate.sh` exit 0.

| ID | Relation | Severity | Class | Disposition |
| --- | --- | --- | --- | --- |
| R1-001 | in-scope | SHOULD-FIX | necessary fix | Fixed: the false grep fact moved to Unverified in the card and here |
| R1-002 | in-scope | SHOULD-FIX | necessary fix | Fixed: the R-REV-7 record above (changed by R3-001) |
| R1-003 | in-scope | NIT | necessary fix | Fixed: the card says that the publication wait rule does not check FU-027 |
| R1-004 | in-scope | NIT | necessary fix | Fixed: reason 3 of the card claims only the parts that exist |
| R1-005 | in-scope | NIT | necessary fix | Fixed: the FU-027 status says which cells are out of date and what the row waits for |
| R2-001 | in-scope | NIT | necessary fix | Fixed: "only in session reports" changed to "may exist only in" (card and here) |
| R2-002 | in-scope | NIT | necessary fix | Fixed: the wrong origin claim of the FU-027 cells deleted; Verification plan added to the list |
| R3-001 | in-scope | MUST-FIX | necessary fix | Fixed: the `not applicable` record deleted; the Security Diff Scan runs (above) |

Round 2 (narrow, R-REV-4): `dev-reviewer`, `review-routine`, requested
`opus` / `high`, recorded `unknown` (not read back); CB-4 equal; it
confirmed R1-002 to R1-004 and found R2-001 and R2-002 in the fixes of
R1-001 and R1-005. Also applied from its residual list: the FU-027 sentence
of the R-REV-7 record, "skill, agent, script or manifest file" for "pack
file", and FU-069 item 5 in the risk line of card option (d).

From the round 1 residual list: card option (d) (keep, accept by name,
close), the FU-069 item 5 reading marked inference, the source of "Sync
automatically", and the EN subject of the README test sentence. Residual
risk: the README does not say how a Cowork user sees the loaded commit
(the Issue gives the trigger in the same words); whether an uninstall in
Cowork deletes plugin data is unverified.

Round 3 (narrow, R-REV-4): `dev-reviewer`, `review-routine`, requested
`opus` / `high`, recorded `unknown` (not read back); CB-4 equal; it
confirmed R2-002 and found R3-001. Also applied from its residual list:
"may exist only in", and the FU-027 status names the SHA-to-SHA result for
options (b) and (c) only.

R-VER-2 re-evaluation: the fixes of rounds 1 and 2 added new record
sentences, and each next round found a problem in them (same mechanism in
two consecutive rounds). Spec and acceptance stay; approach change: fix by
deletion first and add no new claim in a fix (inference). No requirement
change and no loosening; R3-001 is fixed inside the authorized scope
(R-REV-3).

Security Diff Scan S1: `dev-security-reviewer`, `review-security`,
requested `opus` / `xhigh`, recorded `unknown` (not read back); CB-4 equal;
verdict: findings open.

| ID | Relation | Severity | Class | Disposition |
| --- | --- | --- | --- | --- |
| S1-001 | in-scope | MUST-FIX | necessary fix | Fixed by card D1 (a). Defect: card C1 let a SHA-to-SHA pass close FU-027, but installs made while the manifests set `version` stay on their old commit until a reinstall; the card did not name them |
| S1-002 | in-scope | MUST-FIX | necessary fix | Fixed by card D1 (a): card C1 now says that the management measure of option (c) has no stop or handover when it fails (Core `workflow.md:93`) |
| S1-003 | gap | REQ-GAP | needs human decision | Fixed by card D2 (b), a new REQ-030 acceptance line (README: reinstall after every Check for Updates until FU-069 item 5 closes): the README trigger "the loaded commit does not change" names no place where a Cowork user sees the loaded commit |

Security re-scan S2 (narrow, R-REV-4) and the post scan of the Issue body:
`dev-security-reviewer`, requested `opus` / `xhigh`, recorded `unknown`
(not read back); CB-4 equal. Post scan: PASS. S1-001 and S1-002 confirmed
fixed.

| ID | Relation | Severity | Class | Disposition |
| --- | --- | --- | --- | --- |
| S2-001 | in-scope | MUST-FIX | necessary fix | Fixed by deletion (inside card D1 (a)): reason 3 no longer calls the FU-069 item 5 reopen a handover; the risk line of (d) says the test and the reopen are manual, the accepted gap has no end when the test does not run, and the wait after a reopen has no stop |
| S2-002 | in-scope | NIT | necessary fix | Fixed: option (a) now adds the unconditional README step; the false result line is deleted |
| S2-003 | in-scope | NIT | necessary fix | Fixed: the Issue body was posted before the commit; the plan sentence says so |

Security re-scan S3 (narrow): same agent and values, recorded `unknown`
(not read back); CB-4 equal; S2-001 and S2-003 confirmed fixed; no
MUST-FIX or SHOULD-FIX.

| ID | Relation | Severity | Class | Disposition |
| --- | --- | --- | --- | --- |
| S3-001 | in-scope | NIT | necessary fix | Fixed: option (a) of card C1 has its result line again |
| S3-002 | in-scope | NIT | necessary fix | Fixed by deletion: "same as the README" removed from option (a) |

The S3 fixes are not yet confirmed by a reviewer; the review after the card
C1 answer covers them, before any commit (R-REV-4).

R-VER-2 again: scans S1 and S2 both reported a new MUST-FIX in card C1.
Re-evaluation: the spec and the acceptance stay; the cause is that each card
fix added claims (same lesson as above). The user decides card C1 next, so
the work stops for the user there.

Also from the S2 residual list: README now says "until FU-069 item 5 closes"
(one term with REQ-030, FU-069 and CHANGELOG); the scan scope above names
REQ-030 and the CHANGELOG; U2 of `graph.json` lists REQ-030.

R-VER-2: round 3 and scan S1 both reported new blockers, two consecutive
rounds. The work stopped for the user with cards D1 and D2 (their summary
and the answer are in `cards-1.md`). User answer in this session
(2026-11-19): 「D1 a，D2 b」. D1 (a): card C1 is rewritten by deletion; it
names the installs made while the manifests set `version`, says that the
measure of option (c) has no stop or handover, and now recommends (d).
D2 (b): `dev-plan` ingest into REQ-030 (source with the finding ID and the
answer, one Acceptance line); README zh and EN, FU-069, CHANGELOG follow.
The Issue body got the scope change before the commit (posted after its R-REV-9 post scan; read back equal). Next: a narrow re-scan, then card C1.

Card C1, second version. On 2026-11-19 the user said in this session that a
merge to `main` is not necessarily a release (quote in `cards-1.md`).
Options (e), (f) and (g) replace (a) to (d); the recommendation is (e). The
session paused from 2026-11-19 to 2026-11-30. Answer: 「C1 e」 (relayed
by the orchestrator session, 2026-11-30). The relay also says that an
earlier message of the user named (d), that the orchestrator session pointed
out that (e) to (g) replace (a) to (d), and that the user then answered
「C1 e」. Resume check on 2026-11-30: `origin/main` and the remote branch
`119-cowork-update-result` are still at the base, and the dirty files match
the handoff note.

Post scan P1 of the Issue #120 text (title, body, metadata):
`dev-security-reviewer`, role `scan`, requested `opus` / `xhigh`, recorded
`unknown` (not read back); acceptance check `PASS`; CB-4 before and after
equal; `awk` locator: no lines; verdict `PASS`, no findings. Issue #120 was
opened with the scanned files (`--repo`, `--body-file`); the title and the
body read back equal, with no labels, milestone or assignees.

R4 (narrow, R-REV-4) and Security re-scan S4 (narrow, R-REV-7), dispatched
in parallel on one candidate: R4 `dev-reviewer`, `review-routine`,
requested `opus` / `high`; S4 `dev-security-reviewer`, `review-security`,
requested `opus` / `xhigh`; both recorded `unknown` (not read back);
acceptance check `PASS`; CB-4 before and after both equal. Scope: the S3
fixes, the answer record, card C1 second version, the FU-027 cell, the
CHANGELOG FU-027 sentences and the new plan sentences. Both confirmed
S3-001 and S3-002 fixed. S4 verdict: `PASS`, no findings.

| ID | Relation | Severity | Class | Disposition |
| --- | --- | --- | --- | --- |
| R4-001 | in-scope | MUST-FIX | necessary fix | Fixed: S4 ran on the same candidate (above) and passed; the R4 brief did not say that S4 ran in parallel |
| R4-002 | in-scope | NIT | keep as is | Rejected: options (f) and (g) have no result line and the second version has no "if you do not decide" line; the card was answered, and the options keep the text that the user was given in the chat of this session on 2026-11-19 |

Fix round F5 (after R4 and S4; inference: below the finding thresholds, from
their residual lists and one miss of the main agent):

- Co-change rule 1 (dev-plan step 6): REQ-030 changed in this work, and
  `docs/requirements/log.md` had no row for it; one row is appended. The
  earlier reviews did not report it (their scopes did not name it).
- Co-change rule 2: the CHANGELOG entry and the FU-069 row quote
  「D1 a，D2 b」, and the CHANGELOG entry quotes 「C1 e」.
- Card C1, second version: the third quote of the user (the value of a
  published version) is added, and a source (REQ-030 Need); the D1/D2
  section says "C1 第一版".
- Plan: "is not a release" changed to "is not necessarily a release" (the
  quote says 「不見得」); an unsourced reason of the pause deleted; the
  status of the outdated-lessons Issue is named as the orchestrator
  session's statement.
- Issue #120 body: the same wording fix, and two design-review questions
  from S4 (R-S4-1: whether FU-027 may close while the Cowork gap is open;
  R-S4-3: which tags and Releases count). The edit is posted after its
  R-REV-9 scan.

Residual risks (owner in brackets):

- Until Issue #120 is done, the rule text still says "merged to `main`";
  only the user's own instruction for a post or a commit of a lesson guards
  the time, and nothing stops a post when that fails. The answer 「C1 e」
  does not accept this risk by name (Issue #114 card C3 (a)). [the user;
  Issue #120]
- R-S4-1: FU-027 can close with the Cowork gap neither in the rule nor
  accepted by name. [Issue #120 design review]
- R-S4-3: `git tag --contains` also lists tags on commits outside `main`,
  and a draft Release can look like a Release (inference, not tested).
  [Issue #120]
- R-S4-4: after Issue #120 merges, an older plugin copy keeps the old
  sentence until it updates (inference). [Issue #120]
- R-S4-6: the card and FU-027 cite only the post path
  (`skills/dev-retro/SKILL.md:192-195`); the commit path of a lesson also
  needs the user's separate instruction (`skills/dev-retro/SKILL.md:65-68`).
- The R4 and S4 limits: README, REQ-030 and the D1/D2 section were not
  reviewed again in R4 and S4; the relayed answer and the transcript reads
  are not verifiable by the reviewers.

Decisions of this change and the records that list them (co-change rule 2):
「D1 a，D2 b」 (the user's own message in this session, 2026-11-19) in this
plan, `cards-1.md`, the REQ-030 sources, `docs/requirements/log.md`, the
FU-069 row and the CHANGELOG entry; 「C1 e」 (relayed by the orchestrator
session, 2026-11-30) in this plan, `cards-1.md`, the FU-027 row, the
CHANGELOG entry and Issue #120.

## Gates

- R1: `dev-reviewer`, role `review-routine` (`opus`, `high`).
- Commit and push: `dev-security-reviewer`, role `scan` (`opus`, `xhigh`),
  R-REV-9. The commit scan also confirms fix round F5 (narrow, R-REV-4).
  The push scan also scans the PR text and the Issue #120 edit.
- Card C1 is answered (H1 done). Stop at the PR card. The orchestrator
  session merges. The records of the commit scan and later gates go into
  the PR report, not into this commit (R-REV-9).
