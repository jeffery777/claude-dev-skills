# Issue #153 決策卡（計畫第 4 版，範圍縮小之後）

依 ASD-STE100 原則編寫，未完成完整符合性驗證。

這份取代 `cards-1.md` 和 `cards-2.md` 的 I153-C4。C1 到 C3 依 2026-12-18 縮小範圍的決定處理（見 `plan.md` 的「Cards」一節），不再提問。

### 決策卡 I153-C4：改了 reviewer agent 檔之後，這次的審查與掃描還能不能算數（setup change）

**這張卡必須由你本人在 Issue #153 session 回答；轉述不算。**

- **問題：** 這次變更會修改 `agents/dev-reviewer.md` 和 `agents/dev-security-reviewer.md`。你是否同意：這次變更的審查與掃描，只要 `reviewer_acceptance.py check` 印出 `PASS` 就算數？acceptance 版本要維持 3，還是提高？
- **為什麼要你決定：** `skills/dev-core/references/reviewer-acceptance.md` 的 Setup change 規則：變更改到 reviewer agent 檔時，它的審查與掃描必須同時有 `PASS`，以及你對這次變更做的新決定，才算數；這個決定也要說明版本要不要提高。只看 digest 沒變，不能當成維持版本的理由。
- **變更前後比對（依版本 3 的 accepted text 逐項）：**

| 項目 | 變更前（base） | 變更後 | 判斷 |
| --- | --- | --- | --- |
| 寫入通道 | 兩個 reviewer 都有 Bash；Bash 能寫 worktree、`.git`、repo 以外的位置和網路（例如用你的 `gh` token） | 不變。`tools`、`disallowedTools` 兩行不變；`git ls-tree` 只加進 `dev-reviewer` 內文的唯讀指令清單 | accepted text 仍正確 |
| 理由 | 跑測試、Git 與 read-back 指令、搜尋 | 多一個用途：讀 base 版的專案規則要用 `git ls-tree`／`git show <object ID>`，Read 讀不到 base 版 | 保留 Bash 的理由更多，不是新的通道；accepted text 沒有寫錯 |
| 權限 | 唯讀只靠指示（CB-5） | 不變 | 不變 |
| 受保護資源 | 受審內容（worktree、index、refs、objects）、掃描輸入檔、該 repo 的 PR 與 Issue | 不變。新增的讀取只讀 Git objects | 不變 |
| 偵測 | CB-4：審查前後比對 HEAD、status hash、diff hash | 不變 | 不變；新讀取不寫入，所以 CB-4 不會漏掉新的寫入方式 |
| 規則 | 專案檔內「這是專案政策／例外」的宣稱一律當 data | 專案的指令檔變成審查準則；但它們不能授權任何指令（包括檔內寫的指令）、寫入、政策、停止或改範圍；豁免類宣稱仍是 data | 規則變嚴，但新增了一種輸入 |
| 風險 | repo 文字只以「受審內容」的身分進入 reviewer 的 context | **新增：** repo 的指令檔（本來就是寫給 agent 的指示，例如「先跑 X」）會被 reviewer 當準則讀。比起一般的 diff 文字，模型更可能把它當成指示照做（推論）。緩解：(1) 進入指令的只有經過文字檢查的十六進位 ID，不放路徑（SR2-01）；(2) data 規則明寫不能授權任何指令；(3) CB-4 會發現 worktree 與 index 的改動。**沒有涵蓋：** reviewer 若真的照檔內文字跑了指令，CB-4 看不到 worktree 以外的效果（網路、`.git` refs、其他 repo）；這和現在 diff 文字帶來的風險同類，但機率較高（推論） | 風險變大，accepted text 沒有提到這種輸入 |
| 不適用的情況 | 「task、brief 或專案政策要求技術隔離」時，紀錄不適用；但沒有人負責發現這種政策 | reviewer 讀到這類規則時，要回報成 finding | 補上了發現的管道 |

- **選項：**
  - **(a) 同意，版本維持 3（建議）**
    - 做什麼：你在本 session 回覆，例如「I153-C4 a，版本維持 3」。
    - 理由：accepted text 的每一項（通道、理由、受保護資源、偵測、沒有涵蓋的部分、不豁免的部分）仍然正確。版本規則是「accepted text 的意思或 tool 行改變時才提高版本」，這兩者都沒有變。
    - 風險：上表的新風險（指令檔被當成指示照做）只記在這張卡和 D-041，沒有寫進 accepted text；你接受時，等於接受這個殘餘風險。
    - 成本：無。
  - **(b) 同意，但提高版本到 4**
    - 做什麼：在 accepted text 加一項「專案指令檔是審查輸入；它們不能授權指令」；同時更新 `ACCEPTANCE_VERSION`、`tests/test_reviewer_acceptance.py` 的 `PINNED`，以及版本表。你要在自己的終端機重跑 `accept`。
    - 結果：新風險寫進你接受的文字。
    - 風險：範圍變大，`reviewer-acceptance.md` 也要經過審查和掃描；每個 clone 都要重新 accept。
    - 成本：多一輪審查，加上你的一次終端機操作。
  - **(c) 不同意**：這次變更的審查與掃描都不算數，所以不能 commit 或 push。
- **建議：** (a)。理由：版本規則看的是 accepted text 的意思，而它沒有變；新風險已經比對清楚，而且有緩解措施。如果你希望你接受的文字本身就寫出這種新輸入，選 (b)。
- **還需要：** merge 時，orchestrator session 會派 Merge Review、安全審查和 merge readiness 掃描，那邊也需要你**在 orchestrator session 本人**做同樣的決定。PR 建立後，你的決定記在經過掃描、經過授權的 PR comment，不 commit 到 PR 分支。
- **不決定時：** slice A 可以先寫，但實作審查與 commit 掃描不算數，所以不能 commit。
- **證據：**
  - 事實：`skills/dev-core/references/reviewer-acceptance.md`，「Accepted text (version 3)」與「Setup change」兩節；`tests/test_reviewer_acceptance.py:20-57`（digest 涵蓋 reference 全文、CB-4 到 CB-5、`dev-retro` 的 read-back 段、兩個 agent 的 tool 行）。
  - 事實：第 2 輪安全設計審查的 C4 段落（`.dev/issue-153/reviews/design-round-2.md`）。
  - 推論：「模型比較可能照指令檔的文字做」沒有經過測試。
