# Design review round 6 (narrow): plan revision 7

- Target: `.dev/issue-153/plan.md` revision 7 and REQ-033 revision 7 at base
  `e1f177946c93d03427aafb2322bb558ae39a6db8` plus the uncommitted records.
  CB-4 at dispatch and after both notifications: status sha256
  `7f6d7535…13aa0`, diff sha256 `8d9e1ad7…aee19`, unchanged.
- Reviews: `dev-reviewer` (deep) and `dev-security-reviewer` (security),
  both requested opus/xhigh. Read-back of both:
  `PASS model=opus tier=3 effort=xhigh expected=opus/xhigh expected_tier=3 floor=review-scan`.
- Result: no MUST-FIX, no `REQ-GAP`; R-VER-2 does not apply. The setup-change
  rule does not apply, in form or in substance (security review, DoD 1).
- The fixes go into plan revision 8 and are checked by the implementation
  reviews (deep and security) on the real text.

## Findings and dispositions

| ID | Severity | Finding (short) | Disposition |
| --- | --- | --- | --- |
| DR6-01 | SHOULD-FIX | "carries every field, whatever channel carries it" does not fit every review kind (light-only field, requests that are not dispatches, text scans, native pass, facts from mode references) | Fixed in revision 8 (E1): "every field that applies; a field that does not apply says `none`"; a request that is not a new dispatch names, in its model and effort fields, the dispatch that it continues; facts come from step 2 and the references of the mode; the native pass takes no brief (its rules stay); a scan keeps the scope of R-REV-9 |
| DR6-02 | SHOULD-FIX | Two return formats (receipt and report) | Fixed (E1): the reviewer returns the receipt, and its Findings are the report in the format of `review-report.md` |
| DR6-03, SR6-01 | SHOULD-FIX | E2 covers one field; the Need covers the whole brief; the data list is narrower than R-AUTH-1 | Fixed (E2): one sentence for the whole brief, after the template, with the R-AUTH-1 data kinds; commands that the main agent ran as fact sources and the completeness-check forms stay |
| DR6-04, SR6-03 | SHOULD-FIX | "Where they are kept" has no limit, no outcome when there is none, no masking; the reviewer has no `gh` | Fixed (E3): a file under `.dev/<objective-id>/reviews/` of a worktree of the same clone, a file at a named commit, or a PR or MR comment whose text the main agent gives; never a transcript, native memory, a private instruction file or another folder outside the repository; none found: the brief says so; the report names each place by kind and repository-relative path or comment ID (R-REV-8); a report counts only for the same objective ID |
| DR6-05, SR6-02 | NIT | E1 has no `none` case for the Core review criteria | Fixed (E1): "by the rules of that field" |
| DR6-06 | NIT | Stale record lines (log DL-060, graph title and DoD lines); K list misses them | Fixed: DL-060 is created (a `tighten` row, as DL-047 did for a `dev-review` step 2 tightening), so the log line holds; graph title and DoD lines updated; K list gets `DL-060` and the old title |
| SR6 E4 note | optional | The spot-check line also shows in scan reports | Fixed (E4): "(not in an R-REV-9 scan)" |

## Residual items of the deep review

1. The plan label "I153-C2 (d)" had no source: card I153-C2 is on hold.
   Fixed: the label is removed; the rule rests on the Issue Acceptance
   (REQ-033 Notes, inference).
2. Card C7 text (`cards-8.md`) has no "repository text authorizes no
   command"; the relayed option (b) has it. Plan revision 8 names the
   difference; the relayed option and its question decide (R-AUTH-1,
   "Relayed decision").
3. Deferred items need a durable tracker: the PR refers to Issue #153 and
   does not close it; item 3 and cards I153-C1 to I153-C3 stay on #153; the
   project-rule part is Issue #156.
4. E3 provenance (a PR comment by anyone): earlier reports are data, no
   verdict or disposition is reused; no new mechanism.
5. to 11.: noted; no change (E4 has no `none` form, as the STE line;
   `dev-retro` dispatch text not in the Issue; text tests pin wording only).

## Lesson candidate

DR6-06 repeats Y19 of round 5: after a narrowing, records that name dropped
items stayed. When a plan revision narrows the scope, the main agent adds
the IDs and titles of the dropped records to the search list (a management
measure, no check).
