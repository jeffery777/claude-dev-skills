---
id: REQ-012
title: Review convergence
status: active
sources:
  - type: chat
    locator: "Claude Code session 2026-10-20 (PR #2 Merge Review 5), user message at 07:18 UTC (pasted decisions D-009 to D-014), D-013 heading"
    quote: "D-013 Review 收斂規則（寫進 dev-review、dev-gate 與 dev-core 的 delta）："
  - type: chat
    locator: "Claude Code session 2026-10-20 (PR #2 Merge Review 5), user message at 07:18 UTC, D-013 item 1"
    quote: "1. 嚴重度門檻：MUST-FIX 只限 Core 的阻擋項；SHOULD-FIX 必須有可重現的失敗，並影響需求、DoD 或文件寫明的行為；NIT 只限 delta 造成的回歸或不實的文件內容；其餘列為 residual risk，不列為 finding。"
  - type: chat
    locator: "Claude Code session 2026-10-20 (PR #2 Merge Review 5), user message at 07:18 UTC, D-013 item 2"
    quote: "2. 修補前先分類：每個 finding 依 Core wf-assumptions-and-options 判讀為必要修正、值得改善、維持現狀或需要人類決策。管理措施（流程、文件、人工檢查）是有效的修補方式，但必須寫明責任人、可驗證的前提與失效時的處理。"
  - type: chat
    locator: "Claude Code session 2026-10-20 (PR #2 Merge Review 5), user message at 07:18 UTC, D-013 item 3"
    quote: "3. 新增機制前，必須說明它的獨特作用，以及對應哪一條需求；說不出來就列為 SCOPE-CREEP。"
  - type: chat
    locator: "Claude Code session 2026-10-20 (PR #2 Merge Review 5), user message at 07:18 UTC, D-013 item 4"
    quote: "4. 修正後、push 前，先做窄範圍的獨立確認；完整 Merge Review 可以重用未受影響部分的證據，但要寫明理由與覆蓋範圍。"
  - type: chat
    locator: "Claude Code session 2026-10-20 (PR #2 Merge Review 5), user message at 07:18 UTC, D-013 item 5"
    quote: "5. 連續兩輪 review 仍出現新的阻擋項時，停下來重新評估規格、驗收標準與做法，不直接進入下一輪修正。"
  - type: chat
    locator: "Claude Code session 2026-10-20 (PR #2 Merge Review 5), user message at 07:18 UTC, D-013 item 6"
    quote: "6. 審查紀錄的保存方式不能產生新的 head（例如寫成 PR comment），避免出現結構性的循環。"
  - type: chat
    locator: "Claude Code session 2026-10-20 (PR #2 Merge Review 5), user message at 09:19 UTC (on the PR-A round-2 findings)"
    quote: "其實主要是希望發現問題要修，但要想一下正確的修補方式、是否是在符合需求的範圍內的修補？或是原本需求沒考量到的缺陷必須先改需求文件再進行修補。而不是看到問題就順手修，最終過度設計。"
  - type: chat
    locator: "Claude Code session 2026-10-21 (PR-B, Issue #6), user answer to decision card 1 (REQ-GAP G-001 from finding B1-004: add the stop-rule trigger 'the same mechanism needed fixes and produced new problems in two consecutive rounds'), selected option"
    quote: "(a) Add it (Recommended)"
  - type: chat
    locator: "Claude Code session 2026-10-20 (post-merge PR split), user message 1"
    quote: "先用 dev-plan 拆成 PR-A（D-015、R-REV-1、--evidence-file）、PR-B（D-013、D-014、D-016）、PR-C（D-009 到 D-012、context 成本那句話、CHANGELOG、core-feedback、清理項目），一次只做一個，從 PR-A 開始。"
  - type: issue
    locator: "GitHub Issue #68 body, Goal (user decisions of 2026-10-27 on cards E1 and E2 and item 4 of the cost proposal; E2: evidence bound to the tree)"
    quote: "E1 選 A，E2 同意"
  - type: issue
    locator: "GitHub Issue #104 body, Decisions Q1 (a) and Scope (the R-REV-4 order, an accepted residual risk), relayed by the orchestrator session; confirmed by the user's own message in the Issue #104 session, card I104-C2 (`.dev/issue-104/cards-1.md`)"
    quote: "「C1 a，C2 a」"
  - type: chat
    locator: "Claude Code session 2026-12-11 (orchestrator relay to the Issue #134/#135 session), user answer to cards I134-C1 to C5 after the shared design review round 1 (C1 (a), C2 (a), C3 (a), C4 (d), C5 (a'); `.dev/issue-134/cards-1.md`)"
    quote: "全照建議"
  - type: chat
    locator: "Claude Code session 2026-12-11 (orchestrator relay to the Issue #134/#135 session), user answer to card I134-R3-C1 (`.dev/issue-134/cards-2.md`)"
    quote: "I134-R3-C1 a"
  - type: chat
    locator: "Claude Code session 2026-12-11 (orchestrator relay to the Issue #134/#135 session), first line of the user's message that answers card I134-R4-C1 and the Issue #135 cards (`.dev/issue-134/cards-3.md`)"
    quote: "I135-IR1-C1 b，C2 a，C3 a；I134-R4-C1 a"
  - type: chat
    locator: "Claude Code session 2026-12-12 (orchestrator relay to the Issue #137 session), user answers to cards I137-C1 to I137-C3 after design review round 2 (`.dev/issue-137/cards-1.md`)"
    quote: "C1 a、C2 a、C3 a"
  - type: chat
    locator: "Claude Code session 2026-12-12 (orchestrator relay to the Issue #137 session), user answers to cards I137-C4 and I137-C5 after design review round 3 (`.dev/issue-137/cards-1.md`)"
    quote: "C4 a、C5 a"
  - type: chat
    locator: "Claude Code session 2026-12-16 (orchestrator session, relayed to the Issue #148 session), user answer to card I148-C1, item A (`.dev/issue-148/cards-1.md`), question: whether A is adopted with the scope of the card (agreed / not adopted); before the question the orchestrator explained that the wording test applies only to the gates, checks and texts of this pack, and that asking only for a `gap` applies to every project that uses the pack"
    quote: "A 同意"
  - type: chat
    locator: "Claude Code session 2026-12-19, relayed by the orchestrator session. Question: adopt Issue #153 proposal 3 (include documented project rules, retain MUST-FIX and SHOULD-FIX, give minor in-scope issues NIT IDs and dispositions, allow batch disposition) or keep REQ-012 item 1?"
    quote: "同意 NIT 新定義。"
  - type: chat
    locator: "Claude Code session 2026-12-19, relayed by the orchestrator session. Question: MR162-01 和 MR162-02 都選 (b)，維持原本的拆分嗎？ MR162-01: (a) include documented project rules now or (b) keep them in #156. MR162-02: (a) add limits on earlier NITs in briefs, (b) leave intake to #159, or (c) reject."
    quote: "兩項都選 b"
