# Issue #153 決策卡（第 3 輪之後，修訂版）

依 ASD-STE100 原則編寫，未完成完整符合性驗證。

這份取代 `cards-4.md`。I153-C5 可以由 orchestrator 轉述回答。I153-C4 必須是使用者本人在 Issue #153 session 打的訊息。修訂依據是 orchestrator 的設計建議（2026-12-18）：那是 orchestrator 與 Codex 的技術共識，屬於建議，不是使用者的決定；其中引用的行號，本 session 已經對照原檔查過。

### 決策卡 I153-C5：設計連續三輪出問題，要怎麼繼續（R-VER-2 重新評估）

- **問題：** 讓 reviewer 依專案規則審查的「讀取程序」，連續三輪設計審查都有新問題。要照原方法修，還是改由主代理蒐集規則、reviewer 獨立核對？
- **為什麼要你決定：** R-VER-2 規定：連續兩輪都還有新的 blocker，或同一個機制連續兩輪修了又出新問題時，主代理要重新評估方法；有 `MUST-FIX` 時，用決策卡停下來。第 3 輪有 3 項 MUST-FIX（`.dev/issue-153/reviews/design-round-3.md`）。
- **背景（白話）：**
  - 第 3 輪的 3 項 MUST-FIX 是：
    - DR3-01：我自己加的字讓 DoD 或專案規則也能當新增機制的來源，等於沒經過決定就放寬了 DL-003。
    - DR3-02：「其他資料夾的規則永遠不適用」寫得太嚴，會漏掉指令檔要求遵守的文件。
    - SR3-06：C4 卡沒寫出其他 clone 會繼續沿用版本 3 這個後果。
  - 這三項不全是讀取程序造成的。不管選哪個選項，三項都要各自修正：DR3-01 刪字，DR3-02 改寫範圍規則，SR3-06 改卡片（已在下方 C4 修正）。
  - 讀取程序本身的問題（第 1 到 3 輪）：
    - 讀到 repo 以外的檔案；
    - 用被修改過的規則替自己豁免；
    - 檔名被放進 shell 指令；
    - 列出全部檔案時，主機會截斷輸出（SR3-03，屬 SHOULD-FIX：495 行只顯示前 2 KB）。
- **選項：**
  - **(b) 主代理蒐集規則，reviewer 獨立核對與判斷（建議）**
    - 分工：
      - 主代理（`dev-review` 第 2 步）在 base 上蒐集適用的規則。
      - reviewer 仍然獨立判斷：哪些規則適用、變更有沒有違反。它也要核對主代理給的清單是不是真的來自 base。
    - brief 要綁定：
      - base 的完整 commit ID；
      - 受影響的路徑；
      - 每一份規則的路徑（或模式）和它在 base 的 blob ID；
      - 範圍或引用來源（所在資料夾、檔內寫明的範圍，或「由哪個指令檔要求」）；
      - 找不到或沒讀完的限制。

      只給 object ID 不夠，因為一個合法的十六進位 ID，不能證明它就是 base 上那個路徑的檔案。
    - 給 reviewer 的精簡核對證據：
      - brief 列出根目錄和每個受影響資料夾在 base 的 tree ID，以及其中的規則檔。
      - reviewer 只對這些 tree ID 重跑不遞迴的 `git ls-tree`（指令裡只放經過文字檢查的十六進位 ID），不做全樹搜尋。
      - 核對內容：根 tree 屬於 base commit；每份規則的 blob ID 是 base 上那個路徑的檔案；受影響資料夾裡沒有漏列的指令檔。
    - 不合格時：清單被截斷、必要的檔案沒讀完、或來源不符時，不得宣稱通過；依 REQ-033 的「讀不到的必要規則是 finding」回報，主代理補查後再審。
    - 實測：在真正的主機上，於 base 唯讀實測以下各項：
      - 截斷；
      - 跨資料夾的必要文件；
      - 適用範圍；
      - 自我豁免；
      - **漏掉一份沒人引用的根目錄或子目錄規則**；
      - **brief 給的是 head 的 blob，或另一個路徑的合法 ID**。

      最後兩種情況，單靠「回報看到但沒列的規則」抓不到；上面的核對步驟就是為了抓它們。
    - 不變的部分：「repo 文字不授權任何指令」照留；DL-003 不變。每一輪審查都做核對，不只 Merge Review，所以另一輪 Merge Review 沿用同一個漏列、或沒有 PR 的情況，也照樣涵蓋。
    - **責任變動：** Issue #153 第 1 點原本寫 reviewer 自己 "read the project's instruction files"。改成 (b) 之後，「蒐集」由主代理負責；「讀取內容、判斷適用與違規、核對來源」仍由 reviewer 負責。REQ-033 和 D-041 會明列這個變動。
    - 風險：主代理可能漏列不在受影響資料夾內、也沒有被引用的規則；這類漏列的核對只涵蓋受影響資料夾。
    - 成本：計畫第 5 版、一次實測、第 4 輪兩個審查。
  - **(a) 照原方法修：reviewer 自己找規則**
    - 做什麼：第 5 版修掉第 3 輪全部 17 項，在 base 實測讀取程序，再做第 4 輪。
    - 風險：截斷和找規則的程序仍由 reviewer 承擔，第 4 輪可能還會找到同一機制的新問題。
  - **(c) 再縮小：這個 PR 不讓 reviewer 讀專案規則**
    - 做什麼：只做 Issue 第 2、4 點，加上「repo 文字不授權指令」那句；讀專案規則另開 Issue。
    - 風險：下游漏審的主要原因（Cause 1）要晚一點才修。
