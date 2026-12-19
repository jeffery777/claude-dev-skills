# Issue #154 plan: the review of a commit binds the staged candidate

Written per ASD-STE100 principles; full conformance not verified.

Revision 2 (2026-12-19): the fixes of design review round 1
(`reviews/design-round-1.md`): E1 names no `git add` form (DR1-01); the
staged hash has the exit-status check of CB-4 (DS1-02); the working-tree
identity covers untracked content (DR1-02); the reviewer reads a staged
file by its blob ID, and the brief gives the rule (DS1-03, DR1-03); new E6
ties the post-commit read-back to the reviewed staged hash (DS1-01,
DR1-05); E7 fixes the commit order of `dev-implement` (DR1-04); the E4 test
environment follows the existing pattern (DS1-04, DR1-06); locators F4 and
the agent-file line (DR1-07). Revision 1: the first design.

Revision 3 (2026-12-19): the fixes of implementation review round 1
(its record stays outside the commit that it covers; see Records). E6, by decision card I154-IR1-C1
(a) (IS1-01): the new commit is named by the ID that
`git --no-replace-objects rev-parse --verify HEAD` gives right after the
commit; the `parent` check reads the commit header only; the index check
has the flags of the staged-diff command and an exit-code rule; a check
that does not run makes the commit a new candidate. New E6 tests: with
`diff.ignoreSubmodules all`, a path commit that leaves a staged gitlink
out fails the check, and a plain commit of the same index passes; a
`parent` line in the message body does not change the parent check. The
working-tree identity hashes with `--no-filters` (IS1-02). `dev-review`
step 1 reports a different staged hash and keeps its record (IR1-01).
E2 and E3 below show the revision 2 text; the rule files hold the IS1-02
and IR1-01 fixes.

Revision 4 (2026-12-19): the fixes of implementation review round 2.
`dev-continue` step 2 names the check after the commit for the
checkpoint commit (IS2-03, IR2-01; in scope of REQ-034, which binds every
commit that the commit gate covers); the base..head identity of
`review-report.md` gets the option set of the staged diff (IS2-04);
`log.md` gets one REQ-034 row for each fix round (IR2-02); D-042 records
that the working-tree identity follows symbolic links (IS2-01); the DR1-02
disposition notes `--no-filters` (IS2-02); D-042 wording fixes from the
writing spot-check. Node A now also owns `skills/dev-continue/SKILL.md`,
which exists at the base.

Revision 5 (2026-12-19): the fixes of the PR merge gate, round 1 (triage
by the orchestrator session; records kept outside the PR branch,
R-EXH-3). REQ-034 Need: only the binding commands of `dev-gate` step 1
and the reviewer's reads write neither the index nor the working tree;
the CB-4 `git diff HEAD` can refresh index stat data and run a
`post-index-change` hook (D-042 residual risk; CB-4 unchanged). A failed
working-tree identity command is `NOT_RUN`, and nobody stages a file to
get it. The status listing of `dev-gate` step 1 adds
`--ignore-submodules=none`. The source trace and the options section
below are corrected to the reading by blob ID and to the untracked-file
identity of revision 2. D-042 residual risk adds the race between checks
(ii) and (iii) (deliberate tampering, outside the threat model).

- Objective and scope: GitHub Issue #154 (title and body read 2026-12-19;
  author: the repository owner), "Proposed change", all four bullets.
  Base: `f3dd7f51c5d38d4be4e29fad35c30542666f3c6a`
  (`git merge-base HEAD origin/main`). Branch
  `claude/154-staged-review-binding-ad3c69`.
- Start: the user's words 「開始做 #154」 in the orchestrator session on
  2026-12-19, relayed by the orchestrator session (the session that started
  this one) with no question (R-AUTH-1 relay). The brief of that session
  also says: strict rigor, design and security design review before
  implementation, a narrow change, fix by deletion first, no new rule
  beyond what the Issue needs, stop with a merge decision card, no merge
  (data from the orchestrator; each point matches Issue #154 "Process" or
  the pack rules).
- Rigor: `strict` (R-RIG-1): it changes the rule text of a skill pack in a
  public repository (public contract) and the binding of a required review
  and of the commit gate. Issue #154 "Process" proposes `strict`; Discover
  keeps it.
- Requirements: REQ-034 (new), REQ-018 (CHANGELOG).
- Main session: the runtime fields of its own transcript record
  `claude-opus-5-5` / `high` (model and effort fields only). That model is
  listed under `opus` (tier 3) in `skills/dev-core/model-config.json` at
  the base, so the floor check of R-DEL-2 passes for implement and docs
  nodes. Checked again before each write.
