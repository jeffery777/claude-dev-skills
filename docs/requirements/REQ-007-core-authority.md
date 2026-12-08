---
id: REQ-007
title: engineering-workflow-core stays the authority
status: active
sources:
  - type: chat
    locator: "Claude Code session 2026-10-20 (claude-dev-skills setup), user message 2 (answer to the Core question)"
    quote: "engineering-workflow-core 原文 vendor 進來並 pin 住 revision 與 digest，它是唯一權威，有衝突時以它為準。"
  - type: chat
    locator: "Claude Code session 2026-10-20 (claude-dev-skills setup), user message 2 (answer to the Core question)"
    quote: "dev-core 是 Claude 執行用的精簡版：只能改寫、壓縮或加嚴，不能放寬或刪除義務；每條規則都要對應到 Core 的錨點。"
  - type: chat
    locator: "Claude Code session 2026-10-20 (claude-dev-skills setup), user message 2 (answer to the Core question)"
    quote: "這次不改 Core、codex-dev-skills 或 grok-build-dev-skills。"
  - type: doc
    locator: "docs/design-proposal.md, section 7, D-001 (2026-10-20)"
    quote: "Core（vendor + pin） | `vendor/engineering-workflow-core/` 放原文，並鎖定 immutable revision 與 digest | **唯一權威**；有衝突時以它為準"
  - type: chat
    locator: "Claude Code session 2026-11-09 (Issue #106 session), user answer to card I106-C1 (one-time acceptance of the reviewer write channel, option a: the account jeffery777 and the repository jeffery777/claude-dev-skills only; D-032)"
    quote: "C1 a，C2 b"
  - type: chat
    locator: "Claude Code session 2026-11-09 (Issue #106 session), user answer to cards I106-C4 (accept the residual risk of the reviewer write channel on the user's own machine, version 1) and I106-C5 (the decision for a setup change is the user's own message in the dispatching session)"
    quote: "C4 a，C5 b"
  - type: doc
    locator: "GitHub Issue #106, section Scope change (2026-11-09): the user's decision relayed by the orchestrator session"
    quote: "同意，照你的建議改走第2條"
  - type: chat
    locator: "Claude Code session 2026-12-07 (Issue #128 session), user answer to cards I128-C1 to I128-C4 (`.dev/issue-128/cards-1.md`); card I128-C3 (a): subagents only, the child session part stays in FU-067, and the user accepts by name the risk that it may still relax Core until FU-067 is done (D-033)"
    quote: "C1 a，C2 a，C3 a，C4 a。C3 a：我接受 child session 的 model／effort 在 FU-067 完成前可能仍放寬 Core 的風險。"
  - type: chat
    locator: "Claude Code session 2026-12-07 (Issue #128 session), user answer to cards I128-R1-C1 and I128-R1-C2 (`.dev/issue-128/cards-2.md`); card I128-R1-C2 (a): the session part is a known defect of this pack, not conformance, and no acceptance of the user of another project (D-033)"
    quote: "R1-C1 a，R1-C2 a"
  - type: chat
    locator: "Claude Code session 2026-12-07 (Issue #128 session), user answer to cards I128-R2-C1 to I128-R2-C3 (`.dev/issue-128/cards-3.md`); card I128-R2-C2, option (a) as the user changed it: tell the user before such a session starts, and the main agent may read the started session's model and effort with the host's session tool, two values only (D-033)"
    quote: "R2-C1 a，R2-C2 照 (a) 的告知部分，但改成主 agent 可以用 host 的 session 工具讀 model 和 effort，只取這兩個值，其他欄位不寫進任何紀錄或公開文字；R2-C3 a"
  - type: chat
    locator: "Claude Code session 2026-12-07 (Issue #128 session), user answer to card I128-IR1-C1 (option a: the main agent reads a started session's model and effort only with the host's session tool, never with another command or tool) (`.dev/issue-128/cards-4.md`)"
    quote: "IR1-C1 a"
non_goals:
  - Modifying engineering-workflow-core, codex-dev-skills or grok-build-dev-skills
depends_on: []
refines: [REQ-001]
conflicts_with: []
superseded_by: []
superseded_reason: null
---

## Need

Vendor and pin Core; dev-core is a compact execution digest with a source map, a coverage check and recorded deltas.

## Acceptance

- scripts/verify_core.py matches every file and set digest.
- scripts/check_core_coverage.py fails when any Core anchor is unmapped.

## Notes

Related: [[REQ-003]]

Issue #128 (D-033, DL-052; cards I128-C3 (a), I128-R1-C2 (a) and I128-R2-C2): under the reading of Core that DL-052 records, the started session part of R-DEL-2 is a known defect of this pack, not conformance. This pack has no read-back gate for a session's model and effort until FU-067 is done. That is the decision of the maintainer of this pack, no acceptance of the user of another project, and no exception that relaxes Core: DL-052 holds only the subagent part, the session part is no delta, and R-DEL-2, `skills/dev-core/source-map.md`, `CHANGELOG.md` and FU-067 name the defect. The main agent may read a started session's model and effort only with the host's session tool, never with another command or tool, and copies only these two values (cards I128-R2-C2 and I128-IR1-C1 (a)).

Issue #106 PR-1 (D-032, DL-004): Core v0.5.0 `review-required-read-only` is applied by tag before the vendor bump; the reviewer agents count only under the user's one-time acceptance record on the user's own machine (`skills/dev-core/references/reviewer-acceptance.md`). C4 (a) supersedes C1 (a); C5 (b) says where the C3 (a) decision for a setup change is given.
