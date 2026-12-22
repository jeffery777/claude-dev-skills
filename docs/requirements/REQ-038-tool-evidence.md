---
id: REQ-038
title: "Use project linter and formatter evidence in reviews (Issue #165)"
status: active
sources:
  - type: issue
    locator: "GitHub Issue #165, Proposed change and Acceptance cases 1–5"
    quote: "Do not infer coverage from the tool name or a zero exit code alone."
  - type: chat
    locator: "2026-12-22, Codex decision card. #165 要如何限制專案 linter 與 formatter 的執行？我建議 A，讓實作與合併審查都能套用同一條安全規則。若必做檢查無法安全執行，仍會阻擋放行。 A．在共用 dev-core 集中規定安全條件。只執行已授權、確認不改檔且不會執行他人新增或修改程式碼的檢查。無法確認就跳過並說明。 B．只檢查你或你委派的代理所寫的變更。其他人提交的 PR 一律不採用這項工具驗證。 C．暫緩 #165，先處理 #166。"
    quote: "同意方案 A，…繼續完成 #165，再依序處理 #166 → #163。…"
  - type: chat
    locator: "2026-12-22, owner instruction relayed from the Codex side conversation about author and evidence restrictions"
    quote: "同意，請將你的發現和建議轉告主對話，維持方案 A，但請它和 Claude 共同檢討這兩項額外限制是否確有必要。若沒有 Claude 特有的風險或技術限制，就沿用 codex-dev-skills 的做法，不要額外加嚴。"
non_goals:
  - Installing tools, changing CI or granting permissions
  - Replacing independent review or changing the effect of required checks
depends_on: []
refines: [REQ-033, REQ-036]
conflicts_with: []
superseded_by: []
superseded_reason: null
---

## Need

Reviewers need to know which mechanical facts a tool checked and which
rules still need attention. A tool can exclude a file or disable a rule.

## Acceptance

1. Use the shared R-REV-8 safety conditions before running or delegating
   a project linter or formatter. Identify the relevant project checks.
   Verify authority, what will execute and absence of writes. Skip and
   explain uncertain or unsafe checks. No new installation authority.
2. Apply the later owner instruction to option A. Assess the actual code
   and effects, regardless of author. Verify applicable evidence regardless
   of session. A name, receipt or successful exit alone proves no coverage.
3. Bind the evidence to the actual review target and effective inputs.
   State exclusions and results. Recheck affected claims after changes.
   Follow the existing command and evidence reuse rules.
4. Omit manual repetition only for verified mechanical facts. Report
   uncovered applicable style rules as `not tool-verified`. Distinguish
   manual judgment. Keep failures and all required checks. An absent
   optional tool alone adds no gate.
5. Test the rules, templates and worked examples in the plan.

## Limits

A tool that needs a writable cache cannot run under this instruction.
A separate authorization for a specific command or edit remains valid
under existing rules. Formatting an authorized edit gives no evidence
that a check passed. Without
a safe run or qualifying evidence, a missing required check blocks the
dependent action. No reviewer gains write authority.
