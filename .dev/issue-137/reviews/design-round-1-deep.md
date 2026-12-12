# Issue #137 design review round 1: deep

- Target: `.dev/issue-137/plan.md` revision 1, `cards-1.md`, `graph.json` (uncommitted, base `df18622aa38bcbca7d65bb578039eff89bfb3bc4`).
- Reviewer: `dev-reviewer`, requested `opus`/`xhigh` (role `review-deep`).
- Read-back: `git --no-replace-objects cat-file blob df18622aa38bcbca7d65bb578039eff89bfb3bc4:skills/dev-core/scripts/model_effort_readback.py | python3 -I - subagent --config-base df18622aa38bcbca7d65bb578039eff89bfb3bc4 --floor review-scan ...` → `PASS model=opus tier=3 effort=xhigh expected=opus/xhigh expected_tier=3 floor=review-scan`, exit 0; finish seen after: notification turn. Counts as the required deep review.
- Verdict: BLOCKED (1 MUST-FIX, 8 SHOULD-FIX, 1 REQ-GAP, 3 NIT). The report was written in Traditional Chinese; the summary below is the main agent's English summary of it, and the triage is in `design-round-1-triage.md`.

## Findings (summary)

| ID | Severity | Location | Summary |
| --- | --- | --- | --- |
| DR-D-01 | MUST-FIX | plan M2 rule P, card C2 | Rule P stops lawful fixes of existing records: PR #143 commit `0813854671` (after the PR existed) changed `.dev/issue-140/reviews/design-round-1-triage.md` to fix a stale pointer; PR #136 commit `9c5a41b` deleted two reports and changed the triage file. With C2 (a) there is no way out. Fix: rule P only for added files (status A; all four MR133B-01 files are A), or a rule that `reviews/` is never changed after the PR exists. |
| DR-D-02 | SHOULD-FIX | plan M2 step 6 | In a combined diff, "at least one `+`, no `-`" counts branch-side lines of a hand-resolved conflict as added. Count a merge line as added only when every column is `+`. |
| DR-D-03 | SHOULD-FIX | plan M2 steps 5-6 | Reproduced `diff.noprefix` and `diff.relative` effects; missing `--no-relative`, `--no-show-signature`, `--ignore-submodules=none --submodule=short`, explicit prefixes, `--inter-hunk-context=0`; parser must count by hunk header, skip `\ No newline`, decode or stop on quoted paths, handle the trailing TAB, work on bytes. |
| DR-D-04 | SHOULD-FIX | plan M2 step 2 | gh `commits` is cut at 100 (inference from the gh binary); compute the PR commit set locally with `git rev-list` or stop at 100; add `headRefOid` to the set. |
| DR-D-05 | SHOULD-FIX | plan M2 steps 2, 4 | `--head` matches the branch name only; fork PRs with the same name (inference) make `pr-head-differs` stop every push of `main`; `--repo` has no host (`GH_HOST`). Request `isCrossRepository`, `headRepositoryOwner`, `headRepository`; use `--repo github.com/<owner/name>`; check the repo with `REPO_RE`. |
| DR-D-06 | REQ-GAP | plan M4, card C2 | "No user answer passes" also covers gh failures (offline, not logged in, rate limit): all pushes stop. Issue scope item 3 says "removes the records or asks the user"; Core `review-and-security.md:79`, `:113`. New card: NOT_RUN without pass, or the user's own words pass one push recorded as NOT_RUN. |
| DR-D-07 | SHOULD-FIX | plan M2, M4 | Misses: a record in commit G about fix commit F of the same push; a record that names only a tree ID. Add the commits of this push to the set; list tree IDs. |
| DR-D-08 | SHOULD-FIX | card C2, plan M4 | "Do not write the commit ID" also lets a true record pass (`144502ff` `cards-4.md` lines 5-6 have no ID). The stop message, step 4b and the card must say: remove the whole record, not only the ID. |
| DR-D-09 | NIT | plan M1 | The claim that the pack has no other point is too absolute: a Claude Code plugin hook (PreToolUse) is a native option (inference). Give the trade-off or a follow-up. |
| DR-D-10 | NIT | plan M1 | The CI reason "cannot tell records before the PR" is weak (`synchronize` has `before`/`after`, inference); keep "the new head already exists" and "guards only this repository". |
| DR-D-11 | NIT | plan M3, card C1 | Draft text names R-EXH-3 where `push-scan.md` must not; write the exact step 4b text without the three IDs. |
| DR-D-12 | SHOULD-FIX | plan M5 | The fake gh answers any argv; make it answer only the expected argv, record argv, include author name/email in its JSON and assert they never appear; add the missing tests. |

Answers to the brief's points (summary): both incidents trip the planned rules (`a9ccb036`: rule P on four added files and rule H on `433b09d`, `35ae959`; `144502ff`: rule H on the plan and card lines); PR #136 `9c5a41b` also trips rule H (head `93b6e35`); PRs #139, #143 have no rule H hit; rule P hits `0813854` (false positive). The push procedure is the right place; CI conclusion holds with corrected reasons; plugin hook as a follow-up. `dev-review` step 5 should not change; the place of scan and gate records is written once in `dev-core`. Card C1 (a) sound, better decided by the script itself (`NOT_RUN no-profile`, own exit code). Card C2's premise "fixes are cheap" fails for DR-D-01; missing cards: DR-D-01, DR-D-06, DR-D-05.

Unverified (reviewer): the cut at 100 commits; fork PRs in `--head`; PreToolUse on every Bash call; `synchronize` `before`/`after`; Git trailing TAB and `GIT_DIFF_OPTS` behaviour (from Git documentation only).