non_goals:
  - D-009 to D-012, the context-cost sentence, CHANGELOG, core-feedback and cleanups (PR-C)
  - Changes to engineering-workflow-core, codex-dev-skills or grok-build-dev-skills
depends_on: []
refines: [REQ-003]
conflicts_with: []
superseded_by: []
superseded_reason: null
---

## Need

Review rounds converge. Severity follows fixed thresholds. Each finding is
classified before anyone fixes it, and a fix stays inside the requirements. A
new mechanism names its unique role and its requirement. Fixes get a narrow
independent confirmation before a push. Two rounds in a row with new blockers,
or the same mechanism needing fixes and producing new problems in two rounds
in a row, trigger a re-evaluation; the main agent reports it and stops for the
user only on a `MUST-FIX`, a requirement change or a loosening (Issue #104).
Review records never create a new head.

## Acceptance

- Issue #153: [[REQ-035]] replaces the NIT threshold of item 1 for routine
  and deep reviews. The definition of `in-scope` stays unchanged.

- `dev-core` defines the severity thresholds, classification before fixing,
  the narrow confirmation before a push, evidence reuse in the Merge Review
  for provably unaffected parts with reason and coverage, the re-evaluation, and record storage without a new
  head; `deltas.md` records each difference from Core.
- Issue #68 (E2): `dev-core` R-EXH-3 binds reusable content evidence to the
  tree and the diff. When a new head differs from a reviewed head only in
  identities or messages (the same base, the same number of commits, and
  equal trees, one by one, for the commits in
  `git rev-list --reverse <base>..<head>`), the content evidence of the
  reviewed head may be reused when the other R-CAP-3 conditions still
  match and the review records the tree comparison as the reason and the
  coverage (review round 4, R4-002); `git range-diff` is only a view. Other
  partial reuse follows the existing R-CAP-3 sentence (review round 1,
  R1-004; narrowed by Issue #134, below). The new review still binds the exact
  base, head and merge-base and gives its own verdict; this is reuse inside
  a complete review, never a skipped review. `dev-gate` never reuses a
  previous head's verdict. D-021 records the decision.
- Issue #134 (D-035, DL-054) narrows item 4 (card I134-C3 (a)): apart from
  E2, partial reuse of evidence in the Merge Review is allowed only through
  form `fix-delta` of `dev-gate`, after `FIX_DELTA PASS` from
  `skills/dev-gate/scripts/fix_delta.py check`; a failed precondition gives
  form `full`; this reuse never applies inside an R-REV-9 scan or a required
  Security Diff Scan. Every Merge Review record has the field `Form: full |
  E2 | fix-delta`.
- Issue #137 (D-037, DL-056): R-REV-9 push step 4b
  (`push_precheck.py pr-records`) stops, for a branch with a GitHub profile,
  a push that adds records of a head
  of an open pull request to its branch in two forms: an added line of a
  new file under `.dev/<objective-id>/reviews/`, and an added line that
  names a commit of the pull request or a commit that the push sends for
  that branch. Each hit names the
  commit, the file and the line; the case of PR #133 (MR133B-01) and the
  case of PR #136 (MR136-01) stop in the tests. Its exit 0 is no evidence
  that R-EXH-3 was kept.
- Issue #148 (D-039, DL-058; card I148-C1, item A): in R-REV-4, a wording
  edge of the gates, checks and texts of this pack that no realistic agent or
  host error reaches is residual risk (`Rejected`), never for a finding of a
  security review or scan; the user is asked only for a `gap`, and nothing is
  added for any other item that no requirement covers; the Core blocker
  sentence stays. The order of fixes and the scope of a re-review are a
  pointer to Core `review-findings`.
- `dev-review` and `dev-gate` apply these rules.
- `docs/design-proposal.md` records D-013 in zh and EN with a Core-feedback
  note.

## Notes

Issue #104 (D-031, DL-049): the stop of the fix loop is gone; item 5 of D-013
now means a re-evaluation at the Core level. This replaces the bounded exception
of Issue #102, whose text never shipped.

Origin: PR #2 Merge Reviews 1 to 5 did not converge (Merge Reviews 6 and 7
had no findings). Evidence: the PR-A
re-evaluation in `.dev/issue-4-commit-security/reviews/round-2.md` applied
these rules before they were in the pack. The second stop-rule trigger was
added by the user's answer to decision card 1 of PR-B (finding B1-004,
`.dev/issue-6-review-convergence/reviews/round-1.md`). Item 3 is already covered by
`dev-core` R-RIG-3. Related: [[REQ-003]], [[REQ-013]], [[REQ-014]].
