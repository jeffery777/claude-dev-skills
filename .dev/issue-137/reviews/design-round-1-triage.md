# Issue #137 design review round 1: triage

Reports: `design-round-1-deep.md` (BLOCKED), `design-round-1-security.md`
(PASS). Both read back `PASS` opus/`xhigh`. R-VER-2: round 1, no stop.
Each finding: threat model first, then the requirement, then the fix
(removal first).

| ID | Disposition | Reason and fix (plan revision 2) |
| --- | --- | --- |
| DR-D-01 | Accepted | Agent-error scope; acceptance item 2 (a clean push passes). Rule P applies to added files only (status `A`); a changed or deleted file under `reviews/` goes to rule H only. Fixture: a change like `0813854`. This narrows the rule; it changes no requirement. |
| DR-D-02 | Accepted | A merge line counts as added only when every parent column is `+`. Tests: a hand-resolved conflict that keeps both sides passes; an added PR commit ID in a merge stops. |
| DR-D-03, DR-S-01, DR-S-10 | Accepted | Full command with `--no-relative`, prefixes, `--no-show-signature`, `--ignore-submodules=none --submodule=short`, `--inter-hunk-context=0`; byte parser by hunk counts; a quoted path or a line it cannot classify is a STOP; output escapes control bytes; `-h` is no exit 0. Tests for each setting and form. |
| DR-D-04, DR-S-04 | Accepted | The PR commit set is computed locally: `git rev-list <headRefOid> ^<baseRefOid>`; either ID missing locally is a STOP (fetch, then start again). gh is no longer asked for `commits`, which also removes author names and emails from its output (DR-S-06). |
| DR-D-05, DR-S-02 | Accepted | `gh pr list --repo=github.com/<owner>/<name> --head=<branch> --state=open --json number,headRefName,headRefOid,baseRefOid,isCrossRepository --limit=100`; only PRs with `isCrossRepository` false and `headRefName` equal to the branch count; 100 PRs is a STOP; names that are empty or start with `-` are a STOP; clean environment for gh (`GH_PROMPT_DISABLED=1`, `GH_NO_UPDATE_NOTIFIER=1`, `NO_COLOR=1`, no `GH_HOST`, `GH_FORCE_TTY`, `CLICOLOR_FORCE`, `GH_DEBUG`, `GH_REPO`); a time limit. Cross-repository (fork) PRs are a listed miss. |
| DR-D-06 | REQ-GAP → card I137-C3 | Whether the user can let one push go when the check could not run (gh failure, base not fetched) is the user's decision. |
| DR-D-07 | Accepted (part) | The set for rule H also holds the commits that this push sends. A record that names only a tree ID is a listed miss (removal first: no tree lookup). |
| DR-D-08 | Accepted | The stop line, step 4b and card C2 say: remove the whole record (verdicts, read-back results, counts), not only the ID. |
| DR-D-09 | Accepted | M1 gives the trade-off of a plugin hook; the absolute sentence is removed; a hook is a follow-up candidate, not this PR. |
| DR-D-10 | Accepted | M1 keeps two reasons against CI: the new head already exists; CI guards only this repository. |
| DR-D-11, DR-S-08 | Accepted | The plan gives the exact text of step 4b without the three rule IDs; a test asserts that `push-scan.md` has none of them; the `dev-core` sentence says that the check finds only the two forms and that exit 0 is no evidence that the rule was kept. |
| DR-D-12, DR-S-12 | Accepted | The fake gh answers only the expected argv and records argv; `PATH` holds only the fake gh folder and the folder of git; a "no gh" case; marker strings on gh stdout and stderr never reach the output. |
| DR-S-03 | Accepted | The script reads `platform_profile` from `.dev/config.json` in the pushed commit and in the old value; different values are a STOP; no GitHub profile in either gives exit 3 `NOT_RUN no-profile` (card I137-C1); a malformed file is a STOP. `--repo` is removed. |
| DR-S-06 | Accepted | gh stdout and stderr are captured and never printed; reasons are fixed codes. |
| DR-S-07 | Accepted | Step 5 text for 4b (with the answer of card I137-C3). |
| DR-S-09 | Accepted | "Not covered": 4b sends the branch and repository names to the GitHub API before the scan. |
| DR-S-11 | Accepted | Misses listed: records pushed by another ref and then merged cleanly; heads removed earlier; deeper or other-case `reviews/` folders and gate files outside `reviews/`. (Commits of the same push are now in the set: DR-D-07.) |
| DR-S-13 | Rejected (out of scope) | Issue #142 covers `review-report.md:91`. |
| Deep answer 4 | Accepted | `dev-review` step 5 does not change; CB-1 already lists `reviews/` as the place of state files. |
| Deep: lag of `headRefOid` after a push; graph evidence in `events.jsonl` | Accepted | Listed in M4: a `pr-head-differs` stop right after a push is run again after a short wait; graph evidence that names a PR commit after the PR exists is a record of that head and stays uncommitted. |
