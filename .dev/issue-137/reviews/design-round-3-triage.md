# Issue #137 design review round 3: triage and the third R-VER-2 re-evaluation

Reports: `design-round-3.md` (deep BLOCKED, security BLOCKED, the same
MUST-FIX). Both read back `PASS` opus/`xhigh`.

## R-VER-2

Rounds 1, 2 and 3 each reported a new MUST-FIX. Round 3's MUST-FIX
(DR3-D-01 = DR3-S-01) came from the fix of DR2-D-02 in revision 3: the
`fetch-first` stop told the main agent to run `git fetch`, which REQ-011
excludes from the push procedure (FU-014: a fetch can prune local refs;
verified by the security reviewer with `fetch.prune` and `fetch.pruneTags`).

Re-evaluation:

- Spec and acceptance: unchanged; no finding contradicts the Issue.
- Pattern: each MUST-FIX was an interaction of a design addition with an
  existing pack rule (dev-review/R-EXH-2 coherence in round 1, R-AUTH-3 in
  round 2, REQ-011 in round 3). Inference: the remaining risk sits where the
  script asks the agent to act; revision 5 removes every action from the
  script's fixes: the script only stops, and every stop goes to the user or
  is fixed by waiting (`pr-head-differs`).
- Approach: revision 5 removes `git fetch` and moves all object checks
  after the PR lookup, so that a branch without an open PR, a project
  without a profile and a push of tags only never meet them.
- Stop: a MUST-FIX remains until the user answers card I137-C4, so the
  main agent stops for the user. Card I137-C5 asks the user to accept a
  residual risk that only the user can accept (DR3-S review answer 3).

## Dispositions

| ID | Disposition | Revision 5 |
| --- | --- | --- |
| DR3-D-01, DR3-S-01 | Accepted → card I137-C4 | Recommended (a): the agent runs no `git fetch`; `objects-missing` and `shallow` stop and go to the user. |
| DR3-D-02 | Accepted | Shallow and object checks run only for a line with a counted PR, after the PR lookup (M2 step 5). The all-step-6-IDs check is removed: `^<baseRefOid>` with `baseRefOid` local excludes merged main commits (DR2-D-02 case), and a lag of `baseRefOid` stays a listed false positive. |
| DR3-D-03 | Accepted | No `git log` for an empty list; parser lists the blank line, `--- a/`, `--- /dev/null`, `+++ /dev/null`; the path only from `+++ b/`. |
| DR3-D-04, DR3-S-04 | Accepted | Profile read with `git ls-tree --full-tree -z` and `git cat-file blob`. |
| DR3-D-05 | Accepted | Only lines with a counted PR are read; step 4b text says "for each branch that has one". |
| DR3-D-06 | Accepted | Fixed line: "stop and ask the user; a move that the user directs moves the whole record …". |
| DR3-D-07, DR3-S-02 | Accepted | Step 5: no answer lets a push pass while step 4b gives exit 2, also for a `pr-record` line that the user judges to be no record. |
| DR3-D-08, DR3-S-07 (stale text) | Accepted | Plan header sentence removed; Facts corrected; the C3 (b) row of `design-round-2-triage.md` is superseded by the answer C3 (a) (the plan header says so; the round-2 triage stays as written history). |
| DR3-D-09 | Accepted | `.dev/followups.md` added to node U `owns`; the docstring and REQ-011:316 sentence limited to `verify`. |
| DR3-D-10 | Accepted | Test 9 split; DR3-D-02 and DR3-D-03 fixtures added. |
| DR3-S-03 | Accepted | `--root` in the diff command; test with `log.showRoot=false`. |
| DR3-S-05 | Accepted | "after the R-REV-9 text scan". |
| DR3-S-06 | Accepted | Exit 3 recorded as `NOT_RUN no-profile (card I137-C1 (a))`, never a pass and no push-gate blocker; one sentence in the `dev-gate` push gate; output lines start with `R-REV-9 step 4b:`. |
| DR3-S-07 (misses, placement) | Accepted | Two misses added; "Step 4b does not find" is a separate paragraph after "Not covered", with no claim of acceptance. |
| DR3-S-08 | Accepted | The fake gh records only allow-listed environment keys. |
| Security answer 3 (names sent before the scan) | → card I137-C5 | Only the user can accept a residual risk. |
