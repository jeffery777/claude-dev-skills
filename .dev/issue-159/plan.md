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

## Source trace (dev-plan step 2)

The locators are in REQ-037. Q1 and Q2 below cite the descriptions of the
selected options shown to the owner on 2026-12-22, relayed by the Claude
session with the answers. The descriptions explain the scope of the short
answers. The rule locations are in REQ-037, Acceptance, lines 36–50.

| Source sentence or clause | Rule location | Condition kept |
| --- | --- | --- |
| Issue #159, items 1–4 and 6, including "an earlier verdict is never reused" | 36–40 and Need | Limit the sources, check values, modes, symbolic links and text, treat reports as data and retain each finding. |
| Q1 "只對已綁定檔案改用 B (建議)" and "主代理在派出前驗證來源、實體 worktree、精確路徑、版本、檔案模式、各層都沒有連結，以及隱私" | 36–38 | Bind only the selected file. Item 3 specifies symbolic links. No new permissions. |
| Q1 "Reviewer 只用原生 Read 讀這一個檔（commit 檔案用既有允許的 git show 讀已綁定的 blob）" | 39–40 | Read shows the current file. The option shown to the owner explicitly kept git show for a commit because the current file can differ from that blob. |
| Q1 "讀完後主代理再核對一次來源與內容" and Issue #159, Acceptance, "before dispatch or resume and after review" | 40–41 | Compare the draft and recheck the initial selection and content at those points. |
| Q1 "不完整、不確定或不符時一律記為『未讀』，不算數" and "前後兩次 hash 不能證明 Reviewer 實際讀到什麼，這點寫成限制" | 42–43 | No credit for a failed check. State the limit and mask results as item 5 requires. |
| Q1 "第 1–4、6 項不變，不新增權限" and "fix-delta／E2 使用的本 session 已計入報告維持原管道" | 36, 44 and non_goals | Keep the existing rules and the same session's counted channel. |
| Q2 "保留目標，同 session 收據 (建議)" and "留言部分的第 5 項維持原文，傳遞方式之後再設計並驗證" | 45–46, 49–50 | The two PRs are an implementation choice. Keep comments unread until validation. No direct comment read by the reviewer. |
| Q2 "只有張貼的同一個 session 在讀回自己貼的留言時，記下工作、留言 ID 和數字帳號 ID，才算收據" | 47–48 | Require all three elements at posting read-back in PR 2. |
| Q2 "紀錄要遮蔽，也不建持久的 ID 紀錄" and "沒有收據（包括換 session 接手後）就記為『未讀』" | 48–50 | Mask the records, keep no persistent ID log and deny credit after takeover or without a receipt. |

No owner condition was dropped. The synthetic file trial above is the
2026-12-22 CLI B test, cases S1–S5, and the corresponding Desktop B report
from the Claude session. The design results above are from that session's
2026-12-22 round 6 report for the named design digest.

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
3. Run the search list below. Check the procedure, template,
   requirements index and log, design in both languages, delta, README,
   CHANGELOG and tests together. Check the historical exclusions in
   REQ-033, REQ-035 and REQ-036 without changing them.
4. Validate the graph, run the targeted helper and brief tests and
   bash scripts/validate.sh. Check the whole staged diff. Obtain
   independent deep and security reviews and publication scans. Use
   the installed base for counting reviews, never the candidate helper.
   Keep the PR in draft through review. Merge requires the owner's decision.

## Search list and results (dev-plan step 6)

Use the fixed-string index search of step 6 for each entry. This record
covers the file PR including its merge fixes. Exclude this objective's
records from the rows. D-044 supersedes the earlier omission of report
files. Release notes, earlier plans and earlier scope decisions describe
their own versions. Counted fix-delta evidence keeps its existing channel.
K4–K6 have no hits outside this objective. A search cannot find all
translations or phrases split over lines.

- K1 `REQ-037`
- K2 `DL-064`
- K3 `D-044`
- K4 `SR170B-01`
- K5 `MR170B-01`
- K6 `MR170B-02`
- K7 `earlier report`
- K8 `先前的報告`
- K9 `Sources to read first`
- K10 `fix-delta`
- K11 `TMPDIR`
- K12 `#159`
- K13 `transport-unverified`
- K14 `earlier review report`
- K15 `先前的審查報告`

