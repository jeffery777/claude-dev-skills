# Issue #137 plan: a deterministic check that stops a push of PR-head review records

Written per ASD-STE100 principles; full conformance not verified.

Revision 6 (after design review round 4: `reviews/design-round-4.md`, deep
PASS and security PASS, no MUST-FIX; the R-VER-2 series ends). The
dispositions in that file amend M2 to M5 below and govern where they differ
(quoted `---`/`+++` lines; result accepted only as exit 0 with the summary
line or exit 3 with the one `NOT_RUN` line, never through a pipeline; every
step 4b stop goes to the user, who fixes the cause or names the exact
command; "does not apply" wording for no profile; a config without
`platform_profile` is no profile, a top level that is not an object is a
STOP; the `graph-schema.md` sentence; the fixed env key list of the fake
gh). The `fetch-first` code and "fixes the environment" in the revision-4
paragraph below are superseded by card I137-C4 (a).

Revision 5 (after design review round 3: `reviews/design-round-3.md`,
deep and security BLOCKED by the same MUST-FIX, triage and the third R-VER-2
re-evaluation in `reviews/design-round-3-triage.md`; new cards I137-C4 and
I137-C5 in `cards-1.md`). Answers: the maintainer's words 「C4 a、C5 a」
(2026-12-12, typed in the orchestrator session and relayed word for word by
it): C4 (a), the agent runs no `git fetch`; C5 (a), the maintainer accepts
that step 4b sends the branch and repository names to the GitHub API before
the scan of step 8. Neither changes a floor, model, effort or rigor; C4 (a)
keeps REQ-011, so the relayed answers count here.

Revision 4 (after the answers to cards I137-C1 to C3; design review round
2: `reviews/design-round-2-deep.md` BLOCKED,
`reviews/design-round-2-security.md` PASS, triage and R-VER-2
re-evaluation `reviews/design-round-2-triage.md`; round 1:
`reviews/design-round-1-*.md`). Cards: `cards-1.md`.

Answers: the maintainer's words 「C1 a、C2 a、C3 a」 (2026-12-12, typed in
the orchestrator session and relayed word for word by it). Each answer is
the stricter or the recommended option and changes no floor, model, effort
or rigor, so the relayed answer counts here. C3 (a) is not the
recommendation (b): a step 4b stop that is no hit (gh failure, `fetch-first`,
`pr-head-differs`, parse or input STOP) is `NOT_RUN`, and no answer lets
that push through; the main agent fixes the environment and starts again.
Revision 4 therefore drops the DR2-S-01 path (local rules after a gh
failure, hit precedence): the script stops at the first failure.

## Objective and scope

- Objective: GitHub Issue #137 (`gh issue view 137`, body read 2026-12-12,
  no comments).
- Base: `df18622aa38bcbca7d65bb578039eff89bfb3bc4` (`origin/main` after
  `git fetch`, 2026-12-12). Branch: `claude/137-pr-head-record-check-4966fc`,
  the worktree branch that the orchestrator session created for this work.
- Rigor: `strict`. Reason: it changes published rule text and a gate step in
  `skills/` (R-RIG-1); the Issue body, section Process, gives the same tier.
- Requirements: REQ-012 (record storage without a new head, R-EXH-3,
  DL-013), REQ-011 (the push procedure of R-REV-9, where the check runs),
  REQ-007 (Core authority), REQ-006 (native first: deterministic code for a
  rule that agents broke twice).
- Threat model (Issue body): an agent error is in scope; deliberate tampering
  (a forged commit ID, a renamed records folder to get past the check, a
  changed copy of the script) is out of scope.
- Out of scope (Issue body): records written before the PR exists; posting
  records as PR comments; Issue #134 (review form); Issue #142 (rule IDs in
  reviewer input files).

## Model and effort of this session

- Turn 1 (2026-12-12): the host session tool (`get_session self`) shows
  `claude-opus-5-5` with effort `high` (fact). `opus` is tier 3 in
  `skills/dev-core/model-config.json` at the base, so the work floor (tier 3
  and `high`) passes. This session is the writer (implement row: role
  `implement`, `opus`, `high`). The check runs again before each write.

## Facts (problem)

- R-EXH-3 (`skills/dev-core/SKILL.md:157`), the R-REV-9 bullet
  (`SKILL.md:148`), CB-1 state files (`SKILL.md:225`) and DL-013
  (`deltas.md:36`): once a PR exists, the records of a review, scan or gate
  of its head never go into a commit on the PR branch.
