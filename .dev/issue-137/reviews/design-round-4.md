# Issue #137 design review round 4 (confirmation of plan revision 5): deep and security, with triage

Both reports were written in Traditional Chinese; this is the main agent's
English summary and triage. Target: `plan.md` revision 5 with the answers
「C1 a、C2 a、C3 a」 and 「C4 a、C5 a」 (uncommitted, base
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

## Verdicts

- Deep: PASS (1 SHOULD-FIX, 6 NIT). No new MUST-FIX: the R-VER-2 series of
  rounds 1 to 3 ends.
- Security: PASS (1 SHOULD-FIX, 6 NIT).

## Findings and dispositions (plan revision 6)

| ID | Severity | Summary | Disposition |
| --- | --- | --- | --- |
| DR4-D-01 | SHOULD-FIX | Verified: Git prints quoted `--- "a/…"` lines (non-ASCII, `"`, `\`, with a trailing TAB) and `+++ "b/…"`; step 8 lists only unquoted `--- a/`, so a clean push that changes such a path would stop with no release (C3 (a)). | Accepted: `--- "a/…"` and `+++ "b/…"` (trailing TAB removed, C-quote decoded) are known lines; tests for changed and deleted quoted paths. |
| DR4-S-01 | SHOULD-FIX | The result is judged by exit code only; a pipe (`… \| tail`) or an exit 127 or a signal could pass a STOP; "no answer" covers only exit 2. | Accepted: step 4b counts only exit 0 whose last line is the summary line, or exit 3 whose only line is the `NOT_RUN no-profile` line; the command runs alone, not in a pipeline; "no answer lets a push pass while step 4b gives any other result". Tests: unchecked line plus a gh STOP on another line → exit 2; unchecked line plus a rule P hit → exit 2. |
| DR4-D-02, DR4-S-03 | NIT | C4 (a) lets the user name how to fetch; the plan says "the agent runs no `git fetch`" absolutely; and "after the cause is fixed" does not say who fixes it. | Accepted: "the user fixes the cause (fetches, deepens the clone, fixes gh), or names the exact command that the main agent then runs; on its own the main agent gets no objects by any command and changes no credentials, tool, configuration or pack script to get past a stop; a command that can delete refs follows R-AUTH-3". Every 4b stop goes to the user. The stale `fetch-first` wording of the revision-4 header is marked superseded. |
| DR4-D-03 | NIT | "the new commits need a new commit scan" can read as after the commit. | Accepted: "each new commit gets the R-REV-9 commit scan before it is made". |
| DR4-S-04 | NIT | "Move the whole record" is only in the script output, not in step 5. | Accepted: step 5 says it (card I137-C2 (a)). |
| DR4-D-05, DR4-S-05 | NIT | `NOT_RUN` that is "no blocker" reads as a conflict with R-AUTH-5 and Core `review-and-security.md:79`. | Accepted: "step 4b does not apply to a branch whose pushed and old commits have no GitHub profile (card I137-C1 (a), the maintainer's decision; reason: no repository to ask); its `NOT_RUN no-profile` is no blocker and never a pass"; the push gate record keeps the 4b result as its own line. A missing 4b result as a gate blocker: not added (no requirement; the push procedure already lists step 4b). |
| DR4-D-07, DR4-S-06 | NIT | A config without `platform_profile` (only `commit_state`) and a top level that is not an object are not specified. | Accepted: no `platform_profile` key is "no profile"; a top level that is not a JSON object is a STOP; tests for both and for a hit on a profiled line next to an unprofiled line (exit 2). |
| DR4-D-04 | NIT | `graph-schema.md:147-151` suggests a commit ID as `--evidence`; after the PR exists such an event in `events.jsonl` would stop by rule H. | Accepted: one sentence in `graph-schema.md`: once a PR exists, an event whose evidence names a commit of the PR is not committed to the PR branch (R-EXH-3), and R-REV-9 push step 4b stops it; M4 lists it as a stop, not as a new rule. |
| DR4-D-06 | NIT | A profile repository that is not the push destination can give a `pr-head-differs` stop that waiting does not fix. | Accepted: listed in M4 and the "Step 4b does not find" paragraph (the user changes the profile or the push). |
| DR4-S-02 | NIT | `GH_*` in the fake gh allow-list can record token values. | Accepted: the fake gh records values only of a fixed key list (`GH_HOST`, `GH_REPO`, `GH_DEBUG`, `DEBUG`, `GH_FORCE_TTY`, `CLICOLOR_FORCE`, `GH_PROMPT_DISABLED`, `GH_NO_UPDATE_NOTIFIER`, `NO_COLOR`, `GH_CONFIG_DIR`, `PATH`); the test environment is built from an explicit dict. |
| DR4-S-07 | NIT | C5's "same host" inference fails when the profile repository is not the push destination. | Accepted: the "sends" sentence says that the names go to the GitHub API of the profile repository, also when the push goes to another host (card I137-C5 (a) has no host limit). |
| Deep residual: a file renamed into `reviews/` | — | With `--no-renames` it shows as a new file and stops by rule P. | Listed as a false positive in M4. |
