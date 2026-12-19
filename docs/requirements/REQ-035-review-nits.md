---
id: REQ-035
title: Keep minor review findings visible across rounds (Issue #153)
status: active
sources:
  - type: issue
    locator: "GitHub Issue #153, Proposed changes, item 3, second bullet"
    quote: "Replace the NIT definition with the usual one, for `in-scope` items: a minor issue below the SHOULD-FIX threshold, for example a naming or wording point in the changed lines."
  - type: issue
    locator: "GitHub Issue #153, Proposed changes, item 3, last bullet"
    quote: "None of this applies to a finding of a security review or of an R-REV-9 scan."
  - type: chat
    locator: "Claude Code session 2026-12-19, relayed by the orchestrator session. Question: adopt Issue #153 proposal 3 (include documented project rules, retain MUST-FIX and SHOULD-FIX, give minor in-scope issues NIT IDs and dispositions, allow batch disposition) or keep REQ-012 item 1?"
    quote: "同意 NIT 新定義。"
  - type: chat
    locator: "Claude Code session 2026-12-19, user's own message in the session dispatching the reviews, relayed by the orchestrator session. Question: 同意 #153 第 3 項的設定變更（staged c61d0064…，只改 agents/dev-reviewer.md 正文）並維持版本 3 嗎？ Scope: Issue #153 item 3, staged SHA-256 c61d0064748042572cd40f4d2a3178faed45689d0b33d7721ad5789a57e48b52 plus this decision record and its log row. Reviewer acceptance version not raised (3)."
    quote: "同意，維持版本 3"
  - type: chat
    locator: "Claude Code session 2026-12-19, relayed by the orchestrator session. Question: MR162-01 和 MR162-02 都選 (b)，維持原本的拆分嗎？ MR162-01: (a) include documented project rules now or (b) keep them in #156. MR162-02: (a) add limits on earlier NITs in briefs, (b) leave intake to #159, or (c) reject."
    quote: "兩項都選 b"
  - type: chat
    locator: "Claude Code session 2026-12-19, user's own message in the session dispatching the reviews, relayed by the orchestrator session. Question: 同意 #162 新版的設定變更（累計 683200f8…，agent 檔只改 NIT 那一句），維持版本 3 嗎？ Scope: PR #162, cumulative diff SHA-256 683200f8c292033e3dfb370021a489f9002133e3ab1ae8fc9669eae78a516459 against main plus this decision record and its log row. Reviewer acceptance version not raised (3)."
    quote: "同意，維持版本 3"
  - type: chat
    locator: "Claude Code session 2026-12-19, user's own message in the session dispatching the reviews, relayed by the orchestrator session. Question: 同意 PR #162 的設定變更（agent 檔：agents/dev-reviewer.md 只有一處修改，把 NIT 的定義從「只限這次改動造成的回歸或錯誤的文件」改成「低於 SHOULD-FIX 的小問題」，並刪掉緊接在後、要求「低於門檻的事項一律記為殘餘風險」的那一句，工具清單和權限都沒改，blob 18d1327；涵蓋目前累計 9f724911…，以及之後不動 agent 檔和被鎖住文字的修正與紀錄行），並維持版本 3 嗎？ Scope: PR #162, agents/dev-reviewer.md blob 18d132719ea0f7cb529e590e7dac6c521111280a, cumulative diff SHA-256 9f724911219a3d6a42d0db7c0a6fba8c8bf3f1a067f4eb20398357fdabd9e31e against main, and later fixes and records that change no agent file or pinned text. Reviewer acceptance version not raised (3)."
    quote: "同意，維持版本 3"
non_goals:
  - Extending `in-scope` to documented project rules (Issue #156, I153-C7 (b))
  - Bringing earlier review records or NITs into the brief (Issue #159, I153-FR3-C1 (b))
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

- In routine and deep reviews, keep the existing definition of `in-scope`
  and the MUST-FIX and SHOULD-FIX thresholds.
- A minor in-scope issue has a NIT ID. It blocks until disposition. A batch
  keeps each ID, class and disposition with their common reason. A false
  fact is at least a NIT. Keep the residual risks assigned by other rules.
- After the review, the main agent maps a repeat NIT on unchanged lines
  to its earlier ID and disposition for the same work. Reassess changed
  premises or impact. Never reuse a verdict or suppress a finding.
- With necessary fixes, also fix NITs that are safe and authorized
  (Core `review-and-security.md:49-51`). No separate fix round is required.
  After a complete Merge Review, only the user can request a new head
  solely for NITs.
- Security reviews and R-REV-9 scans keep their thresholds and handling.

## Scope decisions

- MR162-01 (b): keep the existing scope per I153-C7 (b). Project rules
  remain in #156. This narrows the earlier answer about proposal 3.
- MR162-02 (b): keep earlier NITs out of the brief per I153-FR3-C1 (b).
  Intake remains in #159. The main agent compares findings after review.
