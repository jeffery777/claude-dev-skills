# Issue #134 design round 4, narrow confirmation (deep)

Written from the hand-back in this session's context (no transcript read). [shortened] marks shortened parts. Read-back after its task notification: `PASS model=opus tier=3 effort=xhigh expected=opus/xhigh expected_tier=3 floor=review-scan`, exit 0.

- Reviewer: `dev-reviewer`, role `review-deep`, requested opus/xhigh.
- Target: `.dev/issue-134/plan.md` revision 4 SHA-256 `adbbb1591a3bb768eab4d9993a47e2bcf3bf0a3bbda4b79ed7fa801320cc9cfa`, `graph.json` `bffd5e30f85fb0ad6839da90166f2d6773cf8ade3b97d66189a6be3a45c46226`; same before and after; rule files read at base `7e94bdbc…` with `git show`. No revision-3 copy, so changed lines were found from the triage and the markers.

## Confirmation [shortened]

Fixed: R3-S-02, R3-S-03, R3-D-02, R3-D-03 (line numbers checked at base), S-2, S-5, S-6/D-5, S-8, S-9, D-4, D-7, D-8, D-9, D-10. Mostly fixed: S-7/D-6 (missing rule-text test for empty output). Partly: R3-D-01 (form field undefined, R4-D-03), D-3 (`:375` still "the author"), R-EVD-3 (wrong section cited, R4-D-04). Not fixed: D-2 (tautology, R4-D-01). D-1: value checks added although the triage accepted it as residual (records differ, no conflict). Card conditions kept except "this PR" on the second layer (R4-D-01) and the `full` report check (R4-D-03).

Second-layer analysis (inference): after R3-S-01 the reviewer still covers size, ranges, line caps, path form, merge commits, the form of `F`, the finding mapping and dependents; it no longer covers "this PR" (R4-D-01), ancestry, modes, the byte caps and the form of the D1 command. Gain: no command outside the reviewer's agent file, and a wrong `M0` does not make the reviewer run a wrong blob. The plan's residual risk does not record this trade-off.

## New findings

| ID | Severity | Location | Finding | Suggested fix |
| --- | --- | --- | --- | --- |
| R4-D-01 | SHOULD-FIX | plan `:210-211`, `:126-130` | The objective check of step 1 is a tautology: `git show <H1>:.dev/<id>/graph.json` reads the graph of the `<id>` folder, which always names itself; `<id>` is not bound to this PR. A wrong `<id>` with a D1 line not run on these values (agent error) passes step 1. | Compare `<id>` with the objective in the report of `F`, and require `git diff --name-only <M0> <F> -- .dev/<id>/` to list a path. |
| R4-D-02 | SHOULD-FIX | plan `:223-229` (vs `:243-245`) | Step 4: a string that fails the value rule is not searched, but nothing says how the affected parts are found, and there is no "cannot bound → `full`"; the plan itself has many lines with `'`. | Add "when the reviewer cannot bound them, the form is `full`", or search a fragment that meets the rule. |
| R4-D-03 | SHOULD-FIX | plan `:186-187`, `:212-217`, D3, tests; base `skills/dev-review/references/review-report.md` | Step 1 needs the report of `F` to record form `full`, but no D3 place defines such a field (`review-report.md` has only `Mode:`); as listed, every `fix-delta` would fall back to `full` (fail closed). | Define a field in D3 (for example `Form: full | E2 | fix-delta` in every Merge Review record, in `review-report.md` or the `dev-gate` record fields) and a rule-text test. |
| R4-D-04 | NIT | plan `:178-179` | Cites `.dev/issue-135/plan.md` section "Deviations from R-DEL-2 transcript rule", which does not mention the plugin cache; the observation is in section "Shared design review round 1 (Issues #134 and #135)". | Cite the right section. |
| R4-D-05 | NIT | plan `:214-215`, `:141` | (a) "its agent file allows no pipeline and no script" is too wide (it allows brief-named test commands; "no pipeline" applies to completeness checks); more exact: it allows no `git cat-file` and no `python3` other than named tests. (b) "identical trees fail, because E2 covers that case" is untrue (E2 needs equal commit counts). | Narrow the wording; delete the E2 reason. |

R-VER-2 facts (reviewer): no MUST-FIX; three new SHOULD-FIX; rounds 3 and 4 both had new blockers; the `<id>` binding / reviewer side was fixed in rounds 2, 3 and 4 and each time had a new problem (NC-D-08 → D-2 → R4-D-01).

## Residual (reviewer) [shortened]

Ancestry and the D1 command form not checked by the reviewer (cheap fix: `git log --format=%H <H1>..<F>` empty, compare the D1 command values as text); the reviewer cannot count bytes (say "byte caps stay with D1"); `-U0` header lines for mode, `index`, `Binary` not named; `GIT_DIFF_OPTS` (fails closed) and `--no-replace-objects` on `log`/`show`/`merge-base`; `:375` "the author"; the brief list lacks the gate binding `M`; tests (numstat followed by a patch; rule-text tests for R3-D-01, S-9, step 4 fallback, empty output); the trade-off of R3-S-01 not in residual risk; `:18-19` still says round 4 is open although `cards-2.md` has the answer; check 5 "this PR touched the folder" can hold for a sibling objective's folder.

## Lesson candidate (reviewer) [shortened]

A binding check must compare with a source that the checked value does not decide; a fix that replaces a check names one wrong input the new check stops.
