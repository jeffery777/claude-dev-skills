# Issue #163 — PR evidence trial

Strict. Base acd485e1. REQ-040. Codex owns the implementation and Claude
coordinates independent deep and security reviews including the diff scan.

Replay PR #173 without a live merge. Use the same historical revisions,
a disposable home, synthetic reviewers and simulated platform responses.
Check omitted verification, successful checks, wrong role, session, target
and dispatch, retry, resume, late findings and failed checks. Test real
host pairing separately. Run the repository checks on the candidate.

The first candidate could lose a finding, revive a failed ticket and drop
a required security review. Retest these cases. Do not publish test receipts
as real review evidence or change the user's acceptance record.

## Single-PR evidence, 2026-12-23

At tree 62c2f760 the controlled replay of PR #173 ran 23 cases against
the actual base 0c41df0e and head ee2969e4. The platform responses, user
record and reviewer events were fixtures. With the other inputs unchanged,
`decide` returned exit 1 and "missing review verification" when verification
was omitted. The complete three-role case passed. A new session with three
clean results could not clear the old blocking finding. Both independent
reviews still found defects. In particular, a target change could hide
findings and allow a ticket to count after the change was reversed.

Host checks on the earlier pairing implementation used two synthetic
dispatches per host. Both pairs matched and both swaps failed on each
host. Each host rejected the other session. These checks used metadata
and did not count as reviews.

- Desktop Code: native Bash supplied the session variable. Dispatch,
  completion and file identity matched. A resumed file grew before
  completion. File growth alone cannot prove completion.
- CLI 2.1.339: the external test passed the native stream session ID to
  the probe. Both native agent IDs matched. Automatic Bash propagation
  is BLOCKED. The host denied the read-only variable test in dontAsk mode.
  A zero CLI exit did not make the denied tool call a pass.

The next tests exercise drift before report validation, an incomplete scan,
severity spelling, platform checks and the output fields. No installation,
live merge, change to tool permissions or new acceptance took place.

## Result line and compatibility, 2026-12-23

Free text produced both false passes and false stops. The gate now reads
one structured result supplied by the reviewer. The main agent compares
it with the report. A discrepancy in prose alone is invisible to the
script. A malformed result remains in the finding history for disposition.
An unsuccessful check gives no credit.

The controlled PR #173 replay passed all 32 workflow cases with script
SHA-256 4cc93029098203883d2e7a8d580cdb839866a46c2dd380667e512557755cb5e9
and test module 01e7de1956b041f689065f6b1c02349da3bc2967682ffabe93acc85f0193848e.
The complete three-role case passed and omitted verification blocked.
Unknown levels, missing or duplicate result lines, incomplete scans and
drift did not count. A new session retained earlier findings.

The owner accepted delivery limited to verified hosts. CLI automatic ID
testing remains BLOCKED for a later test. With no ID, the new PR entry
stopped before dispatch and did not overwrite a pending case. The original
session could finish. The nine pre-existing scripts were unchanged from
acd485e1. Across seven existing modules, 320 tests passed with the outer
session variable absent, including the socket test on a compatible host.
These tests cover script behavior, not all interactive use.

## Scope and design record

The strict tier applies because the gate uses private persistent state to
decide whether a required review counts. Sources are the owner decisions
in REQ-040. The search covered the Core review, authorization and evidence
contracts, R-DEL-2, CB-4, R-REV-1 through R-REV-9, the report template,
the acceptance and read-back scripts, platform checks, FU-055 and the
existing tests for those paths. See graph.json for the work split.

The script binds a dispatch and checks its evidence before use. The state
keeps prior findings visible after restart. A session-only list would lose
them. A hook would require a host configuration change. The gate reports
tickets without reports because only the dispatcher can tell a cancelled
task from a result that was never submitted.

## Index search before commit

Counts exclude this objective folder. The final controlled replay is recorded with the PR. The earlier script and test digests above identify the result-line trial only.

