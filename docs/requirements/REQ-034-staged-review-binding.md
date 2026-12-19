---
id: REQ-034
title: The review of a commit binds the staged candidate, and no binding command writes the index (Issue #154)
status: active
sources:
  - type: issue
    locator: "GitHub Issue #154 body (author: the repository owner), Proposed change, bullet 1"
    quote: "Bind the functional review of a commit to the staged candidate (`git diff --cached`), and list unstaged changes and untracked files apart from it."
  - type: issue
    locator: "GitHub Issue #154 body, Proposed change, bullet 2"
    quote: "Use no command that writes the index or the working tree for the binding; read untracked files without staging them."
  - type: issue
    locator: "GitHub Issue #154 body, Proposed change, bullet 3"
    quote: "Check before and after the review that the index did not change (as CB-4 does for HEAD and status), and fix the report template so it asks only for commands a reviewer may run."
  - type: issue
    locator: "GitHub Issue #154 body, Proposed change, bullet 4"
    quote: "Update both places above and any copy of the text; add a test for each defect."
  - type: issue
    locator: "GitHub Issue #154 body, Related points found in the same check, bullet 3"
    quote: "On a commit → push path without a pull request there is no second functional review; only the staged file list is checked."
  - type: chat
    locator: "Claude Code session 2026-12-19 (orchestrator session), the user's own words, relayed to the Issue #154 session by the session that started it; no question"
    quote: "開始做 #154"
non_goals:
  - A change of CB-4, CB-5, R-REV-1, the `dev-retro` read-back or a reviewer agent file (each a setup change of the reviewer acceptance record; `.dev/issue-154/plan.md` P3)
  - Making every review of uncommitted work stage first; a review of the working tree that no commit gate uses stays (R-REV-6)
depends_on: []
refines: [REQ-011]
conflicts_with: []
superseded_by: []
superseded_reason: null
---

## Need

The functional review that the commit gate uses covers what the commit will
record: the staged candidate. The binding commands of `dev-gate` step 1
and the reviewer's reads of the target write neither the index nor the
working tree, and the report template asks a reviewer for no command that
its agent file does not allow.

## Acceptance

- `dev-gate` step 1 binds, before a commit, HEAD and the SHA-256 of the
  staged diff (the same command that the R-REV-9 commit scan hashes), and
  lists the
  unstaged changes and the untracked files apart, as not in the commit; it
  names no `git add`, no `git add -N` and no `git diff HEAD` for this
  binding.
- `dev-review` step 1: a review that the commit gate uses has the staged
  candidate as its target; the main agent takes the staged hash and the
  CB-4 values, each with its exit-status check, before and after the
  review, and a different staged hash means that the review is not a
  review of the candidate, which the main agent reports and keeps on
  record; the brief tells the reviewer to read a staged file by its full
  blob ID (`git show <blob ID>`, the ID checked in the text) and an
  untracked file with Read, and, apart from staging the commit content,
  nobody stages a file to bind or read a target.
- `review-report.md`: the target can be a staged candidate with the paths
  that are not in it; the main agent fills in the diff identity, and the
  template asks for no `git add`; the identity of a working-tree review
  still covers the content of untracked files, with a command that runs
  no filter and writes nothing; when that command fails, the identity is
  `NOT_RUN`.
- `dev-implement` commit order: the review that the commit gate uses
  reviews the staged candidate; right after the commit, the read-back
  checks that the commit records the reviewed candidate (its parent, the
  index equal to the new commit, the staged hash against the bound HEAD);
  otherwise, or when a check does not run, the commit is a new candidate
  and is not pushed before its review and scan. The checkpoint commit of
  `dev-continue` names this check too.
- A test for each defect: an index write by the binding, and a staged
  change that `git diff HEAD` does not show (also at the commit:
  `git commit -a` fails the check).

## Related

REQ-011 (the R-REV-9 commit scan binds the same staged diff), REQ-029
(completeness checks on the index).
