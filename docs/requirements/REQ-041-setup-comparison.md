---
id: REQ-041
title: "Compare reviewer setup changes before asking the user (Issue #163)"
status: active
sources:
  - type: chat
    locator: "Owner's 2026-12-19 instruction recorded in Issue #163"
    quote: "採用 hash 比對搭配獨立審查，確認沒有直接或間接放寬安全限制。"
  - type: chat
    locator: "Owner's principle in Issue #163, 2026-12-19"
    quote: "只有實際風險或權限增加時，才需要我重新決策"
  - type: chat
    locator: "2026-12-24, relayed by the orchestrator session that dispatches the reviews. Question: 是否同意 #163（REQ-041）的設計草稿及三項延後修正，並把審查設定升到版本 5？ Base 73974522, draft f8b96459, tree 50c5098a. Raise to version 5. Covers implementation, this record and in-scope fixes that weaken no limit, add no risk and make no further change to the meaning of bound texts. Excludes merge, installation and acceptance by an agent."
    quote: "同意升到版本 5 (建議)"
non_goals:
  - Changes to the per-clone record, permissions, hooks or Core
depends_on: []
refines: [REQ-024]
conflicts_with: []
superseded_by: []
superseded_reason: null
---

## Need

Avoid repeated user decisions for safe edits that leave the accepted
environment and applicable rules unchanged. Keep the user's own acceptance
for any change to those conditions, including a tighter bound rule.

## Acceptance

Compare the tool lines, permission map, pin history, actual pinned sections
and tool blob. Fail closed on unknown input. Test changed permissions,
a tighter body sentence, indirect loosening, uncertainty and a change to
the meaning of a pinned text. Keep independent security review and the
Security Diff Scan. The version change itself follows the old setup rule.

This narrows the setup decision in [[REQ-024-agent-write-and-delete]].
