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
  - type: chat
    locator: "Owner in Codex, 2026-12-26, CLI account, costs, local history and privacy"
    quote: "同意限定使用，環境或授權有疑義時停止（建議）"
  - type: chat
    locator: "Owner in Codex, 2026-12-26, read limits and no automatic fallback"
    quote: "同意以上限制，不自動切換（建議）"
  - type: chat
    locator: "Owner in Codex, 2026-12-28, proxy design and offline implementation order"
    quote: "同意依上述方案實作，…完成獨立安全設計審查後繼續完成 #177。由你主導開發設計，重大變更一樣由你和 Claude 共同審查，維持既有安全門檻，驗收達標後即收斂交付。"
  - type: chat
    locator: "Owner in Codex, 2026-12-28, offline work before failure tests"
    quote: "同意先離線實作，實際使用前須通過代理故障驗證。先前兩題依共同裁決撤回，技術條件由程式自動核對。維持既有安全門檻，避免不必要的額外限制，驗收達標後即收斂交付。"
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
session on 2026-12-26. The first two chat excerpts above omit coordination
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

4. 「#177 正式使用時，是否同意在既有資料授權範圍內使用本機 Claude CLI 已登入帳號、其費用與原生本機歷史？CLI 可能與 Desktop 帳號不同。建議同一使用環境只確認一次，換帳號、改變資料授權範圍或無法確認必要隱私設定時停止。工具不讀取或保存帳號資料，不逐 clone 重問。這是設計決定，不啟用 v6。」

   The owner chose 「同意限定使用，環境或授權有疑義時停止（建議）」.

5. 「是否同意限定免 accept 的適用範圍？變更或必要引用含無法安全讀取的二進位檔或連結、必讀資料超過已驗證的 233,300 位元組，或要求審查者親自執行測試時，新路徑停止。可先拆分工作，或明確另選已取得 accept 的 Bash 路徑。無關且未變更的圖片等只列出略過理由。」

   The owner chose 「同意以上限制，不自動切換（建議）」.

6. On 2026-12-28 the owner answered 「請確認是否同意依此設計修改 #177，…？後續實機試驗仍會依既有規定另外取得同意。」.
   The owner chose explicit proxy inheritance with a default stop over
   always stopping on proxy variables. The answer was 「同意依上述方案實作，…完成獨立安全設計審查後繼續完成 #177。由你主導開發設計，重大變更一樣由你和 Claude 共同審查，維持既有安全門檻，驗收達標後即收斂交付。」 The owner confirmed that the configured proxy may carry already
   authorized review data. Excerpts omit private and coordination details.

   The proposal required a security design review and proxy failure
   checks before implementation. Asked 「是否同意先做 #177 離線實作，只用模擬子程序、不連網、不啟用正式審查？原先要求的代理故障驗證改在任何實際代理使用前完成，結果僅適用於測過的故障與 CLI 版本。實機試驗會另行取得同意。先前的兩題都免答。」,
   the owner chose offline work first over testing the network first.
   「同意先離線實作，實際使用前須通過代理故障驗證。先前兩題依共同裁決撤回，技術條件由程式自動核對。維持既有安全門檻，避免不必要的額外限制，驗收達標後即收斂交付。」 Neither decision authorizes a live trial.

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
- Stop before launch on the listed connection, credential or privacy
  overrides in restricted_transport.py.
  By default the child inherits only HOME, USER and TMPDIR when present.
  The runner sets PATH to /usr/bin:/bin. Only the explicit proxy option
  below can add variables. The restricted child skips user settings files.
  The metadata reader uses the runner's environment.
  The user must confirm that no required protection depends on skipped
  settings or omitted environment values. Examples include proxies, client
  certificates, credentials, privacy, telemetry and retention settings.
  Do not read settings files. Stop if unsure. Never remove a variable
  that stops the launch. Claude Desktop with
  ANTHROPIC_BASE_URL stops before launch. Use two
  private sibling directories. Start in the empty one. Send only fixed
  messages. Require a tool-free READY and a second matching, qualified
  init in the same process before moving the packet into the work
  directory. Stop on drift, including fast mode changes. Limit the
  handshake to 150 seconds and the exchange to 1800. After the final
  result, allow up to 10 seconds for output to close and the CLI to exit.
  At any stage, allow up to 10 seconds to drain output after detecting
  leader exit, within the existing time limits. On success or failure,
  try to stop the launch group even if its leader exited. Allow up to
  10 seconds for cleanup. Report only the first stop reason or cancellation.
  An interruption or the overall time limit during cleanup can replace
  that reason. Failed cleanup may leave helpers running. A timeout
  cannot yield a completed exercise.
  Read the index
  first (at most 10240 bytes and 220 lines, included in the total).
  Disclose missing or ambiguous memory_paths or safety_stops. Require an empty
  permission_denials list in both results.
