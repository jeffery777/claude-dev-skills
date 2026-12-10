# Issue #132 決策卡片

2026-12-09 依本 session 的 transcript 重建（合併端 finding MR133-01）。卡片原本在 2026-12-08 以本 session 的提問卡或回覆文字提出；下面的問題文字是當時提問的摘要，回答是使用者在本 session 自己的訊息，逐字照錄。卡片在 session 裡沒有編號；下表的 I132-Cn 是記錄用的編號（I132-C1 在 Issue #132 顯示為 I-C1）。

## 開始測試（REQ-017）

- **Headless**：在 scratchpad 下每次一個空目錄、不加權限略過旗標、提示只要求回 OK，跑 11 次 `claude -p`（opus 五個等級各一次；sonnet/medium 父 session 各派一個 subagent，共 6 次）。回答：「同意，跑 11 次」。
- **桌面**：選項是「我開子 session 跑」、「你自己操作」、「這次不測桌面」。回答：「我開子 session 跑」。app 拒絕從本 session 當時那一輪（由另一個 session 啟動）在別的資料夾開 session；之後使用者自己的訊息：「開子 session 測桌面」。
- **headless 重跑**：使用者的訊息：「我剛更新了終端機的claude code，目前版本是2.1.339。想說反正都要重測了，如果有新版的乾脆更新，一次測完」。本 session 把這句當成重跑 11 次的確認（推論）。
- **桌面版本**：使用者的訊息：「桌面版本是 18.35363.2 (46c892)」（關於畫面，app 版本）；查到 `/status` 之後：「看到了，2.1.335」；問桌面有沒有新版：「桌面目前已是最新」。

## I132-C1：tested-host record 怎麼改？

- (a) 新增一筆重測紀錄：舊文字一字不改，後面加 2026-12-08 重測項目，之後觸發條件以這筆版本為準；FU-046 加註。（建議）
- (b) 直接改舊紀錄的版本號。
- (c) REQ-009 先不改，只記在 Issue 和 PR。

回答：「REQ-009照你建議」→ (a)。

## I132-C2：桌面版本來源（設計審查 DR132-02、SR132-02）

- (a) 明定用 `/status`：maintainer 從 Code 分頁 `/status` 的 Claude Code 列讀，只抄版本號，其他列不進任何紀錄，agent 不讀；只有內建 Claude Code 版本變了才觸發重測。（建議）
- (b) 不明定，只記這次怎麼讀。

回答：「明定用 /status (Recommended)」→ (a)。

## I132-C3：這次讀取的依據（設計審查 SR132-03）

- (a) 記為 maintainer 例外：這些讀取是在使用者指示與確認下、依 REQ-009 的 maintainer 重測例外做的，不是 R-DEL-2 在一般工作允許的讀法；寫明誰做了什麼。（建議）
- (b) 記為缺口，另開 FU。

回答：「記為 maintainer 例外 (Recommended)」→ (a)。

## I132-C4：FU-047、FU-060（實作審查第 2 輪 IR2-132-01）

- (a) 這個 PR 補註，不改設定檔、不關閉。（建議）
- (b) 不在這個 PR 處理。

回答：「這個 PR 補註 (Recommended)」→ (a)。

## 第 3 輪的需求缺口（IR3-132-01 FU-045／FU-056、IR3-132-02 CHANGELOG）

- (a) 這個 PR 不再加，PR 說明記下。（建議）
- (b) 加進這個 PR，再審一輪。

回答：「這個 PR 不再加 (Recommended)」→ (a)。

## 合併端（2026-12-09，orchestrator session 轉述）

使用者在 orchestrator session 的回答：「先補再 merge」。內容：MR133-01（補 `.dev/issue-132/` 紀錄）、MR133-02／MRS133-01（先把 `origin/main` merge 進分支，再加 CHANGELOG `[Unreleased]` 條目和 FU-045、FU-056 註記）。這是轉述的決定，不是在本 session 確認的。

第二次 Merge Review（2026-12-10，orchestrator session 轉述）：使用者對 finding MR133B-01 的回答：「選 (a)」。內容：把 PR head 的審查與掃描紀錄從分支移到 PR #133 的留言；同一個 commit 修 MR133B-02（plan 的搜尋清單改成 dev-plan 第 6 步的格式）和 MRS133B-01（REQ-009 和 CHANGELOG 改成與本檔一致：2.1.339 那一輪的確認是推論；PR 說明在 commit 之後更新）。同樣是轉述的決定。