- Rule source: the skills load from the plugin cache at `e1f177946c93`
  (the `v0.4.0` commit), not from this worktree, so the change does not
  alter the rules that judge it (CB-6 Limit does not apply). The cache
  differs from the base only by PR #157 (`git diff --stat e1f1779 f3dd7f5`:
  `task-brief.md`, `dev-review/SKILL.md`, `review-report.md` and records);
  the briefs of this work follow the stricter text of the base too.
- Not touched: the reviewer agent files, CB-4, CB-5, R-REV-1, the
  `dev-retro` read-back, `reviewer_acceptance.py`, `reviewer-acceptance.md`,
  `check_pack.py`, floors, the model configuration, vendored Core. So the
  setup-change rule of `reviewer-acceptance.md` does not apply, and the
  acceptance version stays 3 (premise P3 below; the design review checks
  it).

## Facts (Discover)

- F1 `skills/dev-gate/SKILL.md:39-42` (base): "Before a commit, bind the
  working tree instead: HEAD, `git status --porcelain` (which lists
  untracked files) and a hash of `git diff HEAD` with untracked files
  included (`git add -N` first)."
- F2 `skills/dev-review/references/review-report.md:6-7` (base):
  "Target: <base>..<head> | working tree at <HEAD> (+ uncommitted)" and
  "Diff identity: sha256 of `git diff <base> <head> --binary` (or
  `git diff HEAD --binary` after `git add -N .`)".
- F3 `agents/dev-reviewer.md:14-16`: Bash only for "`git diff`, `git log`,
  `git show`, the test commands named in the brief, and `gitnexus …`"; no
  `git add`, `git status` or hash command.
- F4 `skills/dev-review/SKILL.md:73-75`: step 1 fixes the target as "the
  base and head revisions, or the working-tree diff including untracked
  files (R-REV-6)". Step 2 already says "when its target is staged, it runs
  the commands on the index".
- F5 Search of `skills/`, `agents/`, `tests/`, `scripts/`, `docs/` and
  `README.md` for `add -N` and `intent-to-add`: only F1 and F2
  (`grep -rn`, 2026-12-19). `git diff HEAD` also appears in CB-4
  (`skills/dev-core/SKILL.md:230`), the `dev-retro` read-back
  (`skills/dev-retro/SKILL.md:54,79,101`) and their records (REQ-026,
  `docs/design-proposal.md`, `tests/test_core_checks.py:1260`): those bind
  a review window, not the commit, and need no `git add`.
- F6 Reproduction in a scratch repository (Git 2.54.0, 2026-12-19):
  - with file `f` staged as `b` and the working file set back to the HEAD
    content `a`, `git diff HEAD --binary` printed 0 bytes and the staged
    diff command of F1 (`git --no-replace-objects diff --cached …`)
    printed 83 bytes (defect 2);
  - `git add -N u` changed the status line of `u` from `?? u` to ` A u`
    and changed the bytes of `.git/index`; the staged diff did not change
    (an intent-to-add entry is not in `git diff --cached`) (defect 1);
  - the staged diff command, `git --no-optional-locks status
    --porcelain=v1 --untracked-files=all`, `git diff --name-only`,
    `git ls-files --others --exclude-standard` and
    `git diff --no-index /dev/null u` left the bytes and the mtime of
    `.git/index` unchanged, also with a stat-dirty file; `git diff HEAD`
    rewrote `.git/index` with the same bytes (the known limit of CB-4).
- F7 Second scratch test (Git 2.54.0, 2026-12-19, isolated config): with a
  text change, a binary change, a removed file and a new file staged and an
  unstaged untracked file, the SHA-256 of the staged-diff command before
  `git commit` equals that of `git diff <old HEAD> HEAD` with the same
  options after it, by default and with `diff.noprefix`; with
  `diff.mnemonicPrefix=true` the two differ (`--cached` uses other
  prefixes), so E6 compares two `--cached` forms instead. After the commit
  `git diff --cached --quiet HEAD` exits 0. `git ls-files --others
  --exclude-standard | git hash-object --stdin-paths` prints one blob ID
  per untracked file, exits 0 also with no untracked file, and leaves the
  object count and the bytes of `.git/index` unchanged.
- F8 Implementation test (2026-12-19): the `index` line of the staged diff
  with `--binary` gives an abbreviated blob ID for a text file (a 7-digit
  ID in the test), so E2 takes the full ID from
  `git --no-replace-objects diff --cached --raw --no-abbrev` (the fourth
  field), a `git diff` form that the reviewer may run.