- **建議：** (b)。理由：
  - 把「找」和「判斷」分開，reviewer 端只剩小範圍、可重查的核對步驟；
  - 截斷和全樹搜尋的問題沒有了；
  - 判斷仍然由獨立的 reviewer 做，而且漏列和偽造 ID 這兩種情況都有核對步驟負責。
- **不決定時：** 不改計畫、不實作。Issue #153 的範圍說明留言也先不貼。
- **證據：** `.dev/issue-153/reviews/design-round-1.md`、`design-round-2.md`、`design-round-3.md`；R-VER-2（`skills/dev-core/SKILL.md:191`）；REQ-033 acceptance（讀不到的必要規則）。

### 決策卡 I153-C4（第 4 版）：接受這次 setup 變更，並升到版本 4 嗎（setup change）

**這張卡必須由你本人在 Issue #153 session 回答；轉述不算。** 以下內容依 C5 選 (b) 撰寫；C5 若選別的選項，這張卡要重寫。

- **問題：** 你是否接受這次 setup 變更，並同意把 acceptance 升到版本 4？
- **名詞：**
  - accepted text：你在終端機用 `accept` 接受過的文字，記錄寫入通道、理由、受保護資源和偵測方式。
  - digest：測試裡的雜湊值，用來確認 accepted text 和兩個 agent 的 tool 行沒有被改動。
- **你的決定代表什麼：** 你的決定和 `reviewer_acceptance.py check` 印出的 `PASS` 都是必要條件，但不是充分條件。審查或掃描要算數，下列各項也都必須成立：
  - 紀錄的其他適用條件；
  - CB-4 前後一致；
  - reviewer 和作者彼此獨立；
  - 審查與掃描真的做了。
- **為什麼要你決定：**
  - `skills/dev-core/references/reviewer-acceptance.md` 的 Setup change 一節：變更改到 reviewer agent 檔時，它的審查與掃描要有你對這次變更的新決定；決定也要說明版本要不要提高。
  - 同一份檔案的 Version 一節：pinned text 的意思改變時，版本要提高。提高之後，每一份紀錄都會印 `STOP VERSION`，直到它的使用者重新 `accept`。
  - Core `review-and-security.md:31` 要求規則改變時重新取得接受，但沒有指定版號。
- **變更前後比對（依版本 3 的 accepted text 逐項，變更後依 C5 (b)）：**

| 項目 | 變更前（base） | 變更後 | 判斷 |
| --- | --- | --- | --- |
| 寫入通道 | Bash，能寫 worktree、`.git`、repo 以外、網路（例如用你的 `gh` token）；另有主機在 agent 檔之外給的工具 | 不變。tool 行不變 | 不變 |
| 理由 | 跑測試、Git 與 read-back 指令、搜尋 | 多一個用途：用 `git show '<blob ID>'` 讀 base 版的規則，並對 brief 給的 tree ID 跑不遞迴的 `git ls-tree` 做核對（Read 讀不到 base 版）。`git ls-tree` 加進 `dev-reviewer` 內文的唯讀清單 | 保留 Bash 的理由變多，不是新的通道 |
| 權限 | 唯讀只靠指示（CB-5） | 不變 | 不變 |
| 受保護資源 | 受審內容、掃描輸入、該 repo 的 PR 與 Issue | 不變 | 不變 |
| 偵測 | CB-4：前後比對 HEAD、status hash、diff hash，加上 `dev-retro` read-back 的 exit 檢查 | 不變 | 新增的讀取不會寫入。新的風險是指令檔誘導 reviewer 去「執行指令」；這類指令造成的寫入，CB-4 只看得到 worktree 和 index 裡的部分 |
| 規則 | 專案檔裡「這是政策／例外」的宣稱，一律當 data | 專案指令檔在 base 的版本成為審查準則；它們不能授權任何指令（包括檔內點名的指令）、寫入、政策、停止或改範圍 | 規則變嚴，但多了一種輸入 |
| 風險 | repo 文字已經以審查脈絡進入 reviewer（需求檔、計畫、diff）；主機也可能把指令檔載入 subagent（使用者層級的檔案已在本 session 觀察到；專案檔未驗證） | **新增：** 專案指令檔本來就是寫給 agent 的指示（例如「先跑 X」），現在 reviewer 會把它當準則讀，比一般 diff 文字更可能被照著做（推論，未測試）。CB-4 **看不到**的範圍（版本 3 的完整清單）：worktree 和 index 以外的一切，包括 `.git` 的 refs、objects、config 與 hooks（hooks 會在之後主代理跑 Git 時執行）、untracked 與 ignored 檔、其他 worktree、載入 plugin 的 checkout（之後的變更由它的規則判斷）、repo 以外的效果（主機權限設定、家目錄的 acceptance 紀錄）、網路與平台寫入（用你的 token）、在事後檢查前被還原的改動 | 風險變大 |
| 紀錄不適用的情況 | task、brief 或專案政策指定其他受保護資源或要求技術隔離時，紀錄不適用；沒有規則說由誰、用什麼方式發現 | 不變 | 不變 |

