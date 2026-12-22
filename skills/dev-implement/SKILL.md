---
name: dev-implement
description: Implement one clear, bounded code change or bug fix, verify it, and inspect the diff. Use for implementation requests whose target behavior is clear; use dev-plan first when it is not, and dev-review for review-only requests.
allowed-tools:
  - Read(/${CLAUDE_PLUGIN_ROOT}/skills/**)
  - Read(/${CLAUDE_PLUGIN_ROOT}/vendor/engineering-workflow-core/contracts/**)
---

# dev-implement

Read `${CLAUDE_SKILL_DIR}/../dev-core/SKILL.md` first, then the Core files that its stage map lists for `dev-implement`.
Read, run or copy each file that this skill names with a `${CLAUDE_SKILL_DIR}`
path only with that full absolute path, never with a path relative to the
working directory; when such a path does not resolve or cannot be read, stop
and report it (CB-6).

## Workflow

When the main session does this itself for work under the R-DEL-2 floor,
the floor check of R-DEL-2 applies (`dev-core`).

1. Read the project instructions, the relevant files and tests, and the Git
   state (R-STG-2). If a task graph node drives this work, read the node and
   move it to `in_progress` with
   `${CLAUDE_SKILL_DIR}/../dev-plan/scripts/graph.py transition` (see `dev-plan`); a
   `planned` node moves to `ready` first. The
   transition re-checks the requirement files; a `REQUIREMENT_CONFLICT` means
   the user must decide first.
2. Name the requirement this change serves (R-RIG-3), the affected files, the
   risk and the verification you will run. When GitNexus is available, run
   `gitnexus impact` on the symbols you will change.
3. Make the smallest change that meets the DoD. Follow existing patterns. Do
   not refactor unrelated code, add speculative options or overwrite other
   people's changes (R-STG-4, R-RIG-3).
4. Run the smallest relevant verification, then widen the check to what the
   change can affect (R-STG-4). Record every command and its result.
   For affected languages and modules, identify project linters and
   formatters from configuration, CI and documented commands. Apply
   R-REV-8 even to discovery. Check applicable evidence first (R-CAP-3).
   Run the relevant check-only forms for gaps within authority.
   Do not add or install tools without user approval. Record why a check
   failed or did not run. Preserve failures. A status and diff comparison
   cannot exclude temporary writes or changes outside the checked set,
   including ignored and untracked content.
5. Read the full diff (`git diff`, including untracked files; R-STG-4). Remove anything
   that no requirement covers (R-RIG-3).
6. Hand off. For `standard` and `strict` work, request `dev-review`. For
   `light` work, request `dev-review` and the `dev-gate` commit gate before any
   commit, push or PR. A light change you leave uncommitted reports "not
   independently reviewed" as residual risk (R-RIG-2).

Do not commit, push or open a PR unless the user asked for it (R-AUTH-2).
When the user asked for it, use this order (R-REV-9):

1. Stage only the intended files and check the staged list. The review
   that the commit gate uses reviews this staged candidate (`dev-review`
   step 1).
2. `dev-security-reviewer` scans the staged diff and the author, committer
   (`git var GIT_AUTHOR_IDENT`, `git var GIT_COMMITTER_IDENT`), message and
   trailers the commit will carry, and whether Git will sign it (R-REV-9).
   Before the main agent uses the scan, it reads back the scanner's model and
   effort by R-DEL-2 (`dev-core`); a scan that does not count by R-DEL-2 and
   R-REV-1 is not the R-REV-9 scan, and the commit does not proceed.
3. Pass the `dev-gate` commit gate, then commit without overriding the
   identity. Right after the commit, record the new commit ID once with
   `git --no-replace-objects rev-parse --verify HEAD`. Read back
   `git --no-replace-objects cat-file commit <new commit ID>`. The commit
   must record the reviewed candidate. (i) The commit header (the lines of
   the read-back before its first empty line) has one `parent` line, and
   it names the pre-commit HEAD that `dev-gate` step 1 bound. (ii)
   `git --no-replace-objects diff --cached --quiet --no-relative --no-ext-diff --no-textconv --ignore-submodules=none --submodule=short <new commit ID>`
   exits 0. Exit 1 is a difference, and any other exit code is a failure
   of the check; the record says which of the two it was. (iii) The
   staged-diff command of `dev-gate` step 1, with the pre-commit HEAD that
   `dev-gate` step 1 bound as its last argument, gives the reviewed staged
   hash, with the exit-status check of CB-4. Otherwise, or when a check
   does not run, the commit is a new candidate: no push before its review
   and scan.
4. Before the push, read
   `${CLAUDE_SKILL_DIR}/../dev-core/references/push-scan.md` in full (R-REV-9).
   Confirm that the recorded identity and message match what
   was scanned. Check the remote names and that the fetch and push URLs of
   `<remote>` are one and the same; stop when the configuration of
   `<remote>` sets a push mirror or a `+` or `:<dst>` push refspec,
   or when `push.pushOption` is set (R-REV-9). Then run
   `git ls-remote --heads --tags '<remote>'` (no `git fetch`) and the real
   push command with `--dry-run --porcelain --no-verify` added. The real push has the
   form that R-REV-9 gives: it names `'<remote>'`, always includes
   `--no-recurse-submodules` and has no other option outside that form;
   write each source as a full ref name (`refs/heads/<branch>`). Check that the
   dry-run exits 0 with `Done` as its last line, lists at least one
   tab-separated ref line and lists no `+` (forced update) or `-` (delete)
   ref line, and check the names it lists
   without substituting them (R-REV-9). Run
   `python3 -I ${CLAUDE_SKILL_DIR}/../dev-gate/scripts/push_precheck.py verify --dry-run <saved dry-run output> --remote-ids <file with the ID list of R-REV-9 step 6>`
   in the worktree of the dry-run; any result other than exit 0 stops the
   push, and exit 0 replaces no scan (R-REV-9 step 4a). Run
   `python3 -I ${CLAUDE_SKILL_DIR}/../dev-gate/scripts/push_precheck.py pr-records --dry-run <saved dry-run output> --remote-ids <file with the ID list of R-REV-9 step 6>`
   alone, not in a pipeline, in the same worktree (R-REV-9 step 4b, R-EXH-3):
   exit 0 whose only line is its summary line, or exit 3 with its one
   `NOT_RUN no-profile` line, continues at the scan; any other result stops the push. Run step 6a: a Git LFS
   pointer line in the commits that the push sends stops the push. Have `dev-security-reviewer` scan
   everything it lists: every commit the remote does not have yet and any
   annotated tag; a signature that R-REV-9 step 8 reports as blocking stops
   the push for the user's decision. The read-back of R-DEL-2 applies to this
   scan as to the scan of step 2.
5. Pass the `dev-gate` push gate, then push with exactly those arguments
   (including `--no-recurse-submodules`). Change no ref, configuration or
   remote between the remote-name check and the push; after any change,
   start again at the remote-name check.

Any change after a scan needs a new scan. Scan and gate records go into a
later commit or into a PR comment that the user has authorized, never into
the commit they cover (R-REV-9). Once a PR exists, they never go into a commit on the
PR branch (R-EXH-3). Without `dev-security-reviewer`, stop before the commit
or push (CB-4). A scan that does not count by R-DEL-2 and R-REV-1 counts as
no scan.

## Output

- Requirement IDs served
- Changed files and behavior change
- Verification run (commands and results) and verification skipped
- Residual risk, including "not independently reviewed" when that applies
