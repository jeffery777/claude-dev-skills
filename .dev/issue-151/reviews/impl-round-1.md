# Implementation review round 1 — Issue #151

Condensed record by the main agent of two independent reports; written per
ASD-STE100 principles; full conformance not verified.

- Target: the staged change on `fd7aa3b2ea1d89e2442212d4be27388a6080a6e6`;
  SHA-256 of `git diff --cached --binary --no-ext-diff --no-textconv`:
  `ca9c287ea3193175113d0c42d6ffa06bb6b384f66ef285817f727cabafba05fb`.
- Before and after: HEAD, status hash and diff hash equal. Reviewer
  acceptance check: `PASS`.
- Read-back (the copy at the base with `--config-base`), deep and security
  each: `PASS model=opus tier=3 effort=xhigh expected=opus/xhigh expected_tier=3 floor=review-scan`,
  exit 0; finish seen after: notification turn.
- Verdicts: deep review CHANGES NEEDED (3 SHOULD-FIX, 3 NIT); Security Diff
  Scan FINDINGS (3 SHOULD-FIX, 3 NIT). No MUST-FIX, and no private data.

The main agent checked each finding against the sources: all are true. Class:
necessary fix. A `dev-security-reviewer` confirms the fixes before the commit.

| ID | Finding | Disposition |
| --- | --- | --- |
| SI-01, RI residual risk 1 | `v0.1.0` and `v0.2.0` have the read defect of #146 too (inference from the sizes) | Fixed: notes, plan |
| SI-02, RI-02 | The notes read as if every work had a floor | Fixed: the notes name the work that has floors |
| SI-03 | The posted gate record would differ from the scanned text | Fixed: plan, steps 4 and 5; no more dispatches |
| SI-04 (NIT) | "Stricter than Core" was not marked as the reading of this project | Fixed: notes |
| SI-05 (NIT), RI-01 | "Asks you only about a `gap`" was too wide | Fixed: notes |
| SI-06 (NIT) | `CHANGELOG.md` did not give the security effect of #146 | Fixed: the entry of this release |
| RI-03 | "Read-back" and "work under the floor" were not explained; a redo does not always run | Fixed: notes |
| RI-04 (NIT) | A fifth decision that a relay never replaces, and words without a question, were missing | Fixed: notes |
| RI-05 (NIT) | `fix_delta.py check` is a precondition, not the decision | Fixed: notes |
| RI-06 (NIT) | Placeholder in "Completeness checks" | Fixed: plan |
| RI residual risk 2 | Push step 4b can stop a push for lines that are no record, and no approval lets it pass | Added to the limits |
| RI residual risk 3 | The notes do not mention cost (a raised setting, check-in turns) | Not added: no data yet. The trial is to record dispatches, tokens and time (plan of the main session, not in the repository) |

Confirmation of the fixes and commit scan (one `dev-security-reviewer`
dispatch, read-back as above): both PASSED, with one NIT. CS-01: in the
limit on push step 4b, "this risk" pointed to the wrong stop, and not to the
transfer of names that card I137-C5 (a) accepts. Fixed: the sentences have
another order. The commit scan ran again on the changed content.

Lesson candidates: none in both reports.
