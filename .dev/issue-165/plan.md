# Project tool evidence for review (Issue #165)

Written per ASD-STE100 principles. Full conformance not verified.

Strict. Base f46a087f. Public instructions govern project-controlled
execution. No agent, permission, model, acceptance, Core pin or CI changes.
See REQ-038, D-045 and DL-065. Codex owns delivery. Claude independently
reviews the design and implementation, including security and the diff.

## Source trace

| Source (REQ-038 sources) | Acceptance | What the change preserves |
| --- | --- | --- |
| Option A, “在共用 dev-core 集中規定安全條件” and “無法確認就跳過並說明” | 1 | R-REV-8 covers every entry point, including a separate merging session. Check before delegation too. |
| Option A, “只執行已授權、確認不改檔” | 1 and Limits | No write grant, even for ignored caches. Required checks still block when evidence is missing. |
| Option A, “不會執行他人新增或修改程式碼” and later “若沒有 Claude 特有的風險或技術限制，就沿用 codex-dev-skills 的做法，不要額外加嚴。” | 2 | Apply the later instruction to both restrictions. Check what executes and which evidence applies. Do not use author or session identity as the test. |
| Issue #165, proposed change 1–2 and cases 1–4 | 1–3 | Check-only project commands, no installation, scope and results in the brief. Preserve REQ-033 command provenance. |
| Issue #165, proposed change 3–4 and cases 1–5 | 3–5 | Keep independent project-rule checks, manual assessment of gaps, failures and gate effects. Test both sides of the handoff. |

## Design decisions and limits

The design reviews of 2026-12-22 led to two changes in approach. First,
the merge gate can run without dev-implement. Put the safety check in
dev-core. Second, compare with codex-dev-skills at 78bad67e,
policies/reusable-workflow-contract.md, lines 58–81. A shell can run
project code with the user's privileges (risk, see README on Bash).
An author filter misses unsafe code already in the base and rejects safe
checks for contributors. The data a tool reads can come from a teammate.
Check the executable chain independently. R-CAP-3 and R-EXH-3 govern
reuse. The identity of the session alone cannot validate a result.

The independent design reviews of 2026-12-22 found these blockers.
SD165-01 required a stop for unsafe execution, including configuration
queries. SD165B-01 and DR165B-01 required the stop in a separate merge
session. R-REV-8 now covers both. SD165C-01 and DR165C-01 identified
an unreliable baseline for author checks. Apply the later instruction
in REQ-038 and check actual execution instead.

Claude reported design 4 (df004782) with no MUST-FIX. The two independent
reviews returned WARN for an unlisted opus ID at xhigh. SD165D-01 and
DR165D-01 fixed by checking before delegation. DR165D-02 partially
accepted. Preserve separate explicit authority under existing rules.
Reject an automatic exception for ignored output under option A.
No extra reviewer rights. A check that can write needs a different safe
form or other qualifying evidence under this procedure.

## Worked examples

Synthetic excerpts from the task brief and review report. A and B are
different candidate identities. K1 and K2 are different configurations.
The fictional lint and format commands shown below run without writes. Each named run record
contains the actual selected paths, arguments and per-rule results.
All inputs match the target unless the example identifies a difference.

### Separate facts

Tool evidence (routine and deep reviews): staged A, src/a.py, config K1.
Run 1, `lint --check src/a.py`, lint 2, unused imports U1 enabled, exit 0,
passed. Run 2, `format --check src/a.py`, format 3, final newline F1
enabled, exit 0, passed. Both selected this file. No exclusions.

## Verification evidence

Staged A, src/a.py, K1. Runs 1 and 2 match. U1 and F1 passed.
No duplicate manual check. Logic and security still need review.

### Failed and unsafe

Tool evidence (routine and deep reviews): staged A, src/a.py, K1.
Run 3, `lint --check src/a.py`, lint 2, U1 enabled, no exclusions,
exit 1, failed. Required format 3 check not run. Its wrapper loads
unverified configuration code and would rewrite the file.

## Verification evidence

Staged A, src/a.py, K1. U1 failed in run 3. Report the unused import.
F1 not tool-verified (unsafe wrapper). Required checks block readiness.

### Missing coverage

Tool evidence (routine and deep reviews): staged A, K1. No configured
checker for PEP 8 indentation in src/b.py. Optional format 3 not run
on src/c.py (missing executable). CI run 4, lint 2, exit 0. K1 excluded
src/d.py and disabled U1 in src/e.py. An inline suppression excludes
U1 in src/f.py. No matching tool evidence for these rules.