| Key | File | Count | Disposition | Reason |
| --- | --- | --- | --- | --- |
| K1 | CHANGELOG.md | 1 | changed | Adds this decision. Prior history stays. |
| K1 | docs/design-proposal.md | 2 | changed | Adds this decision. Prior history stays. |
| K1 | docs/requirements/REQ-037-earlier-reports.md | 1 | changed | Records the file intake or its scope. |
| K1 | docs/requirements/index.md | 1 | changed | Records the file intake or its scope. |
| K1 | docs/requirements/log.md | 1 | changed | Adds this decision. Prior history stays. |
| K1 | skills/dev-core/deltas.md | 1 | changed | Records the file intake or its scope. |
| K1 | skills/dev-review/references/earlier-reports.md | 1 | changed | Records the file intake or its scope. |
| K1 | skills/dev-review/scripts/earlier_reports.py | 1 | changed | Records the file intake or its scope. |
| K1 | tests/test_earlier_reports.py | 1 | changed | Checks the new behavior or text. |
| K2 | CHANGELOG.md | 1 | changed | Adds this decision. Prior history stays. |
| K2 | docs/design-proposal.md | 2 | changed | Adds this decision. Prior history stays. |
| K2 | docs/requirements/REQ-037-earlier-reports.md | 1 | changed | Records the file intake or its scope. |
| K2 | docs/requirements/log.md | 1 | changed | Adds this decision. Prior history stays. |
| K2 | skills/dev-core/deltas.md | 1 | changed | Records the file intake or its scope. |
| K3 | CHANGELOG.md | 1 | changed | Adds this decision. Prior history stays. |
| K3 | docs/design-proposal.md | 2 | changed | Adds this decision. Prior history stays. |
| K3 | docs/requirements/REQ-037-earlier-reports.md | 1 | changed | Records the file intake or its scope. |
| K3 | docs/requirements/log.md | 1 | changed | Adds this decision. Prior history stays. |
| K3 | skills/dev-core/deltas.md | 1 | changed | Records the file intake or its scope. |
| K7 | .dev/issue-153/plan.md | 2 | historical | Earlier work predates file intake. |
| K7 | .dev/issue-153/reviews/design-round-2.md | 1 | historical | Earlier work predates file intake. |
| K7 | .dev/issue-153/reviews/design-round-6.md | 1 | historical | Earlier work predates file intake. |
| K7 | .dev/issue-153/reviews/implementation-round-1.md | 1 | historical | Earlier work predates file intake. |
| K7 | .dev/issue-153/reviews/implementation-round-2.md | 1 | historical | Earlier work predates file intake. |
| K7 | .dev/issue-167/plan.md | 1 | historical | Earlier work predates file intake. |
| K7 | .dev/issue-167/release-notes-v0.5.0.md | 1 | historical | Earlier work predates file intake. |
| K7 | CHANGELOG.md | 2 | changed | Adds this decision. Prior history stays. |
| K7 | README.md | 1 | changed | Records the file intake or its scope. |
| K7 | docs/design-proposal.md | 2 | changed | Adds this decision. Prior history stays. |
| K7 | docs/requirements/REQ-036-project-rules.md | 1 | historical | Prior scope or original source retained. |
| K7 | docs/requirements/REQ-037-earlier-reports.md | 3 | changed | Records the file intake or its scope. |
| K7 | docs/requirements/index.md | 1 | changed | Records the file intake or its scope. |
| K7 | docs/requirements/log.md | 4 | historical | Prior requirement decisions remain recorded. |
| K7 | skills/dev-core/deltas.md | 1 | changed | Records the file intake or its scope. |
| K7 | skills/dev-deliver/references/task-brief.md | 1 | changed | Records the file intake or its scope. |
| K7 | skills/dev-review/SKILL.md | 1 | changed | Records the file intake or its scope. |
| K7 | skills/dev-review/references/earlier-reports.md | 5 | changed | Records the file intake or its scope. |
| K7 | skills/dev-review/scripts/earlier_reports.py | 1 | changed | Records the file intake or its scope. |
| K7 | tests/test_review_brief_rules.py | 1 | changed | Checks the new behavior or text. |
| K8 | .dev/issue-167/release-notes-v0.5.0.md | 1 | historical | Earlier work predates file intake. |
| K8 | README.md | 1 | changed | Records the file intake or its scope. |
| K9 | .dev/issue-153/plan.md | 4 | historical | Earlier work predates file intake. |
| K9 | .dev/issue-153/reviews/design-round-3.md | 1 | historical | Earlier work predates file intake. |
| K9 | docs/requirements/REQ-033-review-briefs-and-spot-check.md | 2 | historical | Prior scope or original source retained. |
| K9 | skills/dev-deliver/references/task-brief.md | 2 | changed | Records the file intake or its scope. |
| K9 | skills/dev-review/SKILL.md | 1 | noted | The existing field still applies. |
| K9 | tests/test_review_brief_rules.py | 2 | changed | Checks the new behavior or text. |
| K9 | tests/test_review_nits.py | 1 | noted | The existing field still applies. |
| K10 | .dev/followups.md | 1 | historical | Earlier review form or release record. |
| K10 | .dev/issue-134/cards-1.md | 9 | historical | Earlier review form or release record. |
| K10 | .dev/issue-134/events.jsonl | 1 | historical | Earlier review form or release record. |
| K10 | .dev/issue-134/plan.md | 20 | historical | Earlier review form or release record. |
| K10 | .dev/issue-134/reviews/design-round-3-confirm-deep.md | 4 | historical | Earlier review form or release record. |
| K10 | .dev/issue-134/reviews/design-round-3-triage.md | 1 | historical | Earlier review form or release record. |
| K10 | .dev/issue-134/reviews/design-round-4-confirm-deep.md | 1 | historical | Earlier review form or release record. |
| K10 | .dev/issue-134/reviews/design-round-4-confirm-security.md | 2 | historical | Earlier review form or release record. |
| K10 | .dev/issue-134/reviews/design-round-4-triage.md | 2 | historical | Earlier review form or release record. |
| K10 | .dev/issue-135/reviews/design-round-1-triage.md | 1 | historical | Earlier review form or release record. |
| K10 | .dev/issue-135/reviews/design-round-2-confirm-deep.md | 3 | historical | Earlier review form or release record. |
| K10 | .dev/issue-135/reviews/design-round-2-confirm-security.md | 2 | historical | Earlier review form or release record. |
| K10 | .dev/issue-151/plan.md | 2 | historical | Earlier review form or release record. |
| K10 | .dev/issue-151/release-notes-v0.4.0.md | 2 | historical | Earlier review form or release record. |
| K10 | .dev/issue-153/cards-8.md | 4 | historical | Earlier review form or release record. |
| K10 | .dev/issue-153/completeness.md | 4 | historical | Earlier review form or release record. |
| K10 | .dev/issue-153/reviews/design-round-5.md | 1 | historical | Earlier review form or release record. |
| K10 | CHANGELOG.md | 4 | noted | Counted evidence keeps its channel. |
| K10 | docs/design-proposal.md | 16 | noted | Counted evidence keeps its channel. |
| K10 | docs/requirements/REQ-012-review-convergence.md | 2 | noted | Counted evidence keeps its channel. |
| K10 | docs/requirements/REQ-036-project-rules.md | 1 | noted | Counted evidence keeps its channel. |
| K10 | docs/requirements/REQ-037-earlier-reports.md | 2 | changed | Records the file intake or its scope. |
| K10 | docs/requirements/log.md | 1 | noted | Counted evidence keeps its channel. |
| K10 | skills/dev-core/SKILL.md | 1 | noted | Counted evidence keeps its channel. |
| K10 | skills/dev-core/deltas.md | 2 | noted | Counted evidence keeps its channel. |
| K10 | skills/dev-core/source-map.md | 1 | noted | Counted evidence keeps its channel. |
| K10 | skills/dev-deliver/references/task-brief.md | 1 | changed | Records the file intake or its scope. |
| K10 | skills/dev-gate/SKILL.md | 4 | noted | Counted evidence keeps its channel. |
| K10 | skills/dev-gate/references/fix-delta-review.md | 6 | noted | Counted evidence keeps its channel. |
| K10 | skills/dev-gate/scripts/fix_delta.py | 1 | noted | Counted evidence keeps its channel. |
| K10 | skills/dev-review/SKILL.md | 1 | noted | Counted evidence keeps its channel. |
| K10 | skills/dev-review/references/earlier-reports.md | 1 | changed | Records the file intake or its scope. |
| K10 | skills/dev-review/references/project-rules.md | 1 | noted | Counted evidence keeps its channel. |
| K10 | skills/dev-review/references/review-report.md | 1 | noted | Counted evidence keeps its channel. |
| K10 | tests/test_fix_delta_rules.py | 19 | noted | Counted evidence keeps its channel. |
| K10 | tests/test_review_brief_rules.py | 1 | changed | Checks the new behavior or text. |
| K11 | .dev/issue-167/plan.md | 1 | historical | Earlier work predates file intake. |
| K11 | .dev/issue-167/release-notes-v0.5.0.md | 2 | historical | Earlier work predates file intake. |
| K11 | README.md | 4 | changed | Specifies or checks the macOS temp path. |
| K11 | agents/dev-reviewer.md | 3 | noted | Separate host or launcher contract. |
| K11 | agents/dev-security-reviewer.md | 3 | noted | Separate host or launcher contract. |
| K11 | scripts/check_pack.py | 3 | noted | Separate host or launcher contract. |
| K11 | skills/dev-core/scripts/project_rules.py | 3 | noted | Separate host or launcher contract. |
| K11 | skills/dev-review/references/earlier-reports.md | 1 | changed | Specifies or checks the macOS temp path. |
| K11 | skills/dev-review/references/project-rules.md | 3 | noted | Separate host or launcher contract. |
| K11 | skills/dev-review/scripts/earlier_reports.py | 2 | changed | Specifies or checks the macOS temp path. |
| K11 | tests/test_earlier_reports.py | 3 | changed | Checks the new behavior or text. |
| K11 | tests/test_model_effort_readback.py | 1 | noted | Separate host or launcher contract. |
| K11 | tests/test_project_rules.py | 1 | noted | Separate host or launcher contract. |
| K11 | tests/test_rule_launcher.py | 3 | noted | Separate host or launcher contract. |
| K12 | .dev/issue-153/plan.md | 5 | historical | Earlier work predates file intake. |
| K12 | .dev/issue-167/plan.md | 2 | historical | Earlier work predates file intake. |
| K12 | .dev/issue-167/release-notes-v0.5.0.md | 2 | historical | Earlier work predates file intake. |
| K12 | CHANGELOG.md | 3 | changed | Adds this decision. Prior history stays. |
| K12 | README.md | 2 | changed | Records the file intake or its scope. |
| K12 | docs/design-proposal.md | 6 | changed | Adds this decision. Prior history stays. |
| K12 | docs/requirements/REQ-012-review-convergence.md | 1 | historical | Prior scope or original source retained. |
| K12 | docs/requirements/REQ-033-review-briefs-and-spot-check.md | 3 | historical | Prior scope or original source retained. |
| K12 | docs/requirements/REQ-035-review-nits.md | 3 | historical | Prior scope or original source retained. |
| K12 | docs/requirements/REQ-036-project-rules.md | 1 | historical | Prior scope or original source retained. |
| K12 | docs/requirements/REQ-037-earlier-reports.md | 7 | changed | Records the file intake or its scope. |
| K12 | docs/requirements/index.md | 1 | changed | Records the file intake or its scope. |
| K12 | docs/requirements/log.md | 4 | changed | Adds this decision. Prior history stays. |
| K12 | skills/dev-core/deltas.md | 1 | changed | Records the file intake or its scope. |
| K12 | tests/test_review_brief_rules.py | 1 | changed | Checks the new behavior or text. |
| K13 | skills/dev-review/references/earlier-reports.md | 2 | changed | Records the file intake or its scope. |
| K13 | tests/test_review_brief_rules.py | 1 | changed | Checks the new behavior or text. |
| K14 | .dev/issue-153/plan.md | 4 | historical | Earlier work predates file intake. |
| K14 | CHANGELOG.md | 1 | historical | Original decision to move intake to this Issue. |
| K14 | docs/design-proposal.md | 2 | historical | Original decision to move intake to this Issue. |
| K14 | docs/requirements/REQ-033-review-briefs-and-spot-check.md | 3 | historical | Prior scope or original source retained. |
| K14 | docs/requirements/log.md | 2 | historical | Original decision to move intake to this Issue. |
| K15 | .dev/issue-153/cards-8.md | 1 | historical | Earlier work predates file intake. |
| K15 | docs/design-proposal.md | 1 | historical | Original decision to move intake to this Issue. |
