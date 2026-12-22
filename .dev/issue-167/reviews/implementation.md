# First implementation review

The staged diff against fb3dded07839a3ff76c613ccbccc546c19843f14
had SHA-256 `41e9de1a4f1b79b2043cefc5b907e673a7a817f02c0817561f258f1455f4b4d1`.
It covered all six initial files. IR167 and SR167 do not count.
Wrong-floor read-backs invalidate the evidence below, including the
scan in the combined dispatch. Retain the findings only. Claude reported FINDINGS for IR167
and SR167, PASSED for the Security Diff Scan and PASS for both
read-backs (opus/xhigh, review-routine). Both reviewers matched the
project rule list. No rule files required reading. The Codex review
and its separate security check found a missing acceptance condition.

## Changes for independent re-review

- CX05-05 MUST-FIX, Fixed. The two README and release note introductions
  and the CHANGELOG lead now explain that an environment or applicable
  rule change invalidates acceptance even with PASS. Checked against
  Core review-and-security lines 29 to 31.
- CX05-06 SHOULD-FIX, Fixed. The design record identifies both texts,
  the reviews, read-backs, severity and dispositions. The orchestrator
  confirmed the configuration base for all five read-backs.
- CX05-07 SHOULD-FIX, Fixed. The upgrade prerequisites and CHANGELOG
  state Python 3.9.6 and Git flag support. Checked against the tool's
  runtime guard and Git command.
- IR167-01 SHOULD-FIX, Fixed. Both note languages and the CHANGELOG
  distinguish the transfer in D-037 from lazy fetch and incomplete log
  output in #145. Checked the Issue and the previous release.
- SR167-01 NIT, Fixed. Step 5 distinguishes a cache load from a separate
  tool installation. Both use the verified external acceptance script.
  Checked the two layouts against the project rule instructions.
- SR R1, R2, R4 and R5, Fixed. The text links to the tagged terms,
  stops on incomplete checks and names Bash write risk and D-042.
  The notes also identify DL-062. The version table supplies the
  renewal rule. The graph includes REQ-005. Both languages identify
  the actor and review types. The integrity classification is a judgment.

The initial validation ran 633 tests with three skips. Both plugin
checks passed with version and icon warnings. The review compared
both languages for obligations, steps, limitations and pin values.
Full ASD-STE100 conformance and end-to-end upgrades remain unverified.
Recheck this revision independently before relying on the fixes.

## Revision 2 and recovery

The staged diff had SHA-256
`578f3583be887b91de5b475dc7df6fac05b45d2e388c91983ae6a6395acf8870`.
IR167-2 and SR167-2 had the wrong floor in the brief. Neither was
read back or counted. Their findings remain inputs to the fixes.
The Codex review confirmed CX05-05 and CX05-07 and identified the
floor defect in the added CX05-06 evidence. Local validation again
ran 633 tests including three skips. No previous verdict qualifies
the revised candidate.

- CX05-08 MUST-FIX. Reject the invalid gate evidence. The design
  record and plan explain the corrected dispatches. Require full fresh
  implementation reviews at review-scan before commit.
- SR167-2-01 and IR167-2-02 NIT, Fixed. Both write-channel sections
  include environmental and rule changes even with PASS.
- SR167-2-02 and IR167-2-05 NIT, Fixed. Disclose the pending #163 scope
  and the citation exception from the setup-change rule.
- SR167-2-03 and IR167-2-01 NIT, Fixed. Reject checkout commands and
  identify the external script for both layouts.
- IR167-2-03 NIT, Fixed. Both languages describe the lack of technical
  isolation and the retained write channel.
- IR167-2-04 NIT, Fixed. State why Git diagnostics stop the tool.
  The tool requires support for all flags. No minimum Git release was
  inferred from a single tested host.

Check these fixes against the seven staged files. The release notes
disclose the historical process defect. Only the required new reviews
can establish readiness for this release.

## Revision 3

Staged SHA-256 `cb4936574294dd3b1b175cb35d57e15482b70c77f032071de2b992a7351f1964`.
Local validation ran 633 tests with three skips. The independent
Codex review identified two issues before Claude took over.

- CX05-09 MUST-FIX, Fixed in the v8 delivery plan. Only Claude uses
  its counting reviews and performs the corresponding gated writes.
  Recheck ownership before each action under dev-core R-DEL-2.