| Key | String | File | Hits | Disposition | Reason |
| --- | --- | --- | --- | --- | --- |
| K1 | `REQ-040` | `.dev/followups.md` | 2 | changed | Trace the requirement and the PR scope. |
| K1 | `REQ-040` | `CHANGELOG.md` | 1 | changed | Trace the requirement and the PR scope. |
| K1 | `REQ-040` | `docs/requirements/REQ-040-review-evidence.md` | 1 | changed | Trace the requirement and the PR scope. |
| K1 | `REQ-040` | `docs/requirements/index.md` | 1 | changed | Trace the requirement and the PR scope. |
| K1 | `REQ-040` | `docs/requirements/log.md` | 2 | changed | Trace the requirement and the PR scope. |
| K2 | `FU-075` | `.dev/followups.md` | 1 | changed | Track the CLI test. |
| K2 | `FU-075` | `docs/requirements/REQ-040-review-evidence.md` | 1 | changed | Track the CLI test. |
| K3 | `merge_gate.py` | `README.md` | 2 | changed | Use the PR gate script. |
| K3 | `merge_gate.py` | `skills/dev-gate/SKILL.md` | 1 | changed | Use the PR gate script. |
| K3 | `merge_gate.py` | `tests/test_merge_gate.py` | 4 | changed | Use the PR gate script. |
| K4 | `GATE-RESULT` | `skills/dev-gate/SKILL.md` | 1 | changed | Use the structured result. |
| K4 | `GATE-RESULT` | `skills/dev-gate/scripts/merge_gate.py` | 4 | changed | Use the structured result. |
| K4 | `GATE-RESULT` | `tests/test_merge_gate.py` | 5 | changed | Use the structured result. |
| K5 | `tickets_without_report` | `skills/dev-gate/scripts/merge_gate.py` | 1 | changed | Count only reports for matching tickets. |
| K5 | `tickets_without_report` | `tests/test_merge_gate.py` | 2 | changed | Count only reports for matching tickets. |

## Setup comparison (REQ-041)

Use the prior setup rule for this transition. Compare Git objects without
loading code from either tree. Test permissions, unknown inputs, unchanged
limits, weaker limits, uncertainty and a change to the bound rules.
Keep version 4 as historical evidence. Version 5 changes the rule itself.
The per-clone key and user-only acceptance stay unchanged.

Core and the Codex binding protect the reviewed material and designated
resources. Neither grants the reviewer a temporary write channel. The one
stderr redirection does not establish a recurring need. Keep the existing
test-owned temporary-file exception and no new reviewer write permission.
The repeated omissions concerned dispatch and read-back. REQ-040 addresses
them in the PR gate. No hook or new runtime permission is needed.

## Follow-up to PR #174, 2026-12-24

PR #174 merged at 73974522 with the reviewed tree df664d39. The validate
and gitleaks checks passed. This is the base for node S. The earlier
inventory and replay results refer to the PR gate change.

- DEEPE-02. Refuse an incomplete security scan and a second use of a
  ticket after failed read-back. Removing each control in a separate
  fixture caused its new assertion to fail.
- PR174G-DEEP-01. A refused UNSET result with a matching ticket counted
  as missing after a clean retry. Save receipt on a match. Keep the
  unparsed result for disposition and leave a wrong ticket outstanding.
- PR174G-DEEP-03. Renames and ignored submodule updates gave different
  hashes. Use the report options on the merge base and head. A Git
  warning, including a rename limit warning, still stops the gate.

The initial design consultation used a disposable fixture and does not
count as a formal review. SD163-01 to SD163-05 cover the full comparison,
trusted independent review, user decisions, reuse and unsupported formats.
SD163-06 updates REQ-024 and D-032. SD163-07 adds version and tool tests.
SD163-08 keeps the merge base and the same Git options in both places.

The formal design confirmation on draft f8b96459 closed SD163-01 through
SD163-08. SE163-01 requires literal IDs to avoid selecting the index.
SE163-02 identifies the independent assessment and the applicable rules.
SE163-03 adds the Core version. Test the PR diff when the base moves.

