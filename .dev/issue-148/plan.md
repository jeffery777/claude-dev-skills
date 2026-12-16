# Issue #148 plan: remove causes of rule growth that no requirement asks for

Written per ASD-STE100 principles; full conformance not verified.

- Objective and scope: GitHub Issue #148 (title and body read 2026-12-16).
  Base: `1ded6e84b70a1d829f2c28664dcb2e47cdfe5f62`.
- Rigor: `strict`, published rule text (R-RIG-1).
- Requirements: REQ-003 (new sources: the user's words of 2026-12-15 in
  Issue #148), REQ-009, REQ-012, REQ-029, REQ-018.
- Main session: recorded `claude-opus-5-5` / `medium` at first; it stopped
  before any write, the orchestrator set `high`, and the recorded value is now
  `claude-opus-5-5` / `high`, which passes the floor check.
- Rule source: the copies at the base. The four agent files of the installed
  plugin are equal to the base (`diff -q`).
- The main session implements; reviews and scans go to subagents at
  `opus`/`xhigh` (roles `review-deep`, `review-security`, `scan`).
- Not touched: the texts of the setup-change rule, the floors, the model
  configuration, R-REV-9, R-RIG-1, vendored Core.

## Design

Revision 3, after design review rounds 1 and 2 (`reviews/`). The
exact text is in the diff of the change; this table says what each edit does.
T1, T3, T4, T6, T8, T10 and T11 were in the card (`cards-1.md`); the user
agreed with all of them (Decisions below).

| Edit | Place | Content |
| --- | --- | --- |
| T1 | R-REV-4 | A wording edge that no realistic agent or host error reaches is residual risk, never for a finding of a security review or scan; the user is asked only for a `gap`; two duplicates of the order itself go |
| T3 | R-REV-4 | The sentences on the order of fixes and the scope of a re-review, which repeat Core `review-findings`, become a pointer. Revision 1 deferred a lone `NIT` here; that is deleted, because it conflicts with R-REV-9 and R-REV-3 already allows `Deferred` |
| T4 | R-RIG-3, `agents/dev-implementer.md` | A stop, check, script or record field, also one that fixes a finding, needs a source; a Core safety obligation is a source |
| T5 | R-RIG-4 | The stop rule of Core, and what it never skips |
| T6 | `readback-gate.md` | One redo of a review, scan or explore without a question; three duplicate passages of the paragraph "Required reviews and scans" go |
| T7 | `dev-deliver` step 3 | Points to R-DEL-2 instead of "without a re-run" |
| T8 | `dev-plan` step 6, `requirements-wiki.md` | Co-change rule 2 is deleted; the quote lives in the `sources` of the requirement, or in the plan |
| T9 | R-DEL-2 | MR147-01: "row value" |
| T10 | R-AUTH-1, R-EVD-3 | A relay may hold words that the user gave without a question |
| T11 | `deltas.md` | Type `loosen` (DL-049, DL-057, DL-058); DL-047 loses the quotes that REQ-029 `sources` hold, its design history and rule 2 |

T2 (a closed list for `gap`) is deleted: it could move a decision of the user
to the agent.

## Decisions

- Card I148-C1 (`cards-1.md`), relayed by the orchestrator session,
  2026-12-16; question: whether the user agrees with items A to F (all / all
  but named items / none). Words: 「B~F同意，但A是只對本專案有效？還是對本專案的技能部署之後使用技能的專案也有效？」.
  Reading of the orchestrator: B to F are agreed; A is a question, not an
  answer. Item F changes the FU-067 row.
- The same card, item A, relayed 2026-12-16; question: whether A is adopted
  with the scope of the card (agreed / not adopted); words: 「A 同意」. The
  orchestrator had explained the scope first. A to F are agreed.

## Records

REQ-003 (sources: the words of Issue #148 and, for MR147-02, the decision of
2026-12-15 on relayed consent; acceptance: T1, T4, T5), REQ-009 (T6, T9, T10),
REQ-012 (T1, T3), REQ-029 (T8), each with a `log.md` row; D-039 in both
languages, and the two section 4 passages that restate R-DEL-2 and the relay
rule; REQ-024 (a note at its quoted R-RIG-3 sentence, found by the search
list); the `source-map.md` row of R-RIG-4; CHANGELOG; the FU-067 row (its
trigger becomes: after Issue #146 is merged, the next `strict` Issue starts).
MR147-01 and MR147-02 come from the merge gate comment of PR #147 as deferred;
the third correction (T10) is a residual risk there, not deferred.

## Verification

- Size: `git ls-tree -r -l <commit> -- skills agents`, sum of the `.md` files.
  Base: 447,947 bytes; `skills/dev-core/SKILL.md` 75,773. Final text
  (index, before the commit): 447,636 (311 fewer) and 75,815 (42 more).
- `bash scripts/validate.sh`. Tests change only where they pin a replaced
  sentence: `test_each_dispatch_readback.py` (M15, M19, M27, O4, and a new pin of the redo paragraph),
  `test_orchestrator_setting.py` (relay), `test_rule_slimming.py` (R-REV-4).
- Co-change rule 1: both commands of `dev-plan` step 6 gave exit 0; the first
  names REQ-003, REQ-009, REQ-012, REQ-024, REQ-029 and `log.md`; the second
  has one `+|` row for each of these five IDs and no `-|` line.

### Search list (index, before the commit)

Command: the search-list command of `dev-plan` step 6, exit 0 for each string.
Files of `.dev/issue-148/` get no rows. R-DEL-2, R-AUTH-1, R-EVD-3, DL-047 and
DL-049 are not strings of the list: one clause of each changes, and the list
holds the words of that clause (K8 to K19) instead of every mention of the ID.
Also searched by meaning: "quote" rules of the brief and the reviewer files,
"headless", "residual risk" and "orchestrator ... relayed".

| ID | String | Path | Count | Disposition | Reason |
| --- | --- | --- | --- | --- | --- |
| K1 | `R-REV-4` | `.dev/followups.md` | 2 | noted | names the rule as a reference; still true |
| K1 | `R-REV-4` | `.dev/issue-1-phase1/reviews/round-2.md` | 2 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-10-cleanups/reviews/round-1.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-101/cards-15.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-101/cards-2.md` | 3 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-101/cards-3.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-101/cards-7.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-101/cards-8.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-101/plan.md` | 6 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-101/reviews/design-round-1.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-101/reviews/design-round-2.md` | 2 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-101/reviews/design-round-3.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-101/reviews/impl-u1-nc1.md` | 2 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-101/reviews/impl-u1-nc2.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-101/reviews/impl-u1-nc3.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-101/reviews/impl-u1-round-1.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-101/reviews/impl-u1-round-2.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-101/reviews/impl-u1-round-3.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-101/reviews/impl-u2-round-1.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-101/reviews/impl-u2-round-2.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-101/reviews/impl-u2-round-3.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-101/reviews/impl-u3b-nc.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-101/reviews/impl-u3b-round-1.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-104/cards-1.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-104/graph.json` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-104/plan.md` | 4 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-104/reviews/design-round-1.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-104/reviews/impl-round-1.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-106/plan.md` | 4 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-106/reviews/design-round-1.md` | 2 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-106/reviews/design-round-3.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-106/reviews/pr1-round-1.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-106/reviews/pr2-design-round-1.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-106/reviews/pr2-round-1.md` | 3 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-114/reviews/design-round-1.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-114/reviews/impl-u1-round-2.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-115/plan.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-115/reviews/impl-round-1.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-119/plan.md` | 6 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-12-minimal-ci/reviews/round-1.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-12-minimal-ci/reviews/round-2.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-120/cards-1.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-120/cards-2.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-120/cards-3.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-120/plan.md` | 14 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-120/reviews/design-round-1.md` | 3 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-120/reviews/design-round-2.md` | 3 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-120/reviews/impl-round-1.md` | 4 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-120/reviews/impl-round-2.md` | 6 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-120/reviews/impl-round-3.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-122/plan.md` | 3 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-126/cards-1.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-126/graph.json` | 3 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-126/plan.md` | 5 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-126/reviews/design-round-1.md` | 2 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-126/reviews/design-round-2.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-126/reviews/design-round-3.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-126/reviews/impl-round-1.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-128/plan.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-128/reviews/design-round-1.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-128/reviews/impl-round-1.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-128/reviews/impl-round-2.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-130/cards-1.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-130/events.jsonl` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-130/plan.md` | 4 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-130/reviews/design-round-1.md` | 2 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-130/reviews/impl-round-1.md` | 3 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-134/cards-2.md` | 2 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-134/reviews/design-round-3-triage.md` | 2 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-134/reviews/design-round-4-triage.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-135/plan.md` | 2 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-135/reviews/design-round-1-triage.md` | 2 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-135/reviews/design-round-2-confirm-deep.md` | 2 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-135/reviews/design-round-2-confirm-security.md` | 3 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-135/reviews/design-round-2-triage.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-140/cards-1.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-140/reviews/design-round-1-triage.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-16-single-source-rules/inventory.md` | 5 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-16-single-source-rules/reviews/round-2.md` | 2 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-16-single-source-rules/reviews/round-5.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-16-single-source-rules/reviews/round-6.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-16-single-source-rules/reviews/round-7.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-18-core-audit/audit.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-18-core-audit/reviews/round-1.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-18-core-audit/reviews/round-3.md` | 2 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-22-fu005-records/fu005-checklist.md` | 4 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-22-fu005-records/fu005-spec.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-22-fu005-records/reviews/round-1.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-31-fu005-pr3/reviews/round-2-narrow-and-scan.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-31-fu005-pr3/reviews/round-3-narrow-and-scan.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-31-fu005-pr3/reviews/round-4-confirmation-and-scan.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-6-review-convergence/reviews/round-1.md` | 3 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-62-fu022-dev-plan/plan.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-69-readonly-tools-check/plan.md` | 2 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `.dev/issue-8-decisions-changelog-core-feedback/reviews/round-1.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K1 | `R-REV-4` | `CHANGELOG.md` | 3 | noted | the new entry says what changes; older entries are history |
| K1 | `R-REV-4` | `docs/design-proposal.md` | 14 | noted | D-039 (zh, en) is new; the older decisions keep their text, and D-039 says what changes |
| K1 | `R-REV-4` | `docs/requirements/REQ-009-subagent-model-effort.md` | 1 | noted | names the narrow confirmation, which stays |
| K1 | `R-REV-4` | `docs/requirements/REQ-012-review-convergence.md` | 2 | changed | text or source of this change |
| K1 | `R-REV-4` | `docs/requirements/REQ-027-plan-trace-and-slicing-cost.md` | 1 | noted | a Core blocker fix stays first; still true |
| K1 | `R-REV-4` | `docs/requirements/log.md` | 1 | changed | new rows of Issue #148; the older rows are history |
| K1 | `R-REV-4` | `skills/dev-core/SKILL.md` | 2 | changed | the rule text (card item A); R-EVD-3 only names the confirmation |
| K1 | `R-REV-4` | `skills/dev-core/deltas.md` | 5 | noted | DL-058 is new; the other rows name the narrow confirmation or an earlier state that DL-058 supersedes |
| K1 | `R-REV-4` | `skills/dev-core/references/readback-gate.md` | 4 | noted | names the narrow confirmation, the management measure and the disposition, which stay |
| K1 | `R-REV-4` | `skills/dev-core/source-map.md` | 1 | noted | the row gives the Core section and the delta of R-REV-4; still true |
| K1 | `R-REV-4` | `skills/dev-deliver/SKILL.md` | 1 | noted | a reference to the rule; still true |
| K1 | `R-REV-4` | `skills/dev-gate/SKILL.md` | 1 | noted | a reference to the rule; still true |
| K1 | `R-REV-4` | `skills/dev-plan/SKILL.md` | 1 | noted | a reference to the rule; still true |
| K1 | `R-REV-4` | `skills/dev-review/SKILL.md` | 2 | noted | a reference to the rule; still true |
| K1 | `R-REV-4` | `skills/dev-review/references/review-report.md` | 1 | noted | a reference to the rule; still true |
| K1 | `R-REV-4` | `tests/test_each_dispatch_readback.py` | 2 | noted | pins of text that stays |
| K1 | `R-REV-4` | `tests/test_rule_slimming.py` | 3 | changed | pin of the new text |
| K2 | `R-RIG-3` | `.dev/followups.md` | 2 | noted | names the rule as a reference; still true |
| K2 | `R-RIG-3` | `.dev/handoff/pr-2-checkpoint.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K2 | `R-RIG-3` | `.dev/issue-1-phase1/reviews/merge-review-1.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K2 | `R-RIG-3` | `.dev/issue-1-phase1/reviews/round-2.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K2 | `R-RIG-3` | `.dev/issue-101/cards-2.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K2 | `R-RIG-3` | `.dev/issue-101/plan.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K2 | `R-RIG-3` | `.dev/issue-106/plan.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K2 | `R-RIG-3` | `.dev/issue-120/cards-1.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K2 | `R-RIG-3` | `.dev/issue-120/plan.md` | 3 | historical | record of an earlier Issue; D-039 supersedes it |
| K2 | `R-RIG-3` | `.dev/issue-126/plan.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K2 | `R-RIG-3` | `.dev/issue-134/cards-1.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K2 | `R-RIG-3` | `.dev/issue-134/plan.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K2 | `R-RIG-3` | `.dev/issue-135/cards-1.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K2 | `R-RIG-3` | `.dev/issue-16-single-source-rules/inventory.md` | 3 | historical | record of an earlier Issue; D-039 supersedes it |
| K2 | `R-RIG-3` | `.dev/issue-16-single-source-rules/reviews/round-3.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K2 | `R-RIG-3` | `.dev/issue-16-single-source-rules/reviews/round-4.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K2 | `R-RIG-3` | `.dev/issue-18-core-audit/audit.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K2 | `R-RIG-3` | `.dev/issue-22-fu005-records/fu005-checklist.md` | 2 | historical | record of an earlier Issue; D-039 supersedes it |
| K2 | `R-RIG-3` | `.dev/issue-22-fu005-records/fu005-spec.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K2 | `R-RIG-3` | `.dev/issue-69-readonly-tools-check/plan.md` | 2 | historical | record of an earlier Issue; D-039 supersedes it |
| K2 | `R-RIG-3` | `CHANGELOG.md` | 2 | noted | the new entry says what changes; older entries are history |
| K2 | `R-RIG-3` | `agents/dev-implementer.md` | 1 | changed | the rule text (card item B) |
| K2 | `R-RIG-3` | `agents/dev-reviewer.md` | 1 | noted | "a requirement also counts" stays true; the file is under the setup-change rule and does not change |
| K2 | `R-RIG-3` | `docs/core-feedback.md` | 2 | noted | the reason for a removal; still true |
| K2 | `R-RIG-3` | `docs/design-proposal.md` | 6 | noted | D-039 (zh, en) is new; the older uses (no abstraction without a requirement) stay true |
| K2 | `R-RIG-3` | `docs/requirements/REQ-003-proportionate-rigor.md` | 1 | changed | text or source of this change |
| K2 | `R-RIG-3` | `docs/requirements/REQ-012-review-convergence.md` | 1 | noted | a reference without rule content |
| K2 | `R-RIG-3` | `docs/requirements/REQ-024-agent-write-and-delete.md` | 4 | changed | a note at the quoted sentence; the other hits are sources |
| K2 | `R-RIG-3` | `docs/requirements/REQ-031-release-policy.md` | 1 | noted | a reference without rule content; still true |
| K2 | `R-RIG-3` | `docs/requirements/log.md` | 2 | changed | new rows of Issue #148; the older rows are history |
| K2 | `R-RIG-3` | `skills/dev-core/SKILL.md` | 2 | changed | the rule text (card item B) |
| K2 | `R-RIG-3` | `skills/dev-core/deltas.md` | 3 | noted | DL-058 is new and supersedes the matching part of DL-003 |
| K2 | `R-RIG-3` | `skills/dev-core/source-map.md` | 1 | noted | a reference to the rule; still true |
| K2 | `R-RIG-3` | `skills/dev-gate/SKILL.md` | 1 | noted | a reference to the rule; still true |
| K2 | `R-RIG-3` | `skills/dev-implement/SKILL.md` | 3 | noted | a reference to the rule; still true |
| K2 | `R-RIG-3` | `skills/dev-plan/SKILL.md` | 1 | noted | a reference to the rule; still true |
| K2 | `R-RIG-3` | `skills/dev-plan/references/graph-schema.md` | 1 | noted | a reference to the rule; still true |
| K2 | `R-RIG-3` | `skills/dev-plan/references/requirements-wiki.md` | 1 | noted | a reference to the rule; still true |
| K2 | `R-RIG-3` | `skills/dev-review/references/review-report.md` | 1 | noted | a reference to the rule; still true |
| K3 | `R-RIG-4` | `.dev/followups.md` | 2 | noted | names the rule as a reference; still true |
| K3 | `R-RIG-4` | `.dev/handoff/pr-2-checkpoint.md` | 2 | historical | record of an earlier Issue; D-039 supersedes it |
| K3 | `R-RIG-4` | `.dev/issue-1-phase1/reviews/round-1.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K3 | `R-RIG-4` | `.dev/issue-1-phase1/reviews/round-2.md` | 3 | historical | record of an earlier Issue; D-039 supersedes it |
| K3 | `R-RIG-4` | `.dev/issue-1-phase1/reviews/round-3.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K3 | `R-RIG-4` | `.dev/issue-1-phase1/reviews/round-4.md` | 2 | historical | record of an earlier Issue; D-039 supersedes it |
| K3 | `R-RIG-4` | `.dev/issue-101/reviews/design-round-2.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K3 | `R-RIG-4` | `.dev/issue-101/reviews/design-round-3.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K3 | `R-RIG-4` | `.dev/issue-101/reviews/impl-u1-round-2.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K3 | `R-RIG-4` | `.dev/issue-101/reviews/impl-u3-round-1.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K3 | `R-RIG-4` | `.dev/issue-104/plan.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K3 | `R-RIG-4` | `.dev/issue-104/reviews/design-round-1.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K3 | `R-RIG-4` | `.dev/issue-115/plan.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K3 | `R-RIG-4` | `.dev/issue-126/plan.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K3 | `R-RIG-4` | `.dev/issue-126/reviews/design-round-2.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K3 | `R-RIG-4` | `.dev/issue-130/plan.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K3 | `R-RIG-4` | `.dev/issue-135/reviews/design-round-2-triage.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K3 | `R-RIG-4` | `.dev/issue-18-core-audit/audit.md` | 2 | historical | record of an earlier Issue; D-039 supersedes it |
| K3 | `R-RIG-4` | `.dev/issue-18-core-audit/reviews/round-1.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K3 | `R-RIG-4` | `.dev/issue-18-core-audit/reviews/round-3.md` | 3 | historical | record of an earlier Issue; D-039 supersedes it |
| K3 | `R-RIG-4` | `.dev/issue-22-fu005-records/README.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K3 | `R-RIG-4` | `.dev/issue-22-fu005-records/fu005-checklist.md` | 2 | historical | record of an earlier Issue; D-039 supersedes it |
| K3 | `R-RIG-4` | `.dev/issue-22-fu005-records/fu005-spec.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K3 | `R-RIG-4` | `.dev/issue-31-fu005-pr3/reviews/round-1-deep.md` | 2 | historical | record of an earlier Issue; D-039 supersedes it |
| K3 | `R-RIG-4` | `.dev/issue-31-fu005-pr3/reviews/round-2-narrow-and-scan.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K3 | `R-RIG-4` | `.dev/issue-35-fu005-pr4/table-d-f.md` | 2 | historical | record of an earlier Issue; D-039 supersedes it |
| K3 | `R-RIG-4` | `CHANGELOG.md` | 1 | noted | the new entry says what changes; older entries are history |
| K3 | `R-RIG-4` | `docs/design-proposal.md` | 2 | changed | D-039 (zh, en) only |
| K3 | `R-RIG-4` | `docs/requirements/REQ-003-proportionate-rigor.md` | 1 | changed | text or source of this change |
| K3 | `R-RIG-4` | `docs/requirements/REQ-025-on-demand-core-loading.md` | 1 | noted | lists the rules that became index lines in FU-005 PR-4; the source map row says what R-RIG-4 holds now |
| K3 | `R-RIG-4` | `docs/requirements/log.md` | 1 | changed | new rows of Issue #148; the older rows are history |
| K3 | `R-RIG-4` | `skills/dev-core/SKILL.md` | 4 | changed | the rule text (stop rule of Core); the other hits are references |
| K3 | `R-RIG-4` | `skills/dev-core/source-map.md` | 1 | changed | the row says that R-RIG-4 gives the stop rule |
| K3 | `R-RIG-4` | `skills/dev-plan/SKILL.md` | 1 | noted | premises and options stay in the cited Core section |
| K4 | `DL-057` | `.dev/issue-123/plan.md` | 15 | historical | record of an earlier Issue; D-039 supersedes it |
| K4 | `DL-057` | `.dev/issue-123/reviews/design-round-1.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K4 | `DL-057` | `.dev/issue-123/reviews/impl-round-1.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K4 | `DL-057` | `CHANGELOG.md` | 1 | noted | the new entry says what changes; older entries are history |
| K4 | `DL-057` | `docs/design-proposal.md` | 4 | noted | D-039 (zh, en) says that the type is now `loosen`; D-038 keeps the type of its time |
| K4 | `DL-057` | `docs/requirements/REQ-009-subagent-model-effort.md` | 1 | noted | the header of the Issue #123 group; still true |
| K4 | `DL-057` | `docs/requirements/log.md` | 2 | historical | append-only log; D-039 supersedes it |
| K4 | `DL-057` | `skills/dev-core/deltas.md` | 7 | changed | type `loosen` |
| K4 | `DL-057` | `tests/test_each_dispatch_readback.py` | 1 | changed | pin of the new text |
| K4 | `DL-057` | `tests/test_orchestrator_setting.py` | 1 | noted | a docstring that names the row; still true |
| K5 | `DL-058` | `CHANGELOG.md` | 1 | noted | the new entry says what changes; older entries are history |
| K5 | `DL-058` | `docs/design-proposal.md` | 2 | changed | new text of this change |
| K5 | `DL-058` | `docs/requirements/REQ-009-subagent-model-effort.md` | 1 | changed | new text of this change |
| K5 | `DL-058` | `docs/requirements/REQ-012-review-convergence.md` | 1 | changed | new text of this change |
| K5 | `DL-058` | `docs/requirements/REQ-024-agent-write-and-delete.md` | 1 | changed | new text of this change |
| K5 | `DL-058` | `docs/requirements/log.md` | 5 | changed | new rows of Issue #148; the older rows are history |
| K5 | `DL-058` | `skills/dev-core/deltas.md` | 1 | changed | new text of this change |
| K5 | `DL-058` | `tests/test_each_dispatch_readback.py` | 2 | changed | pin of the new text |
| K6 | `D-039` | `CHANGELOG.md` | 1 | noted | the new entry says what changes; older entries are history |
| K6 | `D-039` | `docs/design-proposal.md` | 6 | changed | new text of this change |
| K6 | `D-039` | `docs/requirements/REQ-009-subagent-model-effort.md` | 1 | changed | new text of this change |
| K6 | `D-039` | `docs/requirements/REQ-012-review-convergence.md` | 1 | changed | new text of this change |
| K6 | `D-039` | `docs/requirements/log.md` | 5 | changed | new rows of Issue #148; the older rows are history |
| K6 | `D-039` | `skills/dev-core/deltas.md` | 1 | changed | new text of this change |
| K7 | `MR147-02` | `docs/requirements/REQ-003-proportionate-rigor.md` | 1 | changed | new text of this change |
| K7 | `MR147-02` | `docs/requirements/log.md` | 1 | changed | new rows of Issue #148; the older rows are history |
| K8 | `without a re-run` | `.dev/issue-128/plan.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K8 | `without a re-run` | `.dev/issue-95-readback-gate-reviews/plan.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K8 | `without a re-run` | `docs/design-proposal.md` | 3 | noted | the section 4 passage is changed; D-027 and D-028 are history, with a note at D-028 item 9; D-039 supersedes them |
| K8 | `without a re-run` | `docs/requirements/REQ-009-subagent-model-effort.md` | 2 | noted | the Issue #148 group overrides the earlier items |
| K8 | `without a re-run` | `docs/requirements/log.md` | 2 | historical | append-only log; D-039 supersedes it |
| K8 | `without a re-run` | `skills/dev-core/deltas.md` | 2 | historical | DL-042 and DL-043; DL-058 supersedes the matching parts |
| K8 | `without a re-run` | `skills/dev-core/references/readback-gate.md` | 1 | changed | now "except the one redo below" |
| K8 | `without a re-run` | `tests/test_each_dispatch_readback.py` | 1 | changed | pin of the new text |
| K9 | `不重新派工` | `.dev/issue-95-readback-gate-reviews/plan.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K9 | `不重新派工` | `docs/design-proposal.md` | 3 | noted | the section 4 passage is changed; D-027 and D-028 are history, with a note at D-028 item 9; D-039 supersedes them |
| K10 | `I77-C3` | `docs/design-proposal.md` | 2 | historical | D-027; D-039 supersedes it for a review, scan or explore |
| K10 | `I77-C3` | `docs/requirements/REQ-009-subagent-model-effort.md` | 1 | noted | the Issue #148 group overrides the earlier item |
| K10 | `I77-C3` | `skills/dev-core/references/readback-gate.md` | 1 | changed | now "except the one redo below" |
| K10 | `I77-C3` | `tests/test_each_dispatch_readback.py` | 1 | changed | pin of the new text |
| K11 | `co-change rule 2` | `.dev/issue-114/plan.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K11 | `co-change rule 2` | `.dev/issue-115/plan.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K11 | `co-change rule 2` | `.dev/issue-119/plan.md` | 2 | historical | record of an earlier Issue; D-039 supersedes it |
| K11 | `co-change rule 2` | `.dev/issue-120/plan.md` | 6 | historical | record of an earlier Issue; D-039 supersedes it |
| K11 | `co-change rule 2` | `.dev/issue-123/plan.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K11 | `co-change rule 2` | `.dev/issue-126/plan.md` | 2 | historical | record of an earlier Issue; D-039 supersedes it |
| K11 | `co-change rule 2` | `.dev/issue-126/reviews/design-round-2.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K11 | `co-change rule 2` | `.dev/issue-128/plan.md` | 2 | historical | record of an earlier Issue; D-039 supersedes it |
| K11 | `co-change rule 2` | `.dev/issue-128/reviews/impl-round-1.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K11 | `co-change rule 2` | `.dev/issue-130/plan.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K11 | `co-change rule 2` | `.dev/issue-130/reviews/design-round-1.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K11 | `co-change rule 2` | `.dev/issue-132/plan.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K11 | `co-change rule 2` | `.dev/issue-134/plan.md` | 3 | historical | record of an earlier Issue; D-039 supersedes it |
| K11 | `co-change rule 2` | `.dev/issue-135/plan.md` | 2 | historical | record of an earlier Issue; D-039 supersedes it |
| K11 | `co-change rule 2` | `.dev/issue-135/reviews/design-round-1-triage.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K11 | `co-change rule 2` | `.dev/issue-135/reviews/design-round-2-confirm-deep.md` | 3 | historical | record of an earlier Issue; D-039 supersedes it |
| K11 | `co-change rule 2` | `.dev/issue-135/reviews/design-round-2-triage.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K11 | `co-change rule 2` | `.dev/issue-137/plan.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K11 | `co-change rule 2` | `.dev/issue-140/plan.md` | 2 | historical | record of an earlier Issue; D-039 supersedes it |
| K11 | `co-change rule 2` | `CHANGELOG.md` | 1 | historical | the entry of Issue #101; D-039 supersedes it |
| K12 | `second co-change rule` | `docs/design-proposal.md` | 1 | changed | text or source of this change |
| K12 | `second co-change rule` | `docs/requirements/REQ-029-review-loop-checks.md` | 1 | changed | says that it is gone |
| K12 | `second co-change rule` | `docs/requirements/log.md` | 1 | changed | new rows of Issue #148; the older rows are history |
| K13 | `every record of the project` | `.dev/issue-101/plan.md` | 2 | historical | record of an earlier Issue; D-039 supersedes it |
| K14 | `highest row` | `.dev/issue-75-issue73-followup/plan.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K14 | `highest row` | `.dev/issue-96-pr2/plan.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K14 | `highest row` | `docs/design-proposal.md` | 2 | noted | section 4 says "highest row value"; the other hit is a decision of its time |
| K14 | `highest row` | `docs/requirements/REQ-009-subagent-model-effort.md` | 1 | noted | same meaning as "highest row value" (MR147-01): the row of the table gives the value |
| K14 | `highest row` | `skills/dev-core/SKILL.md` | 1 | changed | now "highest row value" (MR147-01) |
| K15 | `最高的那一列` | `docs/design-proposal.md` | 1 | historical | a decision of its time; section 4 is the current text |
| K16 | `wrapper or persistent state` | `CHANGELOG.md` | 1 | noted | the new entry says what changes; older entries are history |
| K17 | `the question that they answer` | `.dev/issue-123/reviews/design-round-1.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K17 | `the question that they answer` | `skills/dev-core/SKILL.md` | 1 | changed | R-AUTH-1 (card item E) |
| K17 | `the question that they answer` | `tests/test_orchestrator_setting.py` | 1 | changed | pin of the new text |
| K18 | `is it in the threat model` | `.dev/issue-104/plan.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K18 | `is it in the threat model` | `.dev/issue-106/plan.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K18 | `is it in the threat model` | `.dev/issue-115/plan.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K18 | `is it in the threat model` | `skills/dev-core/SKILL.md` | 1 | changed | the rule text (card item A) |
| K18 | `is it in the threat model` | `tests/test_rule_slimming.py` | 1 | changed | pin of the new text |
| K19 | `Relaxing Core is` | `.dev/followups.md` | 1 | noted | names the rule as a reference; still true |
| K19 | `Relaxing Core is` | `.dev/issue-126/cards-1.md` | 2 | historical | record of an earlier Issue; D-039 supersedes it |
| K19 | `Relaxing Core is` | `.dev/issue-126/plan.md` | 2 | historical | record of an earlier Issue; D-039 supersedes it |
| K19 | `Relaxing Core is` | `.dev/issue-126/reviews/design-round-1.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K19 | `Relaxing Core is` | `.dev/issue-128/cards-2.md` | 1 | historical | record of an earlier Issue; D-039 supersedes it |
| K19 | `Relaxing Core is` | `docs/design-proposal.md` | 1 | noted | D-021 quotes the definition of its time; relaxing Core is still always a defect |
| K19 | `Relaxing Core is` | `skills/dev-core/deltas.md` | 2 | changed | the type `loosen` |

## Reviews

Design: deep and security, before the card. Implementation: deep and security,
then the commit, push and text scans. The merging session runs the Merge Review.
