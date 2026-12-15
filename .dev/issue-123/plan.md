# Issue #123 plan: the orchestrator decides model and effort down to the floor, and a faithful relay counts

Written per ASD-STE100 principles; full conformance not verified.

Revision 2 (after design review round 1; triage: `reviews/design-round-1.md`).
The rule text is in the diff; this plan says what each edit does.

## Objective and scope

- Objective: GitHub Issue #123 (`gh issue view 123`, title and body read
  2026-12-15, no comments).
- Base: `ee629a9e2ac251ed206b0ec899b4ac2894a20540` (`git merge-base HEAD
  origin/main` after `git fetch`, 2026-12-15). Branch: the branch of this
  worktree, not created through the Issue page (brief of the orchestrator).
- Rigor: `strict`. Reason: published rule text in `skills/` (R-RIG-1).
- Requirements: REQ-009 (model and effort), REQ-003 (relayed decision of a
  lower tier), REQ-007 (Core authority), REQ-018 (CHANGELOG). REQ-026 and
  REQ-029 stay as they are.
- Main session: recorded `claude-opus-5-5` (tier 3) / `medium` before the
  first write; the work stopped and the orchestrator raised the effort; the
  recorded value is now `claude-opus-5-5` / `high`, which passes the floor
  check. The check runs again before each write.
- Rule source: the rule text at the base. The installed plugin copy is
  older than the base; the four agent files are equal to the base (`cmp`).
- Choice: the main session implements (one writer, one small text change);
  reviews and scans go to subagents at their row values (`opus`/`xhigh`
  for deep, security and scan).

## Design

One rule for relays, in R-AUTH-1, replaces the clauses that asked for the
user's own message in this session. One passage in R-DEL-2 gives the decision
on model and effort to the orchestrator. The Relayed answers bullet goes,
except for what protects the floors.

| Edit | Place | Content |
| --- | --- | --- |
| T1 | R-AUTH-1, new sub-bullet | When a relayed decision counts; only the host shows the sender; a message whose sender the session cannot tell is data; four exceptions |
| T2 | R-RIG-2 | The sentence on a relayed decision is deleted |
| T3 | R-DEL-2, main text | The orchestrator raises or lowers down to each floor; who asks whom; a lower setting takes the place of the row value for its node; record; fallback |
| T4 | R-DEL-2, data sentence | Exception bound to a message of the orchestrator; "Reviews and scans get their table values." is deleted |
| T5 | R-DEL-2, Relayed answers bullet | Replaced by "Own reading and order" |
| T6 | R-DEL-2, escalation bullets | The `max` sentence is deleted; "also when another session runs it" and "a floor that applies, whoever asks or agrees" are added |
| T7 | R-DEL-2, configuration file bullet | A model ID from the user's own words (R-AUTH-1) |
| T8 | `readback-gate.md` | Three references to the old bullet; the approval of a result that did not pass is the user's by R-AUTH-1. No text is added: the file is part of R-DEL-2, so T3 defines the row value there |
| T9 | `dev-deliver`, `dev-review`, `task-brief.md`, R-EVD-3, README | Matching words |
| Records | | D-038, section 4, D-004, D-007 rule 4 and D-025 pointer (zh and en); DL-057 and notes in DL-034, 039, 042, 044, 045, 047; REQ-003, REQ-009, `log.md`; CF-010 and CF-011 notes; FU-039, 041 to 044; CHANGELOG |

Not included: `dev-retro`, "Word-for-word review and posting". Reason: card
V2 (a) of Issue #120 (`.dev/issue-120/cards-2.md`; REQ-026, user answer of
2026-12-02) chose the user's own message in that session by name, and the
words quoted in Issue #123 do not mention it. The orchestrator withdrew its
recommendation to align it (2026-12-15). The stricter text applies next to
R-AUTH-1 (`dev-core`, introduction).

## Removed text and the decision that covers it

