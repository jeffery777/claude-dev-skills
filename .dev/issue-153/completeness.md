# Completeness checks before the commit (dev-plan step 6)

Run on the index from the top of the worktree (`git rev-parse --show-prefix` printed an empty line), each command alone, with the form `git --no-replace-objects --literal-pathspecs -c core.quotePath=false grep --cached -c -F -i -e '<string>' --`. Exit code 0 for K1 to K13 and K15. K14 holds `'`, so it fails the value rule and was not put into a command (check by reading: two hits outside this folder, the REQ-033 non-goal and the historical log row of 2026-12-17, both still true). K12 is limited to `README.md`. Files under `.dev/issue-153/` get no rows.

Co-change rule 1: the `--name-only` command (exit 0) lists `REQ-033-review-briefs-and-spot-check.md`, `index.md` and `log.md`; the `-U0` command on `log.md` (exit 0) has 9 lines that start with `+|`, each with REQ-033 in the REQ column, and no line that starts with `-|`. Result: pass.

| K | Path | Count | Disposition | Reason |
| --- | --- | --- | --- | --- |
| K1 | `.dev/issue-95-readback-gate-reviews/plan.md` | 1 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K1 | `skills/dev-review/SKILL.md` | 1 | changed | this change edits it |
| K1 | `tests/test_review_brief_rules.py` | 1 | changed | this change edits it |
| K2 | `.dev/followups.md` | 6 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K2 | `.dev/issue-101/cards-11.md` | 1 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K2 | `.dev/issue-101/plan.md` | 11 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K2 | `.dev/issue-101/reviews/impl-u2-round-1.md` | 1 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K2 | `.dev/issue-104/plan.md` | 2 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K2 | `.dev/issue-106/plan.md` | 1 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K2 | `.dev/issue-123/plan.md` | 1 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K2 | `.dev/issue-128/plan.md` | 2 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K2 | `.dev/issue-128/reviews/design-round-2.md` | 1 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K2 | `.dev/issue-128/reviews/impl-round-1.md` | 1 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K2 | `.dev/issue-132/plan.md` | 1 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K2 | `.dev/issue-134/plan.md` | 1 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K2 | `.dev/issue-16-single-source-rules/inventory.md` | 1 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K2 | `.dev/issue-16-single-source-rules/reviews/round-1.md` | 1 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K2 | `.dev/issue-16-single-source-rules/reviews/round-4.md` | 1 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K2 | `.dev/issue-16-single-source-rules/reviews/round-5.md` | 3 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K2 | `.dev/issue-18-core-audit/audit.md` | 1 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K2 | `.dev/issue-20-fu013/graph.json` | 3 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K2 | `.dev/issue-20-fu013/reviews/round-1.md` | 1 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K2 | `.dev/issue-22-fu005-records/README.md` | 1 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K2 | `.dev/issue-22-fu005-records/fu005-checklist.md` | 4 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K2 | `.dev/issue-22-fu005-records/fu005-spec.md` | 7 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K2 | `.dev/issue-22-fu005-records/reviews/round-1.md` | 1 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K2 | `.dev/issue-31-fu005-pr3/comparison.md` | 2 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K2 | `.dev/issue-31-fu005-pr3/graph.json` | 2 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K2 | `.dev/issue-31-fu005-pr3/reviews/round-0-security-design.md` | 2 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K2 | `.dev/issue-31-fu005-pr3/reviews/round-1-deep.md` | 2 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K2 | `.dev/issue-31-fu005-pr3/reviews/round-2-narrow-and-scan.md` | 1 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K2 | `.dev/issue-31-fu005-pr3/reviews/round-3-narrow-and-scan.md` | 1 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K2 | `.dev/issue-35-fu005-pr4/table-d-f.md` | 3 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K2 | `.dev/issue-40-fu011/graph.json` | 1 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K2 | `.dev/issue-50-fu018/graph.json` | 3 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K2 | `.dev/issue-73-model-routing/graph.json` | 2 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K2 | `.dev/issue-73-model-routing/plan.md` | 4 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K2 | `.dev/issue-73-model-routing/reviews/round-4.md` | 1 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K2 | `.dev/issue-75-issue73-followup/plan.md` | 4 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K2 | `.dev/issue-75-issue73-followup/reviews/round-2.md` | 1 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K2 | `.dev/issue-77-effort-readback/plan.md` | 2 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K2 | `.dev/issue-78-relay-edges/plan.md` | 3 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K2 | `.dev/issue-93-readback-gate-dispatch/graph.json` | 2 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K2 | `.dev/issue-93-readback-gate-dispatch/plan.md` | 1 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K2 | `.dev/issue-96-pr2/plan.md` | 2 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K2 | `.dev/issue-96-pr3/plan.md` | 6 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K2 | `CHANGELOG.md` | 6 | changed | this change edits it |
| K2 | `docs/core-feedback.md` | 4 | noted | names the template or its fields for other uses (dev-deliver, CB-6, earlier decisions); still true, dev-review now uses it too |
| K2 | `docs/design-proposal.md` | 35 | changed | this change edits it |
| K2 | `docs/requirements/REQ-009-subagent-model-effort.md` | 6 | noted | names the template or its fields for other uses (dev-deliver, CB-6, earlier decisions); still true, dev-review now uses it too |
| K2 | `docs/requirements/REQ-022-single-source-rules.md` | 2 | noted | names the template or its fields for other uses (dev-deliver, CB-6, earlier decisions); still true, dev-review now uses it too |
| K2 | `docs/requirements/REQ-024-agent-write-and-delete.md` | 2 | noted | names the template or its fields for other uses (dev-deliver, CB-6, earlier decisions); still true, dev-review now uses it too |
| K2 | `docs/requirements/REQ-025-on-demand-core-loading.md` | 3 | noted | names the template or its fields for other uses (dev-deliver, CB-6, earlier decisions); still true, dev-review now uses it too |
| K2 | `docs/requirements/REQ-026-lessons-skill.md` | 1 | noted | names the template or its fields for other uses (dev-deliver, CB-6, earlier decisions); still true, dev-review now uses it too |
| K2 | `docs/requirements/REQ-029-review-loop-checks.md` | 7 | noted | names the template or its fields for other uses (dev-deliver, CB-6, earlier decisions); still true, dev-review now uses it too |
| K2 | `docs/requirements/REQ-033-review-briefs-and-spot-check.md` | 5 | changed | this change edits it |
| K2 | `docs/requirements/index.md` | 1 | changed | this change edits it |
| K2 | `docs/requirements/log.md` | 5 | changed | this change edits it |
| K2 | `skills/dev-core/SKILL.md` | 1 | noted | names the template or its fields for other uses (dev-deliver, CB-6, earlier decisions); still true, dev-review now uses it too |
| K2 | `skills/dev-core/deltas.md` | 6 | changed | this change edits it |
| K2 | `skills/dev-deliver/SKILL.md` | 1 | noted | names the template or its fields for other uses (dev-deliver, CB-6, earlier decisions); still true, dev-review now uses it too |
| K2 | `skills/dev-review/SKILL.md` | 1 | changed | this change edits it |
| K2 | `tests/test_each_dispatch_readback.py` | 1 | noted | names the template or its fields for other uses (dev-deliver, CB-6, earlier decisions); still true, dev-review now uses it too |
| K2 | `tests/test_review_brief_rules.py` | 6 | changed | this change edits it |
| K2 | `tests/test_review_loop_rules.py` | 5 | noted | names the template or its fields for other uses (dev-deliver, CB-6, earlier decisions); still true, dev-review now uses it too |
| K2 | `vendor/engineering-workflow-core/docs/architecture/dependency-inventory.md` | 1 | noted | vendored Core text; not pack text |
| K3 | `.dev/followups.md` | 1 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K3 | `skills/dev-deliver/references/task-brief.md` | 1 | changed | this change edits it |
| K4 | `.dev/issue-10-cleanups/reviews/round-1.md` | 1 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K4 | `.dev/issue-106/plan.md` | 2 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K4 | `.dev/issue-114/reviews/impl-u1-round-1.md` | 1 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K4 | `.dev/issue-115/reviews/impl-round-1.md` | 1 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K4 | `.dev/issue-18-core-audit/audit.md` | 3 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K4 | `.dev/issue-18-core-audit/reviews/round-1.md` | 1 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K4 | `.dev/issue-18-core-audit/reviews/round-2.md` | 1 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K4 | `.dev/issue-18-core-audit/reviews/round-3.md` | 1 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K4 | `.dev/issue-18-core-audit/reviews/round-4.md` | 2 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K4 | `.dev/issue-32-sr21b-001/reviews/round-1.md` | 1 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K4 | `CHANGELOG.md` | 3 | changed | this change edits it |
| K4 | `docs/design-proposal.md` | 4 | changed | this change edits it |
| K4 | `docs/requirements/REQ-023-core-audit.md` | 2 | noted | the R-WRT-2 spot-check obligation and its record; still true |
| K4 | `docs/requirements/REQ-033-review-briefs-and-spot-check.md` | 4 | changed | this change edits it |
| K4 | `docs/requirements/index.md` | 1 | changed | this change edits it |
| K4 | `docs/requirements/log.md` | 2 | changed | this change edits it |
| K4 | `skills/dev-core/SKILL.md` | 2 | noted | the R-WRT-2 spot-check obligation and its record; still true |
| K4 | `skills/dev-core/deltas.md` | 3 | changed | this change edits it |
| K4 | `skills/dev-core/source-map.md` | 2 | noted | the R-WRT-2 spot-check obligation and its record; still true |
| K4 | `skills/dev-review/references/review-report.md` | 1 | changed | this change edits it |
| K4 | `tests/test_review_brief_rules.py` | 2 | changed | this change edits it |
| K5 | `.dev/issue-106/plan.md` | 1 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K5 | `.dev/issue-119/plan.md` | 1 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K5 | `.dev/issue-134/plan.md` | 1 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K5 | `docs/design-proposal.md` | 2 | changed | this change edits it |
| K5 | `docs/requirements/REQ-033-review-briefs-and-spot-check.md` | 3 | changed | this change edits it |
| K5 | `docs/requirements/log.md` | 1 | changed | this change edits it |
| K5 | `skills/dev-core/SKILL.md` | 1 | noted | reuse rules of earlier review evidence (dev-gate, fix-delta); still true |
| K5 | `skills/dev-core/deltas.md` | 1 | changed | this change edits it |
| K5 | `skills/dev-gate/SKILL.md` | 2 | noted | reuse rules of earlier review evidence (dev-gate, fix-delta); still true |
| K5 | `skills/dev-review/SKILL.md` | 1 | changed | this change edits it |
| K5 | `tests/test_fix_delta_rules.py` | 2 | noted | reuse rules of earlier review evidence (dev-gate, fix-delta); still true |
| K5 | `tests/test_review_brief_rules.py` | 2 | changed | this change edits it |
| K6 | `.dev/issue-10-cleanups/reviews/round-1.md` | 1 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K6 | `.dev/issue-106/reviews/pr2-design-round-1.md` | 1 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K6 | `.dev/issue-106/reviews/pr2-round-1.md` | 1 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K6 | `.dev/issue-114/reviews/impl-u1-round-1.md` | 1 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K6 | `.dev/issue-114/reviews/impl-u2-round-1.md` | 1 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K6 | `.dev/issue-114/reviews/impl-u3-round-1.md` | 1 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K6 | `.dev/issue-119/plan.md` | 3 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K6 | `.dev/issue-122/plan.md` | 2 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K6 | `.dev/issue-123/reviews/design-round-1.md` | 1 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K6 | `.dev/issue-123/reviews/impl-round-1.md` | 1 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K6 | `.dev/issue-123/reviews/impl-round-2.md` | 1 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K6 | `.dev/issue-128/plan.md` | 1 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K6 | `.dev/issue-128/reviews/impl-round-2.md` | 2 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K6 | `.dev/issue-132/reviews/scans.md` | 1 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K6 | `.dev/issue-134/plan.md` | 2 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K6 | `.dev/issue-135/plan.md` | 1 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K6 | `.dev/issue-137/cards-1.md` | 1 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K6 | `.dev/issue-137/plan.md` | 2 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K6 | `.dev/issue-137/reviews/design-round-1-deep.md` | 1 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K6 | `.dev/issue-137/reviews/design-round-1-security.md` | 1 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K6 | `.dev/issue-137/reviews/design-round-1-triage.md` | 1 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K6 | `.dev/issue-137/reviews/design-round-2-deep.md` | 1 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K6 | `.dev/issue-137/reviews/design-round-2-security.md` | 1 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K6 | `.dev/issue-137/reviews/design-round-4.md` | 1 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K6 | `.dev/issue-140/reviews/design-round-1-deep.md` | 1 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K6 | `.dev/issue-140/reviews/design-round-1-security.md` | 1 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K6 | `.dev/issue-146/reviews/design-round-1.md` | 1 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K6 | `.dev/issue-146/reviews/impl-round-1.md` | 2 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K6 | `.dev/issue-148/reviews/design-round-1.md` | 1 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K6 | `.dev/issue-148/reviews/design-round-2.md` | 1 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K6 | `.dev/issue-148/reviews/impl-round-1.md` | 2 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K6 | `.dev/issue-151/plan.md` | 1 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K6 | `.dev/issue-151/release-notes-v0.4.0.md` | 1 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K6 | `.dev/issue-151/reviews/design-round-1.md` | 1 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K6 | `.dev/issue-151/reviews/impl-round-1.md` | 1 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K6 | `.dev/issue-18-core-audit/audit.md` | 1 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K6 | `.dev/issue-22-fu005-records/fu005-checklist.md` | 1 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K6 | `.dev/issue-95-readback-gate-reviews/plan.md` | 1 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K6 | `CHANGELOG.md` | 2 | changed | this change edits it |
| K6 | `docs/design-proposal.md` | 4 | changed | this change edits it |
| K6 | `docs/requirements/REQ-012-review-convergence.md` | 2 | noted | verdict reuse rules and Core text; still true |
| K6 | `docs/requirements/REQ-033-review-briefs-and-spot-check.md` | 2 | changed | this change edits it |
| K6 | `docs/requirements/log.md` | 1 | changed | this change edits it |
| K6 | `skills/dev-core/SKILL.md` | 1 | noted | verdict reuse rules and Core text; still true |
| K6 | `skills/dev-core/deltas.md` | 3 | changed | this change edits it |
| K6 | `skills/dev-core/references/push-scan.md` | 2 | noted | verdict reuse rules and Core text; still true |
| K6 | `skills/dev-gate/SKILL.md` | 1 | noted | verdict reuse rules and Core text; still true |
| K6 | `skills/dev-gate/references/fix-delta-review.md` | 2 | noted | verdict reuse rules and Core text; still true |
| K6 | `skills/dev-gate/scripts/push_precheck.py` | 1 | noted | verdict reuse rules and Core text; still true |
| K6 | `skills/dev-review/SKILL.md` | 1 | changed | this change edits it |
| K6 | `tests/test_fix_delta_rules.py` | 4 | noted | verdict reuse rules and Core text; still true |
| K6 | `tests/test_pr_records.py` | 3 | noted | verdict reuse rules and Core text; still true |
| K6 | `tests/test_review_brief_rules.py` | 1 | changed | this change edits it |
| K6 | `vendor/engineering-workflow-core/contracts/exact-head-and-evidence.md` | 3 | noted | vendored Core text; not pack text |
| K6 | `vendor/engineering-workflow-core/contracts/review-and-security.md` | 1 | noted | vendored Core text; not pack text |
| K6 | `vendor/engineering-workflow-core/docs/companion/remaining-feedback-cases.md` | 2 | noted | vendored Core text; not pack text |
| K6 | `vendor/engineering-workflow-core/docs/maintenance/2026-10-31-consumer-feedback.md` | 2 | noted | vendored Core text; not pack text |
| K6 | `vendor/engineering-workflow-core/docs/maintenance/2026-11-04-issue-22-23-followup.md` | 3 | noted | vendored Core text; not pack text |
| K6 | `vendor/engineering-workflow-core/docs/maintenance/issue-22-23-upstream-candidate.md` | 3 | noted | vendored Core text; not pack text |
| K6 | `vendor/engineering-workflow-core/docs/provenance/source-map.md` | 2 | noted | vendored Core text; not pack text |
| K6 | `vendor/engineering-workflow-core/docs/releases/v0.1.0.md` | 2 | noted | vendored Core text; not pack text |
| K7 | `.dev/followups.md` | 2 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K7 | `.dev/issue-101/plan.md` | 10 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K7 | `.dev/issue-101/reviews/impl-u2-round-2.md` | 1 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K7 | `.dev/issue-16-single-source-rules/inventory.md` | 2 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K7 | `.dev/issue-16-single-source-rules/reviews/round-5.md` | 1 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K7 | `.dev/issue-18-core-audit/audit.md` | 1 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K7 | `.dev/issue-22-fu005-records/fu005-checklist.md` | 3 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K7 | `.dev/issue-22-fu005-records/fu005-spec.md` | 2 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K7 | `.dev/issue-35-fu005-pr4/table-d-f.md` | 1 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K7 | `.dev/issue-95-readback-gate-reviews/plan.md` | 1 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K7 | `.dev/issue-96-pr3/plan.md` | 1 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K7 | `CHANGELOG.md` | 1 | changed | this change edits it |
| K7 | `docs/design-proposal.md` | 4 | changed | this change edits it |
| K7 | `docs/requirements/REQ-025-on-demand-core-loading.md` | 1 | noted | the R-DEL-1 rule, its citations and the dev-retro dispatch (not in the Issue); still true |
| K7 | `docs/requirements/REQ-029-review-loop-checks.md` | 1 | noted | the R-DEL-1 rule, its citations and the dev-retro dispatch (not in the Issue); still true |
| K7 | `docs/requirements/log.md` | 1 | changed | this change edits it |
| K7 | `skills/dev-core/SKILL.md` | 1 | noted | the R-DEL-1 rule, its citations and the dev-retro dispatch (not in the Issue); still true |
| K7 | `skills/dev-core/deltas.md` | 5 | changed | this change edits it |
| K7 | `skills/dev-core/source-map.md` | 1 | noted | the R-DEL-1 rule, its citations and the dev-retro dispatch (not in the Issue); still true |
| K7 | `skills/dev-deliver/SKILL.md` | 1 | noted | the R-DEL-1 rule, its citations and the dev-retro dispatch (not in the Issue); still true |
| K7 | `skills/dev-deliver/references/task-brief.md` | 1 | changed | this change edits it |
| K7 | `skills/dev-retro/SKILL.md` | 1 | noted | the R-DEL-1 rule, its citations and the dev-retro dispatch (not in the Issue); still true |
| K7 | `skills/dev-review/SKILL.md` | 1 | changed | this change edits it |
| K7 | `tests/test_review_brief_rules.py` | 2 | changed | this change edits it |
| K7 | `tests/test_rule_citations.py` | 1 | noted | the R-DEL-1 rule, its citations and the dev-retro dispatch (not in the Issue); still true |
| K8 | `docs/design-proposal.md` | 1 | changed | this change edits it |
| K8 | `docs/requirements/REQ-033-review-briefs-and-spot-check.md` | 2 | changed | this change edits it |
| K8 | `skills/dev-review/SKILL.md` | 1 | changed | this change edits it |
| K8 | `tests/test_review_brief_rules.py` | 1 | changed | this change edits it |
| K9 | `CHANGELOG.md` | 1 | changed | this change edits it |
| K9 | `docs/design-proposal.md` | 2 | changed | this change edits it |
| K9 | `docs/requirements/REQ-033-review-briefs-and-spot-check.md` | 1 | changed | this change edits it |
| K9 | `docs/requirements/index.md` | 1 | changed | this change edits it |
| K9 | `docs/requirements/log.md` | 9 | changed | this change edits it |
| K9 | `skills/dev-core/deltas.md` | 1 | changed | this change edits it |
| K9 | `tests/test_review_brief_rules.py` | 1 | changed | this change edits it |
| K10 | `CHANGELOG.md` | 1 | changed | this change edits it |
| K10 | `docs/design-proposal.md` | 2 | changed | this change edits it |
| K10 | `docs/requirements/REQ-033-review-briefs-and-spot-check.md` | 1 | changed | this change edits it |
| K10 | `docs/requirements/log.md` | 1 | changed | this change edits it |
| K10 | `skills/dev-core/deltas.md` | 1 | changed | this change edits it |
| K10 | `tests/test_review_brief_rules.py` | 1 | changed | this change edits it |
| K11 | `.dev/issue-106/cards-1.md` | 1 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K11 | `.dev/issue-22-fu005-records/fu005-spec.md` | 1 | historical | record of an earlier objective; this change and D-041 supersede where they differ |
| K11 | `docs/design-proposal.md` | 4 | changed | this change edits it |
| K11 | `vendor/engineering-workflow-core/contracts/workflow.md` | 2 | noted | vendored Core text; not pack text |
| K11 | `vendor/engineering-workflow-core/contracts/writing.md` | 1 | noted | vendored Core text; not pack text |
| K11 | `vendor/engineering-workflow-core/docs/provenance/source-map.md` | 2 | noted | vendored Core text; not pack text |
| K12 | `README.md` | 4 | noted | "brief" in the Discover tier sentence and the brief and receipt contract row; still true |
| K13 | `CHANGELOG.md` | 1 | changed | this change edits it |
| K13 | `docs/design-proposal.md` | 2 | changed | this change edits it |
| K13 | `docs/requirements/log.md` | 1 | changed | this change edits it |
| K13 | `skills/dev-core/deltas.md` | 1 | changed | this change edits it |
| K13 | `tests/test_review_brief_rules.py` | 1 | changed | this change edits it |
