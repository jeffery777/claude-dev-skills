# Release design review

The Claude orchestrator reported the following results on 2026-12-20.
The following five initial dispatches requested opus/xhigh. The orchestrator verified
the recorded settings with model_effort_readback.py subagent using
config base fb3dded07839a3ff76c613ccbccc546c19843f14. Each exited 0.
Effective settings remain unknown. The first DD167 and SD167 results
do not count because they used review-routine for deep and security
reviews. Their PASS output is historical only. RA05 was advisory.

- RA05 (dev-reviewer) recommended v0.5.0. DD167 (dev-reviewer, deep)
  and SD167 (dev-security-reviewer, security) returned FINDINGS.
  All three read-backs gave
  `PASS model=opus tier=3 effort=xhigh expected=opus/xhigh expected_tier=3 floor=review-routine`.
- ISR and ISR2 (dev-security-reviewer) passed the Issue text scans.
  Both read-backs gave
  `PASS model=opus tier=3 effort=xhigh expected=opus/xhigh expected_tier=3 floor=review-scan`.

Both design reviewers checked design v5 (SHA-256
`a7997742e015ace796ec4aa810285cd76afbee592ce3394a345a72acf8cc095d`).
Both matched the main agent's project rule list. It had two pages
and no rule files to show. The orchestrator verified the changes
in v6 (SHA-256
`08bc5b9fc2c0d6e6e923823dd010b7886f4314cb4037096fa91ce25db878c52e`)
against v5. That was the orchestrator's own comparison. The new design reviews below check v6 independently.
The plan now contains v10.

## Initial dispositions in design v6

- DD167-01 SHOULD-FIX, Fixed in v7 after partial closure in item 4. Check owner, location and
  blob after update and before acceptance. Stop on any mismatch.
- DD167-02 SHOULD-FIX, Fixed in items 3 and 4. Align both README
  languages and both descriptions of Bash with the upgrade.
- DD167-03 SHOULD-FIX, Fixed in Delivery step 3. The merging session
  owns counting head reviews, scans and their read-backs.
- DD167-04 NIT, Fixed in item 4. Cross-check the release pin against
  the approved external pack. A later main can differ.
- DD167-05 SCOPE-CREEP, Fixed in item 3. Drop the bilingual CHANGELOG
  proposal and keep both languages in the notes and README.
- SD167-01 SHOULD-FIX, Fixed in v7 after partial closure in item 4. Use only the active external
  copy. Verify the source and displayed text before a personal decision.
  A future setup decision can consider binding the record to that text.
- SD167-02 NIT, Fixed in item 5. Document host trust and the limits of
  status and hash comparisons.

Codex's independent assessment also recommended v0.5.0. Its first
three findings led to staged review before commit, full version 4 rule
checks and a Ready transition before the final decision. CX05-04
separates hash verification from execution. The launcher runs the
tool and cannot serve as a hash-only check. The plan also covers
the immutable diff comparison, raw protection data, fixed date,
privacy and publication order.

The English technical text uses ASD-STE100 principles. Full conformance
has not been verified.

## New design reviews of v6

After CX05-08, Claude dispatched fresh DD167R and SD167R reviews.
Both count. Each requested opus/xhigh and returned
`PASS model=opus tier=3 effort=xhigh expected=opus/xhigh expected_tier=3 floor=review-scan`
with exit 0 against the same config base. CB-4 stayed unchanged and
the project rule comparisons matched. They checked the whole design
and the earlier findings. DD167R found SD167-01 only partly resolved.
SD167R found DD167-01 only partly resolved. The following fixes in v7
(SHA-256 `275eaa7e579a9caf80580fd88d826b3500b1ae5c762a589ceb5405c1be8cbf2b`)
address both gaps and require independent confirmation.

- DD167R-01 and SD167R-02 SHOULD-FIX, Fixed. Both layouts stop on
  missing or mismatched checks. Switch to the verified external pack
  or stop. Run acceptance from the intended clone's top level.
- DD167R-02 and SD167R-01 SHOULD-FIX, Fixed. The plan names modes,
  floors, ownership and the reason for fresh dispatches.
- SD167R-03 SHOULD-FIX, Fixed. The two acceptance file IDs match the
  base tree. The tag and files share a source.
