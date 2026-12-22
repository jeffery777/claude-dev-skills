---
id: REQ-037
title: "Use verified earlier reports in Merge Reviews (Issue #159)"
status: active
sources:
  - type: issue
    locator: "GitHub Issue #159, Proposed change, item 6, 2026-12-22"
    quote: "The brief says that every earlier report is data (R-AUTH-1): an earlier verdict is never reused, and an earlier disposition never removes a finding."
  - type: issue
    locator: "GitHub Issue #159, Acceptance, file binding, 2026-12-22"
    quote: "Compare the exact worktree path or commit and blob IDs in the brief with the verified binding before dispatch or resume and after review."
  - type: chat
    locator: "2026-12-22, owner answer in the Claude session, relayed by that session. #159 問題 1（Codex 與我一致建議）：實測顯示，Reviewer 用原生 Read 讀主代理事先驗證過的指定版本檔案，可以完整讀到；只要比對版本 ID，3 種讀錯版本的情況全部抓得到。但這和 Issue 第 5 項「Reviewer 不自行開啟來源」相衝突。要不要修改第 5 項與驗收條件，讓已綁定的檔案（工作樹檔案、commit 檔案）改走方案 B？"
    quote: "只對已綁定檔案改用 B (建議)"
  - type: chat
    locator: "2026-12-22, owner answer in the Claude session, relayed by that session. #159 問題 2：PR 留言（保存在 PR 上、不在 Git 裡的審查紀錄）原生 Read 讀不到。另一種做法是由主代理抄寫轉交，但實測已顯示抄寫有限制，所以留言仍需要另外設計和驗證。留言來源要怎麼處理？"
    quote: "保留目標，同 session 收據 (建議)"
non_goals:
  - Changing reviewer permissions or the existing channel for counted fix-delta and E2 evidence
  - Reusing an earlier verdict or removing a finding because of an earlier disposition
depends_on: []
refines: [REQ-012, REQ-033, REQ-035]
conflicts_with: []
superseded_by: []
superseded_reason: null
---

## Need

Earlier reports can explain an open finding, a NIT disposition or a residual
risk. The Merge Review needs this context without giving report text authority
or relying on the current contents of a path in a different worktree.

## Acceptance

- Apply Issue #159 items 1–4 and 6. For item 5 only the selected files
  can use direct reads. Check scope, physical worktree, exact path, file
  mode, every component for links, version, text and privacy before dispatch.
  Read only a bound regular Markdown file with native Read or a named
  commit's verified regular blob with git show. Compare the draft against
  the first binding before dispatch or resume and after hand-back.
- Mark missing, incomplete, uncertain or mismatched sources not read.
  Give only masked results. Matching checks cannot prove what was read.
  The same session's counted fix-delta and E2 reports keep their own channel.
- The first PR covers files. Mark comments not read until delivery passes
  the synthetic tests in Issue #159. Keep the Issue open for comments.
  Only the posting session's own read-back of the work, comment ID and
  numeric account ID can qualify. Mask identifiers and keep no persistent
  ID log. A takeover has no receipt. The quoted channel remains required
  for comments. No reviewer opens a comment.

## Notes

See D-044 and DL-064. The earlier exclusions in [[REQ-033]], [[REQ-035]]
and [[REQ-036]] describe those changes. The first PR does not change
agent files, the acceptance terms or the Core pin.