- CX05-10 SHOULD-FIX, Fixed. The design record identifies the
  dispositions of DD167-01 and SD167-01 after the v7 fixes. The
  remaining DD167R observations 03 to 06 were residuals.

Revision 3 was superseded before formal implementation review. Prior local validation
does not establish that the final candidate passed.

## Revision 4

The staged diff had SHA-256
`978f03e723196aea054cff042238e739be8fa13d5c068c92c70885c4e74dc161`.
Claude rebound it and reported 633 tests including three skips and
no change to the staged content. The independent Codex review found
no new blocker. For CX05-10, DD167-01 and SD167-01 are Fixed after
the v7 corrections. Revision 5 incorporates the v8 design findings
and needs fresh verification, review and scans in Claude's session.

## Revision 5

The staged diff had SHA-256
`d4394563195575ab356735f65fcce2a113f404d15a26bf3337f4ebd1ac203b85`.
The independent Codex Security Diff Scan passed. The Codex deep review found
CX05-11, resolved in the v10 plan and recorded in reviews/design.md.
Revision 6 supersedes this candidate and needs its own checks.

## Revision 6

The staged diff against the original base had SHA-256
`374ddd00630b60218f603c7b85d1088088ef4552dbcdc8c15c88ed9d15eaa51f`.
Claude reported that IR167R6 and SR167R6 counted with unchanged
bindings and matching rule comparisons. Each read-back exited 0 with
`PASS model=opus tier=3 effort=xhigh expected=opus/xhigh expected_tier=3 floor=review-scan`.
Both confirmed the v9 to v10 fixes. The full deep review passed.
Its reviewer disclosed read-only pipeline comparisons, a no-index
diff and a PR lookup. The Security Diff Scan passed. IR167R6 and SR167R6
reported the following items on revision 6. Revision 7 fixes them.

- SR167R6-01 SHOULD-FIX, necessary fix, Fixed. Use the exact status
  command in dev-gate step 1 to avoid refreshing the index. The
  orchestrator reported that its own binding disabled optional locks.
- SR167R6-02 NIT, necessary fix, Fixed. The CHANGELOG and both notes
  languages now describe the prohibition on installation and gather
  as a rule. Bash retains the ability to write.
- IR167R6 observations, worth improving, Fixed. Link the design
  record and distinguish the four merge gates from individual heads.
  State the release-content condition in the delivery steps and graph.
  IR167-2 raised English step 3 and Cowork scope. IR167-2 and SR167-2
  raised the D-042 attribution. Revision 7 clarified Cowork scope and
  fixed the apostrophe that IR167R6 flagged.
  The security classification comes from RA05. D-042 gives residuals.

## Revision 7

The staged SHA-256 was
`5ae4c2311f3d6a3bf57afbf149d6bc3fa5dd36ac0e95cf852ae5413684667d72`.
Claude reported that NC7D and NC7S counted and confirmed the previous fixes with stable
bindings and matching rule comparisons. Both read-backs exited 0 with
`PASS model=opus tier=3 effort=xhigh expected=opus/xhigh expected_tier=3 floor=review-scan`.
The security review and Security Diff Scan of the changes passed.

- NC7D-01 NIT, worth improving, Fixed. Both languages now link the
  design and implementation records and identify the counting reviews.
- NC7D-02 NIT, worth improving, Fixed. Identify both sources above and
  distinguish revision 6 findings from revision 7 corrections.
- NC7S observations, worth improving, Fixed. Revision 8 clarified
  the source rounds and budget approval in the graph. Both NC7D
  corrections above also landed in revision 8.

## Revision 8 and release content

The staged diff had SHA-256
`5398b054ab6f185c58cb730a6c723f5e20a44bc67f732c074df19e744fe40992`.
Claude reported NC8D, RC167D and RC167S counted, with unchanged
bindings and matching rule comparisons. Each read-back exited 0 with
`PASS model=opus tier=3 effort=xhigh expected=opus/xhigh expected_tier=3 floor=review-scan`.

- NC8D-01 NIT, worth improving, Fixed. Use stable wording and link both
  records. Name the budget in both languages and identify the previous
  round and dispositions here (NC8D observations L1 through L3).
