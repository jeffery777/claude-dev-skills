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
  branch with a normal merge commit (MR133-02).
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

Read-only commands of this session, from its transcript, that found the
places to change:

- `grep -n -i "re-test\|retest\|tested host\|tested-host\|2.1.312\|2.1.309\|FU-046\|slice A" docs/requirements/REQ-009-subagent-model-effort.md`
- `grep -n "FU-046" .dev/followups.md`
- `grep -n -i "check\b\|check mode\|candidate\|--config\b\|usage" skills/dev-core/references/model-effort-readback.md`
  (shortened here) and a `grep` of the argument definitions of
  `skills/dev-core/scripts/model_effort_readback.py`
- `grep -n "^model:\|^effort:" agents/*.md`
- `grep -n "REQ-009" docs/requirements/log.md`
- `grep -n "^## Notes\|^Issue #128 (D-033" docs/requirements/REQ-009-subagent-model-effort.md`;
  `grep -n "^non_goals:" docs/requirements/REQ-009-subagent-model-effort.md`
- the FU-047 and FU-060 rows, read by line number with `sed -n`
- for the push procedure: `skills/dev-core/references/push-scan.md`, read
  with `sed -n` (after the first push; see Deviations)
- the reviewers' own searches (for example, no `/status` in the rules or
  records before this change, and the FU-045 and FU-056 triggers)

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

## Verification

- `scripts/check_pack.py` passed after each implementation round;
  `scripts/validate.sh` passed locally on round 1 (tree `c6999545`) and
  in the `validate` job of the PR #133 CI on commit `433b09d`. Both ran
  again locally on the staged tree of the record commit (exit 0), and
  `graph.py validate` passed on `graph.json`.
- Not reconstructed: the event log of the task graph (`events.jsonl`);
  the node states in `graph.json` are the states on 2026-12-09.
- Reviews and scans: `reviews/*.md`. Every one was dispatched at
  `opus`/`xhigh` and read back with the base blob of the script, `--floor
  review-scan`; each read-back gave `PASS`.

## Deviations

- The first push (`433b09d`) ran before the push-scan procedure; a
  reviewer scan of the pushed commit followed (`reviews/scans.md`,
  PPS132-01). From the merge commit on, the push scan runs before the push
  (MRS133-02).
- The strict records were not committed with `433b09d` (MR133-01); this
  folder is the fix.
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
