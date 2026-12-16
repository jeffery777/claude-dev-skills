---
id: REQ-003
title: Proportionate rigor; no over-engineering
status: active
sources:
  - type: chat
    locator: "Claude Code session 2026-10-20 (claude-dev-skills setup), user message 2 (answer to the graph-engineering question)"
    quote: "我發現Codex在開發時，有時會過度工程化，忽略了原始的專案需求，變成了通用需求"
  - type: chat
    locator: "Claude Code session 2026-10-20 (claude-dev-skills setup), user message 2 (answer to the graph-engineering question)"
    quote: "我不是說嚴謹不好，而是要適度地嚴謹。"
  - type: issue
    locator: "GitHub Issue #75 body, Change 5 (rigor at Discover; Issue #73 was planned as standard although R-RIG-1 makes public-contract work strict)"
    quote: "Add a check where the orchestrating agent writes an Issue's process line: work that changes a security rule, a public contract, packaging or a release is `strict`, and its design is reviewed independently before implementation."
  - type: chat
    locator: "Claude Code session 2026-10-28 (orchestrator relay), user answer to the Issue #75 design cards I75-D1 to I75-D6 (D2 (a): R-RIG-1 strict adds packaging, and every change to the rule text of a skill pack in a public repository is public-contract work; D4 (b): the pack re-assesses the tier at Discover (R-RIG-2), and the line in the user's own instructions is outside this repository)"
    quote: "D1 a，D2 a，D3 a，D4 b（全域那一行由你加），D5 a，D6 b"
  - type: chat
    locator: "Claude Code session 2026-10-28 (orchestrator relay), user answer to the Issue #75 review round-1 cards I75-R1-C1 to I75-R1-C3 (R1-C3 (b): R-RIG-2 adds that a relayed decision to lower a tier written before Discover counts only after the user confirms it in this session)"
    quote: "R1-C1 a，R1-C2 b，R1-C3 b"
  - type: issue
    locator: "GitHub Issue #78 body, Change 1 (finding MR1-001 of the PR #76 Merge Review: the README rigor lines use the word Discover without explaining it)"
    quote: 'README uses the word "Discover" in the two new lines and does not explain it. Explain it or link the stage.'
  - type: issue
    locator: "GitHub Issue #148 body, User requirement (2026-12-15, quoted), first quote"
    quote: "愈加愈嚴、愈來愈重。而原因並非來自需求本身。"
  - type: issue
    locator: "GitHub Issue #148 body, User requirement (2026-12-15, quoted), second quote"
    quote: "我也認為先修源頭，否則#146做了可能因為審查發現問題，又變更重了。"
  - type: issue
    locator: "GitHub Issue #123 body, User decisions (quoted), 2026-12-15, relayed consent (it replaces the confirmation of card I75-R1-C3 (b) above; finding MR147-02)"
    quote: "轉述的同意，我也認為算。只是，要忠實轉述。但Orchestrator在轉述前可以判斷決策內容，若發現語意不清，其實可以先澄清"
  - type: chat
    locator: "Claude Code session 2026-12-16 (orchestrator session, relayed to the Issue #148 session), user answer to card I148-C1 (`.dev/issue-148/cards-1.md`), question: whether the user agrees with items A to F (all / all but named items / none); items B to F agreed; for this requirement item B, and item F (the order Issue #148, Issue #146, FU-067)"
    quote: "B~F同意，但A是只對本專案有效？還是對本專案的技能部署之後使用技能的專案也有效？"
non_goals:
  - Weakening Core obligations to reduce ceremony
depends_on: []
refines: []
conflicts_with: []
superseded_by: []
superseded_reason: null
---

## Need

Rigor scales with risk, and every change traces back to the user's original requirement so the work does not drift into generic requirements.

## Acceptance

- Work is classified into light, standard and strict tiers with a recorded reason.
- Additions without a requirement are reported as SCOPE-CREEP findings. A
  stop, a check, a script or a record field is such an addition too, also when
  it fixes a finding: a finding is no requirement, and a Core safety obligation
  is a source (R-RIG-3, Issue #148).
- R-RIG-4 states when to stop improving, and that no required check, review,
  scan, exact-head step or authorization is skipped (Issue #148).
- Issue #75 item 5 (D-023, DL-039; cards I75-D2 (a) and I75-D4 (b)): R-RIG-1 `strict` names security work (a change to a security rule included), data, migration, public contract, packaging or release; every change to the rule text of a skill pack in a public repository is public-contract work; `strict` asks for an early deep and security review of the design before implementation and an early deep code review as soon as code exists. R-RIG-2: a tier written before Discover, for example in an Issue or a brief, is a proposal; Discover re-assesses it with R-RIG-1 and the plan records the result; the re-assessment may raise the tier, and it lowers such a tier only with the user's decision, with the reason in the plan; a faithful relay of the orchestrator counts by R-AUTH-1 (Issue #123, D-038; before, card I75-R1-C3 (b) asked for the user's confirmation in this session). `dev-plan` step 3 cites R-RIG-2; README and D-004 (both languages) agree.
- Issue #78 item 1 (finding MR1-001): the README line on a tier written before Discover says what Discover is (the first stage of the work, `dev-plan` step 1), in both languages.

## Notes

Related: [[REQ-007]], [[REQ-008]]
