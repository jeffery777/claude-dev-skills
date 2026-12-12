# Issue #137 design review round 1: security

- Target: `.dev/issue-137/plan.md` revision 1, `cards-1.md`, `graph.json` (uncommitted, base `df18622aa38bcbca7d65bb578039eff89bfb3bc4`).
- Reviewer: `dev-security-reviewer`, requested `opus`/`xhigh` (role `review-security`).
- Read-back: `git --no-replace-objects cat-file blob df18622aa38bcbca7d65bb578039eff89bfb3bc4:skills/dev-core/scripts/model_effort_readback.py | python3 -I - subagent --config-base df18622aa38bcbca7d65bb578039eff89bfb3bc4 --floor review-scan ...` → `PASS model=opus tier=3 effort=xhigh expected=opus/xhigh expected_tier=3 floor=review-scan`, exit 0; finish seen after: notification turn. Counts as the required security review.
- Verdict: PASS (security), with SHOULD-FIX DR-S-01 to DR-S-06 and NIT DR-S-07 to DR-S-13. The report was written in Traditional Chinese; the summary below is the main agent's English summary of it, and the triage is in `design-round-1-triage.md`.

## Findings (summary)

| ID | Severity | Location | Summary |
| --- | --- | --- | --- |
| DR-S-01 | SHOULD-FIX | plan M2 step 5 | Reproduced: with `diff.relative=true` and a run from a subfolder, `git log -p` hides changes outside the folder (7 `.dev/` files became 0); `diff.noprefix=true` drops the `b/` prefix. Add `--no-relative --src-prefix=a/ --dst-prefix=b/ --no-show-signature`; tests with these settings. |
| DR-S-02 | SHOULD-FIX | plan M2 step 2 | `gh pr list --repo <repo>` does not fix the host (`GH_HOST` chooses it); branch or owner names may start with `-`. Use `--repo=github.com/<owner>/<name>` and `--head=<branch>`; reject empty or `-` names; clean gh environment; timeout. |
| DR-S-03 | SHOULD-FIX | plan M3, card C1 | `<repo>` read by the main agent from the working tree; a removed or wrong profile on the branch skips 4b silently. The script reads the profile itself from the commits; differing values stop; "no profile" is a separate result, not exit 0. |
| DR-S-04 | SHOULD-FIX | plan M2 step 2 | gh fetches `commits(first: 100)` (string in the gh binary; inference that the list is cut at 100); a PR with 100 to 249 commits loses its newest commits. Options: stop at 100; GraphQL with paging; or compute locally with `git rev-list <headRefOid> ^<baseRefOid>`. Also the `--limit` of PRs. |
| DR-S-05 | SHOULD-FIX | plan M2 step 4 | `--head` does not take `<owner>:<branch>` (gh help); fork PRs with the same branch name are listed (inference); `pr-head-differs` would then stop every push of `main`. Check `headRefName`, `isCrossRepository`, `headRepository`. |
| DR-S-06 | SHOULD-FIX | plan M2 step 7 | gh stdout carries author emails and names; gh stderr can carry host, URL, account. Capture all, print nothing of it, fixed reason codes only; tests with marker strings. |
| DR-S-07 | NIT | plan M4 | Step 5 text for 4b: no answer passes a 4b stop; "check could not run" stops: fix the environment and start again at step 1. |
| DR-S-08 | NIT | plan M3 | The R-EXH-3 sentence must not read as complete detection; exit 0 is no evidence that the rule was kept. |
| DR-S-09 | NIT | plan M1 | 4b sends the branch and repo names to the GitHub API before the scan; add to "Not covered". |
| DR-S-10 | NIT | plan M2 step 6 | Parser details: binary content decode, quoted paths, a content line `++ b/x`, control characters in paths, `-h` exit 0. Parse bytes by hunk counts; escape output; tests. |
| DR-S-11 | NIT | plan M4 | More misses: records pushed via another ref then merged; old heads removed by a force push; commits of the same push; `reviews/` deeper or other case (`.dev/issue-78-relay-edges/t2/review-1.md`, `.dev/issue-1-phase1/gate-commit.md`). |
| DR-S-12 | NIT | plan M5 | Tests: `PATH` only the fake gh folder and the git folder, so the real gh is never called; a "no gh" case. |
| DR-S-13 | NIT (unrelated) | `skills/dev-review/references/review-report.md:91` | Existing R-VER-2 citation; this is Issue #142. |

Answers to the brief's points: card I137-C1 agree with (a) on three conditions (the script decides "no profile" deterministically, from commits; a separate "not applicable" result, never recorded as passed; a malformed config stops); card I137-C2 agree with (a) for rule P and H hits, once DR-S-04, DR-S-05 and DR-S-10 keep "could not run" stops from blocking forever. REQ-022 item 2: `push-scan.md` has none of the three IDs at the base; add a test like `tests/test_fix_delta_rules.py:197-208`.

Unverified (reviewer): pflag value handling of `--head -x`; fork PRs in `--head`; the cut at 100 commits; colored JSON with `CLICOLOR_FORCE`/`GH_FORCE_TTY`; update checks; real `gh pr list` not run.
