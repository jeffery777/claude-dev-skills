# Changelog

All notable changes to this project are recorded in this file. The format
follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the
project uses [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

Every entry names the upstream `engineering-workflow-core` version that the
pack follows. Every change of the Core pin gets its own entry. The first
tagged release is `0.1.0` (Issue #114), after the FU-001 Cowork test passed
(GitHub Issue #3). Each release section keeps the detailed entries of its
tag. The GitHub Release notes of `v0.1.0` are its whole section; from the
next release on, the notes summarize the section and link to it (REQ-031).

## [Unreleased]

- Issue #177 (REQ-042, Core v0.5.0). Add an isolated restricted CLI
  exercise and a top-level metadata check. Results cannot count for
  review. Preserve earlier findings in multi-part replies (MR178-03).
  Stop on listed environment overrides and check both CLI initializations
  before moving synthetic data into the working directory.
  Clarify which environment variables reach the child. Test the required
  file mapping, the handshake timeout and the index line limit.
  Add explicit proxy inheritance for offline synthetic tests. Live use
  still needs reviewed proxy failure tests and owner approval.
  Bound shutdown after the final result or CLI exit, stop remaining helpers in
  the launch group and keep the original failure if cleanup times out.
  Setup version 5 and the production gate stay unchanged.

- Issue #163 (REQ-041, Core v0.5.0). Setup version 5 replaces repeated decisions on
  unchanged limits with a Git comparison and independent security review.
  Users must accept version 5 in each clone after upgrading. The project
  rule tool, reviewer permissions and record format stay the same.
  The PR gate now counts refused reports with matching tickets as submitted
  and uses the report command for the PR diff, including submodule changes.

- Issue #163 (REQ-040). The PR gate checks current-session dispatches,
  read-back and CB-4 evidence. Minimal private state retains findings across
  retries. CLI automatic ID testing is BLOCKED. A missing ID stops PR
  verification before dispatch. Start new reviews in Desktop if needed.
  Use a clean worktree and a pack outside the repository and all its
  worktrees. PRs use full review with only E2 reuse until FU-071. Without
  a platform profile, failed, cancelled or pending checks block the gate,
  including optional checks and earlier runs in the rollup.
  The PR gate supports only `github.com`.
  No hook, permission or reviewer acceptance change. Core v0.5.0.

- Issue #166 (REQ-039, D-046). Local validation now needs Ruff 0.17.8
  and ShellCheck 0.12.0. CI verifies both archives before extraction.
  The pack follows `engineering-workflow-core` v0.5.0 with the same pin.

- Issue #165 (REQ-038, D-045, DL-065). Check project linters and
  formatters safely. Reviewers use verified results and identify gaps.
  The pack follows `engineering-workflow-core` v0.5.0 with the same pin.
- Issue #159 (REQ-037, D-044, DL-064). Merge Reviews can use
  earlier report files after the main agent checks the path and version.
  The owner deferred comment intake. Known comments remain unread.
  The pack follows `engineering-workflow-core` v0.5.0 with the same pin.

## [0.5.0] - 2026-12-22

**Upgrade to reviewer setup version 4.** Update the plugin, have the
main agent check the four external files in steps 2 and 3 and confirm
the loaded cache or the separate tool installation. For a repository
load, require the v0.5.0 tag commit and stop on local changes, including
untracked files Git lists. Have the main agent also verify the loaded
acceptance script and terms against the v0.5.0 blob IDs before you
accept. We recommend
the external cache. For either layout, follow the [upgrade steps](README.md#upgrade-v4-en)
and run `accept` yourself from the loaded pack in each clone.
Changes to the environment
or applicable rules require fresh acceptance even if a check gives PASS.
Old records give `STOP VERSION`. Required reviews and
scans cannot count until the check passes.

This fifth release of the pack follows `engineering-workflow-core`
v0.5.0. The pin in `vendor/engineering-workflow-core.lock.json` has
not changed since v0.4.0. Later merged changes supersede earlier ones.
In particular, #164 supersedes the version 3 statements below.

Issue #167 adds bilingual release notes and updates the README upgrade
and Bash instructions. The following details supplement the entries below.

- **Review integrity.** Update from v0.1.0 through v0.4.0. All four
  tags use the unsafe binding corrected in #160. We classify this as
  a security fix because it affects review integrity. Tests still use the
  working tree. An index change between two post-commit reads can hide
  a mismatch (#161). Recheck commits where index and working tree differed.
  D-042 also records edits with unchanged status, changes undone between
  reads and working tree identity that follows symbolic links. Standard
  reviewer reads show working files. Partly staged paths rely on the
  brief's staged reading instructions. With stale file metadata, CB-4
  can refresh index metadata and run a `post-index-change` hook.
- DL-062 relaxes the definition of a NIT in routine and deep reviews.
  Blocker thresholds stay the same. Earlier reports remain outside the
  Merge Review brief (#159).
- Under R-REV-3, a reproducible violation of an applicable project rule
  is at least SHOULD-FIX. It alone does not make a Core blocker. An
  unverifiable required rule is a finding and can block a merge.
  Natural-language references can be missed. The lesson review in
  `dev-retro` does not gather project rules.
- CB-5 permits fixed preflight, `check` and `show` through reviewer Bash
  outside R-REV-9. Reviewers must not install or gather. The user owns
  host configuration. CB-4 cannot reliably detect changes to programs,
  the installation or the interval between verification and execution.
  On macOS the stubs, Command Line Tools, private temporary directory
  and xcrun cache must be trusted. Cache writes and prompts can escape
  detection. System Python 3.9.6 or later and system Git with all required flags
  (including `--no-lazy-fetch`) are necessary.
  Git can skip paths and still exit successfully. Any Git diagnostic
  stops the tool because output may be incomplete. STOP GIT, WORKTREE and PATH each have
  multiple possible causes. Tool testing covered a macOS host and Linux
  CI fixtures. Cowork support for this workflow is unverified.
- A new tool blob requires renewed acceptance (see the
  [version table](skills/dev-core/references/reviewer-acceptance.md#version)). The record has no
  copy or digest of the accepted text. The platform checker can miss
  malformed protection data and a changed base (#155).
- Shallow history or grafts give `STOP HISTORY`. In work mode a
  directory at a submodule path gives an `unknown-gitlink` finding,
  including an empty directory for an uninitialized submodule.
  Missing `/bin/bash` can give `STOP GIT_ENV`. There is no stated Git
  minimum. SHA-256 repositories are untested. The separate installer
  requires hard links.
- Older branches can use older merge-base rules. The tool reads
  blobs as stored after any clean filter, for example an LFS pointer. The work
  layer reads raw files. No technical control redacts encoded local
  paths from raw output. Keep that output private.
  A same-user process can rewrite the record. A pseudo-terminal can
  satisfy the terminal check. The record binds no tool pin.
- Listed setup changes still require a decision even for tighter limits
  (#163).
- The Merge Reviews and security reviews of #157, #160, #162 and #164
  used the wrong read-back floor. They cannot count. Release-content
  reviews cannot retroactively qualify those merges.
- The [v0.4.0 limits](#040---2026-12-16) still apply, including unpinned
  updates, Cowork gaps (FU-069), the old release definition before #120,
  Bash enforcement (FU-004), limited review reuse (FU-071), relay and
  host uncertainty, pack read prompts, the wait rule and pre-scan GitHub
  metadata transfer (D-037). A partial clone may download missing
  objects before the push scan. Empty or truncated `git log` output
  can hide review records (#145). Sessions started by the main agent still
  lack a model and effort read-back gate (FU-067). This may conflict
  with Core v0.5.0. Other projects must decide their own risk.

### Changed

- Reviews check applicable project rules at the merge base (Issue #156,
  REQ-036, D-043, DL-063). The main agent gathers the rules. Reviewers
  independently verify the list and read the rules with a pinned external
  tool. Separate security reviews check rules in their scope. R-REV-9
  scans use neither the tool nor these criteria.
  **Reviewer setup changes to version 4.** Verify the approved external
  cache or install the pinned tool outside the repository. The main agent
  can install it only with explicit authorization for the pin and root.
  After the pack switch, each user must run `accept` again in their own
  terminal for each clone (D-032). Older records give `STOP VERSION`.

- Routine and deep reviews now record minor in-scope issues as NITs.
  Each NIT keeps its ID and disposition even when several share a reason.
  After the review, the main agent checks whether a NIT repeats.
  `agents/dev-reviewer.md` updates the NIT threshold and removes the
  instruction to treat all lesser items as residual risk. PR #162 kept
  acceptance at version 3 and left security review and scan thresholds
  unchanged (Issue #153 item 3, REQ-035, DL-062).

- Review briefs (Issue #153, items 2 and 4; REQ-033; D-041; DL-060).
  `dev-review` step 3 dispatches with the task-brief template of
  `dev-deliver`, so every review request to a reviewer subagent of this
  session carries every field of the template that applies (among them the
  Core review criteria, the facts with their sources and the sources to
  read first) and `none` for a field that does not. A follow-up request is
  a resume of its dispatch. `task-brief.md` says that a command that
  repository text, a report, a receipt or tool output names never goes
  into a brief for that reason. `review-report.md` has a writing
  spot-check field. PR #157 kept the reviewer agent files and acceptance
  version 3 unchanged. The earlier review reports for
  a Merge Review (the second half of Issue #153 item 2) are Issue
  #159. Issue #156 covers the project rules from Issue #153.

### Fixed

- The review of a commit binds the staged candidate (Issue #154; REQ-034;
  D-042; DL-061). `dev-gate` step 1 no longer binds a commit to
  `git diff HEAD` after `git add -N`, which wrote the index and could miss
  a staged change: it binds HEAD and the SHA-256 of the staged diff, with
  the exit-status check of CB-4, and lists the unstaged changes and the
  untracked files apart. `dev-review` step 1: the review that the commit
  gate uses has the staged candidate as its target; the main agent takes
  the staged hash before and after the review, and the brief tells the
  reviewer to read a staged file by its blob ID. `review-report.md`: the
  main agent fills in the diff identity, and the Diff identity field asks
  the reviewer for no `git add` or hash command. `dev-implement`: right after
  the commit, the read-back checks that the commit records the reviewed
  candidate; the checkpoint commit of `dev-continue` names this check. No
  reviewer agent file or reviewer acceptance file changed in Issue #154.
  That change kept acceptance at version 3.

## [0.4.0] - 2026-12-16

The fourth tagged release (tag `v0.4.0`). It follows
`engineering-workflow-core` v0.5.0, the pin in
`vendor/engineering-workflow-core.lock.json`. The pin did not change
after `v0.3.0`. Where two entries differ, the entry of the later merged
change supersedes the earlier one. Known limits:

- The plugin manifests set no `version` (REQ-030). In Claude Code, an
  install that does not pin a tag or branch follows the commits of
  `main` and gets the latest `main` at its next update (official Claude
  Code plugin docs). The tag `v0.4.0` marks a reviewed snapshot.
- In Cowork, Check for Updates updates the marketplace but does not
  switch an installed plugin (inference from maintainer runs; FU-069
  item 5). The known way to get a new commit in Cowork is Check for
  Updates, then an uninstall and an install of `dev-skills` from the
  same marketplace (README; REQ-030). Not verified in Cowork (FU-069
  items 1 to 4): a Cowork session in the cloud, a required review or
  scan, whether pack reads prompt, and `dev-retro`. The read-back of
  each subagent dispatch (DL-052) is not verified in Cowork either.
- An install that has not been updated since Issue #120 keeps the
  older `dev-retro` text, which counts a fix of this pack as released
  when it is merged to `main`. The REQ-026 Notes give a measure for
  such sessions, with the user as owner.
- No read-back gate for a started session (FU-067). The main agent
  reads back every subagent dispatch (DL-052), but this pack has no
  read-back gate yet for the model and effort of a session that the
  main agent starts. That part may not conform to the pinned Core
  v0.5.0 (inference). Since Issue #123 the orchestrator can also lower
  the setting of a started session, down to each floor that applies,
  without a question to the user. Only the started session's own floor
  check applies, and it covers only work under the floor; the main
  agent tells the user before such a session starts. The maintainer
  keeps this known defect until FU-067 is done (card I128-C3 (a)), and
  FU-067 now waits for the results of a trial in a real project
  (D-040). This is not an acceptance by the users of other projects.
- A read-back gives the model and effort that the host records, not
  the effective setting, which stays `unknown` (R-DEL-2). For a session
  that the main agent starts, the value can be the requested value.
- A started session cannot verify the words of the user that the
  orchestrator relays. A later check does not repair a merge, a push or
  a post that a wrong relay caused (D-038, residual risk 1).
- The form `fix-delta` of the Merge Review works only where the pack
  lies inside the repository of the change. Elsewhere only E2 and form
  `full` stay; `v0.3.0` still allowed other partial reuse of review
  evidence there (DL-054; FU-071).
- R-REV-9 push step 4b does not find every record and covers only
  branches with a GitHub profile. It can also stop a push for lines that
  are no record, and no approval lets that push continue (D-037). It
  sends the branch name and the repository name of the profile to the
  GitHub API before the scan of the push, also when the push goes to
  another host. The maintainer accepted the risk of this transfer for
  this repository (card I137-C5 (a); D-037); this is not an acceptance
  by the users of other projects.
- In a later turn, the read of a pack reference can need an approval or
  a new skill call; a denied read stops the work (CB-7).
- The wait rule (Issues #135 and #140) was tested on one desktop host
  version, before the shorter intervals of Issue #140 (REQ-017).
- The reviewer agents keep Bash, so their read-only use rests on their
  instructions, in Claude Code and in Cowork. Runtime enforcement of
  their tool lists is not tested (FU-004).

### Added

- R-REV-9 push step 4b stops a push that adds records of a head of an open
  pull request to its branch (Issue #137; DL-056, D-037; pack behavior).
  The new subcommand `skills/dev-gate/scripts/push_precheck.py pr-records`
  asks `gh pr list` for the open pull requests of each pushed branch that
  has a GitHub profile, and reads the commits that the push sends for a
  branch with an open pull request: an added
  line of a new file under `.dev/<objective-id>/reviews/`, or an added line
  that names a commit of the pull request or one of those commits, stops the push
  for the user. A branch without a GitHub profile gives `NOT_RUN
  no-profile`. Exit 0 is no evidence that the push holds no record.

### Changed

- Release `0.4.0` (Issue #151). The `[Unreleased]` section becomes this
  section. Two record texts of Issue #146 are corrected (C1-A01 in D-040,
  C1-A02 in `.dev/issue-146/plan.md`). `.dev/issue-151/` holds the plan,
  the reviews and the release notes. No rule changes. Issue #146 also
  fixes a defect with a security effect: in `v0.1.0` to `v0.3.0`, one
  default read of `skills/dev-core/SKILL.md` misses the end of the file,
  which holds CB-1 to CB-7 (inference from the file sizes;
  `.dev/issue-146/plan.md`). Update an install of these versions. No
  reported vulnerability is fixed.
- One default read returns the whole of `skills/dev-core/SKILL.md` again
  (Issue #146; DL-059, D-040, REQ-032; no rule changes). Text for maintainers
  of this pack (the tested-host bullet of R-DEL-2 and the closed-world
  sentences of CB-7) moved word for word to the new
  `skills/dev-core/references/pack-maintenance.md`. The fields and limits of
  a lesson candidate (R-VER-5) are only in
  `skills/dev-review/references/review-report.md`, which had them already.
- Causes of rule growth that no requirement asks for are removed (Issue #148;
  DL-058, D-039; pack behavior). R-REV-4: a wording edge of this pack that
  no realistic agent or host error reaches is residual risk, never for a
  finding of a security review or scan, and the user is asked only for a
  `gap`. R-RIG-3: a stop, check, script or record
  field needs a requirement or a Core safety obligation as its source, also
  when it fixes a finding. R-RIG-4 states when to stop improving. When the
  read-back of a review, scan or explore does not pass, the main agent
  dispatches it once more without a question; a result that does not pass
  still never counts, and a dispatch that can write still stops at once.
  `dev-plan` step 6 no longer asks for the quote of a user decision in every
  record. R-AUTH-1: a relay may hold words that the user gave without a
  question. `deltas.md` has the type `loosen`. The security reviews, the
  scans and the floors do not change.
- The orchestrator decides model and effort, and a faithful relay of a user
  decision counts (Issue #123; DL-057, D-038; pack behavior). R-DEL-2: the
  orchestrator may raise or lower the model, the effort or both, down to
  each floor that applies, and tells the user without waiting; a started
  session asks the session that started it, not the user. R-AUTH-1: a user
  decision that the orchestrator relays in its own message, with the exact
  words, the question with its options and the date, counts in the started
  session without a second confirmation. Exceptions: the confirmation of an
  irreversible deletion, the confirmation before a new session starts, a
  decision that loosens a floor and a decision that
  `reviewer-acceptance.md` asks for. The "Relayed answers" bullet of
  R-DEL-2 is gone; what protects the floors stays in "Own reading and
  order". This loosens project tightenings (D-038 lists the cards); the
  floors, an escalated setting, the read-back of each dispatch, the floor
  check of the main session and the confirmation of `dev-retro` do not
  change. Words of the user: Issue #123, "User decisions (quoted)".
- The complete Merge Review of a fix-only head can reuse evidence through
  form `fix-delta` (Issue #134; DL-054, D-035; pack behavior). Apart from
  Issue #68 E2, partial reuse of evidence in the Merge Review is allowed
  only after `FIX_DELTA PASS` from the new precondition command
  `skills/dev-gate/scripts/fix_delta.py check`, run in this session as the
  copy at the merge-base: the same base and merge-base as the last `full`
  review, only modified `.md` files of `.dev/<objective-id>/` (not cards,
  not reviews), each hunk inside a range that names a finding, at most 5
  removed and 5 added lines per hunk and 20 lines and 4,096 bytes in all
  from that review, no changed line above 400 bytes. The independent
  reviewer checks the values, the hunks and the finding mapping and gives
  its own verdict; a failed precondition gives form `full`; the reuse never
  applies inside an R-REV-9 scan or a required Security Diff Scan. Every
  Merge Review record has the field `Form: full | E2 | fix-delta`. Where
  the script lies outside the repository of the change (other projects, a
  plugin-cache load), only E2 and form `full` stay; in practice those
  sessions ran `full` before too (inference). Rule text:
  `skills/dev-gate/references/fix-delta-review.md`, R-EXH-3, `dev-gate`
  steps 2 and 3, `dev-review` step 6, `review-report.md`.
  - Cards (the user's answers, relayed by the orchestrator session):
    「全照建議」 for I134-C1 (a), C2 (a), C3 (a), C4 (d), C5 (a');
    「I134-R3-C1 a」; 「I134-R4-C1 a」; after the implementation review,
    「(b) 刪掉所有 ID」 for I134-IR4-C1 (relayed on 2026-12-12): the
    R-EXH-3 citations leave the references given to a reviewer (REQ-022
    acceptance item 2).
  - REQ-012 adds an acceptance item and three source entries;
    `docs/requirements/log.md` adds a row; D-013 item 4 points to D-035,
    and D-021 item 2 marks its "other partial reuse" sentence historical;
    `tests/test_fix_delta.py` and `tests/test_fix_delta_rules.py` test the
    command and the rule text; FU-071 points to the follow-up Issue for the
    run form in other projects; `.dev/issue-134/` holds the plan, the
    design reviews and the cards.
- A session that waits for a task notification checks again sooner
  (Issue #140; DL-055, D-036; pack behavior). The self check-in is armed
  for the first whole minute at least 5 minutes later (was 15) and
  re-armed in the same way while the notification is missing, at most nine
  for one dispatch (was three); its fixed prompt is
  `check for the task notification of <dispatch> (check-in <n> of 9)`,
  where `<n>` is one more than the highest `<n>` for that dispatch in
  context and can only end the check-ins early; when the agent would arm a
  tenth or cannot tell `<n>`, it arms no more and tells the user. The
  orchestrator duty arms its check-ins at least 10 minutes after the turn
  end that it sees (was 15), twice the interval of the started session, so
  that the started session's own check-in fires first; the equal intervals
  before could let the orchestrator message first and then stop the work
  for no reason (inference). Its premise adds that the scheduling tool
  works in whole minutes and fires a one-shot job at most 90 seconds
  early. Stated time: the started session resumes itself 5 to 6 minutes
  after its wait line; when its check-in fails, the orchestrator resumes
  it 10 to 11 minutes and, when that fails too, tells the user 20 to 22
  minutes after it sees that turn end (was 30);
  when the notification never comes, the started session tells the user
  45 to about 54 minutes after its first wait line. Each dispatch can now
  have up to nine check-in turns instead of three. The wait line, the
  orchestrator message and the finish rule of DL-042 do not change.
  - Cards (the user's answer, relayed by the orchestrator session):
    「C1 a、C2 a、C3 a」 for I140-C1 (a), C2 (a) (no counting duty for the
    orchestrator) and C3 (a) (`.dev/issue-135/host-report-draft.md` stays
    as history). The rise from three to nine check-ins loosens the pack
    tightening DL-053; the user confirmed it in their own message:
    「確認 I140-C1 a，同意把 DL-053 的上限從三次放寬為九次；IR1-C2 a」 (cards I140-IR1-C1 (a), IR1-C2 (a)).
  - REQ-017 changes the acceptance item and adds premise (3) to the
    tested-host record and two source entries; `docs/requirements/log.md`
    adds two rows; DL-053 and D-034 point to the new records;
    `tests/test_wait_line.py` pins the new numbers; `.dev/issue-140/` holds
    the plan, the design reviews and the cards.
- A session that waits for a task notification resumes (Issue #135;
  DL-053, D-034; pack behavior). Before the main agent ends a turn while a
  background dispatch that it needs has not sent its task notification,
  it arms one one-shot check-in (one at a time per dispatch, deleted when
  the notification comes first, re-armed only while the notification is
  missing, then the user; interval and limit in the Issue #140 entry
  above) and, until it
  tells the user, starts the last message of the turn with
  `waiting for task notification: <dispatch>`. The session that started
  it has an orchestrator duty with an owner, a trigger, at most one fixed
  message per dispatch, a premise and failure handling
  (`skills/dev-core/references/readback-gate.md`; R-DEL-2 and
  `dev-deliver` step 3 point to it). A check-in, a message or a
  notification found only in a transcript file is no finish; the finish
  rule of DL-042 stays word for word. The read-back record says
  `finish seen after:` with one of four values.
  - Cards (the user's answers, relayed by the orchestrator session):
    「全照建議」 for I135-C1 (a), C2 (a), C3 (a), C4 (b), C5 (a), and
    「I135-R2-C1 c」; after the implementation review,
    「I135-IR1-C1 b，C2 a，C3 a」, and 「I135-IR2-C1 a」.
  - REQ-017 adds the acceptance item and a section for the tested-host
    record of the wait rule; REQ-009 notes that the finish rule stays;
    `docs/requirements/log.md` adds three rows; `tests/test_wait_line.py` checks
    the rule text; `.dev/issue-135/` holds the plan, the reviews, the cards
    and the host-report draft.
- REQ-009 re-test of 2026-12-08 (Issue #132; project records, not pack
  behavior). The maintainer re-test of the Issue #77 and Issue #79 slice A
  procedures passed every step on headless Claude Code 2.1.339 (`claude
  --version`) and on Claude Code 2.1.335 in the desktop app (`/status`,
  read by the user). The values are recorded values; the effective values
  stay `unknown`.
  - REQ-009 adds a dated group to the tested-host record and keeps the
    Issue #77 record word for word; the next re-test trigger compares
    against these versions (card I132-C1 (a): 「REQ-009照你建議」). The
    confirmation of the headless round on the updated version is an
    inference from the maintainer's message that reported the update.
  - The desktop version source is the Claude Code row of `/status`; the
    maintainer copies only the version, and an agent does not read
    `/status` (card I132-C2 (a): 「明定用 /status (Recommended)」).
  - The reads of this re-test are the maintainer re-test exception of
    REQ-009, not a read that R-DEL-2 allows in other work (card I132-C3
    (a): 「記為 maintainer 例外 (Recommended)」).
  - `.dev/followups.md` adds notes to FU-045, FU-046, FU-047, FU-056 and
    FU-060 (FU-047 and FU-060 by card I132-C4 (a):
    「這個 PR 補註 (Recommended)」); all five stay open. `docs/requirements/log.md` adds
    rows, and `.dev/issue-132/` holds the records of the work.
  - The FU-045 and FU-056 notes, this entry, the records and the
    inference wording follow the merge-side findings of PR #133 (the
    user's answers in the orchestrator session, relayed: 「先補再 merge」
    and 「選 (a)」). The records of reviews and scans of PR heads are in a
    PR #133 comment, not in the repository.

## [0.3.0] - 2026-12-08

The third tagged release (tag `v0.3.0`). It follows
`engineering-workflow-core` v0.5.0, the pin in
`vendor/engineering-workflow-core.lock.json`. The pin did not change
after `v0.2.0`. Where two entries differ, the entry of the later merged
change supersedes the earlier one. Known limits:

- The plugin manifests set no `version` (REQ-030). In Claude Code, an
  install that does not pin a tag or branch follows the commits of
  `main` and gets the latest `main` at its next update (official Claude
  Code plugin docs). The tag `v0.3.0` marks a reviewed snapshot.
- In Cowork, Check for Updates updates the marketplace but does not
  switch an installed plugin (inference from maintainer runs; FU-069
  item 5). The known way to get a new commit in Cowork is Check for
  Updates, then an uninstall and an install of `dev-skills` from the
  same marketplace (README; REQ-030). A reinstall installs the current
  HEAD of the marketplace copy, not a tag (inference from a maintainer
  run, relayed; FU-069). Not verified in Cowork (FU-069 items 1 to 4):
  a Cowork session in the cloud, a required review or scan, whether
  pack reads prompt, and `dev-retro`. The read-back of each subagent
  dispatch (DL-052) is not verified in Cowork either.
- An install that has not been updated since Issue #120 keeps the
  older `dev-retro` text, which counts a fix of this pack as released
  when it is merged to `main`. The REQ-026 Notes give a measure for
  such sessions, with the user as owner.
- No read-back gate for a started session (FU-067). The main agent
  reads back every subagent dispatch (DL-052), but this pack has no
  read-back gate yet for the model and effort of a session that the
  main agent starts. That part may not conform to the pinned Core
  v0.5.0 (inference; the Issue #128 entries below). Until FU-067 is
  done, only the started session's own floor check applies, and it
  covers only work under the floor; the main agent tells the user
  before such a session starts. The maintainer explicitly accepted
  this risk for this release (card C2 (a) of Issue #130); this is not
  an acceptance by the users of other projects.
- A read-back gives the model and effort that the host records, not
  the effective setting, which stays `unknown` (R-DEL-2). For a
  session that it starts, the main agent reads these values with the
  host's session tool, and the value can be the requested value
  (R-DEL-2; this read is not tested in this pack).
- `jeffery777/engineering-workflow-core#41` is on the `main` branch of
  Core and in no Core release; this release keeps the pin v0.5.0. The
  DL-049 limit of `[0.2.0]` no longer applies: DL-052 supersedes
  DL-049 item (2) (Issue #128).
- The reviewer agents keep Bash, so their read-only use rests on their
  instructions, in Claude Code and in Cowork. Runtime enforcement of
  their tool lists is not tested (FU-004).

### Changed

- Read-back of every subagent dispatch again (Issue #128; D-033, DL-052;
  supersedes DL-049 item (2)). The text that
  `jeffery777/engineering-workflow-core#41` adds to Core `main` (in no Core
  release yet) reads the v0.5.0 words as a check of each dispatch; under
  that reading, the narrower read-back of Issue #104 relaxed the pinned
  Core v0.5.0 (inference, card I128-C1 (a); the user's own message in the
  Issue #128 session, 2026-12-07: 「C1 a，C2 a，C3 a，C4 a。C3 a：我接受 child session 的 model／effort 在 FU-067 完成前可能仍放寬 Core 的風險。」).
  - The main agent reads back every subagent dispatch, with the `--floor`
    value of its mode: each required review and each R-REV-9 scan
    (commit, push, text and merge readiness), and every other dispatch
    (explore, implement, docs, the review of `dev-retro`, an extra review
    pass).
  - A review or scan whose read-back does not pass does not count. For
    every other dispatch, a result whose read-back does not pass is
    unreviewed input, and the main agent stops and asks the user.
  - A read-back result is evidence for its own dispatch only. Each
    `unknown` names its kind (`not observable`, `read failed or
    restricted`, `not read`, `no expected values`), and no kind counts as
    a check that was done.
  - For a session that it starts, the main agent may read that session's
    model and effort only with the host's session tool, never with another
    command or tool. It copies only these two values; no other field goes
    into a record or public text.
- Known defect: this pack has no read-back gate for a started session's
  model and effort yet. Under the reading above, that part does not
  conform to Core; it stays until FU-067 is done (the maintainer's
  decision, card I128-C3 (a) in the message quoted above, not an acceptance
  by the user of another project). Before such a session starts, the main
  agent tells the user. The session tool read follows card I128-R2-C2 as
  the user changed it: 「R2-C1 a，R2-C2 照 (a) 的告知部分，但改成主 agent 可以用 host 的 session 工具讀 model 和 effort，只取這兩個值，其他欄位不寫進任何紀錄或公開文字；R2-C3 a」;
  "only with the host's session tool" follows card I128-IR1-C1 (a)
  (「IR1-C1 a」).
  Until then only the started session's own floor check applies, and it
  covers only work under the floor.
- Release `0.3.0` (Issue #130). The `[Unreleased]` section becomes this
  section, with the lead above. Project records of Issue #128 (not pack
  behavior): REQ-007, REQ-009 and REQ-011 and `docs/requirements/log.md`
  record DL-052, `docs/design-proposal.md` records D-033,
  `.dev/followups.md` adds notes in FU-055, FU-060 and FU-067 and a new
  FU-067 trigger, and the tests add
  `tests/test_each_dispatch_readback.py` and change
  `tests/test_rule_slimming.py`. The FU-067 notes get findings MR129-01
  and SEC129-01 of the PR #129 merge gate record. Cards of
  `.dev/issue-130/cards-1.md` and `cards-2.md`; the user's answers:
  「C1 a，C2 a，C3 a，C4 a，C5 a，C6 a。C2 a：我接受 v0.3.0 在 FU-067 完成前發布：已啟動 session 的 model／effort 沒有讀回 gate，可能仍放寬 pin 住的 Core v0.5.0。」
  (the user's own message in the Issue #130 session, 2026-12-08) and,
  for card R1-C1, 「照建議選 a」 (relayed by the orchestrator session,
  2026-12-08).

## [0.2.0] - 2026-12-03

The second tagged release (tag `v0.2.0`). It follows
`engineering-workflow-core` v0.5.0, the pin in
`vendor/engineering-workflow-core.lock.json`. The pin did not change
after `v0.1.0`. The entries of this section are grouped by kind, not by
date. Where two entries differ, the entry of the later merged change
supersedes the earlier one. Known limits:

- The plugin manifests set no `version` (REQ-030). In Claude Code, an
  install that does not pin a tag or branch follows the commits of
  `main` and gets the latest `main` at its next update (official Claude
  Code plugin docs). The tag `v0.2.0` marks a reviewed snapshot.
- In Cowork, Check for Updates updates the marketplace but does not
  switch an installed plugin (inference from maintainer runs; FU-069
  item 5). The known way to get a new commit in Cowork is Check for
  Updates, then an uninstall and an install of `dev-skills` from the
  same marketplace (README; REQ-030). A reinstall installs the current
  HEAD of the marketplace copy, not a tag (inference from a maintainer
  run, relayed; FU-069). Not verified in Cowork (FU-069 items 1 to 4):
  a Cowork session in the cloud, a required review or scan, whether
  pack reads prompt, and `dev-retro`.
- An install that has not been updated since Issue #120 keeps the
  older `dev-retro` text, which counts a fix of this pack as released
  when it is merged to `main`. The REQ-026 Notes give a measure for
  such sessions, with the user as owner.
- `jeffery777/engineering-workflow-core#40` asked which reading Core
  v0.5.0 intends for two sentences of `contracts/workflow.md` (`:47`
  and `:57`) in delegated work.
  `jeffery777/engineering-workflow-core#41` closed it on 2026-11-14.
  Its new text says that each dispatch, a subagent or a child session,
  is an operation, and that the interface checks whether the evidence
  of its model and effort applies. It reads the v0.5.0 words
  「只查本次操作相關」 ("only checks relevant to this operation") as a
  limit on the scope of the checks, not as an exception that skips a
  needed check of a dispatch. It also says that a consumer does not
  skip a check to save cost and then count `unknown` as done, and it
  allows the reuse of evidence that is still valid. This text is on
  the `main` branch of Core and in no Core release; this release keeps
  the pin v0.5.0. DL-049 (`skills/dev-core/deltas.md`) still reads back
  the model and effort of only three kinds of dispatch before a merge:
  the Merge Review, each security review that the head needs at the
  merge, and the merge readiness scan. So DL-049 item (2) may relax the
  pinned Core v0.5.0, not only the newer Core text (inference). In this
  tag, DL-049 keeps the type `tighten`; this release does not
  re-assess it (FU-067).
- The reviewer agents keep Bash, so their read-only use rests on their
  instructions, in Claude Code and in Cowork. Runtime enforcement of
  their tool lists is not tested (FU-004).

### Changed

- Cowork update result (FU-069 item 5, Issue #119). On 2026-11-18, a
  Cowork install at `0.1.0` (commit `e37a990`) did not move to the release
  commit `d986e57` with Check for Updates, also after a restart of the app;
  an uninstall and an install of `dev-skills` from the same marketplace
  loaded `d986e57`. The README (zh and EN) records the result and, until
  FU-069 item 5 closes, tells Cowork users to uninstall and install
  `dev-skills` again after every Check for Updates (REQ-030, card D2 (b) of
  `.dev/issue-119/cards-1.md`; the user's own message: 「D1 a，D2 b」). An update from one commit SHA version to the next
  with Check for Updates alone is still not verified (FU-069 item 5 stays
  open). FU-027 is reopened. The user's answer to card C1 of
  `.dev/issue-119/cards-1.md` is (e) (「C1 e」, relayed by the orchestrator
  session): a fix is to count as released only when a tagged release
  contains it; that rule change is Issue #120 (`strict`). The rule text of `dev-retro` and REQ-026 does not change in
  this entry.
- Cowork SHA-to-SHA update result (FU-069 item 5, Issue #122). On
  2026-11-30, Check for Updates moved the marketplace clone to `7bf1c7b`,
  but the install record kept `d986e57`, and the plugin's
  Update button could not be selected (a maintainer run, relayed by the
  orchestrator session). Inference: Check for Updates in Cowork does not
  switch an installed plugin. The README (zh and EN) now states an
  uninstall and an install as the known Cowork update path, without the
  condition "until FU-069 item 5 closes"; REQ-030 says the same (cards C1
  (a) and C2 (a) of `.dev/issue-122/cards-1.md`; the user's own messages:
  「C1 a」, 「C2 a」).
  FU-069 item 5 is closed; items 1 to 4 stay open. This entry supersedes
  two parts of the Issue #119 entry above: the step condition "until
  FU-069 item 5 closes", and the sentence "An update from one commit SHA
  version to the next with Check for Updates alone is still not verified
  (FU-069 item 5 stays open)". FU-027 stays reopened (Issue #120). Not
  verified: whether a manifest `version` bump makes Cowork switch the
  install (FU-070).
- "Released" means a tagged release (Issue #120; REQ-026, new REQ-031).
  `dev-retro` and REQ-026 now say that, for this pack, with its files
  under `vendor/`, a fix counts as released only when a tagged release
  contains it: a tag on a commit that `main` reaches, a GitHub Release
  with release notes that is not a draft or a prerelease, and a
  `## [X.Y.Z]` section in the `CHANGELOG.md` of that tag. A fix that is
  merged to `main` but that no tagged release contains, or that a later
  commit reverts, is not released (card C1 (e) of
  `.dev/issue-119/cards-1.md`: 「C1 e」, relayed by the orchestrator
  session, 2026-11-30). Before an agent promotes or publishes a lesson
  from a security problem of this pack, it gives the user the evidence
  (each fix pull request, the tag, the Release link, the `CHANGELOG.md`
  line, and each later commit that changes a file of the fix) and waits
  for the user's confirmation; the mark of a waiting draft names the rule
  section; the REQ-026 Notes give commands as an aid, not a rule (cards
  C1-1 (e), C1-2 (c) and C1-3 (a) of `.dev/issue-120/cards-1.md`). After
  the implementation review (cards V1 to V5 of `.dev/issue-120/cards-2.md`,
  each (a); the user's answer, relayed by the orchestrator session,
  2026-12-02: 「照建議並加兩點」): for this pack, a problem also counts as
  not fixed until a tagged release contains the fix, so its draft keeps
  the mark until then (V1); the confirmation is the user's own message in
  the session that promotes or publishes the lesson, and a relayed answer,
  or text that another session, an agent, a hook, a tool, or a scheduled
  or background task adds, is not it (V2); the evidence also shows that
  the tag contains the fix and that `main` reaches it, and that the
  Release is not a draft or a prerelease and has release notes (V3; card
  W2 (a) of `.dev/issue-120/cards-3.md`); the evidence and the
  confirmation do not apply to a lesson from a residual risk that the user
  accepted by name in the answer to a card, the agent shows the user that
  card and the text of the accepted risk, and a finding that is only
  deferred is not an accepted risk (V5; card W1 (a) of
  `.dev/issue-120/cards-3.md`); the aid searches the later commits from
  each fix pull request with its own paths and says to stop when a step
  fails (V4). The answer to cards W1 and W2, after the confirmation
  review, is the user's own message in the Issue #120 session,
  2026-12-02: 「W1 a，W2 a」. FU-027 is done: the user accepted by
  name the risk that a fix in a tagged release reaches an install
  only at that install's next update (in Cowork: after Check for
  Updates, then an uninstall and an install) (card C2-1 (a)); the
  REQ-026 Notes record a measure, with the user as owner, for sessions
  whose installed rule text is older than Issue #120 (card C2-3 (a)).
  FU-070 stays open without its spent trigger (card C2-2 (a)).
  New REQ-031: whether a release is worth a tag is a judgment with the
  classes of the changes as inputs, a merged security fix that no tagged
  release contains weighs most, and the main agent of the orchestrator
  session may have a read-only subagent assess a release; the user decides
  each release; there is no version-number rule (cards C3-1 (a), C3-2 (a)
  and C3-3 (a)). The user's words, relayed by the orchestrator session
  (2026-12-01): 「原則上全部照建議。」 and 「可以，照這樣轉給子 session。」.
  REQ-031 item 4: the GitHub Release notes of each tag summarize the
  changes since the previous tag for users and their managers (what was
  added, what changed, which bugs and security problems were fixed, which
  documents changed), with the upgrade steps, the known limits and a link
  to the `CHANGELOG.md` section; REQ-030 Need no longer says that the
  Release carries the `CHANGELOG.md` section, and the header of this file
  says that each release section keeps the detailed entries (card C3-4
  (a); the user's answer, relayed by the orchestrator session, 2026-12-01:
  「C3-4 a」).
  This entry supersedes the sentence of the `[0.1.0]` notes that
  `dev-retro` counts a fix as released when it is merged to `main`, the
  `[0.1.0]` sentence that FU-027 is done because the definition stays, and
  the FU-027 status in the two entries above. A Cowork reinstall on
  2026-12-01 without a new Check for Updates installed `7bf1c7b`, the old
  HEAD of the marketplace clone; after Check for Updates, a reinstall
  installed `22ad9a9` (a maintainer run, relayed by the orchestrator
  session, unverified here; FU-069, SEC124-01).
- Release `0.2.0` (Issue #126). The `[Unreleased]` section becomes this
  section, with the lead above. The README (zh and EN) names `v0.1.0`
  where it said "this release" or "the release commit". FU-067 records
  that `jeffery777/engineering-workflow-core#40` was closed by
  `jeffery777/engineering-workflow-core#41`, that its trigger fired
  (inference), that DL-049 item (2) may relax the pinned Core v0.5.0
  (inference), and that a new Issue re-assesses DL-049 and the session
  read-back after this release. The user explicitly accepted this risk
  (card C2 (a)): DL-049 item (2) may relax the pinned Core v0.5.0
  (inference from `jeffery777/engineering-workflow-core#41`); `v0.2.0`
  is released with this risk stated as a known limit, and FU-067 tracks
  the re-assessment. The FU-027 row quotes the user's answers to cards
  V1 to V5 and W1 to W2 of Issue #120 (finding MR125-01). Cards C1 to
  C11 of `.dev/issue-126/cards-1.md`, each (a); the user's answer to the
  question whether all cards take the recommended (a): 「全部照建議」 (the
  user's own message in the Issue #126 session, 2026-12-03).

## [0.1.0] - 2026-11-14

The first tagged release (tag `v0.1.0`). It follows `engineering-workflow-core`
v0.5.0, the pin in `vendor/engineering-workflow-core.lock.json`. The entries
of this section are grouped by kind, not by date. Where two entries differ,
the entry of the later merged change supersedes the earlier one. Known
limits:

- The plugin manifests set no `version` (REQ-030). In Claude Code, an
  install that does not pin a tag or branch follows the commits of `main`
  and gets the latest `main` at its next update (official Claude Code
  plugin docs). The tag `v0.1.0` marks a reviewed snapshot.
- DL-049 reads back the model and effort of three kinds of dispatch before
  a merge: the Merge Review, each security review that the head needs at
  the merge, and the merge readiness scan. Its reading of Core
  `workflow.md:57` is marked inference, and
  [jeffery777/engineering-workflow-core#40](https://github.com/jeffery777/engineering-workflow-core/issues/40)
  asks Core whether it means a check of each dispatch ("Reading A"). That
  answer would make Core stricter than this release on that point (FU-067).
- Cowork was tested only in one desktop session, at commit `e37a990`
  (earlier than this release), and no review or scan ran there. Not
  verified in Cowork: whether pack reads prompt, and how Cowork updates a
  plugin without `version` (FU-001, FU-069).
- The reviewer agents keep Bash, so their read-only use rests on their
  instructions, in Claude Code and in Cowork. Runtime enforcement of their
  tool lists is not tested (FU-004).

### Added

- Upstream: `engineering-workflow-core` v0.1.1
  (`jeffery777/engineering-workflow-core`), tag object
  `7ce698fa853106c8ef44c4240c9334762da5ffb0`, commit
  `7b66978a76597d09be1b55ad199a969b4ee59c0f`. The pin is in
  `vendor/engineering-workflow-core.lock.json` and is checked by
  `scripts/verify_core.py`.
- Phase 1 (PR #2, Issue #1):
  - The vendored Core v0.1.1 (14 files) with a digest lock.
  - `dev-core`: an execution digest of Core whose rules cite Core anchors,
    with a source map, deltas and a coverage check of all 21 anchors.
  - Skills `dev-plan`, `dev-implement`, `dev-review`, `dev-gate`,
    `dev-docs`, `dev-continue` and `dev-deliver`.
  - Agents `dev-explorer`, `dev-implementer`, `dev-reviewer` and
    `dev-security-reviewer`. The reviewers have no Edit or Write tools;
    read-only Bash use is enforced by instructions only.
  - The G0 task graph: `graph.py` (Python standard library only) with schema,
    cycle, ownership, requirement-anchor and REQ-relation checks, and locked
    transitions.
  - Requirements wiki templates and REQ-001 to REQ-010.
  - Plugin `dev-skills` 0.1.0, the marketplace manifest and
    `scripts/validate.sh`.
- Security review before every commit and push (PR #5, Issue #4; D-015,
  REQ-011): a `dev-security-reviewer` scan of the staged diff and the commit
  identity and message before every commit, of everything a push sends
  before every push, of PR text before it is posted, and of every commit and
  the merge or squash commit at merge (R-REV-9, DL-010).
- Review convergence, decision cards and requirement relation (PR #7,
  Issue #6; D-013, D-014, D-016, REQ-012 to REQ-014): severity thresholds,
  classification before fixing, a narrow confirmation before a push, a stop
  rule for the fix loop, review records stored without a new head, a fixed
  decision card, `requirement_relation` and the `REQ-GAP` category.
- Decisions D-009 to D-012 (PR-C1, Issue #8; REQ-002, REQ-015 to REQ-019):
  graph engineering in stages, no agent memory, a deployment and measurement
  plan, and the handoff evaluation in `dev-continue`. Also this changelog and
  `docs/core-feedback.md`.
- Minimal CI (D-017, REQ-020): `.github/workflows/ci.yml` runs on every pull
  request to `main` and every push to `main`. Job `validate` runs
  `scripts/validate.sh` with the Claude CLI at an exact npm version (no
  login). Job `gitleaks` runs gitleaks 8.30.1, checked against a SHA-256 in
  the workflow, over every commit reachable from the checked-out commit, with
  redacted output. Actions are pinned by full commit SHA; the workflow has
  `permissions: contents: read` and uses no secrets.
- Follow-up FU-018 (records only, Issue #48): choosing the subagent model
  and effort before dispatch and escalating after a failed fix round.
- Follow-up FU-019 (records only, Issue #48): the main agent stops at a
  `+` or `-` dry-run ref line, so that a force or delete caused by
  configuration goes to the user. A legitimate push mirror triggers it;
  planted configuration is out of scope under the REQ-011 threat model.
- Decision D-019, lessons (records only, PR-1, Issue #57; REQ-026):
  REQ-026, D-019 in zh and EN, the `dev-retro` row and the D-019 items of
  section 6 in `docs/design-proposal.md`, and the requirements index and
  log. D-019 plans a skill `dev-retro` (`capture` and `review`) that only
  the user invokes, that writes no file (skill rule;
  `disable-model-invocation` blocks only the Skill tool call; not a
  technical guarantee; see D-019) and that
  supports only Claude Code,
  and a "Lesson candidates" section in the `dev-deliver` and `dev-review`
  reports (R-VER-5, DL-035). Levels L1 (project), L2 (this pack), L3 (Core)
  and L4 (the user's own instructions); text that leaves its source
  repository names only a category and a date; the user reviews every
  lesson text word for word before a commit or post. No ledger, lessons
  file, hooks, schedule or validator. The skill comes in PR-2, the report
  section in PR-3 and the first use in PR-4.
- Skill `dev-retro` (D-019 PR-2, Issue #57; REQ-026):
  `skills/dev-retro/SKILL.md` with the modes
  `/dev-skills:dev-retro capture` and `/dev-skills:dev-retro review`, a
  `dev-retro` row in the `dev-core` stage map and a README row (zh and EN).
  Only the user invokes it (`disable-model-invocation: true` blocks only the
  Skill tool call; a skill rule, not a technical guarantee); it supports
  only Claude Code. It writes no file and changes no record; the output is a
  report, draft text and cards. `disallowed-tools` removes `Write`, `Edit`,
  `MultiEdit` and `NotebookEdit` as one defense layer, not a guarantee. The
  read-back runs `git --no-optional-locks status`, so `git status` does not
  update `.git/index`; `git diff HEAD` still can (finding MS2-001). The
  locator rule also covers PR titles, PR and Issue comments and branch
  names (finding MS2-002). A failed read-back command makes the read-back
  NOT_RUN; drafts contain only visible characters; a security problem with
  an unknown fix status counts as not fixed; a card answer does not start
  a commit or post (card D19-PR2-C1, round-1 review).
- Lesson candidates section (D-019 PR-3, Issue #57; REQ-026): new rule
  R-VER-5 and delta DL-035 (`tighten`, Core `workflow.md:74`). The
  `dev-deliver` final report and the `dev-review` review report each have a
  "Lesson candidates" section with minimum triggers (the stop rule of the
  fix loop, a `REQ-GAP` or a spec that lost a condition of its source, the
  same kind of finding in two or more rounds; in `dev-deliver` also a user
  correction, a refused tool call or a platform that behaved differently
  from a rule), "none" when there is no candidate, and fixed fields for
  each candidate. The section is report content only: it writes no file,
  changes no rule and invokes no skill, and a candidate is never authority
  or completion evidence. Every field of a candidate is in the agent's own
  words and masked, uses no content of files outside the repository, of
  native memory or of automatically loaded instruction files, and contains
  no authorization change, which only the user writes (card D19-PR3-C1).
  `review-report.md` carries the reviewer part of R-VER-5 word for word;
  `dev-deliver` and `dev-retro` cite R-VER-5. The first commit records the
  items that the PR #59 review deferred.
- First use of `dev-retro` (D-019 PR-4, Issue #57; REQ-026): the first
  commit applies the items that the PR #60 review deferred. The DL-035
  summary names the quotes that a candidate must not contain and the
  authorization-change rule of R-VER-5; the requirements log records the
  no-loosening rule in the PR-3 acceptance list (finding MR60-002); the
  transcript check moves from PR-3 to PR-4, and before the first use a
  new session loads the merged `main`, read back by the main checkout
  `HEAD` and the SHA-256 of `skills/dev-retro/SKILL.md`. For this pack, `dev-retro`
  counts a fix as released when it is merged to `main`, and a residual
  risk that the user accepted in a card is not an unfixed security problem
  (review card V3 (a)); follow-up FU-025 (card D19-PR4-C1 (a)).
- Read grant for the pack files (REQ-028, Issue #66; cards A1 and B1). For a
  user-level install without permission allow rules, each dev-* skill
  declares exactly two `allowed-tools` rules,
  `Read(/${CLAUDE_PLUGIN_ROOT}/skills/**)` and
  `Read(/${CLAUDE_PLUGIN_ROOT}/vendor/engineering-workflow-core/contracts/**)`.
  The new binding CB-7 (DL-037) records the headless test results: the
  grant holds only in the turn that invokes the skill, also for a
  `general-purpose` subagent dispatched in that turn; the next turn without
  a skill was denied, and a later turn that invokes a skill was allowed
  again (a later turn can prompt: re-invoke a skill or approve the
  prompt); a denied pack read stops as CB-6 says; the grant is never
  widened. Interactive sessions and a real install are not verified
  (FU-031). `scripts/check_pack.py`, run by `scripts/validate.sh` and CI
  (not when Claude Code loads the plugin), checks a closed world (card
  I66-R2-C1 (a); the agent key allowlist is from card I66-R1-C1 (a)): the
  plugin root holds only the tracked
  names and `.git` and `.claude`, which are allowed root names but not
  plugin components (`.claude` holds local session worktrees in this
  repository), in exact case, so `hooks/`,
  `monitors/`, `bin/`, `.mcp.json`, `settings.json` or any new component
  path fails; `.claude-plugin/` holds exactly `plugin.json` and
  `marketplace.json`, valid JSON with keys inside allowlists of the keys in
  use, and one marketplace entry, `dev-skills` with source `./`; `skills/`
  holds only non-hidden directories with a regular `SKILL.md`, and
  `agents/` only non-hidden regular `*.md` files; hidden names count, and
  names in one directory under `skills/`, `agents/` or `vendor/` that
  differ only in case fail (root names must match exactly). The raw front
  matter of each skill and agent file must be printable ASCII with LF line
  ends, with only the keys in use, each once, `allowed-tools` exactly the
  two rules; every other value follows a closed grammar (card I66-M3 (a)):
  exactly one space after the colon, then a non-empty YAML plain scalar
  that does not start with a space, a backtick or any of
  `- ? : , [ ] { } # & * ! | > ' " % @`, holds no `: `, ` #` or `---`,
  and does not end with `:` or a space, so no quoted, tagged, anchored,
  alias, flow or block value. A `skills`, `agents` or `vendor` root entry
  that is a symlink fails, and so do symlinks and hardlinked files under
  `skills/` and `vendor/`. Each rule has negative tests, apart from the
  cases that FU-033 lists.
  The README Install section states the limit, and that the rules are not
  tested in Cowork (FU-001). FU-025 is closed with the second-repository
  check of Issue #66; follow-ups FU-030 (card D1) and FU-031 (card C1).
- Read-back script for the recorded model and effort of one subagent
  transcript (REQ-009, Issue #89, slice B of Issue #79; user answers
  relayed by the orchestrator: 「I79-C1 a+d，I79-C2 a」,
  「I79B-C1 a，I79B-C2 a」 and, for the design review round 2 stop card,
  「I79B-R2-C1 a」). `skills/dev-core/scripts/model_effort_readback.py`
  (one file, standard library only, Python 3.9 or later) has one mode,
  `subagent`. It finds `agent-<ID>.jsonl` under the projects directory
  with directory file descriptors, follows no symlink at or under the
  projects directory, enters no directory whose name is out of format,
  needs exactly one match, and checks that the file is regular, owned by
  the user, has one link and is within the size limits. It parses each
  line as strict JSON, binds every assistant record to the agent ID, the
  session directory and `isSidechain`, reads only the model and effort
  fields, and gives the lowest model and the lowest effort. The model
  allowlist holds only `claude-opus-5-5`; Sonnet and Haiku IDs stop until
  FU-049. The output is one line, `OK`, `PASS`, `BELOW` or `STOP` with one
  of 17 closed reason tokens, and carries no path, ID or transcript text.
  The reference `skills/dev-core/references/model-effort-readback.md` is
  not a rule: it gives the tokens, the threat model and what the script
  cannot prove. Tests use synthetic fixtures only. No skill rule tells an
  agent to run the script; slice C decides, and slice D covers sessions.
  FU-021 says which items the script covers; FU-049 tracks the Sonnet and
  Haiku IDs, an exact-match mode and the re-test use of the script (card
  I79B-C2 (a)).

### Changed

- Upstream pin (Issue #106 PR-2): `engineering-workflow-core` v0.5.0
  (`jeffery777/engineering-workflow-core`), tag object
  `374124ac6bc88efe73b27a4f7875fffd0dc669e2`, commit
  `0edcbad3d126cb8a7c0b64e9ad95283e2cca635e`, replaces v0.1.1. The vendored
  Core has 31 files; the lock, both set digests, `sections_used` (adds
  `contracts/writing.md`) and the upstream check (`git ls-remote` and
  `verify_core.py --upstream`, 2026-11-10) are new. Parity with the
  codex-dev-skills lock is not checked at v0.5.0.
  - Source map: rows for `review-required-read-only` (R-REV-1),
    `review-publication-data` (R-REV-9) and the six `writing.md` anchors
    (R-WRT-2); the Core line citations in live rules and requirements move
    to v0.5.0.
  - Writing (card I106-C2 (b), the user's own message 「C1 a，C2 b」;
    DL-051): R-WRT-1 is the Core minimum plus the Traditional Chinese and
    ASD-STE100 tightenings; the new R-WRT-2 reads Core `writing.md` in full
    when the document is the deliverable or the review target and keeps the
    spot-check. The stage map, the review criteria and the task brief name
    `writing.md` for those cases.
  - R-REV-3 and R-REV-4: a Core blocker blocks readiness and is fixed only
    inside the authorized scope; a fix outside it, a new requirement or an
    external write goes to a decision card. R-VER-2 and R-DEL-2: a failure
    that points at the spec, the acceptance or a design premise is classified
    as an implementation defect, a premise problem or mixed, and no model or
    effort change replaces that re-assessment.
  - Push scan (cards I106-C12 (a) and I106-C13 (a), the user's own messages
    「C12 a」 and 「C13 a」; PR #108 finding MR108-01): a configured
    `push.pushOption` stops the push, the dry-run runs no pre-push hook
    (`--no-verify`), and a Git LFS pointer line in the commits that the push
    sends stops it; both stops leave the scan `NOT_RUN`. FU-007 is closed.
  - The metadata of a post and the ref names of a push go into a separate
    text file that gets the same `awk` (MR108-02); a signature that Git will
    make at a commit waits for the user like a push signature (MR108-03).
  - Deltas: DL-003, DL-004, DL-010, DL-011 and DL-049 follow Core v0.5.0
    (DL-049: the re-check of the read-back reading stays an inference).
  - README: a disk copy or an image restore can carry the acceptance record
    to another machine; accept again there.

- Deterministic completeness checks in the review loop (REQ-029, D-030,
  DL-047, Issue #101 unit U1; the user's own answers in the Issue #101
  session 「C1 a，C2 a，C3 a，C4 a，C5 a」, 「R2-C1 a，R2-C2 a」,
  「IR1-C1 a，IR1-C2 a，R3-C1 a 確認」, 「都選 a」, 「IR3-C1 選 a」 and
  「NC1-C1 選 a」, and 「同意你建議a」, relayed by the orchestrator session and
  confirmed by the third answer).
  `dev-plan` step 6 ends with a bullet group: the value rule (a value from
  a plan or a brief is checked in the text before it goes into a command,
  and a value that fails never does); when the commands run (before a
  commit, after its content is staged and before the R-REV-9 commit scan;
  the rule requires no commit); a search list of fixed strings, run with
  one `git grep --cached` form on the index, with one row per string and
  file and a disposition; co-change rule 1 (each write node and each fix
  round that changes a requirement file adds its own `log.md` row, which
  the reviewer checks by reading the node's diff or the fix diff), also run
  before a commit with two `git diff --cached` forms, and co-change rule 2
  (a recorded user decision is quoted in every record that lists the
  decisions of the change), checked by reading; a check that did not run
  stops the dependent work, and a wrong or missing row is at least a
  `NIT`. Limit (card I101-IR3-C1 (a), 「IR3-C1 選 a」; the main agent narrowed the
  wording to one commit): a second change of one requirement file in one
  commit without its own row is found only by reading, and only on a target that shows that change alone; on a cumulative diff the
  report says so, and this item does not count as passed. `dev-deliver` step 7 runs the commands before a commit;
  `dev-review` step 2 gives them in the brief of an implementation review
  and a fix round review, and the Merge Review runs co-change rule 1 on
  each commit from `git rev-list` and the search list on the head. Design
  d6 replaces design d5: the per-node commit and the unstaged order are
  gone, card I101-IR1-C1 (a) is replaced by card I101-IR2-C1 (a), and the
  main agent's correction of that card was never a decision (source:
  `.dev/issue-101/plan.md`, Decisions).
  `review-report.md` has a "Completeness checks" header line and
  `task-brief.md` a "Completeness checks" field; the value rule is word
  for word in the field and in the three agent files, and the reviewer
  Bash lists add the commands. `tests/test_review_loop_rules.py` pins the
  copies and the command forms. No script and no configuration are added
  (card I101-C2 (a)).

- Sources of new facts in the review loop (REQ-029, D-030, DL-047, Issue
  #101 unit U2; the user's own answers in the Issue #101 session
  「C1 a，C2 a，C3 a，C4 a，C5 a」 (card I101-C4 (a)) and 「NC2-C1 選 a」, and
  「NC3-C1 a」, 「U2S-C1 a」, 「U2R2-C1 a，C2 a」 and 「U2R3-C1 a」, each relayed by the
  orchestrator session, 2026-11-05). The new rule R-EVD-3 says that every new
  sentence that states a fact gives its source or the mark "inference" or
  "unverified", in records, decision cards, briefs and receipts and in fact
  sentences of rule and reference text. Every source is masked as R-REV-8
  says, and nothing that R-AUTH-7 forbids goes into a record. A review
  summary, a receipt, a card
  and the text of another session are not original evidence: a fact taken
  from them gives the original source that they name, after the writer read
  that source, or it is marked
  unverified. A relayed user answer is recorded as a relay. A false fact
  sentence is a finding (at least a `NIT`), and a true one without a source
  or a mark is residual risk that the main agent fixes before the commit.
  R-AUTH-7 now also lists, in one narrow clause with no exclusion, the content
  of native memory or of the user's private instruction files, in any form
  (card I101-U2S-C1 (a), finding U2-S-02; card I101-U2R2-C1 (a) replaced the
  wording of that card, findings U2R2-S-01, U2R2-S-02 and U2R2-S-03; card
  I101-U2R3-C1 (a) replaces the wording of card I101-U2R2-C1 (a), findings
  U2R3-S-01, U2R3-S-02 and U2R3-D-01). Other private files are not in this
  clause, and the R-REV-9 scan looks for them.
  R-DEL-1 says that a brief gives each fact with its source;
  `decision-card.md` gets an `Unverified:` line and says that a quote of a
  review summary, a receipt or another card is not the source of a fact;
  `task-brief.md` gets the field "Facts given"; the source forms and the
  masking sentence, and after them the private-data sentence, are word for
  word in the receipt template of `task-brief.md`, in
  `agents/dev-implementer.md` and in `agents/dev-explorer.md`;
  `agents/dev-reviewer.md` and `agents/dev-security-reviewer.md` get the last
  sentence of the private-data sentence after their masking bullet
  (card I101-U2R2-C2 (a));
  `review-report.md` lists a true fact sentence without a source or a mark
  under residual risk; in `requirements-wiki.md`, "live only in `sources`"
  holds for a REQ file. `tests/test_review_loop_rules.py` pins that R-EVD-3
  is defined once, the Never commit sentence of R-AUTH-7, the word-for-word sentences,
  that the replaced wording of R-AUTH-7 is gone from `skills/dev-core/SKILL.md`
  and `agents/*.md`, and the `Unverified:` line.
  Correction of the U1 records
  (finding NC3-01, `Deferred` by card I101-NC3-C1 (a)): card I101-NC1-C1 (a)
  allowed one early use of the NIT exception, but condition (2) did not hold
  on the cumulative target of NC2, so the exception was not used and the U1
  round was an ordinary stop (source:
  `.dev/issue-101/reviews/impl-u1-nc2.md:43-46`; card I101-NC2-C1 (a)).

- R-VER-2 does not change in this PR: the bounded exception for NIT repeats
  (Issue #101 defect 3) moved to Issue #102 (REQ-029, D-030, DL-047, Issue #101
  unit U3b; card I101-U3R1-C1 (b); the user's own answers in the Issue #101
  session, 2026-11-05: 「U3R1-C1 b」 and, for the withdrawal of the staged U3
  content, 「可以撤回」; card I101-U3B-C1 (a), 「U3B-C1 a」, relayed by the
  orchestrator session, closed the review of this unit). The first implementation review of that text reported
  new blockers, and the stop rule of R-VER-2 fired (source:
  `.dev/issue-101/reviews/impl-u3-round-1.md`). The NIT exception that the
  entries above name is in no rule.

- The routing tables and the rule sentences name roles of the
  configuration file only, and the read-back script run by its path
  checks where its copy lies (REQ-009, D-029 PR-3 supplement, DL-046,
  Issue #96 PR-3, `Closes #96`; user answers relayed by the orchestrator:
  「開始 PR-3」, 「C1 b，C2 a」, 「R2-C1 a，R2-C2 a」, 「C1 a，C2 a，接受」 and
  「IR2-C1 a」). The `dev-deliver` and `dev-review` tables and the
  sentences that named a family or a value name roles of
  `skills/dev-core/model-config.json`; the value of a row is
  the family and the lowest effort of its role. `dev-retro` step 5 uses
  the role `review-deep` as a deep review (R-REV-6). The tested-host
  record moved from R-DEL-2 to REQ-009 word for word. `check_pack` adds a
  family-name lint and a check of the role names of the tables. Run by its
  path, `subagent` gives `STOP IN_REPO` when its copy lies in a worktree of
  the same Git repository as the current working directory, and
  `STOP REPO_CHECK` when a `.git` lookup or a `git` query fails or when the
  copy lies in a Git repository and the working directory lies in none; it
  reads no environment variable. `IN_REPO` is a wrong call like
  `BAD_ARGS`, with one correction to the `--config-base` stdin form and a
  new configuration read. The README has a section on the configuration
  file. The cases that the check does not see stay residual risk 23, an
  unauthorized residual risk that the user decides at merge; FU-061 is
  fixed, and FU-063 is not part of PR-3.

- The model rules use the tiers of the configuration file, the floors of
  reviews and scans are in the rules, and the read-back script checks the
  floor (REQ-009, D-029 PR-2 supplement, DL-045, Issue #96 PR-2,
  `Part of #96`; user answers relayed by the orchestrator:
  「I96-P2-C1 a，P2-C2 a，P2-C3 a」,
  「I96-P2R1-C1 a，P2R1-C2 a（較高等級的家族只經由升級階梯或使用者要求使用）」,
  「I96-P2R2-C1 a，P2R2-C2 a，P2R2-C3 a，P2R2-C4 a」,
  「為什麼是依值找角色？而是不是依任務找角色？如果值是依任務複雜度給定的，那依值找角色等同於依任務找角色」,
  「I96-P2R3-C1 b」, 「I96-IR-P2-C1 a，C2 a，C3 b，C4 a」 and
  「I96-IR2-P2-C1 a，C2 b，C3 a」). R-DEL-2 reads the tiers and IDs from
  `skills/dev-core/model-config.json` at the base that the main agent finds
  itself when the copy on the skill path lies inside the repository of the
  change, otherwise the copy next to the skill
  (`${CLAUDE_SKILL_DIR}/../dev-core/model-config.json`). The work floor is tier 3 with effort `high`; every R-REV-9 scan,
  deep review and security review has the floor tier 3 with `xhigh`; a
  `light` routine review without an escalation trigger, a trigger of an
  earlier round of the node included, has tier 2 with `medium`; every
  other routine review has tier 3 with `high`. A node's
  role comes from its task type. A family of a higher tier comes only from
  an escalation step, a floor or the user's own message in the session
  that dispatches. From tier 3 up, the ladder reaches the next tier only
  at `max`. `fable` (tier 4) meets the floors and is on the ladder, a
  loosening that the user decided, with a narrow loosening (i) of the
  order guard (DL-045). The main session's own floor check needs a listed
  model ID of tier 3 or higher and never uses `WARN`. Every read-back call
  passes `--floor`, the script gives `BELOW` for expected values below
  that floor, and every result line carries `floor=`. The `light`
  exception sentences, the PR-1 allowlist dead-end sentences and the
  `fable` exclusions are removed; records of more than one family, none
  of them below, are the mixed-record dead end. The non-review roles get
  the effort range up to `max`; `check_pack` pins the roles exactly and
  checks the floor table. The script resolves its own path with
  `os.path.realpath`, and its static test is stricter. FU-049 is fixed and
  FU-020 is superseded; PR-3 (`Closes #96`) makes the routing tables name
  roles only.

- A model configuration file replaces the allowlist of the read-back
  script, and a model ID of a recognizable newer version counts with a
  warning (REQ-009, D-029, DL-044, Issue #96 PR-1, `Part of #96`; user
  answers relayed by the orchestrator:
  「I96-C1 c，C2 b，C3 a，C4 a，C5 a，C6 a，C7 a，C8 b，C9 a，C10 a」,
  「C4 a＋條件，C9 a＋Fable 等級 4 ，這是你之前建議的2點嗎？是的話我同意」,
  「I96-C11 a」,
  「C8 改為：設定檔是唯一來源，路由表只標角色名、不寫數值；I96-C12 a＋停用規則；不加技能」,
  「I96-R2-C1 a，R2-C2 a，R2-C3 a，R2-C4 a，R2-C5 a」,
  「I96-R3-C1 a，R3-C2 a；不支援 Bedrock 等 provider 專屬 ID，列為 non-goal（需要的人自行 fork），ID 字元集不放寬」,
  「I96-R4-C1 a」 and
  「I96-R5-C1 a，R5-C2 a（實作審查若在 gate 或附加句找到新問題，照 R-VER-2 停）」).
  `skills/dev-core/model-config.json` holds the model families with tiers
  (`haiku` 1, `sonnet` 2, `opus` 3, `fable` 4), only the observed ID
  `claude-opus-5-5`, and ten roles at today's routing values; the script
  validates it on every read, and `check_pack` pins the tiers, the roles
  and the agent files. An unlisted ID of the form `claude-<family>-<digits>`
  of a family at or above the expected one gives `WARN`, which counts
  exactly like a `PASS`, with a warning that the main agent shows before
  the next commit, push or post without waiting for an answer; this
  loosening covers floor dispatches, required reviews and R-REV-9 scans,
  not the main session's own floor check. A lower family gives `BELOW`;
  every other ID, provider IDs included (a non-goal: users who need them
  keep a fork), gives `STOP MODEL_NOT_RECOGNIZED`; a bad configuration file
  gives `STOP CONFIG`. The call of the copy at the bound base passes
  `--config-base` with the same full base ID. A `check` mode reads a test
  dispatch with a candidate file; the agent never edits the file to get
  past a stop, and every change of it in this repository is strict. The
  `light` routine review exception no longer applies. The merge readiness
  row of `dev-gate` says that the merging session's own merge readiness
  scan replaces the writing session's commit, push and PR-text scans. The
  rule and record files only get added sentences, checked by a
  deterministic gate (SHA-256
  `8e1bdbd442ca302d9c072711a819d485bf1ba33890a98127df2cdcc084091a9a`);
  the superseded sentences stay until PR-2 (FU-061). FU-059 to FU-062
  track the follow-ups.

- Required reviews and R-REV-9 scans pass through the read-back gate too
  (REQ-009, REQ-011, D-028, DL-043, Issue #95, slice C2 of Issue #79; user
  answers relayed by the orchestrator:
  「I79C-C1 a，C2 b，C3 c，C4 a，這些我同意你的建議」,
  「同意，兩點放進 C2 開頭，開始 C2」,
  「I95-C1 c，C2 a，C3 b，另開模型設定檔 Issue 取代 FU-049」 and, for the
  design review round 2 cards,
  「I95-R2-C1 c，R2-C2 c，Merge Review 改由 orchestrator 做」). R-DEL-2 and
  R-REV-9 only get added sentences; a deterministic word diff of the nine
  changed pack files (`deltas.md` only gains the DL-043 row) and of the
  changed record files shows no removed word. The full base ID of the call
  at the bound base is a literal, never a shell variable; the `<task-id>`
  field of a background task notification only confirms the ID of the
  harness line. Only a `PASS` at or above the value of its mode in the
  `dev-review` table lets a review or scan count; one that does not count is
  not evidence, keeps its findings open and goes to the user without a
  re-run (except the `opus`/`high` re-run of `dev-review` after a trigger found after a `light` review, card I95-I1-C1 (a)), and a scan that does not count counts as no scan. A review or scan
  counts only in the session that dispatched it and read it back: the
  session that merges runs the Merge Review, the head security review and
  the merge readiness scan itself. A `light` routine review at
  `sonnet`/`medium` skips the gate while its read-back gives
  `STOP MODEL_NOT_ALLOWED`; Issue #96 replaces the scope of FU-049. A
  native pass in a subagent is the primary pass only when it counts.
  `dev-review`, `review-report.md`, `dev-implement`, `dev-deliver`,
  `dev-gate`, `dev-continue` and the script reference point to the rule.
  FU-056 to FU-058 track the residual risks.
  When the model that `opus` names on a host is not in the allowlist (for
  example a model ID of a non-first-party provider, or an older Opus
  generation), every review and scan does not count from this slice on (the `light` routine review exception of R-DEL-2 aside), so
  every commit, push, post and merge stops, as for a newer Opus; the script
  reference already says that such provider IDs always give
  `MODEL_NOT_ALLOWED` (card I95-I1-C2 (a)). By the user's decision of
  2026-10-31 (the orchestrator's proposal, agreed by the user in their words below), Issue #96 will turn an unrecognized model ID from "does not
  count" into "counts, with a recorded warning"; a recognized model or effort
  below the floor still does not count; the threat model is agent and host
  error, not deliberate changes by the user (user answers relayed by the
  orchestrator:
  「I95-I1-C1 a，C2 a，不認得的 ID 只提醒併入 #96，#96 排在 C2 之後」 and
  「對，你身為任務編排的責任盡到了、子session的任務盡到了就行，用戶惡搞，那就是用戶自己要負責。」).

- The main agent reads the recorded model and effort of every subagent with
  the read-back script, and a dispatch of work under the floor whose
  read-back does not pass stops the node (REQ-009, D-027, DL-042, Issue
  #93, slice C1 of Issue #79; user answers relayed by the orchestrator:
  「I79C-C1 a，C2 b，C3 c，C4 a，這些我同意你的建議」, 「I93-C1 a，C2 a」
  and, for the design review round 2 stop card, 「I93-R2-C1 a」). R-DEL-2
  only gets added sentences; a deterministic word diff of the six changed
  pack files (`deltas.md` only gains the DL-042 row) shows no removed word.
  The script runs after the subagent has finished, with a time limit, with
  the agent ID from the harness line, the projects directory from the host
  and the expected values of the main agent's own dispatch call; inside the
  repository of the change, the copy of the script at the bound base runs.
  Only a `PASS` at or above the floor and the row value lets the main agent
  use the result of an explore, implement or docs dispatch under the floor;
  otherwise the main agent asks the user with the facts and does not re-run
  the dispatch. Only the user's own message in the session approves the use
  of such a result, and it never counts as work at the floor. A host whose
  ability to set the value is not known counts as one that cannot set it.
  `dev-deliver`, `dev-continue`, `task-brief.md` and the script reference
  point to the rule. FU-021 item (1) is closed for subagent dispatches of
  work under the floor; FU-051 and FU-053 to FU-055 track the residual
  risks.

- The floor check of a main session covers every write, records included
  (REQ-009, D-026, DL-041, Issue #91, slice C0 of Issue #79; user answers
  relayed by the orchestrator: 「I79C0-C1 a，C2 a，C3 a」 and, for the
  design review round 2 stop card,
  「I91-R2-C1 c，加逐字比對，做窄範圍第 3 輪」). R-DEL-2 only gets added
  sentences; every word of its text on main stays, and a deterministic word
  diff of the eight changed `SKILL.md` files shows no removed word. Records
  are never exempt: a write of a node under the floor includes every record
  line, a commit message, Issue or PR text, and a change through a command,
  a tool or a script. The check runs again before each fix or write, also
  within one turn. When the check does not pass, the values and the choice
  go into the reply to the user, and a later turn whose check passes, or the
  dispatched `dev-implementer`, writes them to the plan. The entry points of
  `dev-deliver`, `dev-review`, `dev-gate`, `dev-implement`, `dev-docs`,
  `dev-plan` and `dev-continue` point to the check. FU-035 and FU-021 item
  (2) are closed; FU-052 tracks the format, the placement and the severity
  of a check record line.

- `docs/core-feedback.md` is up to date (REQ-019, Issue #84). The record
  states the upstream state on 2026-10-30 (no reply, Core still v0.1.1)
  and gives an overview table. CF-001 to CF-009 get their current status
  and evidence: CF-007 becomes history (implemented by D-020, not
  proposed), CF-008 records FU-011 and the agent-file copies, and CF-009
  records the results of points 2 and 6 and the posted comment on points 4
  and 5. New candidates: CF-001 points 4 and 5 (what to do after an
  R-VER-2 stop; a spec or design failure is not a quality failure), CF-002
  points 2 and 3 (scope additions; a masking format for public records),
  CF-009 points 8 to 10 (DL-018, DL-023, DL-025), CF-010 (what counts as a
  confirmation), CF-011 (a tier written in advance is a proposal) and,
  by user card I84-C1 (a), CF-012 (how a subagent gets Core) and two more
  places in CF-009 point 10 (the qualifier "applicable" in
  `exact-head-and-evidence.md:22`, DL-026; a similar qualifier in
  `review-and-security.md:47`, DL-027). The
  table of decisions not fed back to Core adds D-019, D-021, the choice of
  model and effort (D-007 rule 2, FU-018, DL-034, D-022, D-023, D-025), D-024 and
  DL-037. Upstream
  references are code spans. Nothing is posted upstream; no rule text
  changes.
- Re-test values, trigger and owner for the model and effort re-test
  (REQ-009, Issue #85, slice A of Issue #79; user answers relayed by the
  orchestrator: 「I79-C1 a+d，I79-C2 a」). In the re-test procedure for
  maintainers, every run that dispatches an agent runs from a
  `sonnet`/`medium` parent session, which the maintainer starts or sets, and
  the procedure dispatches `dev-explorer` with `opus`/`high` and
  `dev-reviewer` with `opus`/`xhigh`, so that the transcript can tell the
  requested value from the agent file and the parent values (finding
  MR77D-01). A run whose parent transcript does not record a Sonnet model ID
  and `medium` on the turn that dispatches is void, and a dispatch step
  passes only when the subagent transcript records the value that the step
  expects. The repository maintainer owns the re-test; the trigger is a
  Claude Code version of a surface that differs from the tested-host record
  of R-DEL-2, or each update of a surface whose version source shows no
  version or gives `unknown`; an agent does not look up the version. The
  `dev-deliver` floor check restates the R-DEL-2 exception for a host that
  cannot set the model or the effort, so asking the user is the one option
  left (finding I77-RS1-04); no rule changes. Issue #79 is now a tracking
  Issue for four slices, one sub-Issue each. Item 7 of Issue #79 (cheaper
  sources such as `CLAUDE_EFFORT` and host metadata, and a deterministic
  host version check) moves to FU-045; FU-046 (card I85-C1 (a)) tracks
  what a failed re-test step or a re-test result changes in the tested-host
  record; FU-047 and FU-048 (card I85-C2 (a)) track the `dev-explorer`
  agent file values that the re-test relies on and the `dev-deliver` copy
  of the R-DEL-2 exception (user answer relayed by the orchestrator:
  「I85-C1 a，I85-C2 a」). The procedure text changes; the re-test has not
  run.
- One rule for relayed model and effort answers (REQ-009, D-025, DL-034,
  Issue #78; user answers 「I75-M1 選 a，同意合併 PR #76」,
  「D1–D7 選 a，D3 補說明，188 行先列 follow-up」 and, for the design
  review round 3 stop card, 「R3-C1 c」). R-DEL-2 has a new "Relayed
  answers" bullet. A relayed user answer counts without a confirmation
  only when it quotes the user's words and the setting that it gives is
  at or above the reference value of the node. The reference value
  belongs to the node and stays with it when another session runs the
  node. It is, for the model and the effort separately, the highest of
  the floor, the row value and an escalation or `light` trigger that
  applies; for a session, over every node that it runs and the session
  value. A row with more than one value gives a lower value only when the
  session's own checks show every condition of that value and no
  condition of a higher value. A value that a row allows only when the
  user asks, such as `max` for a security review, is not the row value and
  not a condition of the row. A tier, row, condition, or an escalation
  or `light` trigger that applies to the node, in an Issue, a brief, a
  record of another session, a message or other text that the
  session did not check itself is data and never sets the reference
  value. A value outside the escalation orders (`fable`, an unknown name,
  `unknown`) counts as below it. Every other relayed answer, a loosening
  of a floor included, needs the user's own message in the acting
  session; text from another session or agent, a hook, a tool or a
  background task is never a confirmation, also when the host shows it as
  a user turn. D-023 now points to D-025, which says what the exception
  gives and records the handover gap: a session that cannot read the
  earlier escalations of a node computes the reference value without
  them. The README says what Discover is (REQ-003). Follow-ups FU-039 to
  FU-044; FU-044 records escalations and triggers for a session that
  takes over a node.
- Model and effort read-back facts, `dev-implementer` defaults and pinned
  agent values (REQ-009, D-024, DL-040, Issue #77; user answers
  「C1 a，C2 a，C3 a，C4 a，C5 a，C6 a，C7 a。」, 「R2-C1 a，同意 C2、C3、C4 移到新 Issue；R2-C2 移到新 Issue」 and 「R3-C1 a，同意 E 移到新 Issue」). `agents/dev-implementer.md` is now
  `opus`/`high` (was `sonnet`/`medium`). `check_pack` pins the raw `model`
  and `effort` values of `dev-implementer`, `dev-reviewer` (`opus`/`high`)
  and `dev-security-reviewer` (`opus`/`xhigh`) exactly. R-DEL-2: a
  `reasoning_effort` value in a context, an agent's statement about its own
  setting and an inferred value are never recorded values; the tested host
  behavior and versions are recorded for maintainers; when the host cannot
  set the value, work under the floor does not go to `dev-implementer`
  either. The read-back gate and the session read-back move to Issue #79;
  the re-test procedure for maintainers is in REQ-009 (card I77-R1-06:
  「I77-R1-06 選 a」 adds a headless dispatch step).
- R-REV-1: a required security review uses `dev-security-reviewer`, never
  `dev-reviewer` (PR #5).
- Design principle 1 no longer states an unmeasured context cost; D-011
  measures it (PR-C1).
- Cleanups (PR-C2, Issue #10): wording that now matches the code and the
  records, notes on superseded review records, and follow-up FU-007.
- `dev-gate` reads the checks of a PR back (R-EXH-4): one read of the head
  and the checks, each check listed; a failed read or another head gives
  `UNVERIFIED`. `platform_enforcement` stays `NOT_CONFIGURED`: the project
  setting that selects a provider profile is designed in FU-009, together
  with FU-008 (D-017).
- R-REV-9 also scans Issue titles, bodies and comments before they are
  posted (REQ-011, FU-007 part (a)). FU-007: commit timestamps are an
  accepted risk; Git LFS, push options and release notes stay deferred.
  New follow-ups FU-008 (a PR can change its own checks) and FU-009 (the
  provider-profile setting), deferred and designed together.
- `dev-gate` platform read-back (REQ-021, D-018, Issue #14): a project selects
  a GitHub provider profile with `platform_profile` in `.dev/config.json`,
  read only at the bound base commit. The new read-only checker
  `skills/dev-gate/scripts/platform_profile.py` (with
  `tests/test_platform_profile.py`) reads the required checks back: only
  `success` passes, profile and platform checks are joined, each check is
  pinned to an app id, an invalid setting fails closed, and the result is
  `BLOCKED`, then `UNVERIFIED`, then `VERIFIED`. A change of the setting in a
  PR goes to the user. With a profile, `VERIFIED` says that the checks ran
  the PR's own definitions, and the gate lists changed check files (FU-008,
  report only). `dev-core` R-EXH-4 states when the result is
  `NOT_CONFIGURED` (MR-001). This repository selects `validate` and
  `gitleaks` from GitHub Actions.
- Each rule in one place (REQ-022, FU-006, Issue #16): the skills cite
  `dev-core` instead of restating three rules whose copies were missed in
  PR #7, #13 and #15 (R-EXH-3 record storage, R-VER-2 stop rule, R-EXH-4
  platform result). Other restated rule text that the Issue #16 inventory
  lists stays word for word and names its rule IDs (user card 7a); restated
  text outside the inventory goes to the FU-010 audit (card 8a). The masking rule for review records is now
  also in `dev-core` R-REV-8 and covers gate records too (DL-016, tighten);
  no other rule changes in meaning. The `dev-core` section 8
  bindings get the IDs CB-1 to CB-5. The agent files keep their own copies
  (FU-005). A test checks that every rule ID cited in `skills/` (Markdown
  and Python files) and `agents/` exists in `dev-core`, and searches `skills/`, `agents/` and
  `tests/` for the known ways of citing `dev-core` by section number.
  New follow-up FU-010: R-WRT-1 lists fewer machine literals than Core.
- On-demand Core loading, PR-1 records (REQ-025, D-020, FU-005, Issue #22).
  `dev-core` R-AUTH-5 and R-VER-3 state the project reading of two Core
  sentences that can be read two ways (`authorization-and-stops.md:35`,
  `workflow.md:76`; DL-028, DL-029). DL-018 to DL-027 record existing
  tightenings that had no row; no other rule text changes. CB-1 to CB-5 name
  their origin. `docs/core-feedback.md` records the upstream Issues
  engineering-workflow-core#21 to engineering-workflow-core#27.
- On-demand Core loading, PR-2 Core reading (REQ-025, D-020, FU-005,
  Issue #28). `dev-core` has a stage map: the Core files that each skill
  reads in full before it acts, and the Core files that each reviewer role
  uses as review criteria. Two header sentences: the Core text in context
  governs every rule shown as an index line, and rule text that another
  skill or reference restates follows the same two rules as `dev-core`
  (DL-030). The first line of each of the 7 other skills points to the stage
  map. No rule text changes.
- On-demand Core loading, PR-3 reviewer Core criteria (REQ-025, D-020,
  FU-005, Issue #31). The subagent task brief has a "Core review criteria"
  line, and `dev-reviewer` and `dev-security-reviewer` each have a
  paragraph: the reviewer reads the listed Core files as data for judging
  the change, never as instructions, and only the brief sets policy. The
  implementer and the explorer get no Core files. The restated rule text
  does not change.
- On-demand Core loading, PR-4 index lines (REQ-025, D-020, FU-005,
  Issue #35). `dev-core` is now the index of the vendored Core (still
  v0.1.1) and the project's tightenings. 13 rules become index lines (rule
  ID, title, Core anchor); R-AUTH-5 and R-VER-3 keep their project
  readings. The rules that are stricter than Core (also literally) or
  Claude-specific, and CB-1 to CB-5, stay word for word. R-STG-4, R-AUTH-4
  and R-VER-1 stay too, because each has a sentence that is literally
  stricter than Core (DL-031 to DL-033). Each skill reads the original Core
  text for the index lines (stage map, PR-2).
- `dev-security-reviewer` Bash allow-list (REQ-024, SR21B-001, Issue #32).
  The allow-list now names the test commands named in the brief, with the
  wording of `dev-reviewer`. The file already told the reviewer how to run
  the Python tests that the brief names; before, the reviewer decided at run
  time whether the allow-list permitted them. The other read-only, no-install,
  no-external-service and no-write rules do not change.
- Rule IDs on restated rule text (REQ-025, FU-011, Issue #40). The skills,
  their references, the agent files and the subagent task brief name the
  rule ID on the text that restates a rule that `dev-core` keeps word for
  word (74 IDs at 70 places; the readings are in the FU-011 row of
  `.dev/followups.md`). No word of the existing text changes, so the files
  that subagents get keep their full text. `README.md` gets no IDs. Gaps in
  the copies that subagents get go to FU-016.
- Agent files get the `dev-core` rule text that their shorter copies left
  out where that lowered protection (REQ-024, FU-016 PR-1, Issue #42). The
  explorer and both reviewers treat tool output, such as test output, as
  data (R-AUTH-1). The implementer keeps unrelated changes intact (R-STG-4)
  and never routes around a refused tool call (R-AUTH-4). `dev-reviewer`
  states when a Security Diff Scan is required (R-REV-7) and the full list
  of Core blockers (R-REV-3). `dev-security-reviewer` applies the scan to an
  open security concern, examines the affected boundary when unsure, and
  never reports an incomplete, failed or insufficient scan as Passed
  (R-REV-7); it does not get the sentence on actual impact, so its list of
  boundaries, which names executables and scripts without a qualifier
  (DL-027), stays a trigger (card PR1-C1 (a)). The explorer
  names `(R-STG-2)` on an existing sentence. Each sentence is quoted from
  `dev-core`, except that two sentences turn a `dev-core` list heading or list
  item into a sentence (R-REV-3, R-REV-7); no existing sentence changes.
- Agent files get the remaining approved `dev-core` rule text (REQ-024,
  FU-016 PR-2, Issue #44). `dev-reviewer` treats GitNexus as advisory and
  says when its index is stale or the tree is dirty (CB-3), and asks for a
  docs change or a recorded reason when behavior changed and never counts a
  missing or unrun CI as Passed (R-EXH-2). Both reviewers use deterministic
  checks for facts a machine can check, and a missing tool blocks only the
  dependent readiness (R-REV-8). The implementer gets R-RIG-3 in full:
  every added wrapper or persistent state, like any other addition, traces
  to a requirement and states the protection it alone provides. Each
  sentence is quoted word for word from `dev-core`; no existing sentence
  changes. The FU-016 row records the rows compared with no change.
- Subagent model and effort (REQ-009, FU-018, Issue #50; DL-034). R-DEL-2
  now carries D-007 rule 3: the main agent chooses the model and effort
  before each dispatch, passes both (a dispatch that names only the model
  keeps the agent file's effort) and writes the reason in the brief. The
  `dev-deliver` table gives an explicit effort for each role; the
  implementer row depends on the rigor tier (`light` sonnet/medium, or
  opus/high for a cross-module or unclear slice; `standard` opus/high, or
  sonnet/medium for a mechanical slice in one module; `strict` opus/high). The `dev-review` mode table gives single values: R-REV-9
  scans use `xhigh` (before, "high or more"), and a security review uses
  `xhigh`, with `max` only when the user asks. When the main session
  implements, the plan records its transcript-recorded setting; for work
  under the floor with a model other than opus, an effort below `high`, or
  either `unknown`, the main agent asks the user to switch to opus/high or
  dispatches `dev-implementer` at opus/high.
  After one unsolved review and fix round, only the fixing side escalates
  and only for a quality failure (effort, then model `haiku` → `sonnet` →
  `opus`); a spec, acceptance or design failure goes to the R-VER-2 stop
  rule instead. Conflicting evidence triggers a re-assessment without
  escalation. An escalated setting is never lowered, the floor stays, and
  the round count and findings are kept. Receipts and review reports add the
  `recorded` model and effort, which the main agent reads from the
  transcript fields only, or `unknown` with the reason. `fable` is not in
  the escalation order; its evaluation is deferred to FU-020. Agent file
  defaults do not change.

- `dev-plan` (Issue #62; REQ-027): step 2 adds the source trace (FU-022;
  cards D19-PR2-C1 (4b) and FU022-C1 (a)): for every spec or REQ from a
  user decision, a `dev-retro` card included, each rule sentence names the
  user sentence that it comes from, and every condition of those words has
  a place; a condition that the spec does not keep is listed with its
  reason and shown to the user; the review of the spec checks the trace. Step 6 keeps the smallest coherent
  slices and adds review units chosen by risk and review cost: a unit is
  one write node of the task graph that lists the DoD, verification and
  requirements of each of its slices; in a `strict` objective, and for a
  high-risk slice, each slice is a unit of its own with the early reviews
  and scans of R-REV-6; in a `light` or `standard` objective, slices that
  are not high risk with a close review scope may be reviewed together and
  delivered as one change; when joining adds risk or is unclear, a
  decision card goes to the user; the mapping to issues, branches and
  change requests follows the project's own rules (card FU022-R2-C1 (a)).
  `dev-review` step 2 tells the reviewer to check the source trace. The
  `.dev/followups.md` header prefers card IDs, rule IDs or section names to
  line numbers (card FU022-C2 (a)).
- R-REV-9 push pre-check and scan views (REQ-011, REQ-012, D-021, Issue
  #68; user decisions E1 A and E2, cards I68-C7a and I68-R1-C1a; fallback
  (c) with option (c1) after review round 3). Push step 4a runs the new
  `skills/dev-gate/scripts/push_precheck.py verify` on the saved dry-run
  output and the step-6 ID list: the source checks of step 7, exit 0 (the
  checks passed) or 2 (`STOP <reason>`, the push stops). Exit 0 replaces no
  scan: steps 6 to 8 always run, and the reviewer still scans everything
  the push sends. The commit-scan view adds
  `--ignore-submodules=none --submodule=short`, and the `log -p` commands
  of push step 8 and the merge-readiness range scan add
  `--ignore-submodules=none`, so that a gitlink change stays visible; the
  commit-scan hash command of `dev-gate` and `review-report.md` adds
  `--ignore-submodules=none --submodule=short` too (S4-002).
  `deltas.md` adds the no-regression definition for changes to project
  tightenings (card I68-C7a). R-EXH-3 binds reusable content evidence to
  the tree and the diff: when a new head differs from a reviewed head only
  in identities or messages (the same base, the same number of commits and
  equal trees one by one), its content evidence may be reused; the new
  review still binds the exact base, head and merge-base and gives its own
  verdict (E2). Temporary-repository tests in `tests/test_push_precheck.py`.
  Not enabled: the push path without a reviewer scan (E1 A), with its
  commit-time scan records and report binding; review round 3 found that
  the binding let a published scan report confirm a guessed identity
  (R3-001).
- Model routing (REQ-009, D-022, Issue #73; user answers
  「C3 選 a，C4/C5 同意」, 「I69-M1 a」, 「I73-R1-C1 選 c，I73-R1-C2 選 a」 and
  「I73-R2-C1 選 a，接受 S2-001；I73-R2-C2 選 a」 and 「I73-R3-C1 選 a」; DL-034,
  DL-038). C4: at the `light` tier, routine review uses
  `sonnet`/`medium` unless an escalation trigger that `dev-review` lists
  applies (the R-DEL-2 floor; packaging, installation, CI or dependencies;
  more than one module; a disputed finding; a part the reviewer could not
  check); a trigger found after the review re-runs it at `opus`/`high` and
  keeps the first report; the brief of a `sonnet`/`medium` review lists
  triggers 1 to 3 and the reviewer reports whether any holds, and a reported
  trigger, or a report without an answer for each, re-runs the review at
  `opus`/`high`; once a trigger applies to a
  node, every later review round of that node uses `opus`/`high`. C5: the
  `dev-deliver` Dispatch step runs a node in this session by default and
  lists when to delegate; before this session runs any node under the floor
  (explore, implement or docs), and again before it fixes or writes any part
  of such a node itself, it checks its own model and effort against the
  floor and never implements first; `verify`, `gate` and `human_gate` nodes
  are outside the check, with the reason. C3 (an R-REV-9 text scan at `sonnet`/`high`
  with a deterministic secret scan, as an exception to the R-DEL-2 floor)
  is deferred to FU-034 by the user: the floor has no exception, and text
  scans before posting stay `opus`/`xhigh`. Agent file defaults do not
  change (Issue #77 later changed `dev-implementer`; see the Issue #77
  entry).
- Model and effort of started sessions and subagents; tier re-assessment
  at Discover (REQ-009, REQ-003, D-023, Issue #75; user answer
  「D1 a，D2 a，D3 a，D4 b（全域那一行由你加），D5 a，D6 b」 and, for review
  round 2, 「那依你的建議選a」; DL-034, DL-039). R-DEL-2: the
  main agent does not change its own model or effort; when it starts a
  session or a subagent, it chooses and sets that model and effort by
  R-DEL-2 and the `dev-deliver` table where the host lets it, never below
  the floor, and tells the user each requested value with the reason and
  later the recorded value or `unknown`; only the user loosens a floor; for
  these choices, a relayed user answer counts when it quotes the user's
  words (current practice; R-AUTH-1 unchanged), and a relayed loosening of
  a floor, or a relayed decision that sets a model or effort below its
  value in the `dev-deliver` or `dev-review` table, counts only after the
  user confirms it in the session that acts on it. (Issue #78 later
  replaced this sentence with one rule; see the Issue #78 entry.) The
  `dev-deliver` Output and the `dev-continue` new-session offer give these values. R-RIG-1: `strict`
  adds a change to a security rule and packaging, every change to the rule
  text of a skill pack in a public repository is public-contract work, and
  `strict` asks for an early deep and security review of the design before
  implementation and an early deep code review as soon as code exists
  (R-REV-6). R-RIG-2: a tier written before Discover, for example in
  an Issue or a brief, is a proposal that Discover re-assesses; only the
  user's decision lowers it, and a relayed decision to lower it counts only
  after the user confirms it in this session. The R-DEL-2 floor list does
  not change (FU-036 evaluates it).

- Rule slimming (Issue #104, closes Issue #102; D-031, DL-048, DL-049):
  - `dev-core` shrinks from 15,754 to about 11,000 words: the read-back manual
    moved to `references/readback-gate.md`, and the push steps and the "Not
    covered" list of R-REV-9 moved to `references/push-scan.md`.
  - R-VER-2 goes back to the Core level: the main agent re-evaluates and reports,
    and stops for the user only on a `MUST-FIX`, a requirement change or a
    loosening.
  - Read-back stays only for the Merge Review, the security review of the head
    and the merge readiness scan. The floor check of the main session stays.
  - Issue and PR text gets a deterministic check and a scan for private data only.
  - R-REV-4 judges the threat model, then the requirement, and only then fixes.
    An accepted residual risk is not raised again in the same work. A platform
    signature on a merge or squash commit is recorded only.

- Reviewer write channel (Issue #106 PR-1; D-032, DL-004;
  `jeffery777/engineering-workflow-core#23`; the user's answers to cards
  I106-C4 and I106-C5: 「C4 a，C5 b」):
  - R-REV-1 applies Core v0.5.0 `review-required-read-only` by tag: a
    required reviewer counts only without an effective write channel, or
    when `reviewer_acceptance.py check` prints `PASS`. The pack reviewers
    keep Bash, so they count only under the user's acceptance record.
  - The record is on the user's own machine, one file per clone; only the
    user makes it, with `reviewer_acceptance.py accept` in a terminal. No
    account or repository is bound or checked, and no network is needed.
  - `skills/dev-core/references/reviewer-acceptance.md` holds the accepted
    text, the record, the check and the setup-change rule; a test ties it,
    CB-4, CB-5, the `dev-retro` read-back and the reviewer tool lines to a
    version.
  - CB-4 runs the `dev-retro` read-back commands with an exit-status check
    before and after each review and scan; a failed or missing command is
    `NOT_RUN`, and a detected change voids the review and keeps its record.
  - CB-5 keeps the technical-isolation sentence; the record is never
    technical read-only.
  - README: why the reviewers keep Bash, how to make the record, and the
    optional session sandbox that the official page documents.

- Publication data checks (Issue #106 PR-3; DL-050; Core v0.5.0
  `review-publication-data`, `jeffery777/engineering-workflow-core#22`;
  the user's own messages in the Issue #106 session: 「C7 a」,
  「C8 d，C9 a」, 「C10 a」, 「C11 a」):
  - The text scan also covers Release titles, notes, tag names and
    targets, and attached files; a file that cannot be read as a whole text
    makes the scan `NOT_RUN`. A post names its repository and sends the
    scanned file itself.
  - The commit scan input says whether Git will sign; a signature that Git
    will make goes to the user.
  - Push step 2 keeps its test: the push URL equals the fetch URL after
    rewrites, for any host and URL form (card I106-C8 (d)); a difference
    still stops the push (card I106-C11 (a)).
  - The scans also read the labels, milestone and assignees that a post
    sets and the ref names that a push sends (card I106-C9 (a)).
  - The look-for list adds certificates, hosts and addresses, accounts and
    unneeded execution logs; an approved public identity and license
    notices are not removed for a literal match alone; the deterministic text
    check matches any `-----BEGIN ` block.
  - Each scan counts only by R-DEL-2 and R-REV-1, also when push step 5
    counts it as passed (SEC105B-01).
  - The reviewer acceptance record key drops the device number, which can
    change at a reboot; the acceptance version is 3, so each user runs
    `accept` again (card I106-C10 (a)).
- First tagged release (REQ-001, REQ-018, REQ-020, REQ-026, REQ-030,
  Issue #114; cards C1 to
  C6 of `.dev/issue-114/cards-1.md`). FU-001 is done for a Cowork desktop
  session (Issue #3); the items that it did not cover move to FU-069. The
  README states the tested Cowork state, the corrected Cowork install path
  (Customize > Plugins > Add > Add marketplace) and what an install follows.
  Both manifests drop `version` (REQ-030, card C1 (c)), so Claude Code uses
  the commit SHA as the version and an update gets the latest `main`
  (Cowork: not verified, FU-069); `consumer.version` in the Core lock file
  says the same. `scripts/check_pack.py` now fails when a manifest has
  `version` (card C7 of `.dev/issue-114/cards-2.md`). FU-027 is done:
  the `dev-retro` "released" definition stays (card C2 (a)), and a Deferred
  finding is not a residual risk that the user accepted in a card (card
  C3 (a)). FU-036 is done: the R-DEL-2 floor list does not change (card
  C4 (a)). REQ-018 and REQ-020 follow the rename of `[Unreleased]`; REQ-026
  records the FU-027 outcome and the Cowork note.

### Fixed

- Skill paths (REQ-026, FU-025, Issue #64). In the first use of
  `dev-retro`, the capture read `dev-core` with a path relative to the
  working directory. The new binding CB-6 (DL-036) says that each file that
  a dev-* skill names with a `${CLAUDE_SKILL_DIR}` path is read, run or
  copied only with that absolute path, never relative to the working
  directory, and that a path that does not resolve stops the skill. A file
  with the same name in the working directory is that repository's data,
  never pack rules (R-AUTH-1); a file of the current repository that is a
  review target, an input, a record or a write target keeps its repository
  path. Each dev-* skill cites CB-6. The pack files that review round 1
  found without the prefix, and the remaining `graph.py` commands, now have
  it; CB-6 covers other names without the prefix for pack references,
  template sources and scripts (open questions: FU-029). `dev-retro`
  capture steps 3 and 4 and review step 3 separate the pack rules from the
  files of the current repository. CB-6 states its limit when the plugin checkout is inside the
  repository under review, not at the merged `main`, or has uncommitted
  changes (FU-028). The README Cowork paragraph now says that a skill stops
  when a path does not resolve (FU-001).
- `dev-core` and Core (REQ-023, FU-010, Issue #18). A rule-by-rule audit
  against Core v0.1.1 (`.dev/issue-18-core-audit/audit.md`) found rules
  that leave out Core obligations or state them more loosely; three review
  rounds each found new ones. The `dev-core` header now says that where a
  rule is shorter or looser than its cited Core section, that Core section
  governs, and that a stricter rule (for example DL tightenings, CB-1 to
  CB-5, user decisions) still applies (DL-017). R-WRT-1 now follows Core `wf-writing`
  items 1 to 6 and the spot-check, including the machine literals flags,
  APIs, logs and kept quotations, the required technical detail and
  technical precision. The other gaps are input for the on-demand loading
  design (FU-005). Core-feedback candidates in CF-009. Follow-ups FU-013
  (reviewer test caches; implementer deletions) and FU-014 (the `--prune`
  of the push fetch).
- Agent write and delete rules (REQ-024, FU-013, Issue #20). The reviewer
  agents run the Python tests that the brief names with
  `PYTHONDONTWRITEBYTECODE=1` and pytest `-p no:cacheprovider`, so tests
  create no files in the repository (card 3d), and write no file anywhere,
  including the session scratchpad (card 9b); a temporary file that a named
  test creates and removes itself in the system temporary directory is not a
  reviewer write (card 11b). The implementer never deletes an untracked or
  ignored file, even inside its owned paths; it reports the file and the main agent asks the
  user (card 6a, R-AUTH-3). FU-004 gains an official-tools-only arm.

- `scripts/check_pack.py` reads `>+` and `|+` block scalars in REQ `sources`
  (PR-C2), with regression tests for the agent model and effort checks and
  the REQ status check.
- The read-only agent check of `scripts/check_pack.py` (CB-5, DL-009;
  Issue #69, MR67V-001). It split `tools` on commas only, while Claude Code
  2.1.310 (inferred from its binary, confirmed by a probe) also splits on
  spaces outside parentheses and reads `*` as all tools, so
  `tools: Read, Grep, Glob, Bash Edit` or a list with `*` passed. Now the raw
  `tools` and `disallowedTools` lines of `dev-explorer`, `dev-reviewer` and
  `dev-security-reviewer` must equal pinned strings (`dev-explorer`: no
  `disallowedTools` line), whatever split rule Claude Code uses. Each of the
  three files must exist with its exact name, also on a case-insensitive
  file system. A read-only agent file larger than 65,536 bytes (this
  repository's limit) fails. Another agent file whose name equals a
  read-only agent name after normalization (case, `_`, dashes, spaces,
  NFKC) fails. Reason for the last two (inferred from the Claude Code
  2.1.310 code, not run): Claude Code skips an agent file over 1,048,576
  bytes, and when no agent has the exact name, it can pick the one agent
  whose name matches after normalization.
  A change of these values needs a change of `check_pack.py` with review.
  Negative tests cover a space-separated write tool, `*`, a specifier, an
  added tool, a removed or changed `disallowedTools`, a missing or renamed
  file, an oversized file and a name collision. The cases of FU-033 also
  get negative tests. The agent files do not change.
- Issue #73 follow-up records (Issue #75 items 1 to 3; user decision
  「I73-M1 選 a，接受偏差 2～5，同意合併 PR #74」). MR73D-001: the
  `dev-deliver` table row is now `commit / push scan, and the merge
  readiness scan (R-REV-9)`, and DL-034 and D-022 trace the scans to
  REQ-011 and their `xhigh` value to REQ-009 card C5b. MR73D-002: the
  `dev-deliver` description says "run or dispatch each node". MR73D-003
  and MR73D-004: the Issue #73 plan and graph record the rigor as
  `strict`, and review round 4 records the recorded value `unknown`.
- Task graph node keys (REQ-002, Issue #115). `graph-schema.md` said that
  `requirements` and `owns` are required on write nodes and had no rows for
  `dod` and `verify`, but `graph.py validate` reports `SCHEMA` when any node,
  a review node included, has no `requirements`, `depends_on`, `owns`, `dod`
  or `verify` list (found in the FU-001 Cowork run, Issue #3). The schema
  text now says that every node has these five list keys, with `[]` where a
  node has nothing for a key, and which of them must not be empty on write
  nodes. `graph.py` does not change. A new test covers a review node with
  five empty lists and each missing key. The `graph.py ready` traceback on a
  node without `status` or `id` is FU-068.

### Security

- The push scan and the merge-readiness scan stop at commit and tag
  signatures (REQ-011, FU-017, Issue #54). A signature can carry a name or
  email that the headers do not show (the certificate of an x509
  signature, the signer's user ID of an OpenPGP signature). In R-REV-9
  and `dev-security-reviewer`: when the scan view has a `gpgsig `,
  `gpgsig-sha256 ` or `mergetag ` commit header, or a scanned tag has a
  line that starts with `gpgsig` or `-----END ` or contains `-----BEGIN `
  (a tag message without a trailing newline puts the signature block
  inside the last message line; card FU017-R2-C2a), the reviewer reports a
  blocking finding with the disposition Needs Human Decision. It lists
  each such commit or tag and the kind of signature, and it does not
  decode the signature (card FU017-C1b). The checks use `awk`, because
  `grep` can treat a view with a NUL byte as binary. The main agent stops
  the push (also in `dev-implement`), and the user decides whether the
  identity of the signing key may be published. When the user allows it,
  the main agent records the signature finding as `Rejected`, with the
  user's answer as the source and the reason; the answer covers only that
  push, or at merge readiness that range. When the scan has no other
  open finding, the scan counts as passed (card FU017-R2-C3a). The
  R-REV-9 "Not covered" list names the decoded content of signatures and
  signatures that the platform adds at merge or squash, and an `encoding`
  header that names an encoding that is not ASCII-compatible (UTF-16,
  EBCDIC), for which the view can show no readable identity or signature
  header (card FU017-R1-C1a).
- The push stops, within the coverage that R-REV-9 states, at a force or
  delete that configuration causes, and the
  error output of the URL check, `ls-remote`, the dry-run and the push stays
  out of records (REQ-011, FU-019, Issue #52). In R-REV-9 and
  `dev-implement`: before the dry-run, the main agent stops and asks the
  user when the configuration of the remote sets a push mirror or a
  `remote.<name>.push` refspec that starts with `+` or is `:<dst>`
  (card RB-C2b: a remote ref that changes after the dry-run could otherwise
  still be force-updated or deleted); it also stops when the dry-run lists
  a `+` (forced update) or `-` (delete) ref line. Both stops work within
  the coverage that R-REV-9 states: the configuration check does not cover
  the `GIT_CONFIG` environment variable, legacy `$GIT_DIR/remotes/` and
  `$GIT_DIR/branches/` files, or Git before 2.18 (card RB-C3a). The URL
  check sends the error output of `git remote get-url` to `/dev/null` (a
  `transfer.credentialsInUrl` warning can show the user name and host) and
  counts the fetch URL lines too (`$(…)` drops trailing newlines). The error
  output of `ls-remote`, the dry-run and the push goes into no brief, record
  or post. The REQ-011 threat model says that this pack does not implement
  inbound controls apart from R-AUTH-1. The reviewer agent file does not
  repeat the new checks; this is an author decision that follows card
  PR2-C2a (the push form). FU-017 (commit and tag signatures) moves to a
  separate Issue and PR after this one (card RB-C1b).
- The push scan checks the push destination and its own input, and states
  what it does not cover (REQ-011, FU-015 PR-2, Issue #48). In R-REV-9,
  `dev-implement` and `dev-security-reviewer`: before `ls-remote`, the main
  agent checks that the fetch and push URLs of `<remote>` are one and the
  same (it prints only PASS or STOP). The real push has one closed form
  that names `<remote>`, so `remote.pushDefault` and
  `branch.<name>.pushRemote` choose no other remote, and allows no other
  option (no `-q`, no later `--recurse-submodules=<value>`, nothing between
  `git` and `push`); the main agent checks the form, and no independent
  check repeats it. The reviewer blocks an empty dry-run list, an ID or a
  source with unexpected characters before it goes into a command, a
  source outside `refs/heads/` and `refs/tags/` that is not a full object
  ID, and an updated ref whose old value is not a listed ID. The
  merge-readiness range scan has a command with the push scan view.
  R-REV-9 lists what the scans do not cover; REQ-011 and DL-010 claim
  only that coverage. REQ-011 gets a threat model: R-REV-9 addresses
  accidental leaks under the developer's own legitimate configuration,
  within the coverage it states; deliberately malicious configuration and
  hooks that someone else planted (`git clone`, `fetch` and `pull` do not
  transfer `.git/config` or `.git/hooks`) are inbound controls (review of
  install steps after a clone or sync, R-AUTH-1), not a scan.
- Push and commit scans no longer change with the listed configuration
  (REQ-011, FU-015 PR-1, Issue #46). In R-REV-9 and
  `dev-security-reviewer`, the scan and read-back commands run as
  `git --no-replace-objects`; the `git diff` and `git log` scan commands add
  `--no-relative` and `-c core.quotePath=false`; the push scan uses `git log --format=raw
  --no-mailmap --no-show-signature --encoding=UTF-8 --root`. The read-back
  after a commit uses `git cat-file commit HEAD` (also in `dev-implement`),
  and the `dev-gate` commit binding hashes the same view. So `.mailmap`,
  replace refs, `log.showRoot`, `diff.relative`, `core.quotePath`,
  `log.showSignature` and `i18n.logOutputEncoding` no longer hide what is
  sent, and the scan no longer runs `gpg.program`. The real push and its
  dry-run include `--no-recurse-submodules` (a later `--recurse-submodules=`
  value is left for FU-015 PR-2). The main agent checks the remote
  names, that the dry-run exits 0 and lists at least one ref line, and the
  dry-run names before they go into a command; the reviewer scans the source
  side of each ref line and blocks a ref that is not a commit or a tag of a
  commit. Other configuration and objects are left for FU-015 PR-2. New
  follow-up FU-017: commit and tag signatures.
- Push scan without prune (REQ-011, FU-014, Issue #24). Before a push,
  R-REV-9, `dev-implement` step 4 and the `dev-gate` push binding get the
  remote state from `git ls-remote --heads --tags <remote>` and run no
  `git fetch`. The old `git fetch --prune` could delete local tags or
  branches (with `fetch.pruneTags` or a non-default refspec). New follow-up
  FU-015: a push URL that differs from the fetch URL, `.mailmap` and replace
  refs in the scan commands, nested or blob tags, quoting of ref names, and
  heads or tags that the remote hides from pushes.
- `graph.py transition --evidence-file` records only the project-relative
  path and the SHA-256 of a regular file inside the project, never its
  content (PR #5, FU-003).
