# Issue #137 design review round 3 (confirmation of plan revision 4): deep and security

Both reports were written in Traditional Chinese; this is the main agent's
English summary. Target: `plan.md` revision 4, `cards-1.md` with the answers
「C1 a、C2 a、C3 a」, round-1 and round-2 files (uncommitted, base
`df18622aa38bcbca7d65bb578039eff89bfb3bc4`).

## Read-back

- Deep (`dev-reviewer`, requested `opus`/`xhigh`, role `review-deep`): the
  copy of `model_effort_readback.py` at the base, `subagent --config-base
  df18622aa38bcbca7d65bb578039eff89bfb3bc4 --floor review-scan ...` →
  `PASS model=opus tier=3 effort=xhigh expected=opus/xhigh expected_tier=3
  floor=review-scan`, exit 0; finish seen after: notification turn. Counts.
- Security (`dev-security-reviewer`, requested `opus`/`xhigh`, role
  `review-security`): same call → same `PASS` line, exit 0; finish seen
  after: notification turn. Counts.

## Deep: BLOCKED (1 MUST-FIX, 2 SHOULD-FIX, 7 NIT)

| ID | Severity | Summary |
| --- | --- | --- |
| DR3-D-01 | MUST-FIX | The `fetch-first` fix tells the main agent to run `git fetch`; REQ-011:164 says the push procedure "runs no `git fetch`" (FU-014, because `--prune` deletes refs; REQ-011:357-359), and `push-scan.md:9` and `dev-implement/SKILL.md:63` say "(no `git fetch`)". With `fetch.prune` set, a plain fetch prunes (Git documentation). Fix (a): stop and ask the user to fetch, no requirement change; (b): the user changes REQ-011 to allow `git fetch --no-prune --tags '<remote>'`. |
| DR3-D-02 | SHOULD-FIX | Step 1 (shallow, all step-6 IDs local) runs before the profile read, for every push: a project without a profile, or a push of tags only, gets exit 2, not 3 or 0; verified: an orphan tag or a single-branch clone stays missing after a plain fetch. Move the object checks after step 5, only for lines with a counted PR. |
| DR3-D-03 | SHOULD-FIX | Verified: `git log --stdin` with an empty list reads HEAD; a push of only merges would read an unrelated commit. Step 9 does not list the blank line after the marker, `--- a/…`, `--- /dev/null`, `+++ /dev/null`. Skip `log` for an empty list; list the lines; drop the path from `diff --git`. |
| DR3-D-04 | NIT | Verified: `cat-file -t <c>:.dev/config.json` gives exit 128 with the same message for a missing path and a missing commit. Use `--batch-check` (or `ls-tree`). |
| DR3-D-05 | NIT | "Checked line" means "has a profile", not "has a counted PR": a branch without an open PR would be read; fix the wording of step 7 and the 4b text. |
| DR3-D-06 | NIT | The fixed stop line "stop and ask the user; move the whole record" reads as an order to move before the answer. |
| DR3-D-07 | NIT | Step 5: say that a `pr-record` line stops the push also when the user judges it no record. |
| DR3-D-08 | NIT | Plan lines 19-20 ("uses the recommended options") and the triage row of C3 (b) are stale; Facts line 66 cites `--json commits`. |
| DR3-D-09 | NIT | `graph.json` node U does not own `.dev/followups.md`; the docstring "Output carries only counts and reason codes" and REQ-011:316 "no identity and no path" become false for `pr-records`. |
| DR3-D-10 | NIT | Test 9 has two outcomes; add fixtures for DR3-D-02 and DR3-D-03. |

Deep answers: DR2-D-01, 03, 05, 06, 08, 09, 12 fixed; 02 fixed but led to DR3-D-01/02; 07 partly; 10 superseded by C3 (a); 11 mostly. Verified forms (temporary repositories, git 2.54.0): marker followed by a blank line; `--- a/`, `--- /dev/null`, `+++ /dev/null`; `+++ b/sp ace b/q.md<TAB>`; `@@ -2 +2 @@ a`; empty files and mode-only changes; `log.showRoot=false` hides the root diff; `--end-of-options` works with `rev-list`. R-VER-2: rounds 1, 2 and 3 each had a new MUST-FIX.

## Security: BLOCKED (1 MUST-FIX, 2 SHOULD-FIX, 5 NIT)

| ID | Severity | Summary |
| --- | --- | --- |
| DR3-S-01 | MUST-FIX | Same as DR3-D-01; verified in a temporary repository: with `fetch.prune=true` and `fetch.pruneTags=true` a plain `git fetch` deleted a local-only tag and a remote-tracking branch; `--no-prune --no-prune-tags` deleted nothing. Options (a) remove `git fetch` from what the agent may do (ask the user), (b) change REQ-011 to allow one fixed form `git fetch --no-prune --no-prune-tags --no-recurse-submodules '<remote>'`. |
| DR3-S-02 | SHOULD-FIX | "No answer lets a push pass that holds the record" leaves a path: the user judges a hit a false positive. Say: no answer lets the push pass while step 4b gives exit 2, also for a hit that the user judges no record. |
| DR3-S-03 | SHOULD-FIX | Verified: `log.showRoot=false` hides the diff of a root commit; add `--root` (as step 8). |
| DR3-S-04 | NIT | As DR3-D-04; read with `git ls-tree --full-tree -z <c> -- .dev/config.json` (exit 0 and no output: no profile; one blob entry: read it; nonzero: STOP). |
| DR3-S-05 | NIT | Step 5: a PR comment "after the R-REV-9 text scan". |
| DR3-S-06 | NIT | `NOT_RUN` of exit 3 continues, `NOT_RUN` of other stops does not, and the push gate (`dev-gate/SKILL.md:83-85`) treats `NOT_RUN` as a blocker. Record `NOT_RUN no-profile (card I137-C1 (a))`, state that it is no push-gate blocker and never a pass; prefix output lines with `R-REV-9 step 4b`. |
| DR3-S-07 | NIT | Misses: a profile repository that is not the push destination; a branch without a profile whose base branch has one. Put "Step 4b does not find" outside "Not covered" (`dev-core/SKILL.md:145`). Remove plan lines 19-20. |
| DR3-S-08 | NIT | The fake gh must record only allow-listed environment keys, so a failed test does not print CI secrets. |

Security answers: DR2-S-01 fixed by removal (C3 (a)); 02 partly (DR3-S-01, 02, 05); 03, 04, 06, 07 fixed; 05 partly (DR3-S-04); 08 mostly (DR3-S-07). No leak path found in output or the gh environment. Residual risk needing the maintainer: step 4b sends the branch and repository names to the GitHub API before the ref-name scan of step 8.