Issue #167 proposed storing the accepted text digest in the record.
That would need a format change and migration outside REQ-041. Keep the
per-clone format. It cannot prove what text was displayed. Verify the
loaded script and text against the trusted revision before acceptance,
including for a repository load.

## Setup index search

The earlier table records the PR gate change. The following counts cover the setup comparison. Version 5 supersedes the earlier setup decision rule. Version 4 still describes v0.5.0.

| Key | String | File | Hits | Disposition | Reason |
| --- | --- | --- | --- | --- | --- |
| K6 | `REQ-041` | `CHANGELOG.md` | 1 | changed | Trace the comparison and upgrade. |
| K6 | `REQ-041` | `docs/design-proposal.md` | 2 | changed | Trace the comparison and upgrade. |
| K6 | `REQ-041` | `docs/requirements/REQ-024-agent-write-and-delete.md` | 1 | changed | Trace the comparison and upgrade. |
| K6 | `REQ-041` | `docs/requirements/REQ-041-setup-comparison.md` | 2 | changed | Trace the comparison and upgrade. |
| K6 | `REQ-041` | `docs/requirements/index.md` | 1 | changed | Trace the comparison and upgrade. |
| K6 | `REQ-041` | `docs/requirements/log.md` | 3 | changed | Trace the comparison and upgrade. |
| K7 | `D-032` | `.dev/issue-106/cards-1.md` | 3 | historical | Keep the earlier issue record. |
| K7 | `D-032` | `.dev/issue-106/cards-2.md` | 7 | historical | Keep the earlier issue record. |
| K7 | `D-032` | `.dev/issue-106/cards-3.md` | 2 | historical | Keep the earlier issue record. |
| K7 | `D-032` | `.dev/issue-106/graph.json` | 1 | historical | Keep the earlier issue record. |
| K7 | `D-032` | `.dev/issue-106/plan.md` | 35 | historical | Keep the earlier issue record. |
| K7 | `D-032` | `.dev/issue-106/reviews/design-round-1.md` | 9 | historical | Keep the earlier issue record. |
| K7 | `D-032` | `.dev/issue-106/reviews/design-round-3.md` | 1 | historical | Keep the earlier issue record. |
| K7 | `D-032` | `.dev/issue-106/reviews/pr1-round-1.md` | 7 | historical | Keep the earlier issue record. |
| K7 | `D-032` | `.dev/issue-106/reviews/pr1r-round-1.md` | 5 | historical | Keep the earlier issue record. |
| K7 | `D-032` | `.dev/issue-120/plan.md` | 1 | historical | Keep the earlier issue record. |
| K7 | `D-032` | `.dev/issue-128/plan.md` | 7 | historical | Keep the earlier issue record. |
| K7 | `D-032` | `.dev/issue-128/reviews/design-round-1.md` | 1 | historical | Keep the earlier issue record. |
| K7 | `D-032` | `.dev/issue-128/reviews/design-round-2.md` | 1 | historical | Keep the earlier issue record. |
| K7 | `D-032` | `CHANGELOG.md` | 2 | noted | The reference still identifies the decision and its scope. |
| K7 | `D-032` | `docs/design-proposal.md` | 6 | changed | Check the setup decision and version binding. |
| K7 | `D-032` | `docs/requirements/REQ-007-core-authority.md` | 2 | noted | The reference still identifies the decision and its scope. |
| K7 | `D-032` | `docs/requirements/REQ-024-agent-write-and-delete.md` | 3 | noted | The reference still identifies the decision and its scope. |
| K7 | `D-032` | `docs/requirements/REQ-036-project-rules.md` | 1 | noted | The reference still identifies the decision and its scope. |
| K7 | `D-032` | `docs/requirements/log.md` | 3 | noted | The reference still identifies the decision and its scope. |
| K7 | `D-032` | `skills/dev-core/SKILL.md` | 1 | noted | The reference still identifies the decision and its scope. |
| K7 | `D-032` | `skills/dev-core/deltas.md` | 3 | noted | The reference still identifies the decision and its scope. |
| K7 | `D-032` | `skills/dev-core/references/reviewer-acceptance.md` | 2 | changed | Check the setup decision and version binding. |
| K7 | `D-032` | `skills/dev-core/scripts/reviewer_acceptance.py` | 1 | noted | The reference still identifies the decision and its scope. |
| K7 | `D-032` | `skills/dev-core/source-map.md` | 1 | noted | The reference still identifies the decision and its scope. |
| K7 | `D-032` | `tests/test_reviewer_acceptance.py` | 1 | noted | The reference still identifies the decision and its scope. |
| K8 | `Setup change` | `.dev/issue-106/cards-4.md` | 3 | historical | Keep the earlier issue record. |
| K8 | `Setup change` | `.dev/issue-106/cards-6.md` | 1 | historical | Keep the earlier issue record. |
| K8 | `Setup change` | `.dev/issue-106/plan.md` | 7 | historical | Keep the earlier issue record. |
| K8 | `Setup change` | `.dev/issue-106/pr2-c12-design.md` | 1 | historical | Keep the earlier issue record. |
| K8 | `Setup change` | `.dev/issue-106/reviews/pr2-round-1.md` | 1 | historical | Keep the earlier issue record. |
| K8 | `Setup change` | `.dev/issue-106/reviews/pr3-round-1.md` | 1 | historical | Keep the earlier issue record. |
| K8 | `Setup change` | `.dev/issue-153/cards-1.md` | 4 | historical | Keep the earlier issue record. |
| K8 | `Setup change` | `.dev/issue-153/cards-3.md` | 3 | historical | Keep the earlier issue record. |
| K8 | `Setup change` | `.dev/issue-153/cards-4.md` | 3 | historical | Keep the earlier issue record. |
| K8 | `Setup change` | `.dev/issue-153/cards-5.md` | 3 | historical | Keep the earlier issue record. |
| K8 | `Setup change` | `.dev/issue-153/plan.md` | 4 | historical | Keep the earlier issue record. |
| K8 | `Setup change` | `.dev/issue-154/plan.md` | 3 | historical | Keep the earlier issue record. |
| K8 | `Setup change` | `.dev/issue-154/reviews/design-round-1.md` | 1 | historical | Keep the earlier issue record. |
| K8 | `Setup change` | `.dev/issue-167/release-notes-v0.5.0.md` | 1 | historical | Keep the earlier issue record. |
| K8 | `Setup change` | `CHANGELOG.md` | 2 | historical | Keep the previous setup and release history. |
| K8 | `Setup change` | `docs/design-proposal.md` | 6 | changed | Check the setup decision and version binding. |
| K8 | `Setup change` | `docs/requirements/REQ-007-core-authority.md` | 2 | noted | The reference still identifies the decision and its scope. |
| K8 | `Setup change` | `docs/requirements/REQ-024-agent-write-and-delete.md` | 1 | changed | Trace the narrower decision under REQ-041. |
| K8 | `Setup change` | `docs/requirements/REQ-034-staged-review-binding.md` | 1 | noted | The reference still identifies the decision and its scope. |
| K8 | `Setup change` | `docs/requirements/REQ-041-setup-comparison.md` | 1 | changed | Trace the narrower decision under REQ-041. |
| K8 | `Setup change` | `docs/requirements/index.md` | 1 | changed | Trace the narrower decision under REQ-041. |
| K8 | `Setup change` | `docs/requirements/log.md` | 2 | changed | Trace the narrower decision under REQ-041. |
| K8 | `Setup change` | `skills/dev-core/references/reviewer-acceptance.md` | 3 | changed | Check the setup decision and version binding. |
| K9 | `ACCEPTANCE_VERSION` | `.dev/issue-106/plan.md` | 4 | historical | Keep the earlier issue record. |
| K9 | `ACCEPTANCE_VERSION` | `.dev/issue-106/reviews/design-round-3.md` | 1 | historical | Keep the earlier issue record. |
| K9 | `ACCEPTANCE_VERSION` | `.dev/issue-106/reviews/pr1r-round-1.md` | 1 | historical | Keep the earlier issue record. |
| K9 | `ACCEPTANCE_VERSION` | `.dev/issue-106/reviews/pr3-round-1.md` | 1 | historical | Keep the earlier issue record. |
| K9 | `ACCEPTANCE_VERSION` | `.dev/issue-153/cards-1.md` | 1 | historical | Keep the earlier issue record. |
| K9 | `ACCEPTANCE_VERSION` | `.dev/issue-153/cards-3.md` | 1 | historical | Keep the earlier issue record. |
| K9 | `ACCEPTANCE_VERSION` | `.dev/issue-153/cards-4.md` | 1 | historical | Keep the earlier issue record. |
| K9 | `ACCEPTANCE_VERSION` | `.dev/issue-153/cards-5.md` | 1 | historical | Keep the earlier issue record. |
| K9 | `ACCEPTANCE_VERSION` | `scripts/check_reviewer_setup.py` | 1 | changed | Check the setup decision and version binding. |
| K9 | `ACCEPTANCE_VERSION` | `skills/dev-core/references/reviewer-acceptance.md` | 2 | changed | Check the setup decision and version binding. |
| K9 | `ACCEPTANCE_VERSION` | `skills/dev-core/scripts/reviewer_acceptance.py` | 3 | changed | Check the setup decision and version binding. |
| K9 | `ACCEPTANCE_VERSION` | `tests/test_reviewer_acceptance.py` | 11 | changed | Check the setup decision and version binding. |
| K9 | `ACCEPTANCE_VERSION` | `tests/test_reviewer_setup.py` | 1 | changed | Check the setup decision and version binding. |
| K10 | `version 4` | `.dev/issue-153/plan.md` | 2 | historical | Keep the earlier issue record. |
| K10 | `version 4` | `.dev/issue-153/reviews/design-round-4.md` | 1 | historical | Keep the earlier issue record. |
| K10 | `version 4` | `.dev/issue-154/plan.md` | 1 | historical | Keep the earlier issue record. |
| K10 | `version 4` | `.dev/issue-167/plan.md` | 4 | historical | Keep the earlier issue record. |
| K10 | `version 4` | `.dev/issue-167/release-notes-v0.5.0.md` | 5 | historical | Keep the earlier issue record. |
| K10 | `version 4` | `.dev/issue-167/reviews/design.md` | 1 | historical | Keep the earlier issue record. |
| K10 | `version 4` | `CHANGELOG.md` | 2 | historical | Keep the previous setup and release history. |
| K10 | `version 4` | `README.md` | 6 | historical | Keep the previous setup and release history. |
| K10 | `version 4` | `docs/design-proposal.md` | 1 | historical | Keep the previous setup and release history. |
| K10 | `version 4` | `docs/requirements/REQ-036-project-rules.md` | 1 | historical | Keep the previous setup and release history. |
| K10 | `version 4` | `docs/requirements/log.md` | 5 | historical | Keep the previous setup and release history. |
| K10 | `version 4` | `skills/dev-core/deltas.md` | 1 | historical | Keep the previous setup and release history. |
| K11 | `版本 4` | `.dev/issue-153/cards-4.md` | 1 | historical | Keep the earlier issue record. |
| K11 | `版本 4` | `.dev/issue-153/cards-5.md` | 8 | historical | Keep the earlier issue record. |
| K11 | `版本 4` | `.dev/issue-153/cards-6.md` | 1 | historical | Keep the earlier issue record. |
| K11 | `版本 4` | `.dev/issue-153/cards-7.md` | 2 | historical | Keep the earlier issue record. |
| K11 | `版本 4` | `.dev/issue-153/cards-8.md` | 1 | historical | Keep the earlier issue record. |
| K11 | `版本 4` | `.dev/issue-167/plan.md` | 1 | historical | Keep the earlier issue record. |
| K11 | `版本 4` | `.dev/issue-167/release-notes-v0.5.0.md` | 3 | historical | Keep the earlier issue record. |
| K11 | `版本 4` | `README.md` | 4 | historical | Keep the previous setup and release history. |
| K11 | `版本 4` | `docs/design-proposal.md` | 1 | historical | Keep the previous setup and release history. |
| K11 | `版本 4` | `docs/requirements/REQ-036-project-rules.md` | 6 | historical | Keep the previous setup and release history. |
| K12 | `version 5` | `CHANGELOG.md` | 2 | changed | Trace the comparison and upgrade. |
| K12 | `version 5` | `README.md` | 2 | changed | Trace the comparison and upgrade. |
| K12 | `version 5` | `docs/requirements/REQ-041-setup-comparison.md` | 1 | changed | Trace the comparison and upgrade. |
| K12 | `version 5` | `docs/requirements/log.md` | 1 | changed | Trace the comparison and upgrade. |
| K12 | `version 5` | `skills/dev-core/references/reviewer-acceptance.md` | 1 | changed | Trace the comparison and upgrade. |
| K13 | `版本 5` | `README.md` | 2 | changed | Trace the comparison and upgrade. |
| K13 | `版本 5` | `docs/design-proposal.md` | 1 | changed | Trace the comparison and upgrade. |
| K13 | `版本 5` | `docs/requirements/REQ-041-setup-comparison.md` | 2 | changed | Trace the comparison and upgrade. |
| K13 | `版本 5` | `docs/requirements/log.md` | 1 | changed | Trace the comparison and upgrade. |
| K14 | `check_reviewer_setup.py` | `skills/dev-core/references/reviewer-acceptance.md` | 1 | changed | Trace the comparison and upgrade. |
| K14 | `check_reviewer_setup.py` | `tests/test_reviewer_setup.py` | 1 | changed | Trace the comparison and upgrade. |
| K15 | `DEEPE-02` | — | 0 | noted | No match outside this record. |
| K16 | `PR174G-DEEP-01` | — | 0 | noted | No match outside this record. |
| K17 | `PR174G-DEEP-03` | — | 0 | noted | No match outside this record. |
| K18 | `tickets_without_report` | `skills/dev-gate/scripts/merge_gate.py` | 1 | changed | Cover submitted tickets and the recorded PR diff. |
| K18 | `tickets_without_report` | `tests/test_merge_gate.py` | 3 | changed | Cover submitted tickets and the recorded PR diff. |
| K19 | `--no-renames` | `.dev/issue-101/plan.md` | 2 | historical | Keep the earlier issue record. |
| K19 | `--no-renames` | `.dev/issue-106/plan.md` | 1 | historical | Keep the earlier issue record. |
| K19 | `--no-renames` | `.dev/issue-106/reviews/design-round-3.md` | 1 | historical | Keep the earlier issue record. |
| K19 | `--no-renames` | `.dev/issue-134/plan.md` | 3 | historical | Keep the earlier issue record. |
| K19 | `--no-renames` | `.dev/issue-134/reviews/design-round-3-confirm-security.md` | 1 | historical | Keep the earlier issue record. |
| K19 | `--no-renames` | `.dev/issue-135/reviews/design-round-1-triage.md` | 1 | historical | Keep the earlier issue record. |
| K19 | `--no-renames` | `.dev/issue-135/reviews/design-round-2-confirm-security.md` | 2 | historical | Keep the earlier issue record. |
| K19 | `--no-renames` | `.dev/issue-135/reviews/design-round-2-triage.md` | 1 | historical | Keep the earlier issue record. |
| K19 | `--no-renames` | `.dev/issue-137/plan.md` | 1 | historical | Keep the earlier issue record. |
| K19 | `--no-renames` | `.dev/issue-137/reviews/design-round-4.md` | 1 | historical | Keep the earlier issue record. |
| K19 | `--no-renames` | `.dev/issue-153/reviews/design-round-4.md` | 1 | historical | Keep the earlier issue record. |
| K19 | `--no-renames` | `.dev/issue-153/reviews/design-round-5.md` | 1 | historical | Keep the earlier issue record. |
| K19 | `--no-renames` | `.dev/issue-96-model-config/plan.md` | 1 | historical | Keep the earlier issue record. |
| K19 | `--no-renames` | `.dev/issue-96-pr2/plan.md` | 1 | historical | Keep the earlier issue record. |
| K19 | `--no-renames` | `.dev/issue-96-pr3/plan.md` | 1 | historical | Keep the earlier issue record. |
| K19 | `--no-renames` | `docs/requirements/REQ-021-platform-profile.md` | 1 | noted | A separate Git comparison keeps its own options. |
| K19 | `--no-renames` | `skills/dev-core/scripts/project_rules.py` | 1 | noted | A separate Git comparison keeps its own options. |
| K19 | `--no-renames` | `skills/dev-gate/references/fix-delta-review.md` | 1 | noted | A separate Git comparison keeps its own options. |
| K19 | `--no-renames` | `skills/dev-gate/references/platform-profile.md` | 1 | noted | A separate Git comparison keeps its own options. |
| K19 | `--no-renames` | `skills/dev-gate/scripts/fix_delta.py` | 3 | noted | A separate Git comparison keeps its own options. |
| K19 | `--no-renames` | `skills/dev-gate/scripts/platform_profile.py` | 1 | noted | A separate Git comparison keeps its own options. |
| K19 | `--no-renames` | `skills/dev-gate/scripts/push_precheck.py` | 1 | noted | A separate Git comparison keeps its own options. |
| K19 | `--no-renames` | `skills/dev-plan/SKILL.md` | 2 | noted | A separate Git comparison keeps its own options. |
| K19 | `--no-renames` | `tests/test_fix_delta_rules.py` | 2 | noted | A separate Git comparison keeps its own options. |
| K19 | `--no-renames` | `tests/test_review_loop_rules.py` | 1 | noted | A separate Git comparison keeps its own options. |
| K20 | `REQ-040` | `.dev/followups.md` | 2 | historical | Keep the earlier issue record. |
| K20 | `REQ-040` | `CHANGELOG.md` | 1 | changed | Cover submitted tickets and the recorded PR diff. |
| K20 | `REQ-040` | `docs/requirements/REQ-040-review-evidence.md` | 1 | noted | The reference still identifies the decision and its scope. |
| K20 | `REQ-040` | `docs/requirements/index.md` | 1 | noted | The reference still identifies the decision and its scope. |
| K20 | `REQ-040` | `docs/requirements/log.md` | 2 | noted | The reference still identifies the decision and its scope. |
| K21 | `REQ-024` | `.dev/followups.md` | 4 | historical | Keep the earlier issue record. |
| K21 | `REQ-024` | `.dev/issue-101/cards-12.md` | 1 | historical | Keep the earlier issue record. |
| K21 | `REQ-024` | `.dev/issue-101/plan.md` | 1 | historical | Keep the earlier issue record. |
| K21 | `REQ-024` | `.dev/issue-101/reviews/impl-u1-round-1.md` | 1 | historical | Keep the earlier issue record. |
| K21 | `REQ-024` | `.dev/issue-101/reviews/impl-u2-round-1.md` | 1 | historical | Keep the earlier issue record. |
| K21 | `REQ-024` | `.dev/issue-101/reviews/impl-u2-round-2.md` | 1 | historical | Keep the earlier issue record. |
| K21 | `REQ-024` | `.dev/issue-106/graph.json` | 3 | historical | Keep the earlier issue record. |
| K21 | `REQ-024` | `.dev/issue-106/plan.md` | 16 | historical | Keep the earlier issue record. |
| K21 | `REQ-024` | `.dev/issue-106/reviews/pr1-round-1.md` | 4 | historical | Keep the earlier issue record. |
| K21 | `REQ-024` | `.dev/issue-106/reviews/pr1r-round-1.md` | 1 | historical | Keep the earlier issue record. |
| K21 | `REQ-024` | `.dev/issue-123/plan.md` | 1 | historical | Keep the earlier issue record. |
| K21 | `REQ-024` | `.dev/issue-148/plan.md` | 4 | historical | Keep the earlier issue record. |
| K21 | `REQ-024` | `.dev/issue-153/completeness.md` | 1 | historical | Keep the earlier issue record. |
| K21 | `REQ-024` | `.dev/issue-153/plan.md` | 1 | historical | Keep the earlier issue record. |
| K21 | `REQ-024` | `.dev/issue-165/plan.md` | 1 | historical | Keep the earlier issue record. |
| K21 | `REQ-024` | `.dev/issue-20-fu013/graph.json` | 5 | historical | Keep the earlier issue record. |
| K21 | `REQ-024` | `.dev/issue-20-fu013/reviews/round-1.md` | 2 | historical | Keep the earlier issue record. |
| K21 | `REQ-024` | `.dev/issue-22-fu005-records/fu005-checklist.md` | 2 | historical | Keep the earlier issue record. |
| K21 | `REQ-024` | `.dev/issue-22-fu005-records/fu005-spec.md` | 2 | historical | Keep the earlier issue record. |
| K21 | `REQ-024` | `.dev/issue-22-fu005-records/reviews/round-1.md` | 2 | historical | Keep the earlier issue record. |
| K21 | `REQ-024` | `.dev/issue-27-fu004-baseline/report.md` | 1 | historical | Keep the earlier issue record. |
| K21 | `REQ-024` | `.dev/issue-31-fu005-pr3/reviews/round-0-security-design.md` | 3 | historical | Keep the earlier issue record. |
| K21 | `REQ-024` | `.dev/issue-31-fu005-pr3/reviews/round-1-deep.md` | 1 | historical | Keep the earlier issue record. |
| K21 | `REQ-024` | `.dev/issue-31-fu005-pr3/reviews/round-2-narrow-and-scan.md` | 1 | historical | Keep the earlier issue record. |
| K21 | `REQ-024` | `.dev/issue-32-sr21b-001/graph.json` | 5 | historical | Keep the earlier issue record. |
| K21 | `REQ-024` | `.dev/issue-32-sr21b-001/reviews/round-1.md` | 5 | historical | Keep the earlier issue record. |
| K21 | `REQ-024` | `.dev/issue-32-sr21b-001/reviews/round-2.md` | 3 | historical | Keep the earlier issue record. |
| K21 | `REQ-024` | `.dev/issue-38-fu004-after-pr4/report.md` | 2 | historical | Keep the earlier issue record. |
| K21 | `REQ-024` | `.dev/issue-42-fu016-pr1/graph.json` | 5 | historical | Keep the earlier issue record. |
| K21 | `REQ-024` | `.dev/issue-44-fu016-pr2/graph.json` | 5 | historical | Keep the earlier issue record. |
| K21 | `REQ-024` | `CHANGELOG.md` | 4 | changed | Cover submitted tickets and the recorded PR diff. |
| K21 | `REQ-024` | `docs/core-feedback.md` | 2 | noted | The reference still identifies the decision and its scope. |
| K21 | `REQ-024` | `docs/design-proposal.md` | 4 | noted | The reference still identifies the decision and its scope. |
| K21 | `REQ-024` | `docs/requirements/REQ-024-agent-write-and-delete.md` | 5 | changed | Trace the narrower decision under REQ-041. |
| K21 | `REQ-024` | `docs/requirements/REQ-025-on-demand-core-loading.md` | 2 | noted | The reference still identifies the decision and its scope. |
| K21 | `REQ-024` | `docs/requirements/REQ-029-review-loop-checks.md` | 3 | noted | The reference still identifies the decision and its scope. |
| K21 | `REQ-024` | `docs/requirements/REQ-036-project-rules.md` | 1 | noted | The reference still identifies the decision and its scope. |
| K21 | `REQ-024` | `docs/requirements/REQ-041-setup-comparison.md` | 2 | changed | Trace the narrower decision under REQ-041. |
| K21 | `REQ-024` | `docs/requirements/index.md` | 1 | changed | Trace the narrower decision under REQ-041. |
| K21 | `REQ-024` | `docs/requirements/log.md` | 15 | changed | Trace the narrower decision under REQ-041. |
| K21 | `REQ-024` | `skills/dev-core/deltas.md` | 1 | noted | The reference still identifies the decision and its scope. |