## Source trace (dev-plan step 2)

The rule sentences come from Issue #154 "Proposed change" (owner-authored
Issue text; the user's relayed words start the work and add no rule):

| Issue bullet | Where it goes | Kept conditions |
| --- | --- | --- |
| "Bind the functional review of a commit to the staged candidate (`git diff --cached`), and list unstaged changes and untracked files apart from it." | E1, E2, E3 | staged candidate; unstaged and untracked listed apart |
| "Use no command that writes the index or the working tree for the binding; read untracked files without staging them." | E1 (no `git add`), E2 (a staged file read by its checked blob ID, DS1-03; the rule now reads it with `git --no-replace-objects show <blob ID>`; an untracked file with Read) | no index or working-tree write; untracked read without staging |
| "Check before and after the review that the index did not change (as CB-4 does for HEAD and status), and fix the report template so it asks only for commands a reviewer may run." | E2 (staged hash before and after, with CB-4), E3 (the main agent fills the diff identity) | before and after; template asks no command outside F3 |
| "Update both places above and any copy of the text; add a test for each defect." | E1, E3, F5 search, E4 | both places; copies (search list K); a test per defect |

Condition not kept as worded: "as CB-4 does" is met by a check next to
CB-4, not by a change of CB-4 text (P3).

## Premises and options (R-RIG-4)

- P1 The staged diff is the commit candidate: `git commit` without paths
  records the index. Fact: Git behavior; F6. Counter-evidence (design
  review round 1, DS1-01 and DR1-05): `git commit -a`, `-i`, `-o`, a path,
  `--amend`, or a pre-commit hook that stages files records other content.
  So P1 holds only with the check of E6.
- P2 A staged-diff hash before and after the review detects a change of
  staged content; the CB-4 status hash detects a path that moves between
  untracked, unstaged and staged (F6: `add -N` changes the status line).
  Together they cover the index content that a commit takes; the stat
  data of `.git/index` is not compared (it changes with `git diff HEAD`,
  F6). Limit: a change that is undone before the after-check, and a
  change of the staged content of a path whose status code stays the same
  while the staged diff also stays the same (not possible: equal staged
  diff against an equal HEAD means equal staged content; inference).
- P3 The setup-change rule of `reviewer-acceptance.md` lists the texts
  that the acceptance record covers: the sentences of R-REV-1 that apply
  it, CB-4, CB-5 and the `dev-retro` read-back, plus the agent files and
  scripts. This change adds a further check in `dev-review` step 1 and
  edits none of them, so the rule does not apply (inference from the text
  of that file; the design review checks it).
- Options for the index check:
  - (a, chosen) staged-diff hash before and after, next to the CB-4
    commands, in `dev-review` step 1: no CB-4 edit, no acceptance version
    change, no new user decision; the gate compares the reviewed hash with the
    hash that it binds, and E6 compares it with the commit.
  - (b) add the staged-diff hash to CB-4 and the `dev-retro` read-back:
    one place for all review windows, but a setup change (a user decision
    and `accept` again for version 4) and a change of `dev-retro`, which
    the Issue does not ask for. Rejected: cost without a protection that
    (a) lacks for the commit review.
  - (c) hash `.git/index` bytes: false alarms, because `git diff HEAD` of
    CB-4 can rewrite it (F6). Rejected.
- Options for the diff identity in the report: the reviewer cannot run a
  hash command (F3), so the main agent fills the field from the commands
  that it ran, as it fills the Read-back field. Alternative: extend the
  reviewer agent file: a setup change. Rejected.
- Options for working-tree reviews (not used by a commit gate): keep them
  (R-REV-6, `agents/dev-reviewer.md:39-40`), with the CB-4 values as their
  identity. Revision 2 (DR1-02) adds the blob IDs of the untracked files
  to that identity (`review-report.md`), so it covers their content.
  Making every review stage first would edit the agent
  file and R-REV-6: wider than the Issue.
- Considered and not added: a rule that verification on the working tree
  covers the candidate only when the unstaged and untracked paths cannot
  affect it. R-CAP-3 already asks that reused evidence matches the content
  (including the uncommitted diff); the listed paths make the difference
  visible to the gate.

## Design (sections of more than one revision; the rule files hold the current text)

### E1 `skills/dev-gate/SKILL.md` step 1

Replace F1 and the start of the next sentence:

> Before a commit, bind the staged candidate instead: HEAD, the SHA-256 of
> the staged diff
> `git --no-replace-objects diff --cached --no-relative --binary --no-textconv --no-ext-diff --ignore-submodules=none --submodule=short`,
> with the exit-status check of CB-4 (a failed or missing command makes
> the binding `NOT_RUN`), and, apart from it and not in the commit, the
> unstaged changes and the untracked files that
> `git --no-optional-locks status --porcelain=v1 --untracked-files=all`
> lists. The current review for the exact diff is a review of this staged
> hash (`dev-review` step 1). No binding command writes the index or the
> working tree. Also bind what the R-REV-9 scan covered: for a commit, the
> same staged hash and the author, committer and message; for a push, …

(The rest of the sentence stays.)

### E2 `skills/dev-review/SKILL.md` step 1

After "or the working-tree diff including untracked files (R-REV-6).":

> A review that the commit gate uses has the staged candidate as its
> target (`dev-gate` step 1). The main agent stages the commit content
> first, gives HEAD and the staged hash in the brief, and lists the
> unstaged changes and the untracked files apart, as not in the target.
> The main agent takes the staged hash before and after the review (a
> resume included), with the CB-4 commands and their exit-status check; a
> different value means that the review is not a review of the candidate
> (R-REV-6). Nobody stages a file or changes the working tree to bind or
> read a target. The brief tells the reviewer to read a staged file by the
> full blob ID that `git --no-replace-objects diff --cached --raw --no-abbrev`
> gives for it, with `git show <blob ID>` after a check in the text that
> the ID matches
> `[0-9a-f]{40}` or `[0-9a-f]{64}`, because Read, Grep and Glob show the
> working-tree copy; and to read an untracked file with Read.

### E3 `skills/dev-review/references/review-report.md`

> - Target: <base>..<head>, or the staged candidate at <HEAD> (the
>   unstaged changes and untracked files that are not in it: <paths> or
>   none), or the working tree at <HEAD> (+ uncommitted)
> - Diff identity (the main agent fills it in from the commands that it
>   ran, with their exit-status check; the reviewer leaves it empty):
>   sha256 of `git diff <base> <head> --binary`; for a staged candidate,
>   sha256 of the staged diff of `dev-gate` step 1, before and after the
>   review; for a working tree, the CB-4 values and the sha256 of
>   `git ls-files --others --exclude-standard | git hash-object --stdin-paths`
>   (the blob IDs of the untracked files; it writes nothing)

### E4 Tests: `tests/test_staged_review_binding.py` (new)

- Defect 1 (index write): no file under `skills/` or `agents/` holds
  `add -N` or `intent-to-add`; the status and staged-diff commands that
  `dev-gate` step 1 names, taken from its text, run in a temporary
  repository with an untracked file and a stat-dirty staged file and leave
  the bytes of `.git/index` and the status unchanged.
- Defect 2 (missed candidate): in a temporary repository with a staged
  change and the working file set back to HEAD, `git diff HEAD --binary`
  is empty and the staged-diff command of `dev-gate` step 1 shows the
  change; `dev-gate` step 1 binds that command and no longer names
  `git diff HEAD`; `review-report.md` and `dev-review` step 1 name the
  staged candidate.
- Defect 2, at the commit: the E6 check passes after a plain
  `git commit` and fails after `git commit -a` with an unstaged change.
  Revision 3 (IS1-01): with `diff.ignoreSubmodules all`, a path commit
  that leaves a staged gitlink move out fails the check (and the old quiet
  command exits 0 there); a plain commit of the same candidate passes; a
  `parent` line in the message body does not change the parent check.
  The index-bytes test takes the bytes first and shows that a plain
  `git status` changes them (IS1-02 round: a filter test for
  `--no-filters`).
- The temporary repositories follow the existing pattern
  (`tests/test_push_precheck.py:24-29`): every inherited `GIT_*` variable
  and `XDG_CONFIG_HOME` removed, `GIT_CONFIG_GLOBAL` and
  `GIT_CONFIG_SYSTEM` set to the null device, `GIT_CONFIG_NOSYSTEM`, a
  temporary `HOME`, a fixed identity; removed by `tempfile`. Commands taken
  from the rule text run as argument lists, without a shell, after a check
  that they start with `git`.

### E6 `skills/dev-implement/SKILL.md` commit order step 3

Replace "Read back `git --no-replace-objects cat-file commit HEAD`." with:

> Right after the commit, record the new commit ID once with
> `git --no-replace-objects rev-parse --verify HEAD`. Read back
> `git --no-replace-objects cat-file commit <new commit ID>`. The commit
> must record the reviewed candidate. (i) The commit header (the lines of
> the read-back before its first empty line) has one `parent` line, and
> it names the pre-commit HEAD that `dev-gate` step 1 bound. (ii)
> `git --no-replace-objects diff --cached --quiet --no-relative --no-ext-diff --no-textconv --ignore-submodules=none --submodule=short <new commit ID>`
> exits 0. Exit 1 is a difference, and any other exit code is a failure
> of the check; the record says which of the two it was. (iii) The
> staged-diff command of `dev-gate` step 1, with the pre-commit HEAD that
> `dev-gate` step 1 bound as its last argument, gives the reviewed staged
> hash, with the exit-status check of CB-4. Otherwise, or when a check
> does not run, the commit is a new candidate: no push before its review
> and scan.

(F7: a `--cached` form on both sides, so the prefixes match under any
`diff.mnemonicPrefix`. Check (ii) has the option set of the staged-diff
command, with `--quiet` in place of `--binary`, so
`diff.ignoreSubmodules all` does not hide a staged gitlink (IS1-01; test
`test_path_commit_that_leaves_a_staged_gitlink_out_fails_the_check`).)

### E7 `skills/dev-implement/SKILL.md` commit order step 1

> 1. Stage only the intended files and check the staged list. The review
>    that the commit gate uses reviews this staged candidate (`dev-review`
>    step 1).

### E5 Records

- E1 to E7 touch no text that the reviewer acceptance covers (P3); the
  void clause of E2 is target binding (R-REV-6), not a substitute
  detection, and D-042 records this reading (design review round 1,
  residual risk).
- `docs/requirements/REQ-034-staged-review-binding.md` (new), `index.md`
  row, `log.md` row.
- `docs/design-proposal.md`: D-042 (zh and EN).
- `skills/dev-core/deltas.md`: DL-061 (`tighten`: the staged-hash check
  before and after a commit review; Core `review-and-security.md`
  `review-risk-timing` asks for a bound diff, not this check).
- `CHANGELOG.md` `[Unreleased]`: a `Fixed` entry (REQ-018).

## Search list (K; runs on the index before the commit)

K1 `add -N`, K2 `intent-to-add`, K3 `git diff HEAD`, K4
`bind the working tree`, K5 `working tree at <HEAD>`, K6 `staged candidate`,
K7 `REQ-034`, K8 `D-042`, K9 `DL-061`. Co-change rule 1 applies
(`docs/requirements`).

Results on the index of the first commit candidate, with a disposition for
each file with hits: `completeness.md` (every string exit 0; co-change
rule 1 passes).

## Slices, review units and graph

One slice and review unit: node A (rule text E1 to E3, E6 and E7, tests
E4, records E5); `strict`, high risk. Graph: `.dev/issue-154/graph.json`.

## Review and scan plan

| Review | Agent | Role, model/effort | `--floor` |
| --- | --- | --- | --- |
| Design review DR (deep) | `dev-reviewer` | `review-deep`, opus/xhigh | `review-scan` |
| Design review DR (security) | `dev-security-reviewer` | `review-security`, opus/xhigh | `review-scan` |
| Implementation review IR (deep), on the staged candidate | `dev-reviewer` | `review-deep`, opus/xhigh | `review-scan` |
| Implementation review IR (security), on the staged candidate | `dev-security-reviewer` | `review-security`, opus/xhigh | `review-scan` |
| R-REV-9 commit, push and PR-text scans | `dev-security-reviewer` | `scan`, opus/xhigh | `review-scan` |

Before each dispatch, in one Bash command at the top of the worktree: the
reviewer-acceptance `check` of the loaded pack, the CB-4 commands and, for
a staged target, the staged-diff hash; the same commands after the
notification. Each review is read back with the copy of the read-back
script at the base, with `--config-base` set to the base.

Records: the plan, the graph, the completeness record and the design
review records go into the commit; `events.jsonl` (times of day) does not. The implementation review and scan records are written after the
reviewed candidate, so they stay uncommitted (R-REV-9: never in the commit
they cover; R-EXH-3 once the PR exists) and are handed over in the shared
notes folder for the orchestrator session.

## Verification

`bash scripts/validate.sh` (all checks; the known missing manifest
`version` warning, REQ-030), and the new test file alone.

## Human gates

Merge: the orchestrator session, after the user approves there. No other
user decision is planned; a setup change (P3) would need one.
