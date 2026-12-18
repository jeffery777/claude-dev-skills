# Issue #153 決策卡 I153-C6（修訂版）

這是中文卡片，借用簡明寫作原則（一句一個意思、主詞明確、術語一致），不宣稱符合 ASD-STE100。

這份取代 `cards-6.md`。修訂依據是 orchestrator 與 Codex 的技術建議（2026-12-18），屬於建議，不是使用者的決定；其中的實測，本 session 已在 zsh 重跑確認（見「證據」）。本卡要使用者本人在 Issue #153 session 回答：選項 (b) 新增 reviewer 可以執行的指令，是一次新的 setup 變更，C4 的回答不算授權。

### 決策卡 I153-C6：「蒐集與核對規則」的程序連續兩輪出 MUST-FIX，要怎麼繼續（R-VER-2）

- **問題：** 要繼續用「兩個代理照著文字各自輸入 Git 指令」的方法並補上修正 (a)，還是改用一支獨立安裝、有測試的 pack 工具，來蒐集、核對和分段讀取規則 (b)？
- **為什麼要你決定：**
  - R-VER-2（`skills/dev-core/SKILL.md:191`）規定：同一個機制連續兩輪修了又出新問題，而且有 `MUST-FIX` 時，主代理要用決策卡停下來。第 3、4 輪都有 MUST-FIX（`.dev/issue-153/reviews/design-round-3.md`、`design-round-4.md`）。
  - (b) 讓 reviewer 多一支可以執行的工具，這是 reviewer 設定的變更。`skills/dev-core/references/reviewer-acceptance.md` 的 setup-change 規則要你本人在派審查的 session 裡決定。（註：提交前刪掉一個引用，2026-12-18。）
- **背景（白話）：**
  - 「主代理蒐集、reviewer 核對與判斷」的分工（C5 (b)）不變。要決定的是兩邊用什麼工具。
  - 第 4 輪的兩項 MUST-FIX：
    - X1：`git ls-tree` 的路徑相對於 shell 目前所在的資料夾解析；session 從子資料夾啟動時，主代理和 reviewer 會得到同一個錯誤結果，核對還「通過」。
    - X2：核對只拿 brief 欄位跟它自己比，沒有綁到審查目標的 base 和 diff。
  - 每一輪都找到新的 Git 或主機邊界情況：輸出上限、pathspec 特殊語法、目前所在資料夾、路徑前綴重疊、檔案大小。這是「兩個代理要用完全一樣的方式打指令」這種做法的弱點（推論）。
  - X2 的「綁到審查目標」、X5 到 X17 的修正，不論選哪個都分開修（`design-round-4.md` 表格）。
