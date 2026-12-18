# Issue #153 決策卡（第 5 輪之後）

這是中文卡片，借用簡明寫作原則（一句一個意思、主詞明確、術語一致），不宣稱符合 ASD-STE100。

兩張卡都依據 `.dev/issue-153/reviews/design-round-5.md`。I153-C7 可以由 orchestrator 轉述回答。I153-C8 的選項 (b) 和 (c) 會改變 reviewer 可以執行的程式碼範圍，所以選 (b) 或 (c) 時，要你本人在 Issue #153 session 回答。

### 決策卡 I153-C7：改用工具之後，第 5 輪仍有 MUST-FIX，要怎麼繼續（R-VER-2）

- **問題：** 要照第 5 輪的修法改出 plan rev. 7，再跑第 6 輪設計審查 (a)？還是把「專案規則」這一塊拆成獨立的 Issue 和 PR，這個 PR 只交付 Issue 的第 2、4 點 (b)？
- **為什麼要你決定：** R-VER-2（`skills/dev-core/SKILL.md:191`）規定：同一個機制連續兩輪修了又出新問題，而且有 `MUST-FIX` 時，要用決策卡停下來。第 3、4、5 輪都有 MUST-FIX。
- **背景（白話）：**
  - 第 5 輪有 3 項 MUST-FIX（合併重複之後）：
    - Y1：受審 repo 裡的檔名會被放進 shell 指令，放進去之前沒有先做文字檢查。
    - Y2：`--upstream` 沒有定義。push 之後，Git 的 upstream 就是 feature branch 本身，結果錯的 base 也會通過。
    - Y4：`git diff` 沒有加 `--ignore-submodules=none`，有變更的 submodule 可能被藏起來。
  - 這三項都出在「還要經過代理和 shell 的輸入」，不是工具逐層查詢的方法本身（推論，依 `design-round-5.md` 的分類）。
  - rev. 7 的修法以刪減為主：
    - `show` 改用數字編號選檔，檔名不再進指令；
    - 工具自己算 merge base，不再接受 base 參數；
    - 改讀整個 tree 物件，不再用 pathspec；
    - 改成只輸入一個完整的目標 branch ref。
- **選項：**
  - **(a) 改出 rev. 7，跑第 6 輪設計審查（建議）**
    - 做法：Y1 到 Y16、Y18、Y19 全部照 `design-round-5.md` 的處置修，再跑窄範圍的第 6 輪 deep 和 security 審查。
    - 結果：Issue 的第 1、2、4 點，以及第 3 點的 `in-scope` 那一句（包括專案規則的蒐集與核對），都在同一個 PR 交付；第 3 點其他部分依縮小範圍的決定延後。
    - 風險：第 6 輪可能還會找到新的邊界問題（依前幾輪的趨勢推論）；PR 也比較大。
    - 成本：再一輪設計審查；工具加測試的實作和審查。
  - **(b) 拆開：這個 PR 只交付第 2、4 點**
    - 做法：
      - 這個 PR 只做：brief 照範本帶齊所有欄位、Merge Review 列出先前的審查報告、報告加上「寫作抽查」欄位。
      - 專案規則的部分（`in-scope` 定義、工具、版本 4）移到新的 Issue。
    - 結果：低風險的部分可以先合併；專案規則的部分另外設計、另外審查。
    - 風險：下游「reviewer 沒讀專案規則」的問題（Issue Cause 1）要等新 Issue 完成才會解決。
    - 成本：要開一個新 Issue、改寫 REQ-033、記錄拆分，之後再走一次完整流程。
- **建議：** (a)。理由：你定的優先順序是審查品質第一。第 5 輪的問題都有明確的修法，而且大多是刪減。(b) 不會降低品質，但會讓 Cause 1 晚一點解決。
- **如果不決定：** rev. 7、第 6 輪審查、實作和 Issue 留言都停住。
- **證據：**
  - 事實：`design-round-5.md`（兩份報告的讀回都是 PASS，CB-4 前後一致）；R-VER-2：`skills/dev-core/SKILL.md:191`。
  - 推論：第 5 輪的問題集中在輸入；rev. 7 可以靠刪減修掉大部分問題。
  - 未驗證：rev. 7 能不能在第 6 輪就沒有 MUST-FIX。

