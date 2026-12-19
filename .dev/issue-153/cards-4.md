# Issue #153 決策卡（設計審查第 3 輪之後）

依 ASD-STE100 原則編寫，未完成完整符合性驗證。

這份取代 `cards-3.md`。I153-C5 可以由 orchestrator 轉述回答；I153-C4 必須是使用者本人在 Issue #153 session 打的訊息。

### 決策卡 I153-C5：設計連續三輪出問題，要怎麼繼續（R-VER-2 重新評估）

- **問題：** 讓 reviewer 讀專案規則的「讀取程序」，連續三輪設計審查都有新的 MUST-FIX。要照原方法修，還是換方法？
- **為什麼要你決定：** R-VER-2 規定：連續兩輪都還有新的 blocker，或同一個機制連續兩輪修了又出新問題時，主代理要重新評估方法；如果有 `MUST-FIX`，就停下來交給你決定。第 3 輪有 3 項 MUST-FIX（`.dev/issue-153/reviews/design-round-3.md`）。
- **背景（白話）：**
  - 第 1 輪：reviewer 可能讀到 repo 以外的檔案，也可能用被修改過的規則替自己豁免。
  - 第 2 輪：repo 裡的檔名可能被放進 shell 指令。
  - 第 3 輪：
    - 列出全部檔案時，主機會把輸出截斷（495 行只顯示前 2 KB），reviewer 不會發現自己漏掉了規則。
    - 「其他資料夾的規則永遠不適用」寫得太嚴，會漏掉指令檔要求的文件。
    - 我自己加的字，讓 DoD 或專案規則也能當新增機制的來源，等於偷偷放寬了 DL-003。這是我的錯；修法是把那些字刪掉。
  - 三輪的問題有一個共同點：計畫寫得越細，主機與工具實際的行為就越容易和計畫寫的不一樣。
- **選項：**
  - **(a) 照現有方法修，但先實測（建議）**
    - 做什麼：
      - 第 5 版把第 3 輪 17 項發現全部修掉，大多數是刪減，例如刪掉 Addition 7、刪掉放寬 DL-003 的字、刪掉沒有需求依據的 "earlier ID"。
      - 下一輪審查之前，我先在 base 上用唯讀方式實際跑一遍讀取程序，確認主機上的行為（這是「換方法」的部分）。
      - 然後做第 4 輪窄範圍審查。
    - 結果：Issue 第 1 點（reviewer 自己找出並讀取專案規則）照原計畫完成。
    - 風險：第 4 輪仍可能找到新問題。
    - 成本：一次實測，加上一輪兩個審查。
  - **(b) 改由主代理找規則，reviewer 只讀**
    - 做什麼：由主代理在 `dev-review` 第 2 步找出適用的規則檔，把它們在 base 的 object ID 寫進 brief。reviewer 只用這些 ID 讀檔；如果它看到規則提到某份文件，但 brief 沒有列出來，就回報。
    - 結果：reviewer 端的程序變得很短，截斷、資料夾、衝突這些問題大多由主代理判斷。
    - 風險：找規則這一步不再獨立；寫變更的主代理可能漏列規則，而 reviewer 只能發現自己看得到的漏洞。
    - 成本：計畫要大改，另做一輪設計審查。
  - **(c) 再縮小：這個 PR 不讓 reviewer 讀專案規則**
    - 做什麼：這個 PR 只做 Issue 第 2、4 點（brief 欄位、Merge Review 帶前幾輪報告、spot-check 欄位），加上「repo 文字不能授權指令」那句；reviewer 讀專案規則改到另一個 Issue。
    - 結果：風險最低，C4 可能不需要問。
    - 風險：下游漏掉審查的主要原因（Cause 1）要晚一點才修。
    - 成本：要再開一個 Issue。
- **建議：** (a)。理由：每一項發現都有明確的修法，而且大多是刪減。實測直接針對三輪反覆出現的那類問題（工具在主機上的實際行為）。讀取程序也維持由獨立的 reviewer 執行。
- **不決定時：** 不改計畫、不實作。Issue #153 的範圍說明留言也先不貼，因為內容要看這張卡的答案。
- **證據：** `.dev/issue-153/reviews/design-round-1.md`、`design-round-2.md`、`design-round-3.md`；R-VER-2（`skills/dev-core/SKILL.md:191`）。

### 決策卡 I153-C4（第 3 版）：改了 reviewer agent 檔之後，這次的審查與掃描能不能算數（setup change）

**這張卡必須由你本人在 Issue #153 session 回答；轉述不算。** 如果 C5 選 (c)，這張卡要重寫。

- **問題：** 這次變更會修改兩個 reviewer agent 檔的內文，讓 reviewer 開始讀 repo 裡的專案指令檔。你是否同意，只要 `reviewer_acceptance.py check` 印出 `PASS`，這次變更的審查與掃描就算數？acceptance 版本要維持 3，還是提高到 4？
- **名詞：**
  - accepted text：你在終端機用 `accept` 接受過的那段文字，記錄寫入通道、理由、受保護資源和偵測方式。
  - digest：測試裡用來確認那段文字和 agent 的 tool 行有沒有被改動的雜湊值。
- **為什麼要你決定：**
  - `skills/dev-core/references/reviewer-acceptance.md` 的 Setup change 規則：變更改到 reviewer agent 檔時，它的審查與掃描必須有 `PASS`，再加上你對這次變更做的新決定，才算數。這個決定也要說明版本要不要提高。
  - Core `review-and-security.md:31` 寫：「環境或規則改變時，須重新取得使用者接受」。
- **變更前後比對（依版本 3 的 accepted text 逐項）：**

