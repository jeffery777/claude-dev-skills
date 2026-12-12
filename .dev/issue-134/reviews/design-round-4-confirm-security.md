# Issue #134 design round 4, narrow confirmation (security)

Written from the hand-back in this session's context (no transcript read). [shortened] marks shortened parts. Read-back after its task notification: `PASS model=opus tier=3 effort=xhigh expected=opus/xhigh expected_tier=3 floor=review-scan`, exit 0.

- Reviewer: `dev-security-reviewer`, role `review-security`, requested opus/xhigh.
- Target: `.dev/issue-134/plan.md` revision 4 SHA-256 `adbbb1591a3bb768eab4d9993a47e2bcf3bf0a3bbda4b79ed7fa801320cc9cfa`, `graph.json` `bffd5e30f85fb0ad6839da90166f2d6773cf8ade3b97d66189a6be3a45c46226`; same before and after. Rule files read at base `7e94bdbc251830db3481fe539c655a8f73a53ced` with `git show`.

## Confirmation [shortened]

R3-S-02 resolved and run once read-only on `75429b2..7e94bdb` (numstat: NUL-terminated records only; `-U0` form: headers, hunk headers (7 of 14 with function context), 666 `+`, 5 `-`, no context; counts equal). S-5 tested (`<stdin>`, isolated, no bytecode). R3-S-03, R3-D-01, R3-D-02, R3-D-03, S-2, S-6, S-8, S-9, D-3, D-7..D-10, R-EVD-3 resolved. R3-S-01: executable now; coverage gap → R4-S-01. D-2 and D-4 partly resolved.

## New findings

| ID | Severity | Location | Finding | Suggested fix |
| --- | --- | --- | --- | --- |
| R4-S-01 | SHOULD-FIX | plan `:207-217`, `:188-191`, `:373-387` | After R3-S-01 the reviewer no longer reruns D1, and step 1 does not (a) compare the values and run form in the D1 command text with the brief values, (b) treat type/mode/binary header lines, a path without hunks or no hunk at all in its own `git diff` as a mismatch, (c) bind `<id>` to this PR (every folder's graph names its own objective), (d) check that `F` is an ancestor of `H1`. A stale or wrong D1 PASS line (agent error, in the threat model) could let a head that fails checks 3-5 reach `fix-delta`. Bounded (content lines still reviewed; merge readiness scan reads each patch); not a Core relaxation. | Text only, no new command kinds: (a) compare each ID, `<id>`, each `--range` and the `<full M0>` literal (equal to `--recorded-merge-base` and to M0 in the report of `F`) and the run form in the D1 command text; (b) any line other than `diff --git`, `index`, `---`, `+++`, `@@`, `+`, `-`, `\`, a path without hunks, or no hunk → mismatch; (c) `<id>` equals the objective in the report of `F`; optional (d) `git log --format=%H <H1>..<F>` empty and `git diff --name-only <M0> <F> -- .dev/<id>/` lists a path. Or by deletion: record in residual risk that the reviewer side relies on the main agent's D1 line for checks 1-4 and the folder binding, for the user to accept. |
| R4-S-02 | NIT | plan `:215-217` | "A report of `F` with a `FIX_DELTA` line … → `full`" also hits `full` reports that record the precondition result; fails closed but breaks consecutive fix-delta (card C4 (d)). | "a report of `F` that records form `fix-delta`, or no visible form". |
| R4-S-03 | NIT | plan `:141` | "identical trees (no hunk) fail, because E2 covers that case": E2 needs equal commit counts; an empty commit or a commit and its revert give equal trees with other counts. Fails closed; wrong reason. | Delete "because E2 covers that case". |

No loosening of R-REV-9, R-REV-7, DL-010 or Core exact-head. No injection path found. No private data in the targets.

## Residual (reviewer) [shortened]

Step 4 should cite the `dev-review` step 2 head form of `git grep`; strings that fail the value rule → search a fragment or `full` (18 plan lines hold `'`); the reviewer cannot unset `GIT_DIFF_OPTS` (fails closed); `git --no-replace-objects` on the main agent's `merge-base` and the reviewer's `log`/`show`; `<start>-<end>` ASCII digits only; parser accepts function-context text after hunk headers (test); rule-text test for empty output = FAIL; numstat test for non-record content; byte counting for non-UTF-8 or CR; a `light` objective without `graph.json` is always `full`.

## Lesson candidate (reviewer) [shortened]

Reviewer-side coverage recurred (DR-S-04 → NC-D-07 → R3-S-01 → R4-S-01): when a fix deletes a check, the triage lists the cases that check covered and who covers each now, or records it as residual.
