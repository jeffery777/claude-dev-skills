# Issue #132 plan: record the REQ-009 re-test of 2026-12-08

Written per ASD-STE100 principles; full conformance not verified.

Rebuilt on 2026-12-09 from this session's own data (its transcript, the
tool results it shows and the shared note of the orchestrator group) for
merge-side finding MR133-01: the strict records were not committed with
the first commit `433b09d`. Text that this session cannot rebuild is
marked "not reconstructed".

## Objective and scope

- Objective: GitHub Issue #132 (`gh issue view 132`). Record the
  maintainer re-test of REQ-009 (the Issue #77 procedure and the Issue #79
  slice A procedure) and update the tested-host record.
- Base: `005f3b88c7d1519a76b8a01caae92f1f45a0af2b` (`git merge-base HEAD
  origin/main` at the start). Branch: `132-req009-retest-2026-12-08`,
  created with the GitHub API at the base, not linked to the Issue. On
  2026-12-09 `origin/main` (`75429b2`, v0.3.0, PR #131) was merged into the
  branch with a normal merge commit (MR133-02). On 2026-12-10 the
  second Merge Review findings MR133B-01, MR133B-02 and MRS133B-01 were
  fixed on one more commit.
- Rigor: `strict`. Reason: a change of the tested-host record, which
  FU-046 names a strict change (R-RIG-1). Process: an independent design
  review before the edit, a deep review and a Security Diff Scan of the
  diff, the R-REV-9 scans before every commit, push and post.
- Requirements: REQ-009 (the re-test procedure, the trigger and owner
  item, the tested-host record in the Issue #96 PR-3 group, the non-goal
  that allows the maintainer re-test to read model and effort fields);
  REQ-017 (a test session starts only after the user confirms); R-DEL-2;
  REQ-018 (the `[Unreleased]` section of `CHANGELOG.md` and the Core
  version it names, for the merge-side fix MR133-02).
- Out: what a failed step changes (FU-046 stays open); a cheaper trigger
  for the re-test (proposal card "Reduce REQ-009 re-test burden" in this
  session, not started); the FU-045 evaluation.

## Model and effort of this session

The transcript of this session records `claude-opus-5-5` throughout. The
first records of 2026-12-08 give effort `medium`: reading files, `claude
--version`, the REQ-017 card, writing the runner scripts to the session
scratchpad and starting the 2.1.332 round. Every later record gives
`xhigh`: the 2.1.339 round, the desktop test, every review and scan, and
every write to the repository. The 2.1.339 round replaces the 2.1.332
round; each test run's own effort comes from its `--effort` parameter, not
from this session. The main session ran the re-test and wrote the
records. Not reconstructed: a floor
check record before each write of 2026-12-08.

## Source trace

| Source | What it gave |
| --- | --- |
| `docs/requirements/REQ-009-subagent-model-effort.md` (Issue #77 group, re-test procedure; Issue #79 slice A group, values that differ and trigger and owner; Issue #96 PR-3 group, tested-host record; non-goals) | the steps, the limits, the version sources, the trigger |
| `skills/dev-core/references/model-effort-readback.md` (the `subagent` and `check` modes, `--config-base`, `--floor`) | how to read subagent values from the base blob |
| `skills/dev-core/references/readback-gate.md` | the read-back of each review and scan of this work |
| `skills/dev-core/model-config.json` at the base | only `claude-opus-5-5` is listed |
| `agents/*.md` at the base | agent file values: `dev-explorer` `haiku`/`low`, `dev-implementer` and `dev-reviewer` `opus`/`high`, `dev-security-reviewer` `opus`/`xhigh` |
| `.dev/followups.md` FU-045, FU-046, FU-047, FU-056, FU-060 | what a re-test changes, and which triggers hold |
| `skills/dev-core/references/push-scan.md` | the push procedure (see Deviations) |
| Desktop docs, `/status` in the Code tab (a `claude-code-guide` lookup; data, not a rule; dispatched without model or effort, so it has no read-back result: `unknown`; see Deviations) | where the desktop app shows the Claude Code version; the user then read it in the app, so the lookup is only a pointer |

## Search list

`dev-plan` step 6 format (merge-side finding MR133B-02). The strings were
checked in the text by the value rule. Command on the index, run alone
from the top of the worktree after the content of the commit was staged
(2026-12-10, the staged state of the fix commit of MR133B-01):
`git --no-replace-objects --literal-pathspecs -c core.quotePath=false grep --cached -c -F -i -e '<string>' --`.
Files under `.dev/issue-132/` get no rows. Every command exited 0.

| ID | Fixed string |
| --- | --- |
| K1 | `I132-C1` |
| K2 | `I132-C2` |
| K3 | `I132-C3` |
| K4 | `I132-C4` |
| K5 | `MR133-01` |
| K6 | `MR133-02` |
| K7 | `MRS133-01` |
| K8 | `MR133B-01` |
| K9 | `MR133B-02` |
| K10 | `MRS133B-01` |
| K11 | `2.1.339` |
| K12 | `2.1.335` |
| K13 | `2.1.312` |
| K14 | `2.1.309` |
| K15 | `tested-host record` |
| K16 | `Claude Code row of` |
| K17 | `maintainer re-test exception` |
| K18 | `updated version` |
| K19 | `re-test of 2026-12-08` |

| ID | Path | Count | Disposition | Reason |
| --- | --- | --- | --- | --- |
| K1 | `.dev/followups.md` | 1 | changed | the FU-046 note of this change |
| K1 | `CHANGELOG.md` | 1 | changed | the `[Unreleased]` entry of this change |
| K1 | `docs/requirements/REQ-009-subagent-model-effort.md` | 3 | changed | the source entry, the group lead and the Trigger item of this change |
| K1 | `docs/requirements/log.md` | 1 | changed | the row of 2026-12-08 of this change |
| K2 | `CHANGELOG.md` | 1 | changed | the `[Unreleased]` entry |
| K2 | `docs/requirements/REQ-009-subagent-model-effort.md` | 3 | changed | the source entry, the group lead and the Trigger item |
| K2 | `docs/requirements/log.md` | 1 | changed | the row of 2026-12-08 |
| K3 | `CHANGELOG.md` | 1 | changed | the `[Unreleased]` entry |
| K3 | `docs/requirements/REQ-009-subagent-model-effort.md` | 3 | changed | the source entry, the group lead and the Reads item |
| K3 | `docs/requirements/log.md` | 1 | changed | the row of 2026-12-08 |
| K4 | `.dev/followups.md` | 2 | changed | the FU-047 and FU-060 notes of this change |
| K4 | `CHANGELOG.md` | 1 | changed | the `[Unreleased]` entry |
| K6 | `.dev/followups.md` | 2 | changed | the FU-045 and FU-056 notes of this change |
| K8 | `docs/requirements/REQ-009-subagent-model-effort.md` | 1 | changed | the source entry of 「選 (a)」 |
| K8 | `docs/requirements/log.md` | 1 | changed | the row of 2026-12-10 |
| K9 | `docs/requirements/REQ-009-subagent-model-effort.md` | 1 | changed | the source entry of 「選 (a)」 names the fix |
| K10 | `docs/requirements/REQ-009-subagent-model-effort.md` | 2 | changed | the inference wording and its source entry |
| K10 | `docs/requirements/log.md` | 1 | changed | the row of 2026-12-10 |
| K11 | `.dev/followups.md` | 3 | changed | the notes of this change |
| K11 | `CHANGELOG.md` | 1 | changed | the `[Unreleased]` entry |
| K11 | `docs/requirements/REQ-009-subagent-model-effort.md` | 3 | changed | the group of 2026-12-08 |
| K11 | `docs/requirements/log.md` | 1 | changed | the row of 2026-12-08 |
| K12 | `.dev/followups.md` | 2 | changed | the notes of this change |
| K12 | `CHANGELOG.md` | 1 | changed | the `[Unreleased]` entry |
| K12 | `docs/requirements/REQ-009-subagent-model-effort.md` | 2 | changed | the group of 2026-12-08 |
| K12 | `docs/requirements/log.md` | 1 | changed | the row of 2026-12-08 |
| K13 | `.dev/issue-114/cards-2.md` | 1 | noted | a `claude plugin validate` run on that version, not the tested-host record; still true |
| K13 | `.dev/issue-114/plan.md` | 1 | noted | a `claude plugin validate` run on that version, not the tested-host record; still true |
| K13 | `.dev/issue-114/reviews/impl-u2-round-1.md` | 1 | noted | a `claude plugin validate` run on that version, not the tested-host record; still true |
| K13 | `.dev/issue-77-effort-readback/plan.md` | 1 | historical | the Issue #77 test that produced the old record; the record stays word for word (card I132-C1 (a)) |
| K13 | `docs/design-proposal.md` | 2 | historical | the D-record of the Issue #77 test of 2026-10-29 |
| K13 | `docs/requirements/REQ-009-subagent-model-effort.md` | 1 | noted | the Issue #77 record stays word for word, and the group of 2026-12-08 says that the trigger compares against the new versions |
| K13 | `skills/dev-core/deltas.md` | 1 | historical | DL-040 records the Issue #77 decision; the Trigger item of REQ-009 supersedes the comparison versions |
| K14 | `.dev/issue-77-effort-readback/plan.md` | 1 | historical | as K13 |
| K14 | `docs/design-proposal.md` | 2 | historical | as K13 |
| K14 | `docs/requirements/REQ-009-subagent-model-effort.md` | 2 | noted | as K13 |
| K14 | `skills/dev-core/deltas.md` | 1 | historical | as K13 |
| K15 | `.dev/followups.md` | 3 | noted | FU-046 and the other rows name the record; the FU-046 note of this change qualifies it |
| K15 | `.dev/issue-104/cards-1.md` | 1 | noted | a record of Issue #104 that names the record; still true |
| K15 | `.dev/issue-128/cards-1.md` | 1 | noted | a record of Issue #128 that names the record; still true |
| K15 | `.dev/issue-77-effort-readback/plan.md` | 2 | noted | the Issue #77 plan that created the record; still true |
| K15 | `.dev/issue-85-retest-values/plan.md` | 1 | noted | the Issue #85 plan of the re-test procedure; still true |
| K15 | `.dev/issue-96-pr2/plan.md` | 1 | noted | a record of Issue #96 PR-2; still true |
| K15 | `.dev/issue-96-pr3/plan.md` | 1 | noted | the move of the record to REQ-009; still true |
| K15 | `CHANGELOG.md` | 2 | changed | one hit is the `[Unreleased]` entry; the other is an earlier release entry that stays true |
| K15 | `docs/design-proposal.md` | 5 | noted | D-records of the record and its move to REQ-009; still true |
| K15 | `docs/requirements/REQ-009-subagent-model-effort.md` | 9 | changed | the group of 2026-12-08 adds a dated item; the earlier groups stay true |
| K15 | `docs/requirements/log.md` | 1 | noted | a row of Issue #96 PR-3 that names the record; still true |
| K15 | `skills/dev-core/SKILL.md` | 3 | noted | R-DEL-2 points to the record in REQ-009 and says that the maintainers run the test again; still true |
| K15 | `skills/dev-core/deltas.md` | 3 | noted | DL-040, DL-046 and DL-049 name the record; still true |
| K15 | `skills/dev-deliver/references/task-brief.md` | 1 | noted | values inferred from the record are not recorded values; still true |
| K16 | `CHANGELOG.md` | 1 | changed | the `[Unreleased]` entry |
| K16 | `docs/requirements/REQ-009-subagent-model-effort.md` | 3 | changed | the group of 2026-12-08 and the source entry of card I132-C2 |
| K16 | `docs/requirements/log.md` | 1 | changed | the row of 2026-12-08 |
| K17 | `CHANGELOG.md` | 1 | changed | the `[Unreleased]` entry |
| K17 | `docs/requirements/REQ-009-subagent-model-effort.md` | 2 | changed | the Reads item and the source entry of card I132-C3 |
| K17 | `docs/requirements/log.md` | 1 | changed | the row of 2026-12-08 |
| K18 | `CHANGELOG.md` | 1 | changed | the inference sentence of this fix |
| K18 | `docs/requirements/REQ-009-subagent-model-effort.md` | 2 | changed | the Who-did-what sentence and the source entry of 「選 (a)」 |
| K18 | `docs/requirements/log.md` | 1 | changed | the row of 2026-12-10 |
| K19 | `.dev/followups.md` | 1 | changed | the FU-046 note |
| K19 | `CHANGELOG.md` | 1 | changed | the `[Unreleased]` entry |
| K19 | `docs/requirements/REQ-009-subagent-model-effort.md` | 2 | changed | the group of 2026-12-08 |
| K19 | `docs/requirements/log.md` | 1 | changed | the row of 2026-12-08 |

K5 and K7 have hits only under `.dev/issue-132/`. The PR #133 body is not
in the index; it is checked by reading. Limit: the search finds only the
listed strings; another wording or a translation is found only by reading.

Co-change rule 1: the two `git diff --cached` commands of `dev-plan` step 6
exited 0; the staged requirement files are REQ-009 and `log.md`, and the
`log.md` diff has one `+|` row whose REQ column is REQ-009 and no `-|`
line. The earlier REQ-009 change of commit `433b09d` has its own row of
2026-12-08.

Co-change rule 2: the records that list the decisions of this change are
this plan (Decisions), `cards-1.md` and the PR #133 body (the body is
updated after this commit); each quotes every user decision, including the relayed 「先補再 merge」 behind the FU-045
and FU-056 notes and the relayed 「選 (a)」. `CHANGELOG.md`, REQ-009 and
`log.md` quote only the decisions behind their own text: the CHANGELOG
entry cards I132-C1 to C4, 「先補再 merge」 and 「選 (a)」; REQ-009 and
`log.md` cards I132-C1 to C3 and 「選 (a)」; the FU-045 and FU-056 notes
「先補再 merge」; the FU-047 and FU-060 notes card I132-C4.

## Re-test runs (2026-12-08)

- Headless: `claude --version` gave 2.1.332, then, after the user updated
  the terminal Claude Code, 2.1.339. Each round: 11 runs of `claude -p`,
  each in its own new empty directory under the session scratchpad, no
  permission bypass. Five level runs (`--model opus --effort
  low|medium|high|xhigh|max`, prompt: reply OK, no tools). Six dispatch
  runs (`--model sonnet --effort medium --plugin-dir <worktree at the
  base>`, one Agent dispatch each; the subagent prompt: reply OK, no
  tools). The 2.1.339 round replaces the 2.1.332 round; both gave the same
  values.
- Desktop: a test session in an empty directory, started by this session
  with `start_session` at `claude-sonnet-5-5`/`medium`, default permission
  mode, after the user's 「開子 session 測桌面」; six dispatches in one
  prompt. The first try from this session's own turn was refused by the app
  (another place, turn started by another session). The user read the
  version with `/status` (Claude Code 2.1.335) and the About screen (app
  18.35363.2 (46c892)); the app had no update.
- Reading: parent values with a field reader of `message.model` and
  `effort` of assistant records; subagent values with the base blob of the
  read-back script from stdin (`subagent --config-base <base> --floor none`
  with the expected values; `check` with the base configuration file).
  Results: `.dev/issue-132/reviews/retest-results.md`.
- Raw output: the stdout files, the runner scripts and the field reader
  were in the session scratchpad, which was empty on 2026-12-09; they are
  lost. The test sessions' transcripts stay in the host's projects folder
  and were not read again.

## Decisions

The user's own messages in this session (cards in `cards-1.md`):

| Card | Answer (verbatim) | Meaning |
| --- | --- | --- |
| headless start (REQ-017) | 「同意，跑 11 次」 | run the 11 headless runs |
| desktop start | 「我開子 session 跑」, later 「開子 session 測桌面」 | this session starts the desktop test session |
| headless re-run | 「我剛更新了終端機的claude code，目前版本是2.1.339。想說反正都要重測了，如果有新版的乾脆更新，一次測完」 | re-run on 2.1.339 (taken as the confirmation) |
| I132-C1 | 「REQ-009照你建議」 | (a) keep the Issue #77 record word for word, add a dated item, the trigger compares against its versions, FU-046 note |
| I132-C2 | 「明定用 /status (Recommended)」 | (a) the desktop version source is the Claude Code row of `/status` |
| I132-C3 | 「記為 maintainer 例外 (Recommended)」 | (a) the reads of the re-test are the maintainer re-test exception |
| I132-C4 | 「這個 PR 補註 (Recommended)」 | (a) notes on FU-047 and FU-060 |
| round 3 REQ-GAP | 「這個 PR 不再加 (Recommended)」 | no FU-045, FU-056 or CHANGELOG change in commit `433b09d` |
| merge side (relayed by the orchestrator session, 2026-12-09) | 「先補再 merge」 | MR133-01 and MR133-02 are fixed on new commits before the merge |
| merge side, second Merge Review (relayed by the orchestrator session, 2026-12-10) | 「選 (a)」 | MR133B-01 option (a): the records of reviews and scans of PR heads move from the branch to a PR #133 comment; MR133B-02 (this search list) and MRS133B-01 (the confirmation of the 2.1.339 round is an inference, in REQ-009 and the CHANGELOG) are fixed in the same commit; the PR body follows after the commit |

## Verification

- `scripts/check_pack.py` passed after implementation rounds 1 and 2;
  `scripts/validate.sh` passed locally on round 1 (tree `c6999545`).
- Not reconstructed: the event log of the task graph (`events.jsonl`);
  the node states in `graph.json` are the states on 2026-12-09.
- Reviews and scans before the PR: `reviews/*.md`. Every one was
  dispatched at `opus`/`xhigh` and read back with the base blob of the
  script, `--floor review-scan`; each read-back gave `PASS`.
- Reviews and scans of PR heads, and checks of PR heads, are not recorded
  on the PR branch (R-REV-9, R-EXH-3; MR133B-01): see the PR #133
  comments and the PR body.

## Deviations

- The first push (`433b09d`) ran before the push-scan procedure; a
  reviewer scan of the pushed commit followed (PPS132-01; its record is
  in the PR #133 comment). From the merge commit on, the push scan runs before the push
  (MRS133-02).
- The strict records were not committed with `433b09d` (MR133-01); this
  folder is the fix. Commit `a9ccb03` also committed records of reviews
  and scans of PR heads, against R-REV-9 and R-EXH-3 (MR133B-01); the
  next commit moved them to a PR #133 comment.
- The `claude-code-guide` lookup was dispatched without model or effort
  values, so it was not read back against expected values (`unknown`).
  Its output was used only as a pointer; the user then read the version
  in the app.
- The node states of `graph.json` were written directly, not through
  `graph.py transition`, because the rebuild has no transitions to replay
  (no `events.jsonl`).
- The Issue #79 slice A text has the maintainer start the parent runs; an
  agent session did it at the maintainer's request and confirmation.

## Residual risks

- Recorded is not effective; the raw output is lost and no one re-ran the
  results independently.
- FU-046 stays open (later results, a failed step, void runs, one-surface
  re-tests). FU-045 is not done. FU-056 is partly covered (note in the row).
- The maintainer re-test exception has no mechanism that bounds it beyond
  the text.
