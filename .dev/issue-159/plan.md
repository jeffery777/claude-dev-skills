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
