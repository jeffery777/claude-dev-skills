# Issue #134 design round 3, narrow confirmation (deep)

Written from the hand-back in this session's context (no transcript read). [shortened] marks shortened parts. Read-back after its task notification: `PASS model=opus tier=3 effort=xhigh expected=opus/xhigh expected_tier=3 floor=review-scan`, exit 0.

- Reviewer: `dev-reviewer`, role `review-deep`, requested opus/xhigh.
- Target: working tree at base `7e94bdbc251830db3481fe539c655a8f73a53ced`; `.dev/issue-134/plan.md` SHA-256 `df4d01b0d895f5151cffb3f99f727b8d8990cc6a041524e6afa8ecf25a85f8d8`, `graph.json` `bffd5e30f85fb0ad6839da90166f2d6773cf8ade3b97d66189a6be3a45c46226`; same before and after.

## Result

All #134 findings of rounds 1 and 2 and the round-2 residual items resolved or decided by cards [table shortened]. No new finding on the D1 diff parsing (checks 4-8, output rule, run form). Three new SHOULD-FIX, no MUST-FIX.

## New findings

| ID | Severity | Location | Finding | Suggested fix |
| --- | --- | --- | --- | --- |
| R3-D-01 | SHOULD-FIX | plan `:177`, `:171-173`, `:314-315`; `cards-1.md:114` | Step 1 does not check that the report of `F` is a `full` review (or an E2 on a `full`). An agent error that passes a fix-delta head as `F` lets the cumulative cap of C4 (d) be bypassed (cumulative change up to twice the cap; evidence stacked). Agent error = in threat model. | Step 1: confirm the report of `F` records form `full`; for E2, the brief also gives the underlying `full` report and the reviewer confirms it. A report with a `FIX_DELTA` line, or form not visible → `full`. |
| R3-D-02 | SHOULD-FIX | plan `:39-40`, `:54`, `:156-157`, `:246-247`; `cards-1.md:128`, `:15` | Card I134-C5 (a') says "open a follow-up Issue for (b)"; the plan only adds row FU-071, without a reason. | Open the follow-up Issue as well (external write under the main agent's authority rules), or record why an FU row replaces it and ask the user. |
| R3-D-03 | SHOULD-FIX | plan `:280-287`, `:241-245` | The search list has no translated strings and misses line-wrapped sentences; D3 does not list D-013 item 4 (zh `docs/design-proposal.md:370`, en `:1841-1846`) and D-021 item 2 (en `:2372-2373`, zh `:493`), which still state general partial reuse. | Add `D-013`, `D-021`, the new DL/D IDs, zh strings (`其他部分重用`, `未受之後任何變更影響`, `Issue #68，E2`) and an unwrapped fragment (`reuse follows the existing R-CAP-3`). D3: pointer in D-013 item 4 (both languages) as D-021 did; D-021 item 2 (both) `historical`, superseded by the new record. |

R-VER-2 facts given by the reviewer: no new MUST-FIX; no new D1 parsing finding; chaining had NC-S-04 in round 2 and R3-D-01 now.

## Card condition map [shortened]

All conditions of I134-C1..C5 kept, except: C4 (d) "evidence always from `F`" / "reviewer compares with the `full` report" → R3-D-01; C5 (a') "follow-up Issue" → R3-D-02.

## R-EVD-3

`:157-159` "as the child sessions of this repository do today (NC-D-09)": true, but cites a review finding, not the primary source (`.dev/issue-135/plan.md:329`, `.dev/issue-128/plan.md:41`); "today" is a generalization, mark as inference and keep it out of rule text.

## Residual risk (reviewer's list) [shortened]

1. `--range` / `--objective` values are not checked as command text first (fail closed in the threat model).
2. NC-S-03 binding compares brief with brief; the reviewer should read the report title of `F` and `git show <H1>:.dev/<id>/graph.json` itself.
3. "the author" (`:212`, `:310`) undefined; say "the main agent of the session that runs D1".
4. D2 step 4 has no `git grep` command form; step 6 says "every review" but not scans.
5. Byte counting of the 4096/400 limits and the exact `BAD_ARGS` line format undefined.
6. Missing tests: `F` = `H1`; 40-hex non-commit; bad `<id>`; bad path characters; range > 5 lines or start > end; exception → one FAIL line; `BAD_ARGS` exit 2; hunk header without counts (`@@ -a +c @@`); identical trees → zero hunks PASS (vacuous); rule-text tests for other projects → `full`, acceptance 1 record field, chaining, empty output rule.
7. "as today" in `:169`, `:294`: state it explicitly.
8. The fix-delta brief list (`:171-176`) lacks the completeness-check values step 5 needs.
9. The unique role of D1/D2 (Core `workflow.md:91`) not stated.
10. Savings limit: after `F`, if the target branch moves (`B ≠ B0`), fix-delta is not available (inference: frequent with parallel merges).
11. E2 on top of fix-delta not mentioned (no content risk).

## Lesson candidates (reviewer) [shortened]

1. Card conditions lost in a third round (NC-D-01, NC-D-02, NC-D-08; R3-D-02, R3-D-01): map each condition of each chosen option to a sentence or check.
2. Search lists miss translations and wrapped phrases (DR-D-04, NC-D-11, R3-D-03): add a zh fragment and an unwrapped fragment per affected text.

## Limits (reviewer)

Core files read in part; no temporary repository; one `git status --porcelain` without `--no-optional-locks` may have refreshed index stat data; hashes unchanged.
