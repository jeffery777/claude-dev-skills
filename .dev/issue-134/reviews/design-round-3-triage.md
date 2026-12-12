# Issue #134 design round 3 triage (R-REV-4, R-VER-2)

Inputs: `design-round-3-confirm-security.md`, `design-round-3-confirm-deep.md` (both read back PASS opus/xhigh after their task notifications). Target: plan revision 3 (`df4d01b0d895f515`).

Order of the questions (user rule, 2026-11-05): threat model first, then requirement, then fix; fix by deletion where possible.

| ID | Sev | Threat model | Requirement | Decision | Fix in revision 4 |
| --- | --- | --- | --- | --- | --- |
| R3-S-01 | SHOULD-FIX | yes (agent error; shell parsing of values) | REQ-012 item 4 (C3 (a)); `agents/dev-reviewer.md` limits | fix by deletion | The reviewer no longer reruns D1 (no pipeline, no blob run, no `merge-base`). Step 1 becomes commands its agent file allows, one at a time, values checked as text first: `git diff` in the fixed form of check 6 for `F H1`, `git log --merges --format=%H F..H1` (empty), `git show <H1>:.dev/<id>/graph.json`. Step 4 strings follow the Issue #101 value rule; a string that fails it is not searched, and what it may affect is reviewed in depth and not reused. D1 stays the deterministic check of the main agent. No agent-file change. |
| R3-S-02 | SHOULD-FIX | yes (parsing) | REQ-012 item 4 | fix | numstat command written in full, without `-U0`; output holds numstat records only; test. Both commands add `--no-indent-heuristic` (residual S-1). |
| R3-S-03 | NIT | yes (rule text read as narrowing, DL-010) | REQ-011 | fix | Cite instead of listing: "keeps its full scope (`dev-gate`, merge readiness row; R-REV-9)". |
| R3-D-01 | SHOULD-FIX | yes (agent error) | card I134-C4 (d) | fix | Step 1: the reviewer confirms that the report of `F` records the form `full`; for an E2 head the brief also gives the underlying `full` report and the reviewer confirms it. A `FIX_DELTA` line in the report of `F`, or no visible form → `full`. |
| R3-D-02 | SHOULD-FIX | n/a (card fidelity) | card I134-C5 (a') "open a follow-up Issue for (b)" | fix | At #134 implementation, open the follow-up Issue for (b) (text scan before posting; opening Issues is in the delegated scope) and add row FU-071 that points to it. |
| R3-D-03 | SHOULD-FIX | n/a (completeness, REQ-005, REQ-029) | `dev-plan` step 6 | fix | Search list adds `D-013`, `D-021`, the new DL/D IDs, `其他部分重用`, `未受之後任何變更影響`, `Issue #68，E2`, `reuse follows the existing R-CAP-3`. D3 adds D-013 item 4 (both languages, pointer as D-021 did) and D-021 item 2 (both languages, `historical`, superseded by the new record). |

Residual items of the reviewers:

| Item | Decision |
| --- | --- |
| S-2 `merge-base --all` | fix: D1 check 2 requires exactly one line |
| S-5 `-B` | fix: run form `python3 -I -B -` |
| S-6 / D-5 byte counting, `BAD_ARGS` line | fix: count the bytes of the line content without the `+`/`-` prefix and without the newline; `BAD_ARGS` line format `FIX_DELTA FAIL BAD_ARGS` |
| S-7 / D-6 tests | fix: add the listed tests to node U |
| S-8 `dev-gate` step 3 test | fix: add the rule-text test |
| S-9 criterion change | fix: a change of a requirement, DoD, acceptance or card answer line makes the parts that depend on it not reusable, or the form `full` |
| D-2 graph objective | fixed by the R3-S-01 fix (reviewer reads `graph.json` at `H1` itself) |
| D-3 "the author" | fix: "the main agent of the session that runs D1" |
| D-4 `git grep` form, scans in step 6 | fixed by the R3-S-01 fix; step 6 adds scans |
| D-7 "as today" | fix: state it explicitly |
| D-8 completeness-check values in the brief | fix |
| D-9 unique role (Core `workflow.md:91`) | fix: one sentence |
| D-10 savings limit when `B ≠ B0` | fix: one sentence in the savings note (inference) |
| R-EVD-3 `:157-159` | fix: cite `.dev/issue-128/plan.md:41`, mark as inference, keep "today" out of rule text |
| S-3 `BY_PATH` via `cat`, S-4 old `M0` copy, D-1 values fail closed, D-11 E2 on fix-delta | accept as residual risk (within the threat model they fail closed or have no content risk) |

## R-VER-2 re-evaluation (main agent)

Facts: round 2 and round 3 both found new blockers (SHOULD-FIX) for #134; round 3 found no MUST-FIX and no new finding in the D1 diff parsing (checks 4-8, output rule). The new findings sit in the reviewer side of D2, one Git option interaction, card fidelity and the completeness list.
Inference: the design converges; the remaining findings are bounded text fixes, one of them a design change by deletion (R3-S-01).
R-REV-4 asks for a narrow independent confirmation after fixes. Card I135-R2-C1 (c) granted one more round (round 3); a round 4 is outside that answer, so it goes on card I134-R3-C1 (`cards-2.md`).