- **選項：**
  - **(a) 保留文字指令程序，補上修正**
    - 做法：每個 `ls-tree` 都加 `--full-tree` 和 `-c core.quotePath=false`；名稱只允許一段路徑；`.claude` 自成一層；改用 `git cat-file blob` 讀檔。
    - 結果：規則文字更長；每個新的邊界情況都要再加一句、再審一輪。
    - 風險：
      - 大檔（第 4 輪實測：35 KB 只顯示 2 KB）讀不完，只剩兩條路：允許 reviewer 用 Read 讀主機存下的輸出檔（新的讀取通道），或當成 limit、那份規則不套用。
      - 回歸測試只能測指令本身，測不到代理有沒有照著打（推論）。
    - 成本：小；但下一輪很可能又找到新的邊界情況（推論，依前兩輪的趨勢）。
    - 授權：不新增 reviewer 可執行的指令，可以由 orchestrator 轉述回答。
  - **(b) 改用獨立安裝、有測試的 pack 工具（建議）**
    - **信任來源：**
      - 工具和規則資料分開。工具一律來自已確認、獨立安裝、版本固定的 pack（目前是 plugin cache 裡的那一份）；受審 repo 的 base 只提供規則資料。
      - 永遠不執行受審 repo 裡的同名檔。
      - 只有 pack 審查它自己、而技能副本又在受審的樹內時，才從已確認可信的 pack base 載入（比照 `skills/dev-core/references/readback-gate.md:30` 的前提）。
      - 以後已載入的 pack 缺少這支工具時，不能默默改從 head 執行；結果是「核對沒有跑」，要停下來。
    - **reviewer 只能執行的子命令：** 只開放這支工具的 `check` 和 `show` 兩個子命令，用固定入口和固定參數形式。不開放一般的 Python，也不開放其他腳本。主代理用 `gather`。
    - **載入方式：** 用可信安裝的固定路徑直接執行，不用 `git cat-file … | python3 -`。原因：
      - 在 zsh 預設下，Git 失敗（exit 128）時 pipeline 仍然 exit 0，空的程式也算成功；
      - reviewer 不准用 pipeline；
      - `python3 -` 會占用 stdin。

      若確實要從 base 載入（只有上面的自我審查情況），要先驗證來源、路徑、普通 blob 和完整讀取都正確，才執行；缺失、空白或結果不如預期，一律不得 PASS。不能靠事後的 pipefail 判斷，因為那時部分內容已經執行。
    - **`gather`（主代理）：** 在 base 上逐層輸出 brief 的「Project rules」欄位；固定在 repo 頂層、用 `--full-tree`，只接受通過文字檢查的 ID 和一段式名稱。輸出要能驗證是完整的：附上筆數和結尾標記。
    - **`check`（reviewer）：** 不拿 brief 自證。工具自己用獨立取得的權威目標重新計算，並區分兩件事：
      - 規則所在的 base：整個變更綁定的 base；
      - 當輪的 diff：包含 staged、untracked，以及 rename 的兩端。

      然後逐層重查、逐項比對，輸出「符合」或「不符合清單」。
    - **`show`（reviewer）：** 每次都驗證是允許的「base、路徑、blob」組合，不接受任意 ID。行範圍解決不了 35 KB 的單一長行，所以輸出有大小上限、頁序和結尾標記；缺頁就算沒讀完，是 finding。
    - **測試：** 預期集合要手寫，或取自獨立的 Git 證據；不能只驗證 gather 和 check 彼此對得上。trial 的案例都寫成測試：C1 到 C9、G1 到 G4、H1 到 H5，以及 orchestrator 的 `src/api/new/x`。
    - **仍由 reviewer 判斷：** 哪些規則適用、引用有沒有漏列、變更有沒有違反。工具只負責來源和完整讀取。
    - **首次導入（這個 PR）：**
      - base `e1f1779` 沒有 `skills/dev-review/scripts/`，版本 3 也沒有這支工具。
      - 依 C4 的切換順序，這個 PR 仍用目前已載入的舊版流程，審新工具和它的測試。
      - 新工具的行為只在合成 fixture 上隔離測試。它不能替自己背書，也不能說成這個 PR 已經走了版本 4。
    - 結果：Git 邊界情況由一份程式處理，並被測試鎖住；大檔有安全的讀法；規則文字變短。
    - 風險：
      - 主代理和 reviewer 共用同一份程式，程式本身的錯會同時影響兩邊。這由手寫預期的測試來抓。文字程序也有同樣的「兩邊犯同一個錯」問題（X1 就是例子）。
      - reviewer 多一支可以執行的工具，是新的 setup 變更；限制是只開放兩個子命令和固定入口。這是用指令規定，不是技術上的強制（CB-5）。
    - 成本：一支工具加測試，大約數百行（推論）；PR 變大；第 5 輪設計審查和實作審查的範圍都變大。
    - 授權：要你本人在 Issue #153 session 回答。這會擴大 C4 所接受的變更範圍；之後升到版本 4 的 accepted text 會寫進這支工具。
- **建議：** (b)。理由：你定的優先順序是先求審查品質（少漏報），其次才是精簡與成本。(b) 把每一輪都冒出來的 Git 邊界情況，變成有測試的程式，大檔也有安全的讀法。(a) 的大檔問題只能二選一：開新的讀取通道，或接受漏讀。orchestrator 和 Codex 也支持 (b)（建議，不是決定）。
- **如果不決定：** 實作、第 5 輪設計審查和 Issue #153 留言都停住。
- **證據：**
  - 事實：
    - R-VER-2 原文：`skills/dev-core/SKILL.md:191`。
    - 兩輪的發現：`.dev/issue-153/reviews/design-round-3.md`、`design-round-4.md`。
    - 主機實測：`.dev/issue-153/trial-1.md` 的 F2、F3、G1 到 G4、H1 到 H5。
    - 大檔被截斷：第 4 輪 deep 審查的 DR4-04（35,599 bytes 的 blob 只顯示 2 KB 預覽）。
    - pipeline 失敗仍成功：本 session 在 zsh 跑 `git cat-file blob HEAD:no/such/path | python3 -I -B -`，`pipestatus` 是 `128 0`，整體 exit 0。
    - reviewer 不能用 pipeline：`agents/dev-reviewer.md:14-26`。
    - 從 base 載入的前提：`skills/dev-core/references/readback-gate.md:30`。
    - base 沒有 `skills/dev-review/scripts/`：`ls skills/dev-review/` 只列出 `SKILL.md` 和 `references`。
  - 推論：文字程序還會再出現新的邊界情況；工具大約數百行；工具的錯由手寫預期的測試來抓。
  - 未驗證：主機會不會從其他檔案（例如 rules 資料夾或 override 檔）載入規則（S-c）。
