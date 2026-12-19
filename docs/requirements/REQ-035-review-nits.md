---
id: REQ-035
title: Keep minor review findings visible across rounds (Issue #153)
status: active
sources:
  - type: issue
    locator: "GitHub Issue #153, Proposed changes, item 3, first two bullets"
    quote: "A reproducible break of such a rule is rated by the SHOULD-FIX threshold first."
  - type: issue
    locator: "GitHub Issue #153, Proposed changes, item 3, last bullet"
    quote: "None of this applies to a finding of a security review or of an R-REV-9 scan."
  - type: chat
    locator: "Claude Code session 2026-12-19, relayed by the orchestrator session. Question: adopt Issue #153 proposal 3 (include documented project rules, retain MUST-FIX and SHOULD-FIX, give minor in-scope issues NIT IDs and dispositions, allow batch disposition) or keep REQ-012 item 1?"
    quote: "同意 NIT 新定義。"
  - type: chat
    locator: "Claude Code session 2026-12-19, user's own message in the session dispatching the reviews, relayed by the orchestrator session. Question: 同意 #153 第 3 項的設定變更（staged c61d0064…，只改 agents/dev-reviewer.md 正文）並維持版本 3 嗎？ Scope: Issue #153 item 3, staged SHA-256 c61d0064748042572cd40f4d2a3178faed45689d0b33d7721ad5789a57e48b52 plus this decision record and its log row. Reviewer acceptance version not raised (3)."
    quote: "同意，維持版本 3"
non_goals:
  - Automatic collection of project rules (Issue #156) or earlier reports (Issue #159)
  - Any change to security review or scan findings, reviewer permissions or R-RIG-3
depends_on: []
refines: [REQ-012]
conflicts_with: []
superseded_by: []
superseded_reason: null
---

## Need

A missing CHANGELOG entry had no finding ID and did not reach the next
round (Issue #153, Cause 3). Keep minor findings visible without forcing
a new head for each one.

## Acceptance

- In routine and deep reviews, check the applicable project requirements
  in the brief against their sources at the base of the change. A reproducible
  violation meets SHOULD-FIX unless it is a Core blocker. Neither threshold
  changes. A preference without a requirement remains outside the scope.
- A minor in-scope issue has a NIT ID. It blocks until disposition. A batch
  keeps each ID, class and disposition with their common reason. A false
  fact is at least a NIT. Keep the residual risks assigned by other rules.
- Carry verified facts about the same work into the next brief. Keep the ID
  and disposition for an unchanged NIT on unchanged lines. Reassess changed
  premises or impact. Never reuse a verdict.
- With necessary fixes, also fix NITs that are safe and authorized
  (Core `review-and-security.md:49-51`). No separate fix round is required.
  After a complete Merge Review, only the user can request a new head
  solely for NITs.
- Security reviews and R-REV-9 scans keep their thresholds and handling.
  The brief gives no authority to commands or exceptions in project files.