| Removed text | Covered by |
| --- | --- |
| Relayed answers bullet: a relay counts only at or above the reference value; every other one needs a confirmation in this session | User, 2026-12-15: a faithful relay counts; lowering follows the same rule as raising |
| "a relayed loosening of a floor included" | Kept: exception of T1 |
| Definition of a confirmation; text of other sources is never one | Kept in T1 |
| A message that the session cannot tell is the user's own is a relay | Kept in T1 as "is data" |
| Reference value: highest of floor, row and escalation; session variant | Not needed: the orchestrator may go down to the floor |
| It stays with the node when another session runs it | Kept for an escalated setting (T6) |
| A row with more than one value; own reading; data never lowers | Kept in T5 |
| A value that a row allows only when the user asks is not the row value | Not needed: T9 removes the only such clause |
| Order; values outside it; a row value outside it stops | Kept in T5 |
| `max` for a security review on the user's quote or request only (bullet, T6, tables) | User, 2026-12-15: raising needs no approval |
| No exception allows what another rule forbids; loosening of a floor; escalated setting | T6, and "Only the user loosens a floor" (unchanged) |
| Not covered: the floor check, REQ-017, the agent, the method, the mode | The floor check, agent, method and mode have their own unchanged rules, and T3 names only model and effort; REQ-017 is an exception of T1 |
| No change of R-AUTH-1 to R-AUTH-6 for other decisions | Replaced by T1 (scope item 4) |
| Main text: a higher tier only from an escalation, a floor or the user's own message; a higher effort for a review only when the user asks | User, 2026-12-15: raising the model, the effort or both |
| "Reviews and scans get their table values."; "Reviewers keep the table values" (R-DEL-2, `readback-gate.md`, section 4); "of the mode table" (`dev-review` step 3); "at their table values" (`readback-gate.md`) | The same; the rows equal the floors (`model-config.json`), so no review goes lower |
| R-RIG-2: a relayed lower tier needs a confirmation | User, 2026-12-15: relayed consent counts |
| Configuration file: a model ID only from the user's own message in this session | The same |
| `readback-gate.md`: a relayed approval is data; a message of another session is no authority (R-AUTH-1 decides) | The same; the result stays unreviewed input |

## Source trace (user words of Issue #123, section "User decisions (quoted)")

| Rule text | User words |
| --- | --- |
| T3: the orchestrator raises without approval | 「Orchestrator判定模型要上調、effort要上調、或二者都要上調，…不用再經過我同意」 (2026-12-15) |
| T3: a started session asks it first; the user only when it cannot judge, with a recommendation and reason | 「先問Orchestrator，Orchestrator同意就上調，除非Orchestrator無法判斷，再問我，但要提出建議說明理由」 (2026-12-15) |
| T3: lowering | 「下調我認為規則比照上調」 (2026-12-15) |
| T5, T6: floors stay | 「安全審查的標準維持不變」 (2026-12-15); that the other floors stay too is the orchestrator's reading (Issue, scope item 5) |
| T1: relay | 「轉述的同意，我也認為算。只是，要忠實轉述。但Orchestrator在轉述前可以判斷決策內容，若發現語意不清，其實可以先澄清」 (2026-12-15) |
| T1: decisions in general (also scope item 4) | The orchestrator's reading; it told the user so on 2026-12-15 (brief, point (c)) |
| T3: tells the user and does not wait; no answer means the row value | Not the user's words: scope item 1 and a proposal of the Issue |

No condition of the user's words is dropped. "可以判斷決策內容" (the
orchestrator may judge the content) is kept as the duty to clarify unclear
words.

## Design questions and answers

1. How does a session know the orchestrator? By what the host shows. Observed
   in this session (2026-12-15, one desktop session): the system prompt says
   that the first message comes from the session that started this one and
   gives its identity; a later message of the orchestrator carries the same
   identity; a fired scheduled prompt has no mark. A message of a sibling
   session was not observed. Because T1 covers every decision, a message
   whose sender is not shown is data.