| 項目 | 變更前（base） | 變更後 | 判斷 |
| --- | --- | --- | --- |
| 寫入通道 | Bash（能寫 worktree、`.git`、repo 以外、網路，例如用你的 `gh` token）；另有主機在 agent 檔之外給的工具 | 不變。tool 行不變；`git ls-tree` 只加進 `dev-reviewer` 內文的唯讀指令清單 | 正確 |
| 理由 | 跑測試、Git 與 read-back 指令、搜尋 | 多一個用途：讀 base 版的專案規則（Read 讀不到 base 版） | 正確；不是新的通道 |
| 權限 | 唯讀只靠指示（CB-5） | 不變 | 正確 |
| 受保護資源 | 受審內容、掃描輸入、該 repo 的 PR 與 Issue | 不變 | 正確 |
| 偵測 | CB-4（前後比對 HEAD、status hash、diff hash，加上 `dev-retro` read-back 的 exit 檢查） | 不變 | 新增的「讀取」不會寫入；但新的風險是指令檔誘導 reviewer「執行指令」，而指令造成的寫入，CB-4 只看得到 worktree 和 index 裡的部分 |
| 規則 | 專案檔裡「這是政策／例外」的宣稱當 data | 專案指令檔變成審查準則；它們不能授權任何指令（包括檔內點名的指令）、寫入、政策、停止或改範圍 | 規則變嚴，但多了一種輸入 |
| 風險 | repo 文字本來就會以審查脈絡進入 reviewer（需求檔、計畫、diff）；主機也可能把指令檔載入 subagent（使用者層級的檔案已在本 session 觀察到，專案檔未驗證） | **新增：** 專案指令檔本來就是寫給 agent 的指示（例如「先跑 X」），現在 reviewer 會把它當準則讀，比一般 diff 文字更可能被照著做（推論，未測試）。CB-4 **看不到**的範圍（版本 3 的完整清單）：worktree 與 index 以外的一切，包括 `.git` 的 refs、objects、config 與 hooks（hooks 會在之後主代理跑 Git 時執行）、untracked 與 ignored 檔、其他 worktree、載入 plugin 的 checkout（之後的變更由它的規則判斷）、repo 以外的效果（主機權限設定、家目錄的 acceptance 紀錄）、網路與平台寫入（用你的 token）、在事後檢查前被還原的改動 | 風險變大；accepted text 沒有提到這種輸入 |
| 紀錄不適用的情況 | task、brief 或專案政策指定了其他受保護資源，或要求技術隔離時，紀錄不適用；沒有規則說由誰、用什麼方式發現 | 不變（第 4 版的 Addition 7 已刪除） | 不變 |

- **選項：**
  - **(a) 同意，版本維持 3**
    - 做什麼：你在本 session 回覆，例如「I153-C4 a，版本維持 3」。
    - 依據：pack 的版本規則是「pinned text 或 tool 行的意思改變時才提高版本」，這次兩者都沒有改。但這是一種解讀，不是已確定的事實；而且沒有前例：上一次修改 reviewer 內文（`9d17e9c`，#108）也把版本從 2 提高到 3，雖然是別的原因。
    - 後果：**其他 clone 現有的版本 3 紀錄**（你的其他專案，以及公開 pack 的其他使用者；這些紀錄是否存在，未驗證）在更新 pack 之後會繼續印 `PASS`。它們的 reviewer 會開始讀 repo 指令檔，但那些使用者沒有重新接受。上表的新風險只記在這張卡和 D-041。
    - 成本：不需要額外工作，但上面這個後果就是代價。
  - **(b) 同意，提高到版本 4（建議）**
    - 做什麼：accepted text 加一項：「專案指令檔是審查輸入；它們不能授權任何指令」。同時更新 `ACCEPTANCE_VERSION`、`tests/test_reviewer_acceptance.py` 的 `PINNED` 和版本表。你要在終端機對這個 clone 重跑一次 `accept`；其他 clone 更新 pack 之後，`check` 會停下來，要它們的使用者重新接受。
    - 結果：符合 Core `:31`；每個使用者都會看到新的輸入並自己決定。
    - 風險：範圍變大，`reviewer-acceptance.md` 也要經過審查與掃描；在你重跑 `accept` 之前，這個 clone 的審查不算數。
    - 成本：多一段審查範圍，加上你的一次終端機操作。
  - **(c) 不同意**：這次變更的審查與掃描不算數，不能 commit 或 push。
- **建議：** (b)。理由：
  - 新的輸入（寫給 agent 的指示檔）落在唯一的防護上，也就是 reviewer 內文的指示（CB-5）。
  - Core `:31` 要求規則改變時重新取得接受。
  - 兩位第 3 輪 reviewer 都認為 (b) 對所有使用者最一致。
  - 如果你只在意自己的 clone，也接受上表的風險，可以選 (a)。
- **還需要：**
  - merge 時，orchestrator session 會派 Merge Review、安全審查和 merge readiness 掃描，那邊也需要你在 **orchestrator session** 本人做同樣的決定。
  - PR 建立後，決定記在經過掃描、經過授權的 PR comment，不 commit 到 PR 分支。
- **不決定時：** 可以先寫實作，但實作審查與 commit 掃描不算數，不能 commit。
- **證據：**
  - 事實：
    - `reviewer-acceptance.md`：「Accepted text (version 3)」、「Setup change」，以及 version rule（pinned text 或 tool 行）。
    - `tests/test_reviewer_acceptance.py:20-57`：digest 涵蓋 reference 全文、CB-4 到 CB-5、`dev-retro` read-back 段，以及兩個 agent 的 tool 行。
    - Core `review-and-security.md:29`、`:31`。
    - `git log` 顯示 `9d17e9c` 把版本 2 改成 3。
  - 推論：指令檔比較容易被模型照著做。