## Verification evidence

Staged A, K1. PEP 8 indentation in src/b.py not tool-verified (no tool).
Manual assessment found four spaces. F1 in src/c.py not tool-verified
(missing executable). U1 not tool-verified in src/d.py (excluded),
src/e.py (disabled) and src/f.py (suppressed). No new gate.

### Different candidate

Tool evidence (routine and deep reviews): staged B, src/a.py, K2.
Run 1 passed U1 on local A with K1. The staged file differs. K2 also
changes the rule selection. A worker receipt gives no supporting evidence.
The PR changed its own CI job to omit this file.

## Verification evidence

Staged B, src/a.py, K2. U1 not tool-verified (file and configuration
mismatch). Neither the receipt nor the changed CI job covers the gap.

### Path safety (before dispatch)

A file named `-sample.py` is data. Use a verified literal path form such
as `./-sample.py` if the tool accepts it as a path. If that cannot be
established, skip this invocation and state the reason. Do not pass the
bare name as an option.

## Verification plan

Run tests/test_tool_evidence.py and the review, staged binding, fix-delta
and project-rule tests. Check the negative controls against the examples.
Run the graph validator, scripts/validate.sh, and the full diff review.
Check one default Read of dev-core (REQ-032). On 2026-12-22 the CLI
2.1.339 trial returned all 72660 bytes after removal of line numbers.
After IR165D-01 the CLI called Read twice despite a request for one
call. Each default call alone returned all 72738 bytes, including the
final LF. IR165D-02 fixed the example and rule assertions. Nine altered
inputs that passed before the fix failed after it. IR165D-03 added
the source map to the graph node.
These examples and tests verify instructions, not actual model behavior,
tool availability or token savings. Check an independent security review
and Security Diff Scan, then full Merge Review and platform checks.

## Index search

- K1 `R-REV-8`
- K2 `REQ-038`
- K3 `D-045`
- K4 `DL-065`
- K5 `#165`
- K6 `not tool-verified`
- K7 `Tool evidence (routine and deep reviews)`
- K8 `Project linters and formatters`
- K9 `專案的程式碼檢查與格式驗證`
- K10 `專案工具的檢查範圍`

