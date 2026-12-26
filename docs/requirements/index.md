# Requirements index

One row per requirement. Agents read this first, then open only the files they need.

| ID | Title | Status | File |
| --- | --- | --- | --- |
| REQ-001 | Software-development skill pack for Claude Code and Cowork | active | [[REQ-001-claude-skill-pack]] |
| REQ-002 | Graph engineering, delivered in phases | active | [[REQ-002-graph-engineering-phased]] |
| REQ-003 | Proportionate rigor; no over-engineering | active | [[REQ-003-proportionate-rigor]] |
| REQ-004 | Code impact graph plus requirement lookup, usable by Claude, Codex and Grok Build | active | [[REQ-004-code-and-requirement-graphs]] |
| REQ-005 | Language - English skills and agents, bilingual human docs | active | [[REQ-005-language]] |
| REQ-006 | Use native Claude capabilities first | active | [[REQ-006-native-first]] |
| REQ-007 | engineering-workflow-core stays the authority | active | [[REQ-007-core-authority]] |
| REQ-008 | Per-project requirements wiki with precise sources, templates and ingest | active | [[REQ-008-requirements-wiki]] |
| REQ-009 | Choose model and effort per task for subagents and sessions | active | [[REQ-009-subagent-model-effort]] |
| REQ-010 | Phase 1 scope | active | [[REQ-010-phase-1-scope]] |
| REQ-011 | Security review before every commit and push | active | [[REQ-011-security-review-before-commit-push]] |
| REQ-012 | Review convergence | active | [[REQ-012-review-convergence]] |
| REQ-013 | Decision card for human decisions | active | [[REQ-013-decision-card]] |
| REQ-014 | Review findings and their relation to requirements | active | [[REQ-014-requirement-relation]] |
| REQ-015 | No agent memory; project state lives in the repository | active | [[REQ-015-no-agent-memory]] |
| REQ-016 | Deploy the pack and measure it on real tasks | active | [[REQ-016-deploy-and-measure]] |
| REQ-017 | Automatic handoff evaluation in dev-continue | active | [[REQ-017-automatic-handoff]] |
| REQ-018 | CHANGELOG with the upstream Core version | active | [[REQ-018-changelog]] |
| REQ-019 | Feed Core-level changes back to engineering-workflow-core | active | [[REQ-019-core-feedback]] |
| REQ-020 | Minimal CI - validate.sh and a gitleaks scan on GitHub Actions | active | [[REQ-020-minimal-ci]] |
| REQ-021 | Provider profile setting and platform read-back in dev-gate (FU-009, FU-008, MR-001) | active | [[REQ-021-platform-profile]] |
| REQ-022 | Each rule in one place - skills cite dev-core rule IDs (FU-006) | active | [[REQ-022-single-source-rules]] |
| REQ-023 | dev-core is never weaker than Core - full audit and R-WRT-1 (FU-010) | active | [[REQ-023-core-audit]] |
| REQ-024 | Reviewer tests write no files; the implementer never deletes untracked or ignored files; official-tools arm in FU-004 (FU-013); agent files get the `dev-core` rule text that they lacked (FU-016) | active | [[REQ-024-agent-write-and-delete]] |
| REQ-025 | On-demand loading of the original Core text; project readings of two unclear Core sentences (FU-005) | active | [[REQ-025-on-demand-core-loading]] |
| REQ-026 | Lessons - the user-invoked `dev-retro` skill and a Lesson candidates section in reports (D-019) | active | [[REQ-026-lessons-skill]] |
| REQ-027 | dev-plan - source trace of rule sentences (FU-022) and review units by risk and review cost | active | [[REQ-027-plan-trace-and-slicing-cost]] |
| REQ-028 | User-level install without permission allow rules - a narrow Read grant for the pack files (Issue #66) | active | [[REQ-028-user-level-read-grant]] |
| REQ-029 | Review loop - deterministic completeness checks and sources of new facts (Issue #101) | active | [[REQ-029-review-loop-checks]] |
| REQ-030 | Plugin version policy - no version in the manifests; a tag marks a reviewed snapshot (Issue #114) | active | [[REQ-030-plugin-version-policy]] |
| REQ-031 | Releases of this pack - when a release is worth a tag, and an advisory release assessment (Issue #120) | active | [[REQ-031-release-policy]] |
| REQ-032 | Lighter rule text - dev-core fits one default read, and its outputs stay (Issue #146) | active | [[REQ-032-lighter-rule-text]] |
| REQ-033 | Every review brief follows the task-brief template, and the report has a writing spot-check field (Issue #153) | active | [[REQ-033-review-briefs-and-spot-check]] |
| REQ-034 | The review of a commit binds the staged candidate, and no binding command writes the index (Issue #154) | active | [[REQ-034-staged-review-binding]] |
| REQ-035 | Keep minor review findings visible across rounds (Issue #153) | active | [[REQ-035-review-nits]] |
| REQ-036 | Check changes against documented project rules (Issue #156) | active | [[REQ-036-project-rules]] |
| REQ-037 | Use verified earlier reports in Merge Reviews (Issue #159) | active | [[REQ-037-earlier-reports]] |
| REQ-038 | Use project linter and formatter evidence in reviews (Issue #165) | active | [[REQ-038-tool-evidence]] |
| REQ-039 | Check tracked Python and shell files locally and in CI (Issue #166) | active | [[REQ-039-pinned-lint]] |
| REQ-040 | Verify PR review evidence before use (Issue #163) | active | [[REQ-040-review-evidence]] |
| REQ-041 | Compare reviewer setup changes before asking the user (Issue #163) | active | [[REQ-041-setup-comparison]] |
| REQ-042 | Review a fresh clone with a restricted CLI (Issue #177) | active | [[REQ-042-restricted-review]] |
