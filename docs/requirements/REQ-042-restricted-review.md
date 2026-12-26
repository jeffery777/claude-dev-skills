---
id: REQ-042
title: "Review a fresh clone with a restricted CLI (Issue #177)"
status: active
sources:
  - type: chat
    locator: "Owner directly in Codex, 2026-12-26, Issue #177 implementation request"
    quote: "…將 #177 從可行性評估延伸到正式實作，以全新 clone 無須執行 accept 即可完成正式審查為目標。由你主導開發設計，重大變更一樣由你和 Claude 共同審查，維持既有安全門檻，驗收達標後即收斂交付。"
  - type: chat
    locator: "Owner directly in Codex, 2026-12-26, answer to the three design questions below"
    quote: "同意三項建議，…由你主導開發設計，重大變更一樣由你和 Claude 共同審查，維持既有安全門檻，驗收達標後即收斂交付。"
  - type: issue
    locator: "GitHub Issue #177, implementation scope"
    quote: "第一階段只實作及隔離測試，結果不可採計。"
non_goals:
  - A permission increase, an agent accepting for a user or a change to Core
  - A claim that the native Desktop subagent or the whole host is isolated
depends_on: [REQ-036, REQ-040, REQ-041]
refines: []
conflicts_with: []
superseded_by: []
superseded_reason: null
---

## Owner choices

The owner chose the recommended answer to each question in the Codex
session on 2026-12-26. The two chat excerpts above omit coordination
details. Major changes require joint review by Codex and Claude. Keep
the existing safety requirements. The questions and decisions follow.

1. 「是否同意把可信執行器為單次審查啟動的受限 CLI 視為審查派工，免逐次確認？現行 R-DEL-2／REQ-017 要求另開工作階段先確認。僅允許既有讀回腳本核對該次的工作階段識別、主從類型、模型與 effort，不讀對話正文。一般新工作階段維持原規則。」

   The recommended option was 「同意限定派工與讀回」.

   Only a restricted CLI started by the trusted runner for one review
   counts as a dispatch without separate confirmation for that child.
   The existing reader may check only that child's session ID, sidechain
   status, model and effort. Never read conversation bodies. Ordinary
   new sessions keep their existing rules.

2. 「是否同意只在新路徑由可信執行器獨立執行 REQ-036 規則核對、完整性檢查與推送掃描的 Git 步驟，讓審查者查看原始輸出、追查引用及自行判斷？資料不完整就停止。」

   The recommended option was 「同意由程式執行、審查者裁決」.

   Only on this route may the trusted runner independently run the commands
   for the REQ-036 rule checks, completeness checks and Git steps of
   the push scan. The reviewer must inspect the raw results, follow
   references and judge independently. Stop if the data is incomplete.

3. 「是否同意等所有必要模式完成再一次切換 v6？新路徑每次核驗唯讀資格，免 accept。續用 Bash 審查的 clone 才須重新 accept。這是設計方向，實際設定變更須等候選完成後依現行規則在 Claude 端確認。」

   The recommended option was 「同意最後一次切換 v6」.

   Verify effective read-only access for every restricted dispatch.
   Switch to setup version 6 once, after all required modes are ready
   and the owner approves the exact setup change in the Claude session.
   Only the qualified restricted route can dispense with acceptance.
   Continued Bash review requires renewed acceptance in each clone.

These decisions describe the intended integration. The synthetic route
does not enable it or change v5.

## First slice

Only isolated synthetic exercises. No production dispatch, publication
scan, receipt or gate credit. The runner and reader must be in a trusted
external copy. Automated tests use fixtures. Get direct confirmation of
the purpose, number of live trials and model and effort read-back before
a live exercise. It uses the signed-in local CLI account, which can differ
from the parent account. Do not sign in or change permissions. The CLI
keeps its own local history. Never copy that history into a report.

- Bind an independently specified integration commit, unique merge base,
  clean head, current staged and work state, brief, approved pack and
  dispatch. Rebuild the rule inventory, compare the main gather digest,
  check all pages and show every rule. Follow citations. Require the
  complete diff and plan checks. Make the bound text trees searchable.
- Check the actual init and each event. Require a fresh named top-level
  child, only Read, Grep and Glob, no MCP or added roots, exact mandatory
  reads, completion, matching model and effort and unchanged inputs.
  Preserve all visible reviewer text in a completed exercise, including text
  before the final message (MR178-03). A stopped exercise prints only its
  failure reason. Preserve known findings on failure before formal use.
  Disclose failed lookups. Stop on a request outside the packet or
  if a mandatory part remains unread at completion.
  Exercise the normal and security role separately. Reject lost coverage,
  compaction, permission or identity mismatch and interrupted streams.
- The initial mandatory text limit is 233300 bytes (controlled Opus
  exercise, 2026-12-26). This is a measured case, not a model limit.
  Binary or linked content, active instruction files in ancestors,
  managed hook events and reviewer-run tests are outside this exercise.
  The maintainer repeats isolation controls on a CLI version change,
  records host, version and limits, and stops affected use on failure.
  SIGKILL or SIGHUP may leave a temporary packet and a running child.
  An unrestricted control is a separate maintenance test only.
- Require one real parent with a native ID, reduced-environment login,
  complete mid-size input and model and effort read-back before the next
  slice. Test Desktop and CLI separately. A missing ID always stops.

## Final acceptance

Use a fresh clone without an acceptance record through design, work,
fix, merge and security reviews, applicable Security Diff Scans and
all publication scans. Reject omitted, stale, mismatched and incomplete
verification at the actual gate. Retain unresolved findings. No silent
fallback. A Bash reviewer still needs the user's applicable acceptance.
Report untested hosts and obtain an owner scope decision before closing
with a blocked host. Source for these cases is Issue #177 and REQ-040.
