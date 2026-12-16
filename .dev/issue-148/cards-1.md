### 決策卡 I148-C1：移除讓規則變重、但不是需求要求的原因

依 ASD-STE100 原則編寫，未完成完整符合性驗證。

- **問題：** 是否同意下面 A 到 F 的最後文字？可以全部同意，也可以指名排除某幾項。
- **為什麼要你決定：** A 到 E 放寬你以前決定過的專案規則（B 只放寬來源種類，其餘是加嚴）；放寬只能由你決定（`skills/dev-core/deltas.md` 的 no-regression 定義）。F 延後一個你接受過的已知缺陷。

| 項 | 白話 | 改掉的舊決定 |
| --- | --- | --- |
| A | 審查發現若只是「實際的 agent 或主機錯誤碰不到的文字邊角」，記為殘餘風險並 `Rejected`，不再加規則。安全審查或掃描的發現不適用。需求沒涵蓋的發現，只有 `gap`（有理由補成需求的缺口）才問你；其他不加、不問 | Issue #104 的 R-REV-4 順序（D-031、DL-049） |
| B | 新增停止點、檢查、腳本或紀錄欄位，即使是為了修審查發現，也要有需求來源；Core 的安全義務也算來源 | R-RIG-3 只認 `REQ-…`（DL-003） |
| C | 審查、掃描或探索的 read-back（讀回實際 model／effort）沒過時，主代理自動重派一次並告訴你，第二次沒過才問你。沒過的結果仍然不算數。會寫入的派工維持第一次就停 | I77-C3 (a)、Issue #95 規則（DL-043）、Issue #128（DL-052） |
| D | 你的決定原話只放在它改到的需求的 `sources`，沒改需求就放計畫；其他紀錄只寫卡號 | Issue #101 的 co-change rule 2（REQ-029） |
| E | 你主動說的決定（沒有人先問）也可以由 orchestrator 忠實轉述 | Issue #123 的轉述條件（D-038） |
| F | 順序是 #148、#146、FU-067。FU-067 完成前，主代理啟動的 session 仍沒有 model／effort 的 read-back 關卡 | FU-067 原本在下一個 `strict` Issue 開始時觸發 |

- **選項：**
  - **(a) A 到 F 全部同意**
    - 做什麼：套用下面的文字。
    - 結果：例行停止與提問變少；`skills/` 加 `agents/` 的 Markdown 變小。
    - 風險：寫變更的主代理自己判斷「文字邊角」，可能判錯；理由留在紀錄裡，安全發現與 Core blocker 不受影響。C 每次最多多花一次審查的費用。F 讓已知缺陷多留一個 Issue 的時間。
    - 成本：一個 PR。
  - **(b) 同意，但排除你指名的項目**
    - 做什麼：被排除的項目維持現行文字。
    - 結果：其他項目照做。
    - 風險：排除 D 時，規則文字可能不會變小，要另找刪減。
    - 成本：可能多一輪窄範圍確認。
  - **(c) 都不同意**
    - 做什麼：只做不需要你決定的部分（R-RIG-4 的停止規則、MR147-01、MR147-02）。
    - 結果：Issue #148 的驗收不成立，要改 Issue。
    - 風險：#146 之後規則可能再變重（推論）。
    - 成本：重訂範圍。
- **建議：** (a)。理由：A、C、D、E 減少停止、提問或紀錄，B 擋下沒有需求來源的新機制；兩輪獨立設計審查沒有找到「read-back 沒過卻算數」的路徑；安全審查、掃描、floor 與 reviewer 獨立性的標準不變。
- **不決定時：** 實作停住；沒有其他可先做的部分。
- **證據：**
  - 事實：在副本上套用後是 447,571 bytes，基準是 447,947（`find skills agents -name '*.md'` 的總和；還沒含 `source-map.md` 兩列）。`skills/dev-core/SKILL.md` 多 42 bytes（75,773 到 75,815）。
  - 事實：第一輪審查擋下兩處，已刪除：縮小 `gap` 的定義，以及延後單獨的 `NIT`。後者與 R-REV-9 衝突，而且 R-REV-3 本來就允許 `Deferred`。
  - 推論：C 在 headless（無人值守）執行也適用；另外，`light` 審查事後發現升級條件時，headless 不再直接結束，會先做升級重審。重審仍要 read-back 通過才算數。
  - 未驗證：新規則在真實主機上的行為。

### 最後文字

**A**（R-REV-4，`skills/dev-core/SKILL.md`）

> First: is it in the threat model of the target? For the gates, checks and texts of this pack, agent or host errors and program or config-parsing bugs are in; deliberate runtime tampering, and a wording edge that no realistic agent or host error reaches, are out: record them as `Rejected` (residual risk). The wording test never applies to a finding of a security review or scan. Second: does a requirement cover it? If not, ask the user only for a `gap` (`REQ-GAP`), and add nothing for any other item. Third: only then fix, inside the requirements, and prefer deletion over a new sentence. This order does not lower a Core blocker: fix it first, inside the authorized scope (R-REV-3).

同一條規則裡，修正順序與重審範圍的句子和 Core `review-and-security.md:49-51` 重複，改成一句指向 Core。

**B**（R-RIG-3；`agents/dev-implementer.md` 有同一句）

> Every added abstraction, configuration, fallback, validator, wrapper, persistent state, stop, check, script or record field, also one that fixes a finding, must trace to a requirement (`REQ-…` or a Core safety obligation, never the finding) and state the protection it alone provides. Anything else is a `SCOPE-CREEP` finding.

**C**（`skills/dev-core/references/readback-gate.md`）

> One redo without a question (Issue #148). When the read-back of a finished review, scan or explore does not pass, its agent has no Edit or Write tool, and the state read back after it (for a review or scan, the CB-4 check) shows no change, the main agent dispatches the same brief once more, at values that meet this rule, and tells the user the requested values and the case. That redo, and a redo that the user chooses, get no further redo without a question. When that redo does not pass, in every other case of a read-back that does not pass, and when a redo cannot change the cause (for example a second wrong call, a read that did not run, the kinds `not observable` and `no expected values`, `STOP CONFIG` or `STOP MODEL_NOT_RECOGNIZED`), the main agent stops and asks the user with the facts, or ends a headless run with them. A clean redo is no reason to reject a finding of the first report.

**D**（`skills/dev-plan/SKILL.md` 刪除 co-change rule 2；`requirements-wiki.md` 加）

> The quote of a user decision goes into the `sources` of each requirement that it changes, or into the plan when it changes none. Other records name the card or the requirement, unless a rule asks them for the quote.

**E**（R-AUTH-1；R-EVD-3 的 "the question" 改成 "the question, if any"）

> … the user's exact words, the question that they answer with its options (or that the user gave them without a question), and the date …

**F**（`.dev/followups.md`，FU-067 的觸發條件）

> after Issue #146 is merged, the next `strict` Issue starts

`deltas.md` 另加類型 `loosen`，讓放寬有自己的名稱；放寬 Core 仍一律是缺陷。