| Key | File | Lines | Disposition | Reason |
| --- | --- | --- | --- | --- |
| K1 | .dev/followups.md | 3 | historical | Earlier objective record. Its scope stays unchanged. |
| K1 | .dev/issue-1-phase1/reviews/round-1.md | 1 | historical | Earlier objective record. Its scope stays unchanged. |
| K1 | .dev/issue-1-phase1/reviews/round-2.md | 3 | historical | Earlier objective record. Its scope stays unchanged. |
| K1 | .dev/issue-1-phase1/reviews/round-3.md | 1 | historical | Earlier objective record. Its scope stays unchanged. |
| K1 | .dev/issue-101/cards-11.md | 3 | historical | Earlier objective record. Its scope stays unchanged. |
| K1 | .dev/issue-101/cards-14.md | 1 | historical | Earlier objective record. Its scope stays unchanged. |
| K1 | .dev/issue-101/cards-4.md | 1 | historical | Earlier objective record. Its scope stays unchanged. |
| K1 | .dev/issue-101/plan.md | 2 | historical | Earlier objective record. Its scope stays unchanged. |
| K1 | .dev/issue-101/reviews/design-round-1.md | 1 | historical | Earlier objective record. Its scope stays unchanged. |
| K1 | .dev/issue-101/reviews/design-round-3.md | 1 | historical | Earlier objective record. Its scope stays unchanged. |
| K1 | .dev/issue-101/reviews/impl-u2-round-1.md | 2 | historical | Earlier objective record. Its scope stays unchanged. |
| K1 | .dev/issue-106/cards-8.md | 1 | historical | Earlier objective record. Its scope stays unchanged. |
| K1 | .dev/issue-106/plan.md | 1 | historical | Earlier objective record. Its scope stays unchanged. |
| K1 | .dev/issue-106/reviews/pr2-design-round-1.md | 1 | historical | Earlier objective record. Its scope stays unchanged. |
| K1 | .dev/issue-120/plan.md | 1 | historical | Earlier objective record. Its scope stays unchanged. |
| K1 | .dev/issue-120/reviews/design-round-2.md | 1 | historical | Earlier objective record. Its scope stays unchanged. |
| K1 | .dev/issue-128/plan.md | 1 | historical | Earlier objective record. Its scope stays unchanged. |
| K1 | .dev/issue-153/plan.md | 1 | historical | Earlier objective record. Its scope stays unchanged. |
| K1 | .dev/issue-153/reviews/design-round-5.md | 1 | historical | Earlier objective record. Its scope stays unchanged. |
| K1 | .dev/issue-153/reviews/design-round-6.md | 1 | historical | Earlier objective record. Its scope stays unchanged. |
| K1 | .dev/issue-16-single-source-rules/graph.json | 1 | historical | Earlier objective record. Its scope stays unchanged. |
| K1 | .dev/issue-16-single-source-rules/reviews/round-3.md | 1 | historical | Earlier objective record. Its scope stays unchanged. |
| K1 | .dev/issue-16-single-source-rules/reviews/round-4.md | 1 | historical | Earlier objective record. Its scope stays unchanged. |
| K1 | .dev/issue-16-single-source-rules/reviews/round-5.md | 1 | historical | Earlier objective record. Its scope stays unchanged. |
| K1 | .dev/issue-16-single-source-rules/reviews/round-7.md | 1 | historical | Earlier objective record. Its scope stays unchanged. |
| K1 | .dev/issue-18-core-audit/audit.md | 2 | historical | Earlier objective record. Its scope stays unchanged. |
| K1 | .dev/issue-18-core-audit/reviews/round-1.md | 2 | historical | Earlier objective record. Its scope stays unchanged. |
| K1 | .dev/issue-18-core-audit/reviews/round-3.md | 2 | historical | Earlier objective record. Its scope stays unchanged. |
| K1 | .dev/issue-18-core-audit/reviews/round-4.md | 1 | historical | Earlier objective record. Its scope stays unchanged. |
| K1 | .dev/issue-22-fu005-records/fu005-checklist.md | 4 | historical | Earlier objective record. Its scope stays unchanged. |
| K1 | .dev/issue-22-fu005-records/fu005-spec.md | 2 | historical | Earlier objective record. Its scope stays unchanged. |
| K1 | .dev/issue-22-fu005-records/reviews/round-1.md | 1 | historical | Earlier objective record. Its scope stays unchanged. |
| K1 | .dev/issue-31-fu005-pr3/comparison.md | 2 | historical | Earlier objective record. Its scope stays unchanged. |
| K1 | .dev/issue-31-fu005-pr3/reviews/round-0-security-design.md | 1 | historical | Earlier objective record. Its scope stays unchanged. |
| K1 | .dev/issue-31-fu005-pr3/reviews/round-1-deep.md | 1 | historical | Earlier objective record. Its scope stays unchanged. |
| K1 | .dev/issue-31-fu005-pr3/reviews/round-2-narrow-and-scan.md | 1 | historical | Earlier objective record. Its scope stays unchanged. |
| K1 | .dev/issue-35-fu005-pr4/table-d-f.md | 2 | historical | Earlier objective record. Its scope stays unchanged. |
| K1 | CHANGELOG.md | 3 | changed | Covers tool evidence or its tests. |
| K1 | agents/dev-explorer.md | 1 | noted | The existing masking duty stays. |
| K1 | agents/dev-implementer.md | 1 | noted | The existing masking duty stays. |
| K1 | agents/dev-reviewer.md | 2 | noted | The existing masking duty stays. |
| K1 | agents/dev-security-reviewer.md | 2 | noted | The existing masking duty stays. |
| K1 | docs/core-feedback.md | 4 | noted | Existing evidence and masking rules still apply. |
| K1 | docs/design-proposal.md | 8 | changed | Covers tool evidence or its tests. |
| K1 | docs/requirements/REQ-022-single-source-rules.md | 2 | noted | Existing evidence and masking rules still apply. |
| K1 | docs/requirements/REQ-024-agent-write-and-delete.md | 1 | noted | Existing evidence and masking rules still apply. |
| K1 | docs/requirements/REQ-026-lessons-skill.md | 3 | noted | Existing evidence and masking rules still apply. |
| K1 | docs/requirements/REQ-029-review-loop-checks.md | 4 | noted | Existing evidence and masking rules still apply. |
| K1 | docs/requirements/REQ-038-tool-evidence.md | 1 | changed | Covers tool evidence or its tests. |
| K1 | docs/requirements/log.md | 3 | changed | Covers tool evidence or its tests. |
| K1 | skills/dev-core/SKILL.md | 6 | changed | Covers tool evidence or its tests. |
| K1 | skills/dev-core/deltas.md | 7 | changed | Covers tool evidence or its tests. |
| K1 | skills/dev-core/source-map.md | 1 | changed | Covers tool evidence or its tests. |
| K1 | skills/dev-deliver/references/task-brief.md | 1 | changed | Covers tool evidence or its tests. |
| K1 | skills/dev-implement/SKILL.md | 1 | changed | Covers tool evidence or its tests. |
| K1 | skills/dev-retro/SKILL.md | 1 | noted | Existing evidence and masking rules still apply. |
| K1 | skills/dev-review/SKILL.md | 2 | changed | Covers tool evidence or its tests. |
| K1 | skills/dev-review/references/decision-card.md | 1 | noted | Existing evidence and masking rules still apply. |
| K1 | skills/dev-review/references/earlier-reports.md | 1 | noted | Existing evidence and masking rules still apply. |
| K1 | skills/dev-review/references/project-rules.md | 1 | noted | Existing evidence and masking rules still apply. |
| K1 | skills/dev-review/references/review-report.md | 4 | changed | Covers tool evidence or its tests. |
| K1 | tests/test_each_dispatch_readback.py | 1 | noted | Existing checks still apply. |
| K1 | tests/test_review_loop_rules.py | 1 | noted | Existing checks still apply. |
| K1 | tests/test_tool_evidence.py | 1 | changed | Covers tool evidence or its tests. |
| K2 | CHANGELOG.md | 1 | changed | Covers tool evidence or its tests. |
| K2 | docs/design-proposal.md | 2 | changed | Covers tool evidence or its tests. |
| K2 | docs/requirements/REQ-038-tool-evidence.md | 1 | changed | Covers tool evidence or its tests. |
| K2 | docs/requirements/index.md | 1 | changed | Covers tool evidence or its tests. |
| K2 | docs/requirements/log.md | 2 | changed | Covers tool evidence or its tests. |
| K2 | skills/dev-core/deltas.md | 1 | changed | Covers tool evidence or its tests. |
| K3 | CHANGELOG.md | 1 | changed | Covers tool evidence or its tests. |
| K3 | docs/design-proposal.md | 2 | changed | Covers tool evidence or its tests. |
| K3 | skills/dev-core/deltas.md | 1 | changed | Covers tool evidence or its tests. |
| K4 | CHANGELOG.md | 1 | changed | Covers tool evidence or its tests. |
| K4 | docs/design-proposal.md | 2 | changed | Covers tool evidence or its tests. |
| K4 | skills/dev-core/deltas.md | 1 | changed | Covers tool evidence or its tests. |
| K4 | skills/dev-core/source-map.md | 1 | changed | Covers tool evidence or its tests. |
| K5 | CHANGELOG.md | 1 | changed | Covers tool evidence or its tests. |
| K5 | README.md | 2 | changed | Covers tool evidence or its tests. |
| K5 | docs/design-proposal.md | 2 | changed | Covers tool evidence or its tests. |
| K5 | docs/requirements/REQ-038-tool-evidence.md | 4 | changed | Covers tool evidence or its tests. |
| K5 | docs/requirements/index.md | 1 | changed | Covers tool evidence or its tests. |
| K5 | docs/requirements/log.md | 2 | changed | Covers tool evidence or its tests. |
| K5 | skills/dev-core/SKILL.md | 1 | changed | Covers tool evidence or its tests. |
| K5 | skills/dev-core/deltas.md | 1 | changed | Covers tool evidence or its tests. |
| K5 | tests/test_tool_evidence.py | 1 | changed | Covers tool evidence or its tests. |
| K6 | README.md | 2 | changed | Covers tool evidence or its tests. |
| K6 | docs/requirements/REQ-038-tool-evidence.md | 1 | changed | Covers tool evidence or its tests. |
| K6 | skills/dev-review/references/review-report.md | 1 | changed | Covers tool evidence or its tests. |
| K6 | tests/test_tool_evidence.py | 7 | changed | Covers tool evidence or its tests. |
| K7 | skills/dev-deliver/references/task-brief.md | 1 | changed | Covers tool evidence or its tests. |
| K8 | README.md | 1 | changed | Covers tool evidence or its tests. |
| K8 | skills/dev-core/SKILL.md | 1 | changed | Covers tool evidence or its tests. |
| K8 | skills/dev-core/deltas.md | 1 | changed | Covers tool evidence or its tests. |
| K9 | README.md | 1 | changed | Covers tool evidence or its tests. |
| K10 | docs/design-proposal.md | 1 | changed | Covers tool evidence or its tests. |
