# Issue #137 design review round 2: deep

- Target: `.dev/issue-137/plan.md` revision 2, `cards-1.md` (C1-C3), round-1 reports and triage (uncommitted, base `df18622aa38bcbca7d65bb578039eff89bfb3bc4`).
- Reviewer: `dev-reviewer`, requested `opus`/`xhigh` (role `review-deep`).
- Read-back: the copy of `model_effort_readback.py` at the base, `subagent --config-base df18622aa38bcbca7d65bb578039eff89bfb3bc4 --floor review-scan ...` → `PASS model=opus tier=3 effort=xhigh expected=opus/xhigh expected_tier=3 floor=review-scan`, exit 0; finish seen after: notification turn. Counts.
- Verdict: BLOCKED (1 MUST-FIX, 4 SHOULD-FIX, 7 NIT). Round-1 status: DR-D-01, 02, 04, 05, 07, 08, 09, 10, 11 fixed; DR-D-03, 06 partly; DR-D-12 text fixed, effect partly. The report was written in Traditional Chinese; this is the main agent's English summary.

| ID | Severity | Summary |
| --- | --- | --- |
| DR2-D-01 | MUST-FIX | "Remove the whole record from the commits that the push sends" is a history rewrite (Core `authorization-and-stops.md:21` lists history/ref overwrite as destructive); the text does not send it to R-AUTH-3 (intent, exact target, preview, restore point; never rewrite commits the agent did not make). |
| DR2-D-02 | SHOULD-FIX | Verified in a temporary repository: when the local `origin/main` is behind and is merged into the PR branch, main commits stay in `<source> ^<local remote IDs>`; every squash commit of this repository adds 3 to 6 `reviews/` files, so rule P stops and step 5 tells the agent to rewrite main commits. Fix: `fetch-first` STOP, never rewrite commits the agent did not make; fixture. |
| DR2-D-03 | SHOULD-FIX | Verified: `--cc -U0` prints wrong hunk counts for a merge that deletes a file (`+1,18446744073709551615`, body of 2 lines) and for an octopus merge; a count-based parser always stops on such a merge. |
| DR2-D-04 | SHOULD-FIX | What follows exit 3 and a C3 (b) `NOT_RUN` is not written (step 5 treats `NOT_RUN` of steps 3/6a as "no push"; the push gate needs a passed scan; `dev-implement` "a stop stops the push"). A push of only tags gives a wrong `no-profile`. |
| DR2-D-05 | SHOULD-FIX | `profile-differs` is a dead end under C3 (a) (first profile, renamed repository, removed profile); card C3 does not list it. Fix by removal: query every distinct repository of the old and the new commit and take the union. |
| DR2-D-06 | NIT | A non-github provider is both STOP and `NOT_RUN` in the plan; prefer STOP (as `platform_profile.py:81-82`). |
| DR2-D-07 | NIT | Parser forms not listed: blank line after the commit marker; `index`, mode and combined mode lines; octopus `@@@@`; context text after `@@`; unquoted paths with ` b/` (split in equal halves); commit marker only at line start in header state (binary content can hold it); `GIT_DIFF_OPTS` overrides `-U0` (remove it from the environment). |
| DR2-D-08 | NIT | The "Not covered" paragraph of `push-scan.md` claims user acceptance; no card asks for it. |
| DR2-D-09 | NIT | git and gh in one folder (CI runner, Homebrew): the "missing gh" test finds the real gh; use a temporary folder with a git link; record the environment in the fake gh. |
| DR2-D-10 | NIT | C3 (b) is too wide (self-fixable stops such as `fetch` and `pr-head-differs`), and a gh failure of one branch ends before another branch's hits are computed. |
| DR2-D-11 | NIT | Missing tests: malformed configs, bad branch names, several branches, tags only, missing `baseRefOid`, regex bounds, path escapes, no traceback, DR2-D-02/03/05 cases; a shorter time limit in tests. |
| DR2-D-12 | NIT | Check `headRefOid`/`baseRefOid` with `ID_RE` before they go into `git rev-list`. |

Answers (summary): the PR set `git rev-list <headRefOid> ^<baseRefOid>` is correct when the base moved; after a merge of main it can include main commits when `baseRefOid` lags (timing unverified); the step 4b text has none of the three IDs and describes rules P and H accurately; card C1 (a) sound with DR2-D-04/05/06; C2 (a) sound for the agent's own commits once rewriting follows R-AUTH-3; C3 (b) only after narrowing. Plan Facts lines 63-65 are stale (`commits`, `--state open`).
