# Issue #134 design round 3, narrow confirmation (security)

Written from the hand-back in this session's context (no transcript read). [shortened] marks shortened parts.

- Reviewer: `dev-security-reviewer`, requested opus/xhigh. Read-back: `PASS model=opus tier=3 effort=xhigh expected=opus/xhigh expected_tier=3 floor=review-scan`, exit 0, after its task notification.
- Target: working tree at base `7e94bdbc251830db3481fe539c655a8f73a53ced`; `.dev/issue-134/plan.md` SHA-256 prefix `df4d01b0d895f515`, `graph.json` `bffd5e30f85fb0ad`; same before and after the review.
- Scope: DR-S-01..09, DR-D-01..03, NC-S-02..04, residual R-1, R-2, R-4, R-5, R-6 and the new text of revision 3.

## Result

All 20 earlier items resolved or decided by cards (DR-S-04 and R-2 resolved on the main-agent side; the reviewer side is R3-S-01). No MUST-FIX. DL-010, R-REV-9, R-REV-7 not loosened.

## New findings

| ID | Severity | Location | Finding | Suggested fix |
| --- | --- | --- | --- | --- |
| R3-S-01 | SHOULD-FIX | plan `:170-181`, `:187-190`, `:94-97`; `agents/dev-reviewer.md:14-30`; `graph.json:44-51` | D2 step 1 (rerun D1 as a pipeline, `merge-base`, `rev-list --merges`, `diff-tree`) and step 4 (`git grep` of removed/added strings taken from the diff) ask the reviewer for commands its agent file does not allow, and values put into commands are not checked as text (Issue #101 value rule). A wrong `M0` in the brief makes the reviewer run the same wrong blob. | The brief gives the full D1 command; the reviewer checks each value as text first and computes `git --no-replace-objects merge-base <B> <H1>` itself and compares with `M0`; any mismatch → `full`. Step 4 strings follow the Issue #101 value rule and the brief's `git grep` form, one command at a time; strings that fail the rule are not put into commands, and what they may affect is reviewed in depth and excluded from reuse. If `agents/dev-reviewer.md` changes, add it to node U `owns`. |
| R3-S-02 | SHOULD-FIX | plan `:120-128` | check 6 says `--numstat` with the same options; `-U0` implies `--patch` (git docs; tested read-only on `75429b2..7e94bdb -- CHANGELOG.md`: numstat line, blank line, then the patch). Fails closed. | Write the numstat command in full without `-U0`, e.g. `git --no-replace-objects -c core.quotePath=false diff --numstat -z --no-color --no-ext-diff --no-textconv --no-relative --ignore-submodules=none --diff-algorithm=myers --no-renames F H1 --`; output must hold numstat records only; add a test. |
| R3-S-03 | NIT | plan `:215-218` | The parenthesis that lists the merge readiness scan scope is shorter than `dev-gate/SKILL.md:29` and R-REV-9 (`SKILL.md:144`); copied into rule text it can read as narrowing. | Cite instead of listing: "keeps its full scope (`dev-gate`, merge readiness row; R-REV-9)". |

## Residual risk (reviewer's list) [shortened]

1. `diff.indentHeuristic` not fixed; add `--no-indent-heuristic` to check 6 and numstat (no false PASS; mismatch → `full`).
2. Criss-cross history: require `merge-base --all` to print exactly one line.
3. `BY_PATH` does not stop `cat <copy> | python3 -I -`; known residual like `IN_REPO`.
4. A script bug fixed later stays in the `M0` copy of older branches (property of the base-copy design).
5. `python3 -I` implies `-E`; add `-B` to avoid writing bytecode (inference).
6. Define how the 400/4096-byte limits count the `+`/`-` prefix and newline; boundary tests.
7. Missing tests for revision 3 rule sentences: bad `--objective`; path outside the character set; `Reviews/` case variants; `F` = `H1`; range of 6 lines, start 0, start > end; internal exception keeps one stdout line; argparse `SystemExit` → `BAD_ARGS`, `-h` and abbreviations (`add_help=False`, `allow_abbrev=False`); `GIT_EXTERNAL_DIFF`; `diff.srcPrefix`/`dstPrefix`/`mnemonicPrefix`; added line starting `++ `; numstat output form.
8. Rule-text test (`:275-278`) checks only "other partial reuse"; `dev-gate` step 3 (`:61-64`) general reuse sentence needs its own test.
9. A changed plan line that changes a requirement, DoD, acceptance or card answer has dependents a text search does not find; `:312-313` overstates; add: when a change touches a criterion that reused evidence depends on, the affected parts are not reused, or the form is `full`.
10. R-3 and R-11 unchanged per round-2 triage.

## Lesson candidate (reviewer) [shortened]

Same class of finding in several rounds (D1 Git command form: DR-S-03/DR-D-02, NC-S-02, R3-S-02; reviewer ability: NC-D-07, R3-S-01). Smallest fix: mark each command form in a plan as "run once (output shape)" or "unverified", and check new reviewer commands against the reviewer's agent file.

## Limits (reviewer)

No temporary repository; Git behaviour from docs and six read-only experiments on existing commits. One `git status --short` without `--no-optional-locks` may have refreshed index stat data; file hashes unchanged.
