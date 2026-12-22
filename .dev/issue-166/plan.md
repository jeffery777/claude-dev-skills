# Pinned lint checks (Issue #166)

Written per ASD-STE100 principles. Full conformance not verified.

Strict. Base 0c41df0e. REQ-039 extends REQ-020. See D-046.
Codex owns delivery. Claude independently reviews design, code and security.

## Decisions and trace

- Issue case 1. Baseline: 35 Python files and one shell script.
  Fix F401 and F541 separately in aa923798. Omit I because nine I001
  findings include pinned scripts. No baseline exceptions. Check current
  tracked files. No changes to vendor, downstream rules or permissions.
- Cases 2 and 3. Test the real check commands with clean and failing
  working files. Expect F821 and SC2086, exit 1 and unchanged bytes.
  Use stub tools for wrong and missing versions. Exercise the CI step
  with synthetic archives and a curl stub. Only two good hashes permit
  extraction. Run full validation with and without the pinned tools.
- Case 4. Verify the entire workflow and executable diff, permissions,
  release provenance, independent security review and Security Diff Scan.
  Confirm validate and gitleaks on the exact PR head. The PR controls
  its own workflow. CI does not replace independent checks.

## Design review dispositions

- DR166-01, SD166-02 fixed. An unavailable linter gives INCOMPLETE.
  Keep independent checks. Actual lint errors stop validation.
- DR166-02 fixed. Check stdin explicitly and include a positive control.
- SD166-01 fixed. Local commands run in a subshell with exit on error.
- DR166-03 fixed. Extend D-017 through D-046 and update the script header.
- DR166-04 fixed in part. Use the existing CI download pattern. Retain
  file type checks because a directory in place of a tracked file can
  expand the scope and a link can point outside the checkout. Test
  directory substitution. Assume a stable, trusted working tree and PATH.
- DR166-05 fixed. Report tracked scope. Stage new files before checking.
- DR166-06 fixed. Revert the rules commit on the branch or revert the
  squash commit after merge to restore the previous workflow.

## Implementation review

- IR166D-01 and IR166S-01 fixed. Report incomplete checks after plugin
  output. Verify exit 2 and the final line without matching tools.
- IR166D-02 rejected. Even a trusted checkout can contain a link to an
  unrelated file. Keep the check to confine analysis to the selected files.
- IR166D-03 fixed. Include a fixable violation and a tracked vendor fixture.
  Verify the validation script directly with and without matching tools.
- IR166D-04 and IR166D-05 fixed. Correct the script header and platform
  list. Use strict hash checks on both platforms.

## Pins and limits

README lists both release URLs and four archive digests. The workflow
pins Linux archives. scripts/lint.py checks versions. tests/test_lint.py
uses the Ruff version and archive member names. CHANGELOG records versions.
Compare downloaded bytes with the official GitHub release API digest and
the Ruff checksum files when updating pins. Both reviewers checked all
four digests. No signature verification. ShellCheck releases can change.
The pin trusts the original publisher and first download. Replacement
bytes fail the check. Version output alone cannot authenticate local tools.

## Index search

- K1 `REQ-039`
- K2 `D-046`
- K3 `#166`
- K4 `ruff`
- K5 `shellcheck`
- K6 `scripts/lint.py`
- K7 `Repository lint checks`
- K8 `本專案的靜態檢查`

| Key | File | Lines | Disposition | Reason |
| --- | --- | --- | --- | --- |
| K1 | CHANGELOG.md | 1 | changed | Implements or describes the repository checks. |
| K1 | docs/design-proposal.md | 2 | changed | Implements or describes the repository checks. |
| K1 | docs/requirements/REQ-039-pinned-lint.md | 1 | changed | Implements or describes the repository checks. |
| K1 | docs/requirements/index.md | 1 | changed | Implements or describes the repository checks. |
| K1 | docs/requirements/log.md | 1 | changed | Implements or describes the repository checks. |
| K2 | CHANGELOG.md | 1 | changed | Implements or describes the repository checks. |
| K2 | docs/design-proposal.md | 2 | changed | Implements or describes the repository checks. |
| K2 | docs/requirements/REQ-039-pinned-lint.md | 1 | changed | Implements or describes the repository checks. |
| K2 | scripts/validate.sh | 1 | changed | Implements or describes the repository checks. |
| K3 | CHANGELOG.md | 1 | changed | Implements or describes the repository checks. |
| K3 | docs/design-proposal.md | 2 | changed | Implements or describes the repository checks. |
| K3 | docs/requirements/REQ-038-tool-evidence.md | 2 | noted | Existing project examples or other rules stay unchanged. |
| K3 | docs/requirements/REQ-039-pinned-lint.md | 2 | changed | Implements or describes the repository checks. |
| K3 | docs/requirements/index.md | 1 | changed | Implements or describes the repository checks. |
| K3 | docs/requirements/log.md | 1 | changed | Implements or describes the repository checks. |
| K3 | tests/test_lint.py | 1 | changed | Implements or describes the repository checks. |
| K4 | .dev/followups.md | 1 | historical | Earlier objective record. Its scope stays unchanged. |
| K4 | .dev/issue-1-phase1/reviews/merge-review-1.md | 1 | historical | Earlier objective record. Its scope stays unchanged. |
| K4 | .dev/issue-1-phase1/reviews/security-review-merge.md | 1 | historical | Earlier objective record. Its scope stays unchanged. |
| K4 | .dev/issue-73-model-routing/plan.md | 1 | historical | Earlier objective record. Its scope stays unchanged. |
| K4 | .github/workflows/ci.yml | 5 | changed | Implements or describes the repository checks. |
| K4 | CHANGELOG.md | 1 | changed | Implements or describes the repository checks. |
| K4 | README.md | 6 | changed | Implements or describes the repository checks. |
| K4 | docs/design-proposal.md | 2 | changed | Implements or describes the repository checks. |
| K4 | docs/requirements/REQ-039-pinned-lint.md | 1 | changed | Implements or describes the repository checks. |
| K4 | scripts/lint.py | 5 | changed | Implements or describes the repository checks. |
| K4 | scripts/validate.sh | 2 | changed | Implements or describes the repository checks. |
| K4 | tests/test_lint.py | 6 | changed | Implements or describes the repository checks. |
| K5 | .github/workflows/ci.yml | 5 | changed | Implements or describes the repository checks. |
| K5 | CHANGELOG.md | 1 | changed | Implements or describes the repository checks. |
| K5 | README.md | 6 | changed | Implements or describes the repository checks. |
| K5 | docs/design-proposal.md | 2 | changed | Implements or describes the repository checks. |
| K5 | docs/requirements/REQ-039-pinned-lint.md | 1 | changed | Implements or describes the repository checks. |
| K5 | scripts/lint.py | 3 | changed | Implements or describes the repository checks. |
| K5 | scripts/validate.sh | 2 | changed | Implements or describes the repository checks. |
| K5 | tests/test_lint.py | 5 | changed | Implements or describes the repository checks. |
| K6 | scripts/validate.sh | 1 | changed | Implements or describes the repository checks. |
| K6 | tests/test_lint.py | 1 | changed | Implements or describes the repository checks. |
| K7 | docs/design-proposal.md | 1 | changed | Implements or describes the repository checks. |
| K8 | docs/design-proposal.md | 1 | changed | Implements or describes the repository checks. |
