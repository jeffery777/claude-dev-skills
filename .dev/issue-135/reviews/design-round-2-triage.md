# Narrow confirmations of revision 2: triage (Issues #134 and #135)

Written per ASD-STE100 principles; full conformance not verified.

Reports (this folder): `design-round-2-confirm-security.md` (NC-S-01 to
NC-S-04) and `design-round-2-confirm-deep.md` (NC-D-01 to NC-D-11). Both
count (read-back `PASS` at `opus`/`xhigh`, `floor=review-scan`, exit 0).
Order of judgment (R-REV-4): threat model, requirement, fix. Every finding
is in the threat model (agent or host errors, parsing bugs). Each fix below
is in revision 3 of the plan named.

| Finding | Severity | Class | Disposition (revision 3) |
| --- | --- | --- | --- |
| NC-S-01, NC-D-06 | MUST-FIX / SHOULD-FIX | necessary fix (deletion) | #135 Facts restated without transcript values; section "Deviations from R-DEL-2 transcript rule"; the round-1 report files carry an "extracted" note; M1 and M2: a notification found only in a transcript file is no finish, M2 reads the child only with the session tool |
| NC-S-02 | SHOULD-FIX | necessary fix | #134 D1 check 6: three path sets equal, no context lines, `--inter-hunk-context=0 --no-renames`, `GIT_DIFF_OPTS` unset; tests added |
| NC-S-03, NC-D-08 | SHOULD-FIX | necessary fix | #134: `<id>` pattern; `diff-tree M0 F -- .dev/<id>/` not empty; case-insensitive exclusions; the reviewer checks `<id>` against the PR's graph objective |
| NC-S-04 | SHOULD-FIX | necessary fix | #134 D2 step 6: open findings of every counted review since `F`; named parts reviewed in depth, not reused |
| NC-D-01 | SHOULD-FIX | necessary fix | #135 M1 step 1: re-arm only while the host shows the run, at most three check-ins, then the user and a stop (R-AUTH-5) |
| NC-D-02 | SHOULD-FIX | necessary fix | #135 M1: one check-in at a time per waited dispatch |
| NC-D-03 | SHOULD-FIX | necessary fix | #135 M2 upkeep: node V writes a tested-host record into REQ-017, re-tested on the REQ-009 trigger by the maintainer |
| NC-D-04 | SHOULD-FIX | necessary fix | #135: one M2 sentence in the started-session text of R-DEL-2 (`skills/dev-core/SKILL.md:176`) |
| NC-D-05 | SHOULD-FIX | necessary fix | #135 node V: T1 during a pending background dispatch, T1b only when needed, T2 record line; pass needs a check-in that started a turn and the T2 line; tests for the record line, the headless and never-in-record sentences |
| NC-D-07 | SHOULD-FIX | necessary fix | #134 D1: `--range` arguments, no ranges file; the brief gives every counted report since `F` |
| NC-D-09 | NIT | worth improving | #134 run form names both cases (another project, plugin-cache load) |
| NC-D-10 | NIT | necessary fix | #135 graph: REQ-017 added to the objective and node U |
| NC-D-11 | NIT | necessary fix | Both plans: co-change rule 2 names every record that carries the quote |
| S-2 (deep, unverified suspicion) | — | answered | #135 Facts: the finish used was the harness task notification in this session's context, `<task-id>` equal to the agent ID of the dispatch result |
| S-1 (deep, unverified suspicion) | — | marked | #135 M1 step 1 marks the premise as observed once and unverified in general |
| Residual items of both reports (R-1, R-2, R-4, R-5 by NC-D-07, R-6 by NC-D-09; DL-013, REQ-012, `source-map.md` in D3; other R-CAP-3 conditions; "Issue #68, E2"; REQ-009 in the search list; each pending dispatch in the wait line; bilingual decision record) | below threshold | worth improving | Fixed in revision 3 |
| Residual items kept (R-3 `B` wording at implementation; R-7 only the session-only form of `CronCreate`; R-8 cost; R-9 a separate allowed use of the session tool, stated at implementation; R-10; R-11 shallow clone fails closed; M2 30-minute time depends on when the orchestrator sees the turn end; a tool that blocks in the turn: none found in Discover) | below threshold | keep as is, residual risk | Recorded here |

## R-VER-2 re-evaluation (two consecutive rounds with new blockers)

Round 1 had new blockers (MUST-FIX), and the confirmation of revision 2 had a
new one (NC-S-01). R-VER-2 asks the main agent to re-evaluate the spec, the
acceptance criteria and the approach (R-RIG-4), and to stop for the user with
a card on a `MUST-FIX`.

- Spec and acceptance (inference): no finding showed a wrong premise in the
  Issues or the cards. The findings of the confirmation were lost card
  conditions (NC-D-01, NC-D-02, NC-D-08), hardening details of D1 (NC-S-02,
  NC-S-03), missing records or tests (NC-D-03, NC-D-05, NC-D-10, NC-D-11) and
  one data-rule breach of the main agent (NC-S-01). The acceptance criteria
  stay.
- Approach (inference): the same mechanism (D1 diff parsing) needed fixes in
  both rounds (DR-S-03 / DR-D-02, then NC-S-02). Its remaining risk is in
  code, which the implementation review checks with tests. The approach
  stays.
- The MUST-FIX NC-S-01 is fixed by deletion. The stop card is
  `.dev/issue-135/cards-2.md` (card I135-R2-C1, shared by both Issues).
