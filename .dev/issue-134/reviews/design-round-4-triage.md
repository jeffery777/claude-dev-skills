# Issue #134 design round 4 (narrow confirmation): triage

Written per ASD-STE100 principles; full conformance not verified.

Reports: `design-round-4-confirm-security.md` (R4-S-01 to R4-S-03) and `design-round-4-confirm-deep.md` (R4-D-01 to R4-D-05). Both count (read-back `PASS` at `opus`/`xhigh`, `floor=review-scan`, after their task notifications). Target: plan revision 4 `adbbb1591a3bb768…`, graph `bffd5e30f85fb0ad…`.

Order of judgment (R-REV-4): threat model, then requirement, then fix. All findings are agent errors in the threat model of Issue #134 (an agent that wrongly claims a narrow fix). No MUST-FIX, no requirement change, no loosening.

| Finding | Severity | Class | Disposition |
| --- | --- | --- | --- |
| R4-S-01, R4-D-01 | SHOULD-FIX | necessary fix | Fix in rev. 5, text only, commands of the reviewer's agent file: (a) compare each ID, `<id>`, each `--range`, the `<full M0>` literal and the run form in the D1 command text of the brief with the brief values and the report of `F`; (b) in its own `git diff`, any line other than `diff --git`, `index`, `---`, `+++`, `@@`, `+`, `-`, `\`, a path without hunks, or no hunk → mismatch; (c) `<id>` equals the objective that the report of `F` names, and `git diff --name-only <M0> <F> -- .dev/<id>/` lists at least one path (replaces the tautological graph check, D-2); (d) `git log --format=%H <H1>..<F>` prints nothing. The byte caps stay with D1; residual risk records that the reviewer does not count bytes. |
| R4-D-02 | SHOULD-FIX | necessary fix | Fix in rev. 5: step 4 adds "when the reviewer cannot bound the parts that such a string may affect, the form is `full`" (as S-9). |
| R4-D-03 | SHOULD-FIX | necessary fix | Fix in rev. 5: D3 defines the field `Form: full | E2 | fix-delta` in every Merge Review record (`skills/dev-review/references/review-report.md`), with a rule-text test. |
| R4-S-02 | NIT | worth improving | Fix in rev. 5: "a report of `F` that records form `fix-delta`, or no visible form". |
| R4-S-03, R4-D-05 (b) | NIT | worth improving | Fix in rev. 5: delete "because E2 covers that case". |
| R4-D-05 (a) | NIT | worth improving | Fix in rev. 5: "its agent file allows no `git cat-file` and no `python3` other than the test commands named in the brief". |
| R4-D-04 | NIT | worth improving | Fix in rev. 5: cite section "Shared design review round 1 (Issues #134 and #135)" of `.dev/issue-135/plan.md`. |
| Residual items of both reports | — | — | Fix in rev. 5 where they are one line (`--no-replace-objects` on `merge-base`, `log`, `show`; the `dev-review` step 2 head form of `git grep`; `[0-9]` digits; function-context text after hunk headers with a test; rule-text test for empty output = FAIL; numstat followed by a patch; `:375` "the author"; gate binding `M` in the brief list; `:18-19` round-4 status; the trade-off of R3-S-01 in residual risk); bytes of a non-UTF-8 line or a CR: D1 counts raw bytes (definition in rev. 5); `light` objectives without `graph.json`: no longer applies, because the graph read is removed; others stay residual (`GIT_DIFF_OPTS` fails closed; a sibling objective's folder in the same PR). |

## R-VER-2 re-evaluation

Facts: rounds 3 and 4 both reported new blockers (SHOULD-FIX); the reviewer-side second layer was fixed in rounds 2, 3 and 4 and each time had new problems (NC-D-08 → D-2 → R4-D-01). Result (inference): the spec and the acceptance criteria stand; D1 (the deterministic check) had no new finding in rounds 3 and 4. The method of the second layer changes from "patch each gap" to "bind each value to a source that the checked value does not decide" (lesson candidate of R4-D-01), and the cases that it no longer covers go into residual risk. No MUST-FIX, requirement change or loosening, so R-VER-2 does not stop the work; the user decides whether a fifth design round runs (card I134-R4-C1), because the answer to I134-R3-C1 (a) approved implementation only after round 4 passed.
