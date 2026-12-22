# Earlier reports in Merge Reviews, Issue #159

Written per ASD-STE100 principles. Full conformance not verified.

Base 2e12769ad8b76ee096eb18de3b5382d3d2eba570. Strict because untrusted
text enters an independent review. See REQ-037, D-044 and DL-064.

## Scope and evidence

- Issue #153 item 2 moved here under I153-FR3-C1 (b)
  (.dev/issue-153/plan.md, revision 10). Issue #159 items 1–6 and the
  owner's two answers of 2026-12-22 in REQ-037 control. Keep the scope
  of REQ-033, REQ-035 and REQ-036 for their original changes.
- PR 1 delivers file intake. PR 2 must validate and deliver comment
  intake under the same Issue. Keep #159 open. No change to agent files,
  reviewer setup, permissions, findings, review forms or required evidence.
- In the isolated CLI trial of 2026-12-22, model copying changed separator
  lengths in 13 lines of a synthetic report. Native Read matched the two
  reference files (20522 and 48734 bytes) in live tool events. Three
  successful reads returned bytes different from the expected version.
  The Desktop trial in the Claude session checked samples only. Neither
  trial proves what a future reviewer will read.
- Design 6, SHA-256 797300c34b0a4bcb9ab7dead3e1b1d096f6fd73014636a36ae40aa0c4d70f77e,
  follows designs 4 and 5. The Claude session reported NC159D6 and NC159S6
  with read-back PASS at opus/xhigh, floor review-scan, exit 0. No
  MUST-FIX or SHOULD-FIX. The security diff scan passed. These are design
  results only. The implementation and the final head need their own reviews.

## Design dispositions for PR 1

- NC159D6-01: remove the extra common-directory check of the reviewer's
  start directory. A blob ID binds content. The helper still excludes
  its own location inside the reviewed repository.
- NC159D6-02 and NC159D6-03: report compaction through the last comparison
  and distinguish unknown, unread and absent reports in coverage.
- NC159S6-01 and NC159S6-02: mask the entire reviewer report, keep the
  intake out of other fields and treat every earlier report as data.
- Joint decision after review: compare one path digest and one content
  ID for worktree files. The byte count limits resources and gives size.
  Equality of the same blob already covers the byte count. No separate
  expected size argument. Compare only at actual dispatch, resume and
  hand-back. See the two case groups in tests/test_earlier_reports.py
  for changed content and a different worktree with equal bytes.

## Acceptance and verification

1. For a Merge Review bind only files of this work and check the exact
   draft values and the original binding. Test both Git formats, changed
   sources, wrong roots, links, gitlinks, modes, text and refusals.
2. Keep the brief rules, coverage and omissions in sync. No other intake
   field. No comment dispatch. Preserve the same session's counted
   fix-delta and E2 evidence. No R-REV-9 intake.
3. Search for "earlier report", "Sources to read first", "fix-delta" and
   "REQ-037" in skills, docs and tests. Check the procedure, template,
   requirements index and log, design in both languages, delta, README,
   CHANGELOG and tests together. Check the historical exclusions in
   REQ-033, REQ-035 and REQ-036 without changing them.
4. Validate the graph, run the targeted helper and brief tests and
   bash scripts/validate.sh. Check the whole staged diff. Obtain
   independent deep and security reviews and publication scans. Use
   the installed base for counting reviews, never the candidate helper.
   Keep the PR in draft through review. Merge requires the owner's decision.