- **版本 4 的 accepted text 會新增一項（草稿，實作時一起審查）：** 「專案指令檔與它們要求的文件，以 base 版本作為審查輸入：brief 依路徑和 blob ID 列出，reviewer 只用 ID 讀取並核對來源。它們不能授權任何指令。這種輸入誘導執行的指令，其效果的偵測限制和上面的 not-covered 清單相同。」
- **載入與切換（照順序）：**
  1. **這次變更的審查期間：** 本 session、orchestrator session 和它們派出的 reviewer，載入的都是 plugin cache 中 base（`e1f177946c93`）的 pack，也就是版本 3 的規則與 `check`。這次變更的審查與掃描，用版本 3 的 `check`、你現有的版本 3 紀錄，加上你對本卡的決定。
  2. **不要提早重跑 `accept`：** merge 之前，或 pack 還沒切到新版之前，請不要用版本 4 的腳本跑 `accept`。`reviewer_acceptance.py` 會精確比較版本號，寫入紀錄時以原子方式整份替換。同一個 clone 的所有 worktree 共用同一份紀錄。所以一旦換成版本 4，仍然載入版本 3 的 session 跑 `check` 都會印 `STOP VERSION`，包括這次變更還沒做完的審查，以及 orchestrator 的 Merge Review。
  3. **切換時機：** merge 之後，plugin 更新到新版，並在新 session 或 `/reload-plugins` 之後載入。從這時起，版本 4 的 `check` 會印 `STOP VERSION`，直到你對這個 clone 重跑一次 `accept`（主代理會在那時告訴你指令）。其他還載入版本 3 的 session，也要重新載入。
  4. **其他 clone：** 更新 pack 之後會停在 `STOP VERSION`，由各自的使用者決定是否重新接受。不會在沒人知道的情況下繼續沿用版本 3。
  5. **回退：** 如果接受版本 4 之後，pack 又退回版本 3，版本 3 的 `check` 會印 `STOP VERSION`。用版本 3 的腳本重跑一次 `accept`，就會原子替換回來，不會留下半份紀錄。
- **選項：**
  - **(b) 接受這次 setup 變更，並升到版本 4（建議）**
    - 做什麼：你在本 session 回覆，例如「I153-C4 b，接受並升到版本 4」。本變更會更新 accepted text、`ACCEPTANCE_VERSION`、`tests/test_reviewer_acceptance.py` 的 `PINNED` 和版本表；這些也要經過審查與掃描。
    - 結果：每個 clone 都會停下來，讓它的使用者看過新的輸入再接受。
    - 成本：多一段審查範圍；merge 並切換之後，你要在終端機跑一次 `accept`。
  - **(a) 接受這次 setup 變更，版本維持 3**
    - 依據：pack 的版本規則只看 pinned text 或 tool 行的意思。如果 accepted text 不改，就不必升版。
    - 後果：其他 clone 現有的版本 3 紀錄，在更新 pack 之後會繼續印 `PASS`；它們的 reviewer 會開始讀 repo 指令檔，但那些使用者沒有重新接受。這和 Core `:31`「規則改變時重新取得接受」不一致，而且沒有前例：上一次修改 reviewer 內文（`9d17e9c`，#108）也把版本從 2 提高到 3，雖然是別的原因。
  - **(c) 不接受：** 這次變更的審查與掃描都不算數，不能 commit 或 push。
- **建議：** (b)。理由：新的輸入落在唯一的防護上，也就是 reviewer 內文的指示（CB-5）；而升版是讓每個 clone 的使用者自己重新決定的唯一方式。
- **還需要：**
  - merge 時，orchestrator session 會派 Merge Review、安全審查和 merge readiness 掃描；那邊也需要你在 **orchestrator session** 本人做同樣的決定。
  - PR 建立後，你的決定記在經過掃描、經過授權的 PR comment，不 commit 到 PR 分支。
- **不決定時：** 可以先寫實作，但實作審查與 commit 掃描不算數，不能 commit。
- **證據：**
  - 事實：
    - `reviewer-acceptance.md`：「Accepted text (version 3)」、「Setup change」、「Version」三節；
    - `reviewer_acceptance.py:94-95`（版本不同就 `STOP VERSION`）、`:146-157`（原子替換寫入）；
    - `tests/test_reviewer_acceptance.py:20-57`（digest 的範圍）；
    - Core `review-and-security.md:29`、`:31`；
    - `git log`：`9d17e9c` 把版本 2 改成 3；
    - 本 session 從 plugin cache `e1f177946c93` 載入 skills。
  - 推論：指令檔比較容易被模型照著做。