- Check the actual init and each event. Require a fresh named top-level
  child, only Read, Grep and Glob, no MCP or added roots, exact mandatory
  reads, completion, matching model and effort and unchanged inputs.
  Preserve all visible reviewer text in a completed exercise, including text
  before the final message (MR178-03). A stopped exercise prints only its
  failure reason.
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

## Proxy option for synthetic exercises

Keep the protection confirmation above. Only the owner can select
`--proxy inherit`. Never set, edit or
remove proxy variables for a launch except in the reviewed failure test
harness below. Never request values.
Trust the owner's user and managed environment within the approved scope.
For each launch with this option the orchestrator must verify the parent
stayed in the same controlled synthetic clone and the runner is outside
the Bash sandbox. Require no .claude entries at the bound HEAD and no
local .claude/settings.json or .claude/settings.local.json (including
links) from creation through launch. Check presence only. Stop on any
uncertainty. These conditions apply only to this synthetic fixture.

Get the owner's direct authorization for review and account login traffic through
the configured proxies, possible decryption, direct NO_PROXY exceptions
and limited route visibility. Ask if the route is mandatory. If so,
require independent evidence of network enforcement. Reconfirm when
the host, account, network, proxy or authorization changes. A new clone
alone needs no new decision. Neither the option nor design approval
counts as authorization for first use.

Require at least one HTTP_PROXY or HTTPS_PROXY setting in uppercase
or lowercase. Validate each as http:// or https:// with an ASCII host
name or canonical IPv4 address and an explicit port. Allow a single
trailing slash and no credentials. Pass all present values and NO_PROXY
and no_proxy unchanged. The CLI decides precedence. Stop on custom
client certificate, key, certificate store or proxy DNS overrides in
this mode. OS-only proxies and PAC are unsupported. Never record values.
Passing variables does not prove the route.

Before live use require separate consent and reviewed failure tests.
The tests themselves need prior review and consent. Use an authorized
direct network with no existing proxy. Only the reviewed test harness
may set proxy variables, and only for its own synthetic children.
Require READY before and after both failures. Require
a local proxy to observe the target CONNECT and reject every request
with 403. Also test an unavailable local proxy. Each failure must be
explicit with no READY. Timeout or ambiguity cannot pass. Limit conclusions
to the tested CLI version and failures. The tests cannot exclude failed
direct attempts or establish the route of other traffic.

## Final acceptance

Before formal use, a stopped run must also retain all known findings.
Before formal use with a proxy, separately verify successful proxy routing,
isolation and the actual parent.

Use a fresh clone without an acceptance record through design, work,
fix, merge and security reviews, applicable Security Diff Scans and
all publication scans. Reject omitted, stale, mismatched and incomplete
verification at the actual gate. Retain unresolved findings. No silent
fallback. A Bash reviewer still needs the user's applicable acceptance.
Report untested hosts and obtain an owner scope decision before closing
with a blocked host. Source for these cases is Issue #177 and REQ-040.