### 決策卡 I153-C8：pack 是從受審 repo 本身載入時，工具要怎麼做（REQ-GAP，Y17）

- **問題：** 工具發現自己就在受審 repo 裡時，該停下來 (a)、跳過但記成 limit (b)，還是只在「工具檔案和 merge base 上的版本完全相同」時才執行 (c)？
- **為什麼要你決定：** 第 5 輪 deep 審查（DR5-11）把這列為 `REQ-GAP`：沒有任何需求說明這種載入方式下該怎麼做。只有你能新增需求（R-REV-3）。(b) 是放寬，(c) 會改變 reviewer 可以執行的程式碼範圍。
- **背景（白話）：**
  - 「從受審 repo 本身載入」的情況：
    - 本 repo 用目錄方式安裝 pack（plugin 根目錄就是 repo 根目錄）；
    - 或某個專案把 pack 當一般資料夾放在自己的 repo 裡。
  - 目前的 rev. 6 設計：工具在這種情況下印出 `STOP IN_REPO`，什麼都不做。這樣每一次審查都會多一個「來源沒驗證」的 finding，主代理也會請你切換 pack。
  - fix-delta 形式的 Merge Review 只能在這種載入方式下用（`skills/dev-gate/references/fix-delta-review.md:50-62`），所以兩者互斥。
  - 本 repo 的 base 上沒有任何指令檔，所以在本 repo，這個 finding 實際上沒有保護到任何規則。
- **選項：**
  - **(a) 停下來，記錄成本**
    - 做法：維持 `STOP IN_REPO`。REQ-033 寫明這種載入方式下審查會得到 finding，並寫明成本（本 repo 的目錄安裝、fix-delta）。
    - 結果：從不執行受審 repo 裡的程式碼。
    - 風險：在這種載入方式下，每次審查都要多處理一個 finding；把 pack 放在自己 repo 裡的專案，它的規則沒有被核對。
    - 成本：每次審查一個 finding，外加一次切換 pack 的提問。
  - **(b) 跳過，記成有 owner 的 limit（放寬）**
    - 做法：這種載入方式下不核對專案規則，報告寫成 limit，由主代理處置。
    - 結果：審查不會被擋。
    - 風險：在這種載入方式下，專案規則完全沒被套用，等於漏報。
    - 成本：低。
  - **(c) 只在完全相同時才執行（建議）**
    - 做法：工具先比對自己這個檔案的 Git blob ID，和 merge base 上同一路徑的 blob ID；相同才執行，不同就 `STOP IN_REPO`。
    - 結果：
      - 變更沒有改到工具時：工具照常執行，fix-delta 也能用。
      - 變更改了工具時（例如這個 PR）：停下來，失敗即停。
    - 風險：
      - 這個比對是在被檢查的程式碼裡面執行的。它擋得住「不小心改到工具」這種錯誤，擋不住刻意的竄改。依 pack 的威脅模型，蓄意竄改不在防範範圍內。
      - reviewer 會執行受審 repo 裡的檔案，前提是它和 merge base 的版本完全相同。這擴大了 C6 (b)「永遠不執行受審 repo 裡的同名檔」的範圍，所以要你本人決定。
    - 成本：工具多一段比對，加一個測試。
- **建議：** (c)。理由：(a) 在本 repo 的常見用法下，每次審查都會擋，卻沒有保護到任何規則；(b) 會漏報。(c) 在「工具沒被改」時照常核對，在「工具被改」時失敗即停，符合「品質第一、只防錯誤」的原則。
- **如果不決定：** rev. 7 先照 (a) 寫，因為 (a) 最保守；實作要等你決定後才定案。
- **證據：**
  - 事實：
    - DR5-11（第 5 輪 deep 審查報告，紀錄在 `design-round-5.md` 的 Y17）；
    - `skills/dev-gate/references/fix-delta-review.md:50-62`；
    - `skills/dev-core/references/readback-gate.md:30`（讀回腳本在這種情況下改執行 base 上的版本，用的是 pipeline，reviewer 不能這樣做）；
    - base 上沒有指令檔（第 4、5 輪 `git ls-tree` 與 `git grep` 的結果）。
  - 推論：(c) 的比對擋得住非故意的修改。
  - 未驗證：主機在目錄安裝下，subagent 看到的 pack 路徑是不是 worktree 裡的那一份。