- SD167R-04 SHOULD-FIX, Fixed. Include D-042 limits. A local fixture
  changed only file metadata. The CB-4 diff ran a marker hook without
  a staged content change.
- DD167R-03 through 06 and SD167R residuals were advisory observations. The revised materials
  cover environment changes, release checks, upgrade paths, responsible
  sessions, stop conditions and host trust. Keep all private paths and
  encodings out of public records. Follow up on the acceptance record
  and command wording in the #163 design discussion.

## Independent review of design v7

DD167R2 and SD167R2 each reported an unchanged CB-4 state and
matching project rule comparisons. Claude reported exit 0 for both
with `PASS model=opus tier=3 effort=xhigh expected=opus/xhigh expected_tier=3 floor=review-scan`.
The following dispositions address the findings in design v8
(SHA-256 `59936e100a30d4536866b9f2a4bba91d3d65aa060976e74db8c8ee348bacf76e`). Confirm against
the final implementation before commit.

- SD167R2-01 SHOULD-FIX, Fixed. Compare the four IDs before use.
  The installer and its input IDs match the base Git tree.
- DD167R2-01 and SD167R2-02 NIT, Fixed. The working directory
  identifies the clone. The script comes from the external pack.
- DD167R2-02 NIT, Fixed. State the restart, CLI help source and
  untested upgrade flow.
- SD167R2-03 NIT, Fixed. Distinguish the wrong floor for review
  from the session boundary for scans. Attribute the earlier records.
- The remaining observations were advisory. The README clarifies
  isolation and renewal. The plan names the #163 follow-up and
  covers prior candidates, floors, tag checks and blocking findings.

## Independent review of design v8

Claude reported that DD167R3 and SD167R3 counted at base fb3dded.
Both had unchanged CB-4 state, matching rule comparisons and exit 0
with `PASS model=opus tier=3 effort=xhigh expected=opus/xhigh expected_tier=3 floor=review-scan`.
The security reviewer listed scratch directory names outside the
allowed list. The orchestrator disclosed and accepted this read-only
deviation. These are the dispositions in design v9, subject to narrow
confirmation before delivery.

- DD167R3-01 SHOULD-FIX, necessary fix, Fixed. The plan records the
  main session setting and requires the check before each write.
- DD167R3-02 NIT, necessary fix, Fixed. Claude rebinds the staged set,
  checks the frozen files and moves the draft to Ready.
- SD167R3-01 NIT, necessary fix, Fixed. Read both configured identities
  under R-REV-9 and use no overrides.
- SD167R3-02 SHOULD-FIX, necessary fix, Fixed. Bind the full ref to the verified
  commit as clarified under CX05-11 below.
- SD167R3-03 NIT, worth improving, Fixed. Clarify #157 and #160 scope.
- SD167R3-04 NIT, necessary fix, Fixed. Check the loaded root and
  state the four-file comparison limit in both upgrade instructions.

## Lesson candidates

After repeated review findings, the two sessions reassessed the
premises under R-VER-2. The problems were mixed. One assumed load
path hid the repository case. Treating checks from another session
as gate evidence hid the need for a single owner. REQ-031, REQ-026,
D-043 and the existing review floors suffice. For future releases,
trace each layout from verified files through acceptance and map
each write to its dispatching session before design review.

## Narrow confirmation of v8 to v9

Claude reported NC167D and NC167S at the same base with unchanged
CB-4 state and matching rule comparisons. Each read-back exited 0 with
`PASS model=opus tier=3 effort=xhigh expected=opus/xhigh expected_tier=3 floor=review-scan`.
NC167S passed. It used cat-file for blobs and sed and cat for reads.
NC167D confirmed the earlier changes with the following corrections.

- NC167D-01 NIT, necessary fix, Fixed. The main session checks the
  work floor before every write. Unknown stops the write.
- NC167D-02 NIT, necessary fix, Fixed. At takeover require only the
  expected staged files. Stop on unstaged or untracked files.
- CX05-10 clarification. DD167-01 and SD167-01 are Fixed as recorded
  above. Claude supplies both identities to the security reviewer.
- CX05-11 SHOULD-FIX, necessary fix, Fixed in v10. Although NC167S
  accepted an object ID under push-scan step 7, step 3 requires the
  main agent to use a full ref name. Verify the ID before the dry
  run, in the scan brief, before push and on the remote after push.

Confirm v9 to v10 in the fresh full implementation reviews.
