---
id: REQ-040
title: "Verify PR review evidence before use (Issue #163)"
status: active
sources:
  - type: chat
    locator: "2026-12-23, owner instruction on the single-PR trial, relayed by the owner's Codex side conversation"
    quote: "…請它和 Claude 將正式流程強制核驗納入 #163 …的驗收條件，與目前的問題同步處理，並實測刻意略過核驗時是否確實無法放行。"
  - type: chat
    locator: "2026-12-23, FU-055 choice of the native session ID, relayed by the owner's Codex side conversation"
    quote: "FU-055 同意使用原生工作階段識別碼，維持不讀取對話正文、不增加權限的原則，分別實測 CLI 與 Desktop，並確認同一 Session 內的不同派遣不會誤採計。"
  - type: chat
    locator: "2026-12-23, Codex decision card, #163 要如何保存核驗狀態？ Option 1, private local records by PR revision."
    quote: "同意決策卡第一項，採用本機私有目錄持久保存最小核驗紀錄，避免跨 Session 遺失阻擋項。維持資料最小化，沿用既有證據保存及清理規範，不額外增加複雜度。驗收達標後即收斂交付。"
  - type: chat
    locator: "2026-12-23, scope relayed by the owner's Codex side conversation"
    quote: "這次先處理 Agent 操作疏失及漏做核驗的問題，刻意繞過整套流程的行為另行評估，不擴大範圍，驗收達標後就收斂交付。"
  - type: chat
    locator: "2026-12-23, owner answer to the Codex CLI acceptance card"
    quote: "同意第一項，先交付已驗證範圍，CLI 自動帶入標記為 BLOCKED，保留後續補測，不放寬權限，也不宣稱已驗證。交付前請確認不會造成既有 CLI 工作流程的非預期中斷。其餘必要審查及驗收通過後即收斂交付。"
non_goals:
  - Hooks, new permissions, changes to acceptance or enforcement outside the gate
  - Replacement of independent review or automation of the owner's judgment
depends_on: []
refines: []
conflicts_with: []
superseded_by: []
superseded_reason: null
---

## Need

Make an omitted verification visible before a PR review counts. This slice
of Issue #163 covers the merge gate. Setup approval has separate acceptance cases. This slice tests only the review evidence path so that it can proceed without changing the accepted setup.

## Acceptance

1. Compare a complete case with one that skips verification on the same PR.
2. Reject wrong sessions, mixed or repeated dispatches, stale resumes,
   failed checks and missing evidence. Keep valid independent results on retry.
3. Preserve blocking findings across sessions for the same PR head without
   storing report bodies or raw host IDs. Follow R-EVD-2 and R-AUTH-7.
4. Test native pairing separately on CLI and Desktop. State the limits of
   the host evidence and retain the independent security and review steps.
   The owner accepted the verified scope. CLI automatic ID propagation
   remains BLOCKED for FU-075. A missing ID cannot count.