- `dev-review` step 5 (`skills/dev-review/SKILL.md:130`): review reports are
  saved to `.dev/<objective-id>/reviews/<round>.md` for standard and strict
  work. This is the existing place convention.
- PR #133, commit `a9ccb036`: added `.dev/issue-132/reviews/*.md` (design and
  implementation review reports, scans) after the PR existed (MR133B-01).
- PR #136, commit `144502ff`: added lines to `.dev/issue-135/plan.md` and a
  new `.dev/issue-135/cards-4.md` that summarize the reviews of PR head
  `9c5a41b00f01eaaa8af30c9252e39ab5aebdf660` (verdicts, read-back results,
  severity counts). Several of these lines name that head by its ID, some
  do not (`cards-4.md` lines 5-6) (fact: `git show 144502ff`). `9c5a41b` is
  the parent of `144502ff` (`git log -1 --format=%P 144502ff`) and one of
  the four commits of PR #136 (`gh pr list --head 135-wait-line-resume
  --state all --json commits`, run 2026-12-12).
- An exact-head review binds the reviewed head by its commit ID (R-EXH-1,
  R-EXH-3); a record of a review of a PR head therefore names that head.
- The push procedure (`skills/dev-core/references/push-scan.md`, R-REV-9
  push steps 1 to 9; `skills/dev-implement/SKILL.md` step 4) already has a
  deterministic pre-check: step 4a,
  `skills/dev-gate/scripts/push_precheck.py verify` (stdlib, exit 0 or 2,
  every Git error a STOP).
- `gh pr list --repo github.com/<owner/name> --head=<branch> --state all
  --json number,headRefName,headRefOid,baseRefName,baseRefOid,isCrossRepository,headRepositoryOwner`
  returned PR #136 (merged) with these keys, exit 0 (gh 2.88.1, tried
  2026-12-12); `--head` matches the branch name only (`gh pr list --help`).
  No open PR was tried.
- `platform_profile.repository` in `.dev/config.json` names the GitHub
  repository of a project that has a profile (REQ-021); this repository has
  one.

## Design

Revision 2 changes after design review round 1 are marked with the finding
IDs of `reviews/design-round-1-triage.md`; revision 3 changes after round 2
are in `reviews/design-round-2-triage.md`.

### M1 Where the check runs: a new step 4b of the push procedure

- The check runs in the push procedure, after step 4a and before the scan
  (steps 6 to 8), in the worktree of the dry-run. It reads the saved dry-run
  output and the step-6 remote ID list, as step 4a does.
- Why there: both violations were pushes by sessions that ran this
  procedure; a stop before the push makes no new head.
- Not a Git hook: the pack does not install hooks in a project, and the
  dry-run runs with `--no-verify`.
- A Claude Code plugin hook (for example a hook before each Bash call) would
  also see pushes made outside the procedure (inference, not tested). It is
  not part of this change (DR-D-09): it needs the user's approval of a hook,
  parsing of free shell command lines, and the pack has no hooks yet. It is
  a follow-up candidate.
- Not CI (DR-D-10): CI runs after the push, so the new head already exists;
  and CI guards only this repository, not projects that install the pack.

### M2 The script: `push_precheck.py pr-records`

Revision 3 removed the merge-commit parse, the profile comparison and the
autonomous removal (`reviews/design-round-2-triage.md`). Revision 5 removes
`git fetch` from what the main agent does (card I137-C4) and moves the
object checks after the PR lookup (`reviews/design-round-3-triage.md`).

A new subcommand of the existing script, so that it reuses the checked parse
of the dry-run lines and the Git helper (`python3 -I` puts no script folder
on `sys.path`, so a second script could not import them). It writes no
file. Every output line starts with `R-REV-9 step 4b:`.

```
python3 -I .../dev-gate/scripts/push_precheck.py pr-records \
  --dry-run <saved dry-run output> --remote-ids <step-6 ID list>
