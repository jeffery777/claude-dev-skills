# Issue #146 plan, revision 2: `dev-core` fits one default read

Written per ASD-STE100 principles; full conformance not verified.

- Base: `c21af2a55f607c62e3c528179a844f02be8223c6`. Rigor: `strict`, published
  rule text (R-RIG-1). Requirements: REQ-032 (new), REQ-018, REQ-022, REQ-025.
- Revision 1 had seven moves and got both design reviews
  (`reviews/design-round-1.md`). The user then chose the small version, M5 to
  M7 only (2026-12-16, relayed by the orchestrator session, to the question
  「要改走『縮小版 #146 → 發布 → 先到實際專案試用』嗎？（同意，照這個做／停掉 #146）」):
  「同意，照這個做」. The merge is not approved.
- Main session: recorded `claude-opus-5-5` / `high` before the writes (floor
  check passes; the first turn recorded `medium` and wrote nothing). Reviews
  and scans: subagents at `opus`/`xhigh`.
- Not touched: the texts of the setup-change rule of `reviewer-acceptance.md`,
  CB-6, R-REV-9, every floor, scripts, skills, agents, outputs. No new gate,
  script or record kind.

## Reason, corrected

The Issue cites an observation of 2026-12-15 that one default read returned
the whole file. That does not hold on this host: the orchestrator session read
the file at the base on 2026-12-16 and got lines 1 to 195 of 238, with 25,899
tokens reported against a limit of 25,000 (relayed; not repeated here). The
second half of R-VER-5, section 7 and CB-1 to CB-7 were cut off.

## Source trace (REQ-032)

| User words (2026-12-15) | Place in REQ-032 |
| --- | --- |
| 「這技能包感覺愈來愈重，愈來愈複雜。」 | Need; acceptance 1 |
| 「但是刪除技能使用原生功能的同時，也需要保持該有的輸出，否則本專案其它的技能要讀取時可能會出錯。」 | acceptance 2 to 4 |

## Moves

| ID | Passage of `SKILL.md` | Bytes | New place | Read when |
| --- | --- | --- | --- | --- |
| M5 | R-DEL-2, bullet "Tested host behavior" | 1,000 | `references/pack-maintenance.md` (new) | Before a change of a pack file (pointer in CB-7) |
| M6 | CB-7, five sentences: what loads and what `check_pack` checks | 2,152 | same | same |
| M7 | R-VER-5, five bullets: fields and limits of a candidate | 2,409 | `dev-review/references/review-report.md`, which had them word for word | Before a candidate is written |

New text, the whole list: one pointer each in R-DEL-2, R-VER-5 and CB-7; the
title, note, introduction and two headings of `pack-maintenance.md`; in M5 "as
the previous bullet says" becomes "as R-DEL-2 says"; the introduction of the
section in `review-report.md` names both reports and no longer says "word for
word".

Changed after the design reviews, for the implementation reviews to confirm:
M1 to M4 stay; the "Not verified" sentence of CB-7 stays in `SKILL.md`, and the
pointer of CB-7 has one trigger (D1-05); the introduction in `review-report.md`
(D1-06, S1-03).

## Results

| Check | Result |
| --- | --- |
| One default Read of the new `SKILL.md` (acceptance 1) | Returned line 1 to the last line (233) with no truncation notice, 2026-12-16; the tool reports no token count then |
| Sentence comparison of old and new text, one-time program | 599 old sentences; 598 present (570 in `SKILL.md`, 15 in `pack-maintenance.md`, 13 in `review-report.md`); the other one is the M5 cross-reference above. The trigger bullet of R-VER-5 is in `SKILL.md` and in `review-report.md`, as at the base; no sentence got a second copy |
| Reading point (acceptance 3: the step that uses the passage) | M5 and M6: pointer before a change of a pack file. M7: pointer before a candidate is written. Both implementation review reports checked it; the condensed record `reviews/impl-round-1.md` does not state this (PR #150, Open findings, C1-A02) |
| `bash scripts/validate.sh` | all checks passed |

Bytes (`wc -c`): `SKILL.md` 75,815 to 70,862 (4,953 fewer, 6.5 %);
`review-report.md` 7,971 to 7,987; `pack-maintenance.md` 3,526, read only for a
change of this pack. Token and time runs of a scenario are replaced by the
read test and these sizes (orchestrator, 2026-12-16). FU-058 closes; FU-067
waits for results of the trial (D-040).

## Reviews

Deep and security implementation reviews; after fixes, one narrow confirmation
by one reviewer, chosen by the source of the finding. Then the commit, push and
text scans. The session that merges runs the Merge Review.

## Completeness checks

Searched on the index with the command of `dev-plan` step 6 (each exit 0).
R-DEL-2 is searched by the words of its moved bullet (K6), not by its ID,
because no other part of that rule moves.

| ID | String | Path | Count | Disposition | Reason |
| --- | --- | --- | --- | --- | --- |
| K1 | `DL-059` | `CHANGELOG.md` | 1 | changed | new with this change |
| K1 | `DL-059` | `docs/design-proposal.md` | 2 | changed | new with this change |
| K1 | `DL-059` | `docs/requirements/log.md` | 1 | changed | new with this change |
| K1 | `DL-059` | `skills/dev-core/deltas.md` | 1 | changed | new with this change |
| K2 | `D-040` | `.dev/followups.md` | 1 | changed | new with this change |
| K2 | `D-040` | `CHANGELOG.md` | 1 | changed | new with this change |
| K2 | `D-040` | `docs/design-proposal.md` | 4 | changed | new with this change |
| K2 | `D-040` | `docs/requirements/log.md` | 1 | changed | new with this change |
| K3 | `REQ-032` | `CHANGELOG.md` | 1 | changed | new with this change |
| K3 | `REQ-032` | `docs/design-proposal.md` | 2 | changed | new with this change |
| K3 | `REQ-032` | `docs/requirements/REQ-032-lighter-rule-text.md` | 1 | changed | new with this change |
| K3 | `REQ-032` | `docs/requirements/index.md` | 1 | changed | new with this change |
| K3 | `REQ-032` | `docs/requirements/log.md` | 1 | changed | new with this change |
| K3 | `REQ-032` | `skills/dev-core/deltas.md` | 1 | changed | new with this change |
| K4 | `pack-maintenance.md` | `CHANGELOG.md` | 1 | changed | new with this change |
| K4 | `pack-maintenance.md` | `docs/design-proposal.md` | 2 | changed | new with this change |
| K4 | `pack-maintenance.md` | `skills/dev-core/SKILL.md` | 2 | changed | new with this change |
| K4 | `pack-maintenance.md` | `skills/dev-core/deltas.md` | 1 | changed | new with this change |
| K4 | `pack-maintenance.md` | `tests/test_rule_slimming.py` | 1 | changed | new with this change |
| K5 | `FU-058` | `.dev/followups.md` | 1 | changed | this change edits the file; its older mentions stay true or are dated records |
| K5 | `FU-058` | `.dev/issue-95-readback-gate-reviews/graph.json` | 1 | historical | record of an earlier Issue; D-040 gives the new place or order |
| K5 | `FU-058` | `.dev/issue-95-readback-gate-reviews/plan.md` | 3 | historical | record of an earlier Issue; D-040 gives the new place or order |
| K5 | `FU-058` | `CHANGELOG.md` | 1 | changed | this change edits the file; its older mentions stay true or are dated records |
| K5 | `FU-058` | `docs/design-proposal.md` | 6 | changed | this change edits the file; its older mentions stay true or are dated records |
| K5 | `FU-058` | `docs/requirements/REQ-009-subagent-model-effort.md` | 2 | historical | dated record; D-040 gives the new state or order |
| K5 | `FU-058` | `docs/requirements/log.md` | 1 | changed | this change edits the file; its older mentions stay true or are dated records |
| K5 | `FU-058` | `skills/dev-core/deltas.md` | 2 | changed | this change edits the file; its older mentions stay true or are dated records |
| K6 | `Tested host behavior` | `.dev/issue-96-pr3/plan.md` | 2 | historical | record of an earlier Issue; D-040 gives the new place or order |
| K6 | `Tested host behavior` | `docs/design-proposal.md` | 1 | changed | this change edits the file; its older mentions stay true or are dated records |
| K6 | `Tested host behavior` | `docs/requirements/REQ-009-subagent-model-effort.md` | 2 | noted | the statement stays true: the moved text is still part of the rule that it names |
| K6 | `Tested host behavior` | `docs/requirements/log.md` | 1 | changed | this change edits the file; its older mentions stay true or are dated records |
| K6 | `Tested host behavior` | `skills/dev-core/SKILL.md` | 1 | changed | this change edits the file; its older mentions stay true or are dated records |
| K6 | `Tested host behavior` | `skills/dev-core/deltas.md` | 1 | changed | this change edits the file; its older mentions stay true or are dated records |
| K6 | `Tested host behavior` | `skills/dev-core/references/pack-maintenance.md` | 3 | changed | this change edits the file; its older mentions stay true or are dated records |
| K7 | `closed world` | `.dev/issue-66-user-level-install/plan.md` | 1 | historical | record of an earlier Issue; D-040 gives the new place or order |
| K7 | `closed world` | `.dev/issue-69-readonly-tools-check/plan.md` | 1 | historical | record of an earlier Issue; D-040 gives the new place or order |
| K7 | `closed world` | `CHANGELOG.md` | 1 | changed | this change edits the file; its older mentions stay true or are dated records |
| K7 | `closed world` | `README.md` | 1 | noted | names the rule by its ID, which does not change |
| K7 | `closed world` | `docs/requirements/REQ-028-user-level-read-grant.md` | 1 | noted | the statement stays true: the moved text is still part of the rule that it names |
| K7 | `closed world` | `scripts/check_pack.py` | 3 | noted | names the rule by its ID, which does not change |
| K7 | `closed world` | `skills/dev-core/deltas.md` | 1 | changed | this change edits the file; its older mentions stay true or are dated records |
| K7 | `closed world` | `skills/dev-core/references/pack-maintenance.md` | 2 | changed | this change edits the file; its older mentions stay true or are dated records |
| K8 | `Each candidate gives` | `skills/dev-review/references/review-report.md` | 1 | changed | this change edits the file; its older mentions stay true or are dated records |
| K8 | `Each candidate gives` | `tests/test_rule_slimming.py` | 1 | changed | this change edits the file; its older mentions stay true or are dated records |
| K9 | `R-VER-5` | `.dev/issue-101/cards-11.md` | 3 | historical | record of an earlier Issue; D-040 gives the new place or order |
| K9 | `R-VER-5` | `.dev/issue-101/cards-3.md` | 1 | historical | record of an earlier Issue; D-040 gives the new place or order |
| K9 | `R-VER-5` | `.dev/issue-101/plan.md` | 5 | historical | record of an earlier Issue; D-040 gives the new place or order |
| K9 | `R-VER-5` | `.dev/issue-101/reviews/design-round-1.md` | 2 | historical | record of an earlier Issue; D-040 gives the new place or order |
| K9 | `R-VER-5` | `.dev/issue-101/reviews/design-round-2.md` | 1 | historical | record of an earlier Issue; D-040 gives the new place or order |
| K9 | `R-VER-5` | `.dev/issue-101/reviews/design-round-3.md` | 2 | historical | record of an earlier Issue; D-040 gives the new place or order |
| K9 | `R-VER-5` | `.dev/issue-101/reviews/impl-u3-round-1.md` | 1 | historical | record of an earlier Issue; D-040 gives the new place or order |
| K9 | `R-VER-5` | `.dev/issue-104/plan.md` | 1 | historical | record of an earlier Issue; D-040 gives the new place or order |
| K9 | `R-VER-5` | `.dev/issue-115/reviews/impl-round-1.md` | 1 | historical | record of an earlier Issue; D-040 gives the new place or order |
| K9 | `R-VER-5` | `.dev/issue-120/plan.md` | 1 | historical | record of an earlier Issue; D-040 gives the new place or order |
| K9 | `R-VER-5` | `.dev/issue-120/reviews/design-round-2.md` | 1 | historical | record of an earlier Issue; D-040 gives the new place or order |
| K9 | `R-VER-5` | `.dev/issue-120/reviews/impl-round-1.md` | 1 | historical | record of an earlier Issue; D-040 gives the new place or order |
| K9 | `R-VER-5` | `.dev/issue-120/reviews/impl-round-2.md` | 1 | historical | record of an earlier Issue; D-040 gives the new place or order |
| K9 | `R-VER-5` | `.dev/issue-120/reviews/impl-round-3.md` | 1 | historical | record of an earlier Issue; D-040 gives the new place or order |
| K9 | `R-VER-5` | `.dev/issue-128/plan.md` | 1 | historical | record of an earlier Issue; D-040 gives the new place or order |
| K9 | `R-VER-5` | `.dev/issue-57-d019-pr2/graph.json` | 1 | historical | record of an earlier Issue; D-040 gives the new place or order |
| K9 | `R-VER-5` | `.dev/issue-57-d019-pr3/graph.json` | 3 | historical | record of an earlier Issue; D-040 gives the new place or order |
| K9 | `R-VER-5` | `CHANGELOG.md` | 6 | changed | this change edits the file; its older mentions stay true or are dated records |
| K9 | `R-VER-5` | `docs/design-proposal.md` | 7 | changed | this change edits the file; its older mentions stay true or are dated records |
| K9 | `R-VER-5` | `docs/requirements/REQ-026-lessons-skill.md` | 9 | noted | the statement stays true: the moved text is still part of the rule that it names |
| K9 | `R-VER-5` | `docs/requirements/REQ-029-review-loop-checks.md` | 1 | noted | the statement stays true: the moved text is still part of the rule that it names |
| K9 | `R-VER-5` | `docs/requirements/log.md` | 2 | changed | this change edits the file; its older mentions stay true or are dated records |
| K9 | `R-VER-5` | `skills/dev-core/SKILL.md` | 3 | changed | this change edits the file; its older mentions stay true or are dated records |
| K9 | `R-VER-5` | `skills/dev-core/deltas.md` | 3 | changed | this change edits the file; its older mentions stay true or are dated records |
| K9 | `R-VER-5` | `skills/dev-core/source-map.md` | 1 | noted | names the rule by its ID, which does not change |
| K9 | `R-VER-5` | `skills/dev-deliver/SKILL.md` | 1 | noted | names the rule by its ID, which does not change |
| K9 | `R-VER-5` | `skills/dev-retro/SKILL.md` | 1 | noted | names the rule by its ID, which does not change |
| K9 | `R-VER-5` | `skills/dev-review/references/review-report.md` | 3 | changed | this change edits the file; its older mentions stay true or are dated records |
| K9 | `R-VER-5` | `tests/test_rule_slimming.py` | 1 | changed | this change edits the file; its older mentions stay true or are dated records |
| K10 | `CB-7` | `.dev/followups.md` | 4 | changed | this change edits the file; its older mentions stay true or are dated records |
| K10 | `CB-7` | `.dev/issue-104/reviews/design-round-1.md` | 1 | historical | record of an earlier Issue; D-040 gives the new place or order |
| K10 | `CB-7` | `.dev/issue-106/reviews/design-round-1.md` | 1 | historical | record of an earlier Issue; D-040 gives the new place or order |
| K10 | `CB-7` | `.dev/issue-114/cards-2.md` | 1 | historical | record of an earlier Issue; D-040 gives the new place or order |
| K10 | `CB-7` | `.dev/issue-114/reviews/impl-u2-round-1.md` | 1 | historical | record of an earlier Issue; D-040 gives the new place or order |
| K10 | `CB-7` | `.dev/issue-114/reviews/impl-u3-round-1.md` | 1 | historical | record of an earlier Issue; D-040 gives the new place or order |
| K10 | `CB-7` | `.dev/issue-66-user-level-install/graph.json` | 2 | historical | record of an earlier Issue; D-040 gives the new place or order |
| K10 | `CB-7` | `.dev/issue-66-user-level-install/plan.md` | 1 | historical | record of an earlier Issue; D-040 gives the new place or order |
| K10 | `CB-7` | `.dev/issue-69-readonly-tools-check/plan.md` | 1 | historical | record of an earlier Issue; D-040 gives the new place or order |
| K10 | `CB-7` | `.dev/issue-78-relay-edges/graph.json` | 1 | historical | record of an earlier Issue; D-040 gives the new place or order |
| K10 | `CB-7` | `.dev/issue-78-relay-edges/plan.md` | 1 | historical | record of an earlier Issue; D-040 gives the new place or order |
| K10 | `CB-7` | `CHANGELOG.md` | 2 | changed | this change edits the file; its older mentions stay true or are dated records |
| K10 | `CB-7` | `README.md` | 2 | noted | names the rule by its ID, which does not change |
| K10 | `CB-7` | `docs/core-feedback.md` | 2 | noted | names the rule by its ID, which does not change |
| K10 | `CB-7` | `docs/design-proposal.md` | 4 | changed | this change edits the file; its older mentions stay true or are dated records |
| K10 | `CB-7` | `docs/requirements/REQ-028-user-level-read-grant.md` | 1 | noted | the statement stays true: the moved text is still part of the rule that it names |
| K10 | `CB-7` | `docs/requirements/log.md` | 1 | changed | this change edits the file; its older mentions stay true or are dated records |
| K10 | `CB-7` | `scripts/check_pack.py` | 31 | noted | names the rule by its ID, which does not change |
| K10 | `CB-7` | `skills/dev-core/SKILL.md` | 3 | changed | this change edits the file; its older mentions stay true or are dated records |
| K10 | `CB-7` | `skills/dev-core/deltas.md` | 2 | changed | this change edits the file; its older mentions stay true or are dated records |
| K10 | `CB-7` | `skills/dev-core/references/pack-maintenance.md` | 2 | changed | this change edits the file; its older mentions stay true or are dated records |
| K10 | `CB-7` | `tests/test_core_checks.py` | 29 | noted | names the rule by its ID, which does not change |
| K11 | `Issue #146` | `.dev/followups.md` | 1 | changed | this change edits the file; its older mentions stay true or are dated records |
| K11 | `Issue #146` | `.dev/issue-123/plan.md` | 1 | historical | record of an earlier Issue; D-040 gives the new place or order |
| K11 | `Issue #146` | `.dev/issue-148/cards-1.md` | 1 | historical | record of an earlier Issue; D-040 gives the new place or order |
| K11 | `Issue #146` | `.dev/issue-148/plan.md` | 1 | historical | record of an earlier Issue; D-040 gives the new place or order |
| K11 | `Issue #146` | `CHANGELOG.md` | 1 | changed | this change edits the file; its older mentions stay true or are dated records |
| K11 | `Issue #146` | `docs/design-proposal.md` | 6 | changed | this change edits the file; its older mentions stay true or are dated records |
| K11 | `Issue #146` | `docs/requirements/REQ-003-proportionate-rigor.md` | 1 | historical | dated record; D-040 gives the new state or order |
| K11 | `Issue #146` | `docs/requirements/REQ-032-lighter-rule-text.md` | 7 | changed | this change edits the file; its older mentions stay true or are dated records |
| K11 | `Issue #146` | `docs/requirements/index.md` | 1 | changed | this change edits the file; its older mentions stay true or are dated records |
| K11 | `Issue #146` | `docs/requirements/log.md` | 1 | changed | this change edits the file; its older mentions stay true or are dated records |
| K11 | `Issue #146` | `skills/dev-core/deltas.md` | 1 | changed | this change edits the file; its older mentions stay true or are dated records |
| K11 | `Issue #146` | `skills/dev-core/references/pack-maintenance.md` | 1 | changed | this change edits the file; its older mentions stay true or are dated records |
| K11 | `Issue #146` | `tests/test_rule_slimming.py` | 1 | changed | this change edits the file; its older mentions stay true or are dated records |
