---
id: REQ-017
title: Automatic handoff evaluation in dev-continue
status: active
sources:
  - type: chat
    locator: "Claude Code session 2026-10-20 (PR #2 Merge Review 5), user message at 07:18 UTC (pasted decisions D-009 to D-014), opening line"
    quote: "請先重讀 docs/design-proposal.md，再新增以下決策："
  - type: chat
    locator: "Claude Code session 2026-10-20 (PR #2 Merge Review 5), user message at 07:18 UTC (pasted decisions D-009 to D-014), D-012"
    quote: "D-012 自動交接：dev-continue 在每個工作項目完成時評估是否換對話，依據是 review/fix 輪數、階段邊界與工作量，context 用量只當參考。決定要換時，自動寫好 checkpoint 並 commit，再提出新 session 卡片附上完整交接說明，由使用者按下確認；原 session 交接後就停止寫入。不宣稱能精確讀取 context 用量。"
  - type: chat
    locator: "Claude Code session 2026-10-20 (post-merge PR split), user message 1"
    quote: "先用 dev-plan 拆成 PR-A（D-015、R-REV-1、--evidence-file）、PR-B（D-013、D-014、D-016）、PR-C（D-009 到 D-012、context 成本那句話、CHANGELOG、core-feedback、清理項目），一次只做一個，從 PR-A 開始。"
  - type: chat
    locator: "Claude Code session 2026-10-21 (PR-C, Issue #8), user answer to the dev-plan decision cards (card 1 split PR-C into C1 and C2: (a) split; card 2 keep each rule in one place: (b) defer; card 3 open the Issue: (a) yes)"
    quote: "1a、2b、3a"
  - type: chat
    locator: "Claude Code session 2026-10-21 (PR-C, Issue #8), user answer to PR-C1 review decision card 1 (REQ-GAP from finding B1-002: once a PR exists, commit the checkpoint to the PR branch or not; options (a) do not commit after a PR exists, (b) commit and accept the new head, (c) defer)"
    quote: "選 a。另外，PR 建立後，checkpoint 的重點改貼成 PR comment（照 REQ-011 先掃描），讓其他 clone 也能接手。"
  - type: chat
    locator: "Claude Code session 2026-12-11 (orchestrator relay to the Issue #134/#135 session), user answer to the Issue #135 design cards I135-C1 (a: the finish rule stays), I135-C2 (a: one-shot self check-in), I135-C3 (a: orchestrator duty as a management measure), I135-C4 (b: host test before the merge) and I135-C5 (a: host-report draft, channel later), together with the Issue #134 cards"
    quote: "全照建議"
  - type: chat
    locator: "Claude Code session 2026-12-11 (orchestrator relay to the Issue #134/#135 session), user answer to the R-VER-2 stop card I135-R2-C1 (option c: Issue #135 goes to implementation; Issue #134 gets one more narrow design confirmation)"
    quote: "I135-R2-C1 c"
  - type: chat
    locator: "Claude Code session 2026-12-11 (orchestrator relay to the Issue #134/#135 session), user answer to the cards after the PR #136 implementation review round 1: I135-IR1-C1 (b: remove the two round-1 reports), I135-IR1-C2 (a: the orchestrator records its own T3 observation in its merge gate record), I135-IR1-C3 (a: the user supplies the host versions), and I134-R4-C1 (a); the line break of the message is shown as a space"
    quote: "I135-IR1-C1 b，C2 a，C3 a；I134-R4-C1 a 補充資訊︰claude code (桌面版) 2.1.341、Desktop 18.57950.2 · macOS 27.2.1 (arm64)"
  - type: chat
    locator: "Claude Code session 2026-12-11 (orchestrator relay to the Issue #134/#135 session), user answer to card I135-IR2-C1 after the PR #136 implementation review round 2 (option a: re-arm the check-in while the notification is missing, within three, without the condition that the host shows the dispatch as running)"
    quote: "I135-IR2-C1 a"
  - type: chat
    locator: "Claude Code session 2026-12-12 (orchestrator relay to the Issue #140 session), user answer to the Issue #140 design cards I140-C1 (a: self check-in at least 5 minutes later, at most nine, the count in the prompt, the orchestrator at least 10 minutes), I140-C2 (a: no counting duty for the orchestrator) and I140-C3 (a: the host-report draft stays as history)"
    quote: "C1 a、C2 a、C3 a"
  - type: chat
    locator: "Claude Code session 2026-12-12 (Issue #140 session), the user's own message, answer to cards I140-IR1-C1 (a: confirm the loosening of DL-053 from three to nine check-ins) and I140-IR1-C2 (a: the complete implementation review of PR #143 stands in for the narrow confirmation that was missed before the push)"
    quote: "確認 I140-C1 a，同意把 DL-053 的上限從三次放寬為九次；IR1-C2 a"