```

1. Ref lines: the same parse and checks as `verify` (any failure: STOP).
   Each line except `=` whose destination starts with `refs/heads/` gives a
   branch (the rest of the destination); an empty branch or one that starts
   with `-` is a STOP. Other lines (tags, other refs) are skipped; with no
   branch line the result is exit 0 with `0 branch lines`.
2. Old value: the abbreviated old value of a line is expanded to exactly
   one full ID of the step-6 list; none or more than one: STOP.
3. Profiles: for the new commit and, for a line with an old value, the old
   commit: `git ls-tree --full-tree -z <commit> -- .dev/config.json`; exit 0
   with no output is "no profile"; exactly one entry of type `blob` is read
   with `git cat-file blob <blob ID>`; anything else (nonzero exit, another
   type, more entries) is a STOP (DR3-D-04, DR3-S-04). A file that is not
   JSON, has a duplicate key, or has a `platform_profile` that is not an
   object with `provider` `github` and a `repository` that matches the
   `REPO_RE` of `platform_profile.py` and does not start with `-` is a STOP.
   The repositories of a line are the distinct repositories of its two
   commits. A line where neither commit has a profile is unchecked.
4. Open PRs: for each repository of a line:
   `gh pr list --repo=github.com/<owner>/<name> --head=<branch> --state=open
   --json=number,headRefName,headRefOid,baseRefOid,isCrossRepository
   --limit=100`, with empty stdin, stdout and stderr captured and never
   printed, a time limit (a module value, 60 seconds), and an environment
   without `GH_HOST`, `GH_REPO`, `GH_DEBUG`, `DEBUG`, `GH_FORCE_TTY`,
   `CLICOLOR_FORCE`, plus `GH_PROMPT_DISABLED=1`, `GH_NO_UPDATE_NOTIFIER=1`,
   `NO_COLOR=1`. STOP codes: `gh-missing`, `gh-exit`, `gh-timeout`,
   `gh-output` (not a JSON list of objects with these keys and types, or an
   ID that does not match the object-format ID pattern), `gh-limit` (100 or
   more entries). Counted PRs: `isCrossRepository` false and `headRefName`
   equal to the branch; the union over the repositories of the line.
   Cross-repository entries are counted for the summary only. A line with
   no counted PR passes and is not read (DR3-D-05).
5. A line with counted PRs: `git rev-parse --is-shallow-repository` must
   print `false` (else STOP `shallow`); when the line has an old value, it
   must be the `headRefOid` of a counted PR (else STOP `pr-head-differs`, a
   GitHub delay right after a push: run again later); `headRefOid` and
   `baseRefOid` of each counted PR must be local commits (else STOP
   `objects-missing`). These checks run only here (DR3-D-02). The PR set is
   `git rev-list --end-of-options <headRefOid> ^<baseRefOid>` for each
   counted PR plus `headRefOid`.
6. The commits read for such a line: `git rev-list --no-merges` of
   `<source>` minus the local IDs of the step-6 list and minus the
   `baseRefOid` of each counted PR (DR2-D-02: when the local main that was
   merged is older than `baseRefOid`, `^<baseRefOid>` excludes its
   commits). The set for rule H: the PR set plus every commit of `<source>`
   minus the local step-6 IDs, merge commits included. An empty list of
   commits to read: no `git log` call (DR3-D-03).
7. Diff command: `git --no-replace-objects -c core.quotePath=true log
   --no-walk=unsorted --stdin --format=%x00commit %H --root --no-color
   --no-relative --src-prefix=a/ --dst-prefix=b/ --no-show-signature
   --no-ext-diff --no-textconv --text --no-renames -p -U0
   --inter-hunk-context=0 --ignore-submodules=none --submodule=short`
   (`--root`: DR3-S-03), the commit IDs of step 6 on stdin, an environment
   without `GIT_DIFF_OPTS` and `GIT_EXTERNAL_DIFF`.
8. Parser (bytes), in two states. Outside a hunk: `\0commit <id>` at the
   start of a line starts a commit; a blank line, `diff --git …`, `index …`,
   `old mode`, `new mode`, `deleted file mode`, `new file mode` (status
   `A`), `--- a/…`, `--- /dev/null`, `+++ /dev/null` (no added lines) and
   `+++ b/<path>` (the path; a trailing TAB removed; a quoted path decoded by
   the C-quote rules of Git, or STOP) are known; a hunk header
   `@@ -a[,b] +c[,d] @@[ text]` (an omitted count is 1) enters the hunk
   state. In a hunk: exactly `b + d` body lines (`+` or `-`), each possibly
   followed by `\ No newline at end of file`, then back outside. Any other
   line is a STOP. Line numbers start at `c` (DR3-D-03).
9. Rules on each added line (`+` in a body):
   - **Rule P:** the file has status `A` in that commit and its path
     matches `^\.dev/[^/]+/reviews/`.
   - **Rule H:** the line holds a hexadecimal word of 7 to 64 characters
     (`(?<![0-9A-Za-z])[0-9a-fA-F]{7,64}(?![0-9A-Za-z])`), which in lowercase
     is the start of an ID in the rule-H set.
10. Output and exit: any failure in steps 1 to 8 ends the run at once with
   `STOP <code>` (a fixed code), exit 2 (card I137-C3 (a)). Then, any hit:
   one line per hit `pr-record <P|H> commit=<12 hex> file=<path>
   line=<n>` (rule H adds `names=<12 hex>`; the path with `\`, control
   bytes and non-ASCII bytes escaped as `\xNN`), then one fixed line: "stop
   and ask the user; a move that the user directs moves the whole record
   (verdicts, read-back results, counts), not only the ID" (DR3-D-06), exit
   2. Else, any unchecked branch line: exactly one line `NOT_RUN no-profile
   <n> unchecked`, exit 3. Else exit 0 with one summary line (branch lines,
   lines with an open PR, skipped cross-repository PRs, commits read).
   Never the text of a line, never gh output; `-h` is no exit 0; an
   unexpected error prints `STOP error`, no traceback. Every Git and gh call
   is a subprocess without a shell; a failure is a STOP, never an empty
   result.

### M3 Rule text

- `push-scan.md` new step 4b, exact text (no R-EXH-3, R-VER-2 or R-EXH-4 by
  ID; the push-scan reviewer also follows this file):

  > 4b. When a pushed branch has an open pull request, no record of a
  > review, scan or gate of a head of that pull request goes into a commit
  > on it (DL-013, DL-056). The main agent runs `python3 -I
  > ${CLAUDE_SKILL_DIR}/../dev-core/../dev-gate/scripts/push_precheck.py
  > pr-records --dry-run <saved dry-run output> --remote-ids <file with the
  > step-6 ID list>` in the worktree of the dry-run. The script reads the
  > GitHub profile of `.dev/config.json` in the pushed and the old commit,
  > asks GitHub with `gh` for the open pull requests of each pushed branch,
  > and, for each branch that has one, reads every commit that the push
  > sends, except merge commits. It stops on an added line of a new file
  > under `.dev/<objective-id>/reviews/`, and on an added line that names
  > the start (7 or more hexadecimal characters) of a commit of that pull
  > request or of this push; each `pr-record` line names the commit, the
  > file and the line. Exit 0 means only that it found no such line: it is
  > no evidence that the push holds no record, and it replaces no scan.
  > Exit 3 (`NOT_RUN no-profile`): a pushed branch has no GitHub profile;
  > the main agent records `NOT_RUN no-profile (card I137-C1 (a))`, which
  > is never a pass and does not block the push gate, and continues at
  > step 6. Exit 2 or any other result: stop (step 5).

- `push-scan.md` step 5: its first sentence names step 4b; added text: "A
  stop of step 4b with `pr-record` lines: the main agent asks the user and
  never rewrites history by itself. When the user's answer directs a
  rewrite, it follows R-AUTH-3: only commits that the main agent made and
  that the remote does not have, with the tip ID before the rewrite
  recorded as the restore point; the record is kept as an uncommitted file
  or in a PR comment that the user has authorized, after the R-REV-9 text
  scan, and never deleted; the new commits need a new commit scan, and the
  main agent starts again at step 1. No answer lets a push pass while step
  4b gives exit 2, also for a `pr-record` line that the user judges to be
  no record (cards I137-C2 (a), I137-C3 (a)). Any other stop of step 4b
  leaves step 4b `NOT_RUN`; the main agent tells the user the code, does
  not run `git fetch` itself, and starts again at step 1 after the cause
  is fixed (card I137-C4)."
- `push-scan.md`, after the "Not covered" paragraph, a separate paragraph
  "Step 4b does not find: …" with the misses of M4, and the note that step
  4b sends the branch and repository names to the GitHub API before the
  scan of step 8 (card I137-C5); no claim of user acceptance except the
  items whose card it names.
- `dev-implement` step 4: "Run R-REV-9 push step 4b (R-EXH-3): exit 0 or 3
  continues at the scan; any other result stops the push."
- `dev-gate` push gate (`SKILL.md:83-85` area): one added sentence: the
  `NOT_RUN no-profile` of R-REV-9 push step 4b is no blocker and no pass
  (card I137-C1 (a)) (DR3-S-06).
- R-EXH-3 (`dev-core/SKILL.md`), one added sentence: "R-REV-9 push step 4b
  stops a push that adds such records in two forms (an added line of a new
  file under `.dev/<objective-id>/reviews/`, or an added line that names a
  commit of the open PR or of the push); it does not find every record, and
  its exit 0 is no evidence that this rule was kept (DL-056)." Additive
  only.
- `push_precheck.py` docstring and REQ-011:316: the sentence "output
  carries only counts and reason codes" is limited to `verify`; `pr-records`
  output is described separately (DR3-D-09).
- `dev-review` step 5 does not change (CB-1 already lists `reviews/`).
- Records: DL-056 (tighten, R-EXH-3, R-REV-9), D-037 (zh and en) in
  `docs/design-proposal.md`, REQ-012 acceptance item, REQ-011 source entry
  and acceptance item for step 4b, `docs/requirements/log.md` rows,
  `CHANGELOG.md` `[Unreleased]`, `.dev/followups.md` (plugin hook
  candidate; owned by node U).

### M4 False positives and misses

- Caught: MR133B-01 (rule P on the four new files of `a9ccb036`; rule H on
  `433b09d`), MR136-01 (rule H on the plan and card lines that name head
  `9c5a41b`; also `9c5a41b` itself, which names head `93b6e35`). Both are
  test fixtures in temporary repositories.
- Misses (the agent's own judgment of the rule still applies): a record
  outside a new `reviews/` file that names no commit of the PR or the push
  (for example `144502ff` `cards-4.md` lines 5-6); a record that names only
  a tree ID; a record in a commit message; lines added by a merge commit
  itself; a head named by fewer than 7 characters or after a letter (the
  `-g<hex>` of `git describe`); a commit that reached the remote by another
  ref first (a fast-forward or a clean merge to it); a head removed by a
  force push; a PR opened or reopened between step 4b and the push;
  `reviews/` deeper than `.dev/<id>/`, other case, or gate files outside it;
  a PR from a fork, or a PR whose head branch has another name; a profile
  whose repository is not the push destination; a branch whose commits have
  no profile while its base branch has one (exit 3); a project without a
  GitHub profile (exit 3).
- False positives: a new file under `reviews/` written after the PR exists
  that is no PR-head record; an added line that names a commit of the PR or
  the push but is no record; a merge of main when `baseRefOid` lags behind
  the merged main (timing not verified). Graph evidence in `events.jsonl`
  that names a PR commit after the PR exists is a record of that head and
  stays uncommitted. Changed or deleted record files never stop by rule P.
  A random hexadecimal word of 7 characters matches a given commit with
  probability 2^-28.
- Stops that need the user: `objects-missing` and `shallow` (the user
  fetches or deepens the clone; the agent runs no `git fetch`, card
  I137-C4), gh failures (card I137-C3 (a)).
- Per commit, not net diff: a record added and deleted again in the same
  push still stops, because the history of the PR branch keeps it.

### M5 Tests (new `tests/test_pr_records.py`)

Temporary repositories and a bare remote; a temporary bin folder with a
link to `git` only and a fake `gh` that answers only the expected argv and
records its argv and only allow-listed environment keys (`GH_*`, `DEBUG`,
`NO_COLOR`, `CLICOLOR_FORCE`, `PATH`; DR3-S-08), else exits 1; `PATH` is
that folder only; `shutil.which("gh")` is asserted to be the fake or none;
the environment has no `GH_TOKEN`, `GITHUB_TOKEN`, `GH_ENTERPRISE_TOKEN`, an
empty `GH_CONFIG_DIR`, no global Git config. The fake JSON and stderr carry
marker strings (name, email, host forms) that must never appear in the
output. The time limit is lowered in tests.

1. No profile: exit 3, one line; no profile with a missing remote object or
   in a shallow clone: still exit 3. Tags only (also shallow): exit 0, `0
   branch lines`.
2. Profile, no open PR: a push that adds `.dev/x/reviews/r.md` and a line
   with a branch commit ID passes; no object check runs.
3. Open PR, clean push: passes; the fake gh got the expected argv and
   environment keys.
4. Rule P (MR133B-01-like): `pr-record` names commit, file and line.
5. Rule H in `plan.md` and `cards-4.md` (MR136-01-like): names file and
   line; the line text is not in the output.
6. Rule H on a commit of the same push.
7. Changed and deleted files under `reviews/` (`0813854`-like): pass.
8. Added and removed in the same push: stops.
9. Merges: a merge of main that brings new `reviews/` files passes; a
   merge of a stale `origin/main` with `baseRefOid` not local: STOP
   `objects-missing`; the same after the objects are local: exit 0; a push
   of only a merge commit while HEAD is on another branch: exit 0 and no
   commit of HEAD read; a merge that deletes a file and an octopus merge:
   no STOP.
10. Git settings: `diff.relative=true` from a subfolder, `diff.noprefix`,
   `diff.mnemonicPrefix`, `color.ui=always`, `log.showSignature=true`,
   `log.showRoot=false` with a root commit, `diff.submodule=log`,
   `GIT_DIFF_OPTS=-u3`: the rule P fixture still stops and the clean push
   still passes.
11. Parser forms: content lines `-- x` and `++ b/x`, a header without
   counts and with context text, a quoted path, a path with ` b/` and a
   space, a binary file, `\ No newline`, a mode-only change, an empty new
   file, a deleted file.
12. gh: missing, nonzero exit, time-out, bad JSON, wrong keys, bad IDs, 100
   entries, a cross-repository entry (ignored and counted), old value not
   the PR head: STOP with the fixed code, exit 2.
13. Profiles: old has one and new none (checked with the old repository);
   new has one and old none; malformed configs (not JSON, duplicate key,
   bad repository, owner starting with `-`, other provider, a tree at the
   path); a missing tree object: STOP; bad branch names; several branches,
   one with a PR; mixed profiled and unchecked lines: exit 3.
14. Old value expansion: none or two matches stop; shallow repository with
   an open PR: STOP `shallow`.
15. Regex bounds: 6, 7, 64, 65 characters, upper case; output path
   escapes; `-h` not exit 0; no traceback on an unexpected error.
16. Rule-text tests: step 4b and the step 5 text in `push-scan.md`, none of
   R-EXH-3, R-VER-2, R-EXH-4 in that file, the `dev-implement` sentence,
   the `dev-gate` sentence, the R-EXH-3 sentence, DL-056.

## Task graph

`graph.json`: DR (design review, deep and security) → U (script, rule text,
records, tests) → G (implementation review of the PR head, deep and
security). Verification: `scripts/validate.sh`.

## Design review plan

- Deep review of this plan (role `review-deep`: `opus`, `xhigh`) and security
  review (role `review-security`: `opus`, `xhigh`), in parallel, both
  read-only, both read back by `readback-gate.md` with `--floor
  review-scan`. Inputs: this plan, `cards-1.md`, the Issue, the files named
  in Facts.
- Round 3 (confirmation of revision 4, after R-VER-2 and the card
  answers): deep and security again, same roles and read-back.
- Round 4 (confirmation of revision 5, after the answers to cards C4 and
  C5): deep and security again.

## Implementation (node U)

- Floor check before the writes (2026-12-12, after the context summary of
  this session): the host session tool (`get_session self`) shows
  `claude-opus-5-5`, effort `high`: tier 3 and `high`, the work floor
  passes; this session writes node U itself (implement row: role
  `implement`).
- Script: `push_precheck.py` gets `checked_push` (the checks of `verify`,
  shared), `pr-records` (M2 with the revision-6 amendments), and a docstring
  that limits "counts and reason codes" to `verify`. Two choices that the
  plan left open: the negative IDs and the sources go to `git rev-list` on
  stdin (`--stdin`), not as arguments, so that a long ID list fits; the
  output marks a `-`/`+` count mismatch inside a hunk as `STOP parse`.
- Rule text and records: M3 with the revision-6 wording (step 4b, step 5,
  "Step 4b does not find", `dev-implement` step 4, `dev-gate` blocker list,
  R-EXH-3, `graph-schema.md`), DL-056, `source-map.md` (two rows), D-037 zh
  and en, REQ-011 (acceptance item, two source entries, the step 4a output
  sentence names `verify`), REQ-012 (acceptance item, two source entries),
  two `log.md` rows, `CHANGELOG.md` `[Unreleased]` `### Added`, FU-072.