- On 2026-12-20 the orchestrator recorded the user's reply 「同意審查」 to its
  question about the two release-content reviews of fb3dded. RC167D and RC167S reviewed the integrated
  fb3dded snapshot with that commit as the rule target. They examined
  the full e1f1779..fb3dded changes without relying on earlier verdicts.
  Both checked the endpoint trees for rule files and found none.
  The prior tag lacks the tool. This cannot count as historical Merge
  Review under the older base. Neither review found a release blocker.
- RC167D-01 NIT, necessary fix, Fixed. Separate the supported repository
  load and installed tool from the stricter cache recommendation in
  both languages. This supersedes the unconditional switch in plan
  item 4. The loaded pack supplies acceptance and check under CB-6.
  The link to the floor rule now uses plain source view.
- RC167D observations and RC167S R01, R02, R04 and R07. Added the
  verified limits to both languages and CHANGELOG. See project_rules.py
  (history, merge base, work layers, blob reads and output), the launcher,
  installer, SHA-1 fixtures and the record reader. Metadata can include
  the encoded top path. Longer paths use a separate inventory row.
- RC167S passed security review and the full Security Diff Scan.
  The reviewer reported these other nonblocking residuals. R03 covers
  local Git configuration, file monitors and the D-042 hook. R05 covers
  the host and execution window already disclosed. R06 covers agent
  wording outside the pinned block, subject to setup review. R08 covers
  private-use characters in escaped text. R09 concerns a generic host
  observation in the earlier trial. R10 concerns existing local output
  hashes. Keep raw host data private.

The NC8D and release-content corrections above landed in revision 9.
The following round found the repository-load instructions incomplete.

## Revision 9

The staged diff had SHA-256
`caa637539228f998f842c5a3d518f7f23616c98ecb1623e00ad0058c8a1feb5c`.
Claude reported that NC9D and NC9S counted with unchanged bindings
and matching project rule comparisons. Each read-back exited 0 with
`PASS model=opus tier=3 effort=xhigh expected=opus/xhigh expected_tier=3 floor=review-scan`.
The Security Diff Scan passed. Revision 10 addresses the following
items for independent confirmation.

- NC9D-01 and CX05-12 NIT, necessary fix, Fixed. Both layouts now
  identify the loaded script root and share terminal and clone checks.
  The CHANGELOG identifies the cache as a recommendation. This completes
  the documentation correction for RC167D-01 and NC9S observation O2.
- NC9D-02 NIT, worth improving, Fixed. The directory test in
  project_rules.py applies even to an empty directory at a gitlink.
- NC9S-01 NIT, necessary fix, Fixed. Instructions require private
  handling. Raw output can still contain encoded paths.
- NC9S O1 and O3 and NC9D observations, worth improving, Fixed.
  Distinguish stored blobs from raw work files, cite the orchestrator's
  budget record and mark the superseded plan instruction.

## Revisions 10 and 11

Revision 10 contains the NC9 fixes above. It had no separate formal
review. Revision 11 changed only the release date from 2026-12-20 to
2026-12-22 on five lines in the plan, release notes and CHANGELOG.
The staged diff had SHA-256
`34795e348e25e986199655b2b86dd05cb4cb8d731ea69dc87b57b3a371de83e7`.

Claude reported that NC11D and NC11S confirmed the changes from
revision 9 through revision 11 with unchanged bindings and matching
project rule comparisons. Both read-backs exited 0 with
`PASS model=opus tier=3 effort=xhigh expected=opus/xhigh expected_tier=3 floor=review-scan`.
The security review and Security Diff Scan of the changes passed.

- NC11D-01 SHOULD-FIX and NC11S R6, Fixed. This section records both
  revisions and the scope of their joint review.
- NC11D-02 NIT and NC11S R5, Fixed. The plan identifies the loaded
  root for both supported layouts.
- NC11D O1 and NC11S R3, Fixed. Both languages identify the main
  agent's check of the loaded root and its source.
- NC11D O2 and O4 and NC11S R4, Fixed. Added the budget decision date,
  clarified how Git stores blobs and aligned the privacy instructions.

Use the PR gate comment to record reviews after revision 11, the commit
and push scans and the merge gate. Keep this file frozen for those checks.
