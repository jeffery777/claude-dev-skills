# Issue #137 design review round 2: triage and R-VER-2 re-evaluation

Reports: `design-round-2-deep.md` (BLOCKED, MUST-FIX DR2-D-01),
`design-round-2-security.md` (PASS, SHOULD-FIX DR2-S-01 to 04). Both read
back `PASS` opus/`xhigh`.

## R-VER-2

Round 1 (DR-D-01) and round 2 (DR2-D-01) each reported a new MUST-FIX, and
the parser and the profile read needed fixes in both rounds. The main agent
re-evaluated the spec, the acceptance and the approach:

- Spec and acceptance: unchanged. The Issue asks for a stop on added records
  with file and line, a pass for a clean push and for a branch without an
  open PR; nothing found contradicts it.
- Approach: the defects came from three parts that the design added beyond
  the Issue: the combined-diff parse of merge commits (DR-D-02, DR2-D-03,
  DR2-D-07), the `profile-differs` comparison (DR2-D-04, DR2-D-05, DR2-S-04)
  and an autonomous removal of records (DR2-D-01, DR2-S-02). Revision 3
  removes all three: merge commits are not read (their own lines are a
  listed miss); the profiles of the old and the new commit are both used,
  never compared; on a hit the agent stops and asks the user, and a rewrite
  happens only by the user's answer under R-AUTH-3.
- Stop: DR2-D-01 is a MUST-FIX, so the main agent stops for the user with
  card I137-C2 (revised) before a round-3 design review.

## Dispositions

| ID | Disposition | Revision 3 |
| --- | --- | --- |
| DR2-D-01, DR2-S-02 | Accepted → card I137-C2 (revised) | On a rule P or H hit the main agent stops and asks the user (step 5). It never rewrites history by itself. A rewrite happens only when the user's answer directs it, under R-AUTH-3: only commits that the main agent made and the remote does not have, with the tip ID before the rewrite recorded as the restore point; the record is kept as an uncommitted file or an authorized PR comment, never deleted. No answer lets the push pass with the record in it. |
| DR2-D-02 | Accepted | The commits read are `<source>` minus the local remote IDs and minus the `baseRefOid` of each counted PR; when any ID of the step-6 list is not a local object, STOP `fetch-first` (fix: `git fetch`, start again at step 1). A hit on a commit that the main agent did not make is never rewritten. Fixture: a merge of a stale `origin/main`. |
| DR2-D-03, DR2-D-07 | Accepted (removal) | Merge commits are not read (`git log -p` without `--cc` or `-m` shows no diff for a merge). Only normal unified diffs are parsed; the parse is by hunk counts (a count omitted in the header is 1), it skips `\ No newline`, it takes the path from the `+++ b/` line (or from `diff --git` for a file with no hunk) and strips a trailing TAB, decodes a quoted path or stops, and finds the commit marker only at the start of a line outside a hunk. `GIT_DIFF_OPTS` and `GIT_EXTERNAL_DIFF` are removed from the environment. Lines added by a merge itself (an evil merge) are a listed miss. |
| DR2-D-04, DR2-S-06 (c), (d) | Accepted | Step 4b text: exit 3 (`NOT_RUN`) records step 4b as `NOT_RUN` and the procedure continues at step 6; it never counts as passed. A push with no branch line is exit 0 with `0 branch lines`. `dev-implement`: "exit 0 or 3: continue at the scan; any other result stops the push". |
| DR2-D-05, DR2-S-04, DR2-S-03 | Accepted (removal) | No `profile-differs`. The script reads the profile of each line from the new and, when there is one, the old commit, and asks GitHub for each distinct repository of the two; the counted PRs are the union. A line where neither commit has a profile is unchecked; when any branch line is unchecked the result is exit 3 with the number of unchecked lines (never exit 0), and the rules still run on the checked lines. |
| DR2-D-06, DR2-S-05 (a) | Accepted | A provider other than `github` is a STOP (as `platform_profile.py`). |
| DR2-S-05 (b), (c) | Accepted | The profile is read with `git cat-file -t` and `-p` on `<commit>:.dev/config.json` (paths from the top level); a missing path is "no profile", any other Git failure is a STOP, a non-blob is a STOP. The dry-run old value (abbreviated) is expanded to exactly one full ID of the step-6 list; zero or more than one: STOP. |
| DR2-D-12, DR2-S-06 (a), (b) | Accepted | `headRefOid` and `baseRefOid` must match the object-format ID pattern; `rev-list` gets `--end-of-options`; "100 or more" entries stop. |
| DR2-S-06 (e), (f) | Accepted | Step 5's first sentence names step 4b; the docstring says that the script writes no file. |
| DR2-S-01, DR2-D-10 | Accepted → card I137-C3 (revised) | The script computes all rule P and rule H hits it can before it decides the exit: for a branch whose gh call fails, rule P and rule H run with the set of the push's own commits and the old value. Any `pr-record` line makes the run a hit (exit 2), whatever else fails; no answer passes a hit. Card C3 (b) covers only the reason codes of a gh failure (`gh-exit`, `gh-timeout`, `gh-output`, `gh-limit`, `gh-missing`) after the main agent has tried the fixes it can make; never `fetch-first`, `pr-head-differs`, a parse STOP, `STOP error` or bad input. The answer binds the saved dry-run (its ref lines and IDs); step 4b is recorded `NOT_RUN` and the procedure continues at step 6; the answer is not committed to the PR branch. |
| DR2-D-08, DR2-S-08 (a) | Accepted (removal) | `push-scan.md` gets a separate sentence "Step 4b does not find: …", with no claim of acceptance. |
| DR2-S-08 (b), (c) | Accepted | Misses added: a fast-forward to commits already on the remote; a PR reopened; a PR opened between step 4b and step 9; a shallow repository (`git rev-parse --is-shallow-repository` true: STOP); `-g<hex>` of `git describe`. The exit-0 summary counts skipped cross-repository PRs. |
| DR2-D-09, DR2-S-07 | Accepted | Tests: a temporary bin folder with a link to `git` only, plus the fake gh; assert `shutil.which("gh")` is the fake or none; remove `GH_TOKEN`, `GITHUB_TOKEN`, `GH_ENTERPRISE_TOKEN`, set an empty `GH_CONFIG_DIR`; the fake records its environment; `GIT_DIFF_OPTS` and a header without counts in the tests; `\` escaped in output paths; the time limit is a module value that tests lower. |
| DR2-D-11 | Accepted | Test list in M5 extended. |
| Deep: plan Facts stale | Accepted | Facts updated (no `commits` field; the tried PR was merged). |
| Security suggestion: no gh call for a new ref | Not taken | Rests on an unverified GitHub behaviour; a new branch name sent to the GitHub API stays a listed item. |