- Tests: `tests/test_pr_records.py`, M5 groups 1 to 16 (44 tests).
- Verification: `bash scripts/validate.sh` exit 0 (`verify_core`,
  core coverage OK, `check_pack`, 546 tests OK with 3 skipped, `claude
  plugin validate` passed with the existing icon warning).

### Completeness checks (dev-plan step 6), on the staged content

Command per string: `git --no-replace-objects --literal-pathspecs -c
core.quotePath=false grep --cached -c -F -i -e '<string>' --`, from the top
of the worktree. Files under `.dev/issue-137/` have no rows.

| ID | String | Exit | Files with hits (count): disposition, reason |
| --- | --- | --- | --- |
| K1 | `DL-056` | 0 | `CHANGELOG.md` (1), `docs/design-proposal.md` (2), REQ-011 (1), REQ-012 (1), `log.md` (2), `dev-core/SKILL.md` (1), `deltas.md` (1), `push-scan.md` (1), `source-map.md` (2), `push_precheck.py` (1), `tests/test_pr_records.py` (4): changed, the new records of this change |
| K2 | `D-037` | 0 | `CHANGELOG.md` (1), `docs/design-proposal.md` (2), REQ-011 (1), REQ-012 (1), `log.md` (2), `deltas.md` (1), tests (2): changed, the new records |
| K3 | `MR133B-01` | 0 | `.dev/issue-132/` files (10 in 5 files): historical, the finding records of Issue #132; `docs/design-proposal.md` (2), REQ-012 (1), `deltas.md` (1), tests (1): changed, the new records; REQ-009 (1), `log.md` (1): historical, Issue #132 records that stay true |
| K4 | `MR136-01` | 0 | `docs/design-proposal.md` (2), REQ-012 (1), `deltas.md` (1), tests (1): changed |
| K5 | `push_precheck.py` | 0 | `push-scan.md` (2), `dev-implement/SKILL.md` (2), REQ-011 (3), `deltas.md` (1), `push_precheck.py` (2), `CHANGELOG.md` (3), `docs/design-proposal.md` (5), REQ-012 (1), `log.md` (2), tests (5 + 2 + 1): changed or noted; the step 4a texts name `verify` and stay true; `.dev/followups.md` (1, FU-065 on the docstring dry-run form): noted, the docstring still names `--dry-run --porcelain`; `.dev/issue-104`, `issue-106`, `issue-120` files: historical |
| K6 | `step 4a` | 0 | `push-scan.md`, `dev-implement/SKILL.md`, REQ-011 (2), `deltas.md` (2), `push_precheck.py` (2), `CHANGELOG.md`, `docs/design-proposal.md` (3), `log.md`, tests: noted, step 4a is unchanged and step 4b comes after it; `.dev/issue-73-model-routing/plan.md`: historical |
| K7 | `DL-013` | 0 | `deltas.md` (3), `source-map.md` (2), `push-scan.md` (1), `docs/design-proposal.md` (8), `docs/core-feedback.md` (2), tests (1): noted, DL-013 stays; DL-056 adds the check; older `.dev/` files: historical |
| K8 | `FU-072` | 0 | `.dev/followups.md` (1), `docs/design-proposal.md` (2): changed |
| K9 | `exit 0 or 2` | 0 | `log.md` (1): historical, the Issue #68 row on `verify`, still true |
| K10 | `carries only counts` | 0 | `push_precheck.py` (1): changed, now limited to `verify` |
| K11 | `step 4a or step 6a` | 1 | none: step 5 now names step 4b |

Reading check: `agents/*.md` name neither step 4a nor `push_precheck.py`;
the R-REV-9 line of `dev-core/SKILL.md` lists no push steps.

Co-change rule 1: `--name-only` on `docs/requirements` lists REQ-011,
REQ-012 and `log.md` (exit 0); the `-U0` diff of `log.md` (exit 0) has two
`+|` lines, with REQ-011 and REQ-012 in the REQ column, and no `-|` line.
Co-change rule 2: the card answers 「C1 a、C2 a、C3 a」 and 「C4 a、C5 a」
are quoted in DL-056, D-037 (zh and en), the REQ-011 and REQ-012 source
entries and the `log.md` rows.
