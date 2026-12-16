---
id: REQ-032
title: Lighter rule text - dev-core fits one default read, and its outputs stay (Issue #146)
status: active
sources:
  - type: chat
    locator: "User message, 2026-12-15, quoted in GitHub Issue #146, section User requirement"
    quote: "這技能包感覺愈來愈重，愈來愈複雜。"
  - type: chat
    locator: "User message, 2026-12-15, quoted in GitHub Issue #146, section User requirement: the condition for replacing a skill with a native feature"
    quote: "但是刪除技能使用原生功能的同時，也需要保持該有的輸出，否則本專案其它的技能要讀取時可能會出錯。"
  - type: chat
    locator: "Claude Code session 2026-12-16 (orchestrator session, relayed to the Issue #146 session), user answer to the question 「要改走『縮小版 #146 → 發布 → 先到實際專案試用』嗎？（同意，照這個做／停掉 #146）」: only the three passages for maintainers or with a second copy move; the orchestrator session says that it told the user with the question that 「刪減與放寬等有實際使用數據再談」 and 「FU-067 延到試用後，這個已知缺陷會多留一陣子」"
    quote: "同意，照這個做"
non_goals:
  - Deleting or loosening a rule; that waits for results of real use (told with the question of the 2026-12-16 answer)
  - A size limit that a script checks (the user has not decided it; Issue #146, Out of scope)
  - Merging or removing skills or agents (Issue #146, Out of scope)
depends_on: [REQ-022, REQ-025]
refines: []
conflicts_with: []
superseded_by: []
superseded_reason: null
---

## Need

The user finds the pack too heavy and too complex. Every dev-* skill reads
`skills/dev-core/SKILL.md` first, and one default read no longer returned its
end. The text that a run does not need leaves this file, and nothing that
another skill reads changes.

## Acceptance (Issue #146)

1. One default Read of `skills/dev-core/SKILL.md` returns its last line,
   measured on the new content.
2. Every sentence of the old text is present in `SKILL.md` or in the reference that `SKILL.md` names, apart from the reviewed list of
   pointers and cross-references in `.dev/issue-146/plan.md`.
3. Each moved passage is read at the same point as before or earlier.
4. File names, skills, agents, outputs, rule IDs and rule meanings do not
   change.

Related: [[REQ-022]], [[REQ-025]]
