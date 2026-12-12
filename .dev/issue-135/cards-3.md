# Issue #135 決策卡片（第 3 組，PR #136 實作審查第 1 輪之後）

來源：PR #136 head `93b6e35444926125d89ce089a9baac1d770ed592` 的實作審查（deep 和 security）。兩份都算數：task notification 到了之後讀回，結果都是 `PASS`，opus／`xhigh`。審查紀錄不 commit 到 PR 分支（R-EXH-3）。結論是 BLOCKED。其餘 finding 不需要你決定，我會直接修：
- 等待規則可能形成沒有上限的喚醒迴圈（IR1-S-01）；
- R-AUTH-1 引用錯了（IR1-D-02）；
- 有規則句沒有測試（IR1-D-03）；
- 其他 SHOULD-FIX 和 NIT。

## 回答

使用者的原話：「I135-IR1-C1 b，C2 a，C3 a；I134-R4-C1 a
補充資訊︰claude code (桌面版) 2.1.341、Desktop 18.57950.2 · macOS 27.2.1 (arm64)」（2026-12-11，由編排 session 轉述）。選擇：I135-IR1-C1 (b) 刪除第 1 輪兩份報告，證據由 `design-round-1-triage.md` 保留；I135-IR1-C2 (a) 編排 session 把自己的觀察記在 merge gate 紀錄（不 commit），PR 繼續寫 `Closes #135`；I135-IR1-C3 (a) 主機版本由使用者提供（Claude Code 桌面版 2.1.341、Claude Desktop 18.57950.2、macOS 27.2.1 arm64），寫進 REQ-017 的 tested-host 紀錄並註明由使用者提供。這些卡片不放寬 floor 或 pack 的收緊，也不是 model、effort 或 rigor 的選擇，所以轉述的回答在此算數（判讀同 `cards-1.md` 的「回答」段）。

## I135-IR1-C1：第 1 輪那兩份設計審查報告要怎麼處理？

- **問題：**
  - `.dev/issue-135/reviews/design-round-1-security.md` 和 `design-round-1-deep.md` 這兩份檔案，是我從 session transcript 抽出審查者的交回文字存成的。R-DEL-2 規定從 transcript 只能讀 model 和 effort 兩個值；R-AUTH-7 規定不 commit 任何形式的 transcript。
  - 這兩份已經在 PR #136 的 commit 裡。
  - 當時決定保留並加註的是我，不是你。
- **選項：**
  - **(a) 接受例外：** 保留這兩份檔案，記下你的決定。
    - 依據：security 審查者已逐行看過，沒有 ID、路徑、metadata 或私人資料。
    - 風險：留下一個「規則禁止的方式取得的文字被 commit」的先例。
  - **(b) 刪除這兩份檔案：** 審查證據改由 `design-round-1-triage.md` 保留。
    - triage 已經列出每個 finding 的 ID、嚴重度和修法，第 2 輪確認也只用 ID 引用。
    - 我會在 plan 的 Deviations 段落記下刪除原因。
    - 會失去：審查者的完整推理文字。
    - 另外，PR #136 是 squash merge，main 不會有這兩份檔案；分支上舊的 commit 仍然留著，到分支刪除為止。
  - **(c) 換成摘要：** 用 context 重寫摘要。
    - 問題：我的 context 已經沒有原文，摘要只能從這兩份檔案改寫，來源一樣是 transcript，所以和 (b) 相比沒有好處。
- **建議：** (b)。
  - 這是刪減式的修法，符合規則。
  - 證據靠 triage 保留，損失小。
  - 不需要你核准一個例外。
- **如果不決定：** 我先修其他 finding，下一個 commit 先不動這兩份檔案；merge 前一定要有答案。

## I135-IR1-C2：T3（編排者在 turn-end note 看得到等待行）的證據怎麼記？

- **問題：**
  - 卡片 I135-C4 (b) 說：主機測試通過才寫 `Closes #135`。
  - 等待行移到第一行之後，「編排者在 turn-end note 看到等待行」的觀察只有轉述，沒有編排 session 自己的紀錄。依 R-EVD-3，轉述在我的紀錄裡最多只能算「未驗證」。
  - 審查者因此判定 `Closes #135` 沒有證據（IR1-D-01，MUST-FIX）。
- **選項：**
  - **(a) 由編排 session 自己記錄它的觀察：**
    - 記在它的 gate 紀錄或 Merge Review 紀錄裡，不 commit 到 PR 分支。
    - 內容：日期、看到的 head、看過幾則 turn-end note、每則是否以等待行開頭（只記是或否，不抄 note 文字）。
    - 我在 plan 和 REQ-017 把這項改標成「編排 session 轉述，原始紀錄在它的 gate 紀錄」。
    - 繼續寫 `Closes #135`。
  - **(b) 走失敗路徑：**
    - PR 改寫 `Refs #135`，Issue #135 保持開著。
    - 加一列 follow-up，之後再測。
- **建議：** (a)。
  - 編排 session 已經實際看過連續 5 則 note，每則都以等待行開頭。只差它自己留紀錄，成本很低。
  - 走 (b) 的話，Issue 會為了紀錄形式一直開著。
- **如果不決定：** 我照常修其他 finding；PR 內文的 `Closes` 和 `Refs` 等你決定後再改。

## I135-IR1-C3：主機版本由誰補？

- **問題：**
  - REQ-017 的 tested-host 紀錄沒有主機版本，所以「主機版本不同就重測」這個條件無法檢查（IR1-D-05，SHOULD-FIX）。
  - 依我們的約定，我不自己查主機版本。
- **選項：**
  - **(a) 你告訴我版本，我寫進紀錄：** 版本是 desktop app 執行 `/status` 時看到的。
    - 寫進 REQ-017 的紀錄，並指向 plan 裡的測試步驟。
  - **(b) 紀錄寫「版本未記錄」：** 第一次重測時再定基準。
    - 這等於放寬維護條件，在那之前重測條件不會觸發。
- **建議：** (a)。只要一行版本號。
- **如果不決定：** 其他修正照常進行；merge 前要有答案。