non_goals:
  - A claim that the agent can read its exact context usage
  - Starting a new session without the user's confirmation
depends_on: []
refines: [REQ-006]
conflicts_with: []
superseded_by: []
superseded_reason: null
---

## Need

At each completed work item, `dev-continue` evaluates whether to switch to a new
session. The basis is the number of review and fix rounds, stage boundaries and
the workload; context usage is a reference only. When it decides to switch, it
writes the checkpoint and commits it without asking, then offers a new-session
card with a full handoff brief. The user confirms. After the handoff, the old
session stops writing. Once a PR exists, the checkpoint is not committed; its
key points go into a PR comment, scanned first, so another clone can take over.

## Acceptance

- Once a PR exists, the checkpoint is not committed; its key points are posted as a PR comment after the R-REV-9 scan, so another clone can take over (user's answer to PR-C1 decision card 1).
- `skills/dev-continue/SKILL.md` states the evaluation trigger, the basis, the checkpoint commit (after the R-REV-9 scan), the new-session offer with the brief, the user's confirmation, and that the old session stops writing.
- No text claims that the agent reads its exact context usage.
- `docs/design-proposal.md` records D-012 in zh and EN with a Core-feedback note.
- Issue #135 (DL-053, D-034; cards I135-C1 (a) to I135-C5 (a)): a session that ends a turn while it waits for the task notification of a background dispatch that it needs arms one one-shot check-in and starts the last message of the turn with the wait line `waiting for task notification: <dispatch>`, with the conditions and limits of `skills/dev-core/references/readback-gate.md` (headless runs, hosts without a scheduling tool, until the user is told); the session that started it has the orchestrator duty of `skills/dev-core/references/readback-gate.md`. Issue #140 (DL-055, D-036; card I140-C1 (a)): the check-in is armed for the first whole minute at least 5 minutes later and re-armed while the notification is missing, at most nine for one dispatch, with the count in its prompt; the orchestrator arms its check-ins at least 10 minutes after the turn end that it sees. A waiting session resumes itself 5 to 6 minutes after its wait line, or, when its check-in fails, the orchestrator resumes it 10 to 11 minutes after it sees that turn end and, when that fails too, tells the user 20 to 22 minutes after it sees that turn end; when the notification never comes, the waiting session tells the user 45 to about 54 minutes after its first wait line; the read-back record says which (`finish seen after:`).

## Tested-host record of the wait rule (Issue #135)

A record for maintainers, not a check that an agent runs. Premises: (1) a one-shot check-in that a session schedules for itself starts a turn by itself; (2) the host's session tool shows a started session's state to the session that started it, and the host's turn-end note quotes the start of that session's last message; (3) (Issue #140) the host's scheduling tool works in whole minutes and fires a one-shot job at most 90 seconds early (source: the tool description that the Issue #140 session read on 2026-12-12; not host-tested; on the tested host, a check-in armed 2 minutes ahead started a turn by itself, `.dev/issue-135/plan.md`, node V, T1). Trigger and owner: the same as the REQ-009 re-test (a host version other than the tested one; the repository maintainer).

Result of 2026-12-11 (Issue #135 node V, desktop app; host versions supplied by the user, card I135-IR1-C3 (a), not read by an agent: Claude Code in the desktop app 2.1.341, Claude Desktop 18.57950.2, macOS 27.2.1 arm64; steps: `.dev/issue-135/plan.md`, section "Host test before the merge (node V, card I135-C4 (b))"): (1) passed: a one-shot check-in started a turn by itself while a dispatch was still running (inference from the modification time of the dispatch's output file; the rule does not use that, and by card I135-IR2-C1 (a) it re-arms while the notification is missing), and once the check-in opened the turn that held a task notification that had started no turn of its own (inference from the order of the turns: the run had ended before the check-in fired); (2) relayed by the orchestrator session, its own observation: the session tool showed the state; the turn-end note quoted only the first 400 characters of the last message, so a wait line at the end of a longer message was cut off (observed once). Therefore the wait line is the first line of the last message; the orchestrator session records its own observation of the wait line at the start of the quoted text after this fix in its merge gate record (card I135-IR1-C2 (a)).

## Notes

PR-C1 decision card 1 (finding B1-002, `.dev/issue-8-decisions-changelog-core-feedback/reviews/round-1.md`):
the user chose (a) and added the PR comment. The checkpoint commit keeps every commit rule: the R-REV-9 scan, `commit_state`,
and R-EXH-3 (a commit on a PR branch makes a new head). Related: [[REQ-006]],
[[REQ-011]].