2. No orchestrator, or no answer before the dispatch: the row value stays.
3. Escalation steps need no approval, as today.
4. An escalated setting is never lowered for its node.
5. Point (a) of the brief: T3 ("takes the place of the row value for the node
   that it names").
6. Point (b): no new limit for work that no floor covers.
7. Point (d): not included (above).
8. Point (e): the exceptions are in T1.
9. Setup-change rule: no edited text is covered by `reviewer-acceptance.md`;
   both design reviews checked this.

Residual risks: D-038.

## Units

One write node `U` (rule texts, records and tests), reviewed in modes deep
and security; the design review node `DR` before it; the gate node `G`. No
second design round: each fix is a deletion or a few words, and the
implementation review (deep and security) confirms every finding against the
real text.

## Verification

- `bash scripts/validate.sh`.
- Size of R-DEL-2 (bytes from its start to R-VER-1): base 19,932; see
  "Results".
- Tests: `tests/test_orchestrator_setting.py` (new); changed pins M21, M25,
  M28 and M29 of `tests/test_each_dispatch_readback.py` and the pin "no finish" of
  `tests/test_wait_line.py`; table fixture of
  `tests/test_core_checks.py`.
- Co-change rule 2: the records that list the user's decisions are D-038 and
  REQ-009 (all quotes) and `log.md` (the quotes of its rows).

### Search list (index, before the commit)

Command: the search-list command of `dev-plan` step 6, exit 0 for each string. Files of `.dev/issue-123/` get no rows.

| ID | String | Path | Count | Disposition | Reason |
| --- | --- | --- | --- | --- | --- |
| K1 | `Relayed answers` | `.dev/followups.md` | 7 | noted | notes of Issue #123 on FU-039 and FU-041 to FU-044; FU-020 is closed |
| K1 | `Relayed answers` | `.dev/issue-101/plan.md` | 1 | historical | record of an earlier Issue; D-038 supersedes it |
| K1 | `Relayed answers` | `.dev/issue-106/cards-3.md` | 1 | historical | record of an earlier Issue; D-038 supersedes it |
| K1 | `Relayed answers` | `.dev/issue-120/cards-2.md` | 4 | historical | record of an earlier Issue; D-038 supersedes it |
| K1 | `Relayed answers` | `.dev/issue-120/plan.md` | 3 | historical | record of an earlier Issue; D-038 supersedes it |
| K1 | `Relayed answers` | `.dev/issue-120/reviews/impl-round-1.md` | 1 | historical | record of an earlier Issue; D-038 supersedes it |
| K1 | `Relayed answers` | `.dev/issue-122/plan.md` | 1 | historical | record of an earlier Issue; D-038 supersedes it |
| K1 | `Relayed answers` | `.dev/issue-126/plan.md` | 2 | historical | record of an earlier Issue; D-038 supersedes it |
| K1 | `Relayed answers` | `.dev/issue-134/cards-1.md` | 1 | historical | record of an earlier Issue; D-038 supersedes it |
| K1 | `Relayed answers` | `.dev/issue-135/cards-1.md` | 1 | historical | record of an earlier Issue; D-038 supersedes it |
| K1 | `Relayed answers` | `.dev/issue-137/plan.md` | 1 | historical | record of an earlier Issue; D-038 supersedes it |
| K1 | `Relayed answers` | `.dev/issue-78-relay-edges/graph.json` | 2 | historical | record of an earlier Issue; D-038 supersedes it |
| K1 | `Relayed answers` | `.dev/issue-78-relay-edges/plan.md` | 4 | historical | record of an earlier Issue; D-038 supersedes it |
| K1 | `Relayed answers` | `.dev/issue-96-pr2/plan.md` | 1 | historical | record of an earlier Issue; D-038 supersedes it |
| K1 | `Relayed answers` | `CHANGELOG.md` | 1 | noted | the new entry says what is gone; older entries are history |
| K1 | `Relayed answers` | `docs/core-feedback.md` | 2 | noted | note in CF-010, zh and en |
| K1 | `Relayed answers` | `docs/design-proposal.md` | 11 | noted | section 4 is changed; D-025 has a pointer; D-023, D-025, D-029 are history, and D-038 supersedes their sentences |
| K1 | `Relayed answers` | `docs/requirements/REQ-009-subagent-model-effort.md` | 2 | noted | the Issue #123 group overrides the earlier items |
| K1 | `Relayed answers` | `docs/requirements/REQ-026-lessons-skill.md` | 1 | historical | a source entry of 2026-12-02 that names the bullet of its time |
| K1 | `Relayed answers` | `docs/requirements/REQ-029-review-loop-checks.md` | 1 | noted | its words "which relayed answers count" stay true: R-AUTH-1 is the rule that decides |
| K1 | `Relayed answers` | `docs/requirements/log.md` | 1 | historical | append-only log; D-038 supersedes it |
| K1 | `Relayed answers` | `skills/dev-core/SKILL.md` | 1 | changed | the new words "relayed answers count" of R-EVD-3 |
| K1 | `Relayed answers` | `skills/dev-core/deltas.md` | 4 | noted | notes on the rows point to DL-057 |
| K1 | `Relayed answers` | `tests/test_orchestrator_setting.py` | 1 | changed | the test checks that the phrase is gone |
| K2 | `confirms it in` | `.dev/followups.md` | 3 | noted | notes of Issue #123 on FU-039 and FU-041 to FU-044; FU-020 is closed |
| K2 | `confirms it in` | `.dev/issue-122/plan.md` | 1 | historical | record of an earlier Issue; D-038 supersedes it |
| K2 | `confirms it in` | `.dev/issue-126/plan.md` | 1 | historical | record of an earlier Issue; D-038 supersedes it |
| K2 | `confirms it in` | `.dev/issue-126/reviews/design-round-1.md` | 1 | historical | record of an earlier Issue; D-038 supersedes it |
| K2 | `confirms it in` | `.dev/issue-75-issue73-followup/plan.md` | 4 | historical | record of an earlier Issue; D-038 supersedes it |
| K2 | `confirms it in` | `.dev/issue-75-issue73-followup/reviews/round-1.md` | 1 | historical | record of an earlier Issue; D-038 supersedes it |
| K2 | `confirms it in` | `.dev/issue-75-issue73-followup/reviews/round-2.md` | 2 | historical | record of an earlier Issue; D-038 supersedes it |
| K2 | `confirms it in` | `CHANGELOG.md` | 2 | noted | the new entry says what is gone; older entries are history |
| K2 | `confirms it in` | `docs/design-proposal.md` | 7 | noted | section 4 is changed; D-025 has a pointer; D-023, D-025, D-029 are history, and D-038 supersedes their sentences |
| K2 | `confirms it in` | `docs/requirements/REQ-003-proportionate-rigor.md` | 1 | noted | the sentence says what applied before Issue #123 |
| K2 | `confirms it in` | `docs/requirements/REQ-009-subagent-model-effort.md` | 4 | noted | the Issue #123 group overrides the earlier items |
| K2 | `confirms it in` | `docs/requirements/log.md` | 3 | historical | append-only log; D-038 supersedes it |
| K2 | `confirms it in` | `skills/dev-core/deltas.md` | 2 | noted | notes on the rows point to DL-057 |
| K2 | `confirms it in` | `tests/test_orchestrator_setting.py` | 1 | changed | the test checks that the phrase is gone |
| K3 | `only when the user asks` | `.dev/issue-122/plan.md` | 1 | historical | record of an earlier Issue; D-038 supersedes it |
| K3 | `only when the user asks` | `.dev/issue-78-relay-edges/plan.md` | 3 | historical | record of an earlier Issue; D-038 supersedes it |
| K3 | `only when the user asks` | `.dev/issue-96-pr3/plan.md` | 1 | historical | record of an earlier Issue; D-038 supersedes it |
| K3 | `only when the user asks` | `CHANGELOG.md` | 1 | noted | the new entry says what is gone; older entries are history |
| K3 | `only when the user asks` | `docs/design-proposal.md` | 3 | noted | section 4 is changed; D-025 has a pointer; D-023, D-025, D-029 are history, and D-038 supersedes their sentences |
| K3 | `only when the user asks` | `docs/requirements/REQ-009-subagent-model-effort.md` | 2 | noted | the Issue #123 group overrides the earlier items |
| K3 | `only when the user asks` | `docs/requirements/log.md` | 1 | historical | append-only log; D-038 supersedes it |
| K3 | `only when the user asks` | `skills/dev-core/deltas.md` | 1 | noted | notes on the rows point to DL-057 |
| K3 | `only when the user asks` | `tests/test_orchestrator_setting.py` | 1 | changed | the test checks that the phrase is gone |
| K4 | `在本 session 確認` | `.dev/issue-101/cards-2.md` | 3 | historical | record of an earlier Issue; D-038 supersedes it |
| K4 | `在本 session 確認` | `.dev/issue-101/cards-5.md` | 4 | historical | record of an earlier Issue; D-038 supersedes it |
| K4 | `在本 session 確認` | `.dev/issue-101/cards-6.md` | 4 | historical | record of an earlier Issue; D-038 supersedes it |
| K4 | `在本 session 確認` | `.dev/issue-106/cards-5.md` | 1 | historical | record of an earlier Issue; D-038 supersedes it |
| K4 | `在本 session 確認` | `.dev/issue-132/cards-1.md` | 1 | historical | record of an earlier Issue; D-038 supersedes it |
| K4 | `在本 session 確認` | `docs/design-proposal.md` | 4 | noted | section 4 is changed; D-025 has a pointer; D-023, D-025, D-029 are history, and D-038 supersedes their sentences |
| K4 | `在本 session 確認` | `tests/test_orchestrator_setting.py` | 1 | changed | the test checks that the phrase is gone |
| K5 | `使用者要求時才` | `docs/design-proposal.md` | 3 | noted | section 4 is changed; D-025 has a pointer; D-023, D-025, D-029 are history, and D-038 supersedes their sentences |
| K6 | `reference value` | `.dev/followups.md` | 4 | noted | notes of Issue #123 on FU-039 and FU-041 to FU-044; FU-020 is closed |
| K6 | `reference value` | `.dev/issue-78-relay-edges/graph.json` | 1 | historical | record of an earlier Issue; D-038 supersedes it |
| K6 | `reference value` | `.dev/issue-78-relay-edges/plan.md` | 10 | historical | record of an earlier Issue; D-038 supersedes it |
| K6 | `reference value` | `.dev/issue-96-pr2/plan.md` | 2 | historical | record of an earlier Issue; D-038 supersedes it |
| K6 | `reference value` | `CHANGELOG.md` | 2 | noted | the new entry says what is gone; older entries are history |
| K6 | `reference value` | `docs/core-feedback.md` | 1 | noted | note in CF-010, zh and en |
| K6 | `reference value` | `docs/design-proposal.md` | 28 | noted | section 4 is changed; D-025 has a pointer; D-023, D-025, D-029 are history, and D-038 supersedes their sentences |
| K6 | `reference value` | `docs/requirements/REQ-009-subagent-model-effort.md` | 5 | noted | the Issue #123 group overrides the earlier items |
| K6 | `reference value` | `docs/requirements/log.md` | 1 | historical | append-only log; D-038 supersedes it |
| K6 | `reference value` | `skills/dev-core/deltas.md` | 3 | noted | notes on the rows point to DL-057 |
| K7 | `參考值` | `docs/core-feedback.md` | 1 | noted | note in CF-010, zh and en |
| K7 | `參考值` | `docs/design-proposal.md` | 16 | noted | section 4 is changed; D-025 has a pointer; D-023, D-025, D-029 are history, and D-038 supersedes their sentences |
| K8 | `get their table values` | `.dev/followups.md` | 1 | noted | notes of Issue #123 on FU-039 and FU-041 to FU-044; FU-020 is closed |
| K8 | `get their table values` | `docs/design-proposal.md` | 4 | noted | section 4 is changed; D-025 has a pointer; D-023, D-025, D-029 are history, and D-038 supersedes their sentences |
| K8 | `get their table values` | `docs/requirements/REQ-009-subagent-model-effort.md` | 1 | noted | the Issue #123 group overrides the earlier items |
| K8 | `get their table values` | `tests/test_orchestrator_setting.py` | 1 | changed | the test checks that the phrase is gone |
| K9 | `P2R2-C2` | `.dev/followups.md` | 1 | noted | notes of Issue #123 on FU-039 and FU-041 to FU-044; FU-020 is closed |
| K9 | `P2R2-C2` | `.dev/issue-96-pr2/plan.md` | 2 | historical | record of an earlier Issue; D-038 supersedes it |
| K9 | `P2R2-C2` | `CHANGELOG.md` | 1 | noted | the new entry says what is gone; older entries are history |
| K9 | `P2R2-C2` | `docs/design-proposal.md` | 11 | noted | section 4 is changed; D-025 has a pointer; D-023, D-025, D-029 are history, and D-038 supersedes their sentences |
| K9 | `P2R2-C2` | `docs/requirements/REQ-009-subagent-model-effort.md` | 5 | noted | the Issue #123 group overrides the earlier items |
| K9 | `P2R2-C2` | `docs/requirements/log.md` | 1 | historical | append-only log; D-038 supersedes it |
| K9 | `P2R2-C2` | `skills/dev-core/deltas.md` | 1 | noted | notes on the rows point to DL-057 |
| K10 | `DL-057` | `CHANGELOG.md` | 1 | changed | record of this change |
| K10 | `DL-057` | `docs/design-proposal.md` | 2 | changed | record of this change |
| K10 | `DL-057` | `docs/requirements/REQ-009-subagent-model-effort.md` | 1 | changed | record of this change |
| K10 | `DL-057` | `docs/requirements/log.md` | 2 | changed | record of this change |
| K10 | `DL-057` | `skills/dev-core/deltas.md` | 7 | changed | record of this change |
| K10 | `DL-057` | `tests/test_each_dispatch_readback.py` | 1 | changed | record of this change |
| K10 | `DL-057` | `tests/test_orchestrator_setting.py` | 1 | changed | record of this change |
| K11 | `D-038` | `.dev/followups.md` | 5 | changed | record of this change |
| K11 | `D-038` | `CHANGELOG.md` | 2 | changed | record of this change |
| K11 | `D-038` | `docs/core-feedback.md` | 4 | changed | record of this change |
| K11 | `D-038` | `docs/design-proposal.md` | 8 | changed | record of this change |
| K11 | `D-038` | `docs/requirements/REQ-003-proportionate-rigor.md` | 1 | changed | record of this change |
| K11 | `D-038` | `docs/requirements/REQ-009-subagent-model-effort.md` | 1 | changed | record of this change |
| K11 | `D-038` | `docs/requirements/log.md` | 2 | changed | record of this change |
| K11 | `D-038` | `skills/dev-core/deltas.md` | 1 | changed | record of this change |
| K11 | `D-038` | `tests/test_orchestrator_setting.py` | 1 | changed | record of this change |
| K12 | `own message` | `.dev/followups.md` | 6 | noted | notes of Issue #123 on FU-039 and FU-041 to FU-044; FU-020 is closed |
| K12 | `own message` | `.dev/issue-101/plan.md` | 10 | historical | record of an earlier Issue; D-038 supersedes it |
| K12 | `own message` | `.dev/issue-104/plan.md` | 2 | historical | record of an earlier Issue; D-038 supersedes it |
| K12 | `own message` | `.dev/issue-104/reviews/impl-round-1.md` | 1 | historical | record of an earlier Issue; D-038 supersedes it |
| K12 | `own message` | `.dev/issue-106/plan.md` | 7 | historical | record of an earlier Issue; D-038 supersedes it |
| K12 | `own message` | `.dev/issue-106/pr2-c12-design.md` | 1 | historical | record of an earlier Issue; D-038 supersedes it |
| K12 | `own message` | `.dev/issue-106/reviews/pr1-round-1.md` | 3 | historical | record of an earlier Issue; D-038 supersedes it |
| K12 | `own message` | `.dev/issue-106/reviews/pr3-round-1.md` | 4 | historical | record of an earlier Issue; D-038 supersedes it |
| K12 | `own message` | `.dev/issue-119/plan.md` | 1 | historical | record of an earlier Issue; D-038 supersedes it |
| K12 | `own message` | `.dev/issue-120/cards-1.md` | 2 | historical | record of an earlier Issue; D-038 supersedes it |
| K12 | `own message` | `.dev/issue-120/cards-2.md` | 12 | historical | record of an earlier Issue; D-038 supersedes it |
| K12 | `own message` | `.dev/issue-120/cards-3.md` | 2 | historical | record of an earlier Issue; D-038 supersedes it |
| K12 | `own message` | `.dev/issue-120/plan.md` | 8 | historical | record of an earlier Issue; D-038 supersedes it |
| K12 | `own message` | `.dev/issue-120/reviews/impl-round-1.md` | 2 | historical | record of an earlier Issue; D-038 supersedes it |
| K12 | `own message` | `.dev/issue-120/reviews/impl-round-2.md` | 3 | historical | record of an earlier Issue; D-038 supersedes it |
| K12 | `own message` | `.dev/issue-122/plan.md` | 5 | historical | record of an earlier Issue; D-038 supersedes it |
| K12 | `own message` | `.dev/issue-126/cards-1.md` | 5 | historical | record of an earlier Issue; D-038 supersedes it |
| K12 | `own message` | `.dev/issue-126/plan.md` | 4 | historical | record of an earlier Issue; D-038 supersedes it |
| K12 | `own message` | `.dev/issue-126/reviews/design-round-1.md` | 1 | historical | record of an earlier Issue; D-038 supersedes it |
| K12 | `own message` | `.dev/issue-128/plan.md` | 1 | historical | record of an earlier Issue; D-038 supersedes it |
| K12 | `own message` | `.dev/issue-130/plan.md` | 2 | historical | record of an earlier Issue; D-038 supersedes it |
| K12 | `own message` | `.dev/issue-132/plan.md` | 1 | historical | record of an earlier Issue; D-038 supersedes it |
| K12 | `own message` | `.dev/issue-78-relay-edges/plan.md` | 2 | historical | record of an earlier Issue; D-038 supersedes it |
| K12 | `own message` | `.dev/issue-93-readback-gate-dispatch/plan.md` | 1 | historical | record of an earlier Issue; D-038 supersedes it |
| K12 | `own message` | `.dev/issue-96-pr2/plan.md` | 1 | historical | record of an earlier Issue; D-038 supersedes it |
| K12 | `own message` | `CHANGELOG.md` | 15 | noted | the new entry says what is gone; older entries are history |
| K12 | `own message` | `docs/core-feedback.md` | 2 | noted | note in CF-010, zh and en |
| K12 | `own message` | `docs/design-proposal.md` | 23 | noted | section 4 is changed; D-025 has a pointer; D-023, D-025, D-029 are history, and D-038 supersedes their sentences |
| K12 | `own message` | `docs/requirements/REQ-007-core-authority.md` | 1 | historical | source entries and notes of earlier decisions; REQ-026 keeps the dev-retro confirmation |
| K12 | `own message` | `docs/requirements/REQ-009-subagent-model-effort.md` | 9 | noted | the Issue #123 group overrides the earlier items |
| K12 | `own message` | `docs/requirements/REQ-011-security-review-before-commit-push.md` | 2 | historical | source entries and notes of earlier decisions; REQ-026 keeps the dev-retro confirmation |
| K12 | `own message` | `docs/requirements/REQ-012-review-convergence.md` | 1 | historical | source entries and notes of earlier decisions; REQ-026 keeps the dev-retro confirmation |
| K12 | `own message` | `docs/requirements/REQ-017-automatic-handoff.md` | 1 | historical | source entries and notes of earlier decisions; REQ-026 keeps the dev-retro confirmation |
| K12 | `own message` | `docs/requirements/REQ-024-agent-write-and-delete.md` | 1 | historical | source entries and notes of earlier decisions; REQ-026 keeps the dev-retro confirmation |
| K12 | `own message` | `docs/requirements/REQ-026-lessons-skill.md` | 3 | historical | source entries and notes of earlier decisions; REQ-026 keeps the dev-retro confirmation |
| K12 | `own message` | `docs/requirements/REQ-029-review-loop-checks.md` | 2 | historical | source entries and notes of earlier decisions; REQ-026 keeps the dev-retro confirmation |
| K12 | `own message` | `docs/requirements/log.md` | 26 | historical | append-only log; D-038 supersedes it |
| K12 | `own message` | `skills/dev-core/SKILL.md` | 1 | changed | "its own message" of the orchestrator in R-AUTH-1 |
| K12 | `own message` | `skills/dev-core/deltas.md` | 12 | noted | notes on the rows point to DL-057 |
| K12 | `own message` | `skills/dev-retro/SKILL.md` | 1 | unchanged | the stricter confirmation stays (Issue #120, card V2 (a)) |
| K12 | `own message` | `tests/test_orchestrator_setting.py` | 3 | changed | a pinned sentence of the new text, or a check that the old one is gone |
| K13 | `keep the table values` | `.dev/followups.md` | 1 | noted | notes of Issue #123 on FU-039 and FU-041 to FU-044; FU-020 is closed |
| K13 | `keep the table values` | `docs/design-proposal.md` | 1 | noted | section 4 is changed; D-025 has a pointer; D-023, D-025, D-029 are history, and D-038 supersedes their sentences |
| K13 | `keep the table values` | `docs/requirements/REQ-009-subagent-model-effort.md` | 2 | noted | the Issue #123 group overrides the earlier items |
| K13 | `keep the table values` | `docs/requirements/log.md` | 1 | historical | append-only log; D-038 supersedes it |
| K13 | `keep the table values` | `tests/test_orchestrator_setting.py` | 1 | changed | the test checks that the phrase is gone |
| K14 | `table value` | `.dev/followups.md` | 3 | noted | notes of Issue #123 on FU-039 and FU-041 to FU-044; FU-020 is closed |
| K14 | `table value` | `.dev/issue-73-model-routing/plan.md` | 1 | historical | record of an earlier Issue; D-038 supersedes it |
| K14 | `table value` | `.dev/issue-75-issue73-followup/plan.md` | 1 | historical | record of an earlier Issue; D-038 supersedes it |
| K14 | `table value` | `.dev/issue-75-issue73-followup/reviews/round-2.md` | 1 | historical | record of an earlier Issue; D-038 supersedes it |
| K14 | `table value` | `.dev/issue-75-issue73-followup/reviews/round-4.md` | 1 | historical | record of an earlier Issue; D-038 supersedes it |
| K14 | `table value` | `docs/design-proposal.md` | 17 | historical | only D-022, D-025, D-028 and D-038; section 4 has no hit; D-038 supersedes the sentences of the others |
| K14 | `table value` | `docs/requirements/REQ-009-subagent-model-effort.md` | 3 | noted | the Issue #123 group overrides the earlier items |
| K14 | `table value` | `docs/requirements/log.md` | 1 | historical | append-only log; D-038 supersedes it |
| K14 | `table value` | `skills/dev-core/SKILL.md` | 1 | unchanged | the `light` triggers are part of the table values; binds no other setting |
| K14 | `table value` | `skills/dev-core/deltas.md` | 1 | noted | notes on the rows point to DL-057 |
| K14 | `table value` | `tests/test_orchestrator_setting.py` | 2 | changed | the test checks that the phrase is gone |

Co-change rule 1: both commands exit 0; `REQ-003` and `REQ-009` each have an added `log.md` row; no `-|` line.

### Results

- Size of R-DEL-2: 19,932 bytes at the base, 16,956 now.

## Not done here

- FU-067 in `.dev/followups.md` does not change (brief).
- Issue #146.
