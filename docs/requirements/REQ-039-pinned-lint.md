---
id: REQ-039
title: "Check tracked Python and shell files locally and in CI (Issue #166)"
status: active
sources:
  - type: issue
    locator: "GitHub Issue #166, Proposed change and Acceptance cases 1–4"
    quote: "Keep local checks and CI consistent without adding unverified installations."
non_goals:
  - Markdown lint, downstream tool policy or changes to vendored Core
  - New permissions, secrets or automatic local installation
depends_on: []
refines: [REQ-020]
conflicts_with: []
superseded_by: []
superseded_reason: null
---

## Need

Catch mechanical errors in this repository before review.

## Acceptance

1. Run the same check-only Ruff E9 and F and ShellCheck commands from
   scripts/validate.sh locally and in CI. Document scope and pins.
   Keep the existing checks. Fix existing violations in a separate commit.
2. Test clean and failing Python and shell fixtures without changing the inputs.
3. Missing or incompatible tools make validation incomplete. Verify exact
   release archive hashes before extraction in CI. Test both hash failures.
4. Review the workflow, provenance and executable changes. Preserve action
   pins, permissions and secret boundaries. Confirm validate and gitleaks
   on the reviewed PR head. See D-046 and [[REQ-020]].
