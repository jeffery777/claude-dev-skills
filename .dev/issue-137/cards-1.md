# Issue #137 決策卡片（第 1 組，設計審查第 2 輪之後修訂）

來源：`plan.md` revision 3。

設計審查結果（兩輪四份都讀回 opus／`xhigh` PASS，所以都算數）：
- 第 1 輪：deep BLOCKED，security PASS。
- 第 2 輪：deep BLOCKED，有 1 個 MUST-FIX（DR2-D-01）；security PASS。

連續兩輪都有新的 MUST-FIX，所以依 R-VER-2 重新評估：
- 需求和驗收不變。
- 方法上拿掉三個自己加出來的部分：merge commit 的解析、新舊 profile 的比對、agent 自己移除紀錄。

因為還有 MUST-FIX，所以停下來問你。分類見 `reviews/design-round-2-triage.md`。

## 回答

維護者的原話：「C1 a、C2 a、C3 a」（2026-12-12，在編排 session 輸入，由編排 session 逐字轉述）。C1、C2 選的是建議選項，C3 選的是比建議更嚴格的 (a)；三者都不放寬 floor，也不是 model、effort 或 rigor 的選擇，所以轉述的回答在此算數。C3 (a) 的結果：檢查跑不起來時（包括 gh 失敗），這次 push 停下並記為 `NOT_RUN`，任何回答都不放行；修好環境後重來。DR2-S-01 那條放行路徑因此整個拿掉（plan revision 4）。

## I137-C1：沒有 GitHub platform profile 的專案，push 時這道檢查怎麼辦？

- **問題：**
  - 檢查要知道「這個分支有沒有 open PR」，只能問 GitHub。
  - repo 由 script 自己讀，從要 push 的 commit 和舊 head 的 `.dev/config.json` 取得。兩邊的 repo 都會查，不做比對。
  - 本 repo 有 profile（事實）。其他專案可能沒有 profile，或不在 GitHub。
  - provider 不是 `github` 時算設定錯誤，會停下。
- **選項：**
  - **(a) 有分支沒有 profile 時，script 輸出 `NOT_RUN no-profile`（exit 3）。** 這一步記為 `NOT_RUN`，不算通過，push 流程接著做掃描。有 profile 的其他分支照樣檢查；只要有命中，仍然會停下。
  - **(b) 沒有 profile 就停下，每次都問你。**
  - **(c) 從 remote URL 推出 repo。**
- **建議：** (a)。兩次違規都發生在有 profile 的本 repo。四份審查都同意 (a)。
- **如果不決定：** 依 (a) 實作。

## I137-C2：檢查找到紀錄（規則 P 或 H）時，怎麼處理？（第 2 輪後修訂，對應 MUST-FIX DR2-D-01）

- **問題：**
  - 第 2 輪 deep 審查指出：要把紀錄「從要 push 的 commit 裡移走」，就得改寫還沒 push 的歷史。Core 把這列為破壞性操作，原設計卻讓 agent 自己動手（MUST-FIX）。
  - 還有一種情形：本機的 `origin/main` 過舊時 merge 進分支，main 上別人的 commit 會被算進來。這時 agent 被叫去改寫的就不是自己的 commit。修法：先要求 `git fetch`（`fetch-first`），而且永遠不改寫不是自己做的 commit。
- **選項：**
  - **(a) 命中時停下來問你；agent 不自己改寫歷史。** 由你的回答決定怎麼移。如果你叫它改寫，依 R-AUTH-3：
    - 只改 agent 自己做、而且 remote 還沒有的 commit；
    - 先記下改寫前的 tip ID，作為復原點；
    - 紀錄保留成未 commit 的檔案，或放進你授權的 PR comment，不刪除；
    - 移走的是整份紀錄（verdict、讀回結果、計數），不是只刪 commit ID；
    - 改寫後重做 commit 掃描，再從 push 第 1 步重來。

    不論怎麼回答，帶著紀錄的 push 都不能放行。
  - **(b) agent 可以自己改寫**：只限自己做、還沒 push 的 commit，先記下復原點，事後告訴你。比較快，但這是破壞性操作，等於放寬 Core 的要求，要你明確同意。
  - **(c) 你的回答可以放行這一次帶著紀錄的 push。** 多一條例外，正是這道檢查要防的「這次可以」。
- **建議：** (a)。這符合 Issue「移除紀錄或問使用者」的寫法，不放寬 Core，也不會讓 agent 改寫別人的 commit。代價是每次命中都要你回答一次；但修好之後，命中應該很少。
- **如果不決定：** 依 (a) 實作。

## I137-C3：檢查本身跑不起來時（只限 gh 的問題），你的回答可以放行這一次 push 嗎？（第 2 輪後縮小範圍）

- **問題：**
  - gh 不存在、未登入、逾時、輸出格式不對、PR 數過多，都會讓檢查查不到 PR。
  - 第 2 輪兩位審查者指出：
    - 原本 (b) 的範圍太寬，連 `git fetch` 就能自己修好的 STOP 也交給你放行；
    - 更嚴重的是，gh 失敗時規則還沒跑，放行可能會讓紀錄在沒人看過的情況下送出去（DR2-S-01）。
  - 已改的設計：
    - gh 失敗時，script 仍然用本機資料（這次 push 的 commit 加上舊 head）跑規則 P 和 H；
    - 只要有命中，就照 C2 處理，任何回答都不能放行；
    - `fetch-first`、`pr-head-differs`（剛 push 完 GitHub 還沒更新）由 agent 自己 fetch 或稍等後重來，不交給你；
    - 解析錯誤和 `STOP error` 也不能放行。
- **選項：**
  - **(a) 不放行。** 記為 `NOT_RUN`。修好 gh（登入、等 rate limit 解除）後重來。
  - **(b) 由你在本 session 親自回答，放行這一次 push。** 條件：
    - 只限 `gh-` 開頭的原因代碼；
    - agent 已先試過自己能做的修法；
    - 本機規則沒有命中；
    - 你的回答綁定這次 dry-run 的 ref 和 ID；
    - 這一步記為 `NOT_RUN`，不記通過，掃描照跑；
    - 轉述的回答不算；
    - 這個回答的紀錄不 commit 到 PR 分支。
- **建議：** (b)。範圍縮小、本機規則也照跑之後，放行只會漏掉「提到已在 remote 上的舊 PR commit」那類紀錄，而且是你親自看過才放行。(a) 則會讓 gh 一有問題就停住所有 push。這兩點都是推論；GitHub 整個掛掉時 git push 本身也會失敗。
- **如果不決定：** 先依 (a) 實作（比較嚴格）。

## 不需要你決定、但要讓你知道的取捨

- **fork 的 PR 不算：** 只算同 repo 的 PR。fork workflow（push 到自己的 fork、PR 開在 upstream）下，這道檢查不會觸發；略過的筆數會印在 summary。
- **merge commit 本身不讀：** merge 時手動加進去的行（evil merge）會漏判。
- **漏判清單：** 寫成 `push-scan.md` 裡獨立的一句「Step 4b does not find: …」，不宣稱你已經接受（DR2-D-08）。
- **plugin hook 不做：** 列為 follow-up 候選。

# 第 2 組（設計審查第 3 輪之後）

設計審查第 3 輪（確認 revision 4）：deep、security 兩份都讀回 opus／`xhigh` PASS，所以都算數；兩份都判 BLOCKED，而且是同一個 MUST-FIX。這是連續第 3 輪出現新的 MUST-FIX，所以依 R-VER-2 重新評估，結果見 `reviews/design-round-3-triage.md`：

- 需求和驗收不變。
- 三次 MUST-FIX 有共同點：設計叫 agent 去「做一件事」，結果和既有規則衝突。依序是：
  - 修正紀錄檔（R-EXH-2）；
  - 改寫歷史（R-AUTH-3）；
  - `git fetch`（REQ-011）。
- revision 5 的做法：script 只負責停下，不再要求 agent 自己去修任何東西。

## 回答（第 2 組）

維護者的原話：「C4 a、C5 a」（2026-12-12，在編排 session 輸入，由編排 session 逐字轉述）。C4 (a)：agent 不執行 `git fetch`，REQ-011 不變。C5 (a)：維護者接受 step 4b 在 step 8 掃描之前，把分支名稱和 repo 名稱送到 GitHub API。兩者都不放寬 floor，也不是 model、effort 或 rigor 的選擇，所以轉述的回答在此算數。

## I137-C4：檢查需要的 commit 本機沒有時（PR 的 base 或 head 沒 fetch、shallow clone），怎麼辦？（MUST-FIX DR3-D-01／DR3-S-01）

- **問題：**
  - revision 3 為了避免誤擋，要求 PR 的 base commit 在本機。缺的時候，修法寫成「agent 執行 `git fetch`」。
  - REQ-011 規定 push 流程不執行 `git fetch`（FU-014：fetch 可能 prune 掉本機的 ref）。security 審查者已實測：設了 `fetch.prune` 和 `fetch.pruneTags` 時，一般的 `git fetch` 刪掉了只在本機的 tag。
  - revision 5 已經縮小這個停下的範圍：只對「有 open PR 的分支」檢查，而且只要求那個 PR 的 base 和 head 兩個 commit 在本機。沒有 PR 的分支、沒有 profile 的專案、只推 tag 的 push，都不會碰到。
- **選項：**
  - **(a) agent 不執行 `git fetch`。** 遇到 `objects-missing` 或 `shallow` 就停下，告訴你原因代碼，由你 fetch（或叫它用你指定的方式 fetch）。之後從 push 第 1 步重來。不改需求。
  - **(b) 修改 REQ-011，允許一個固定寫法：** `git fetch --no-prune --no-prune-tags --no-recurse-submodules '<remote>'`。agent 遇到這兩種停下時，可以自己跑這一行再重來。比較順，但這是需求變更，而且 fetch 仍會依 `remote.<name>.fetch` 的設定寫入 ref（推論）。
- **建議：** (a)。
  - 不改需求，規則最少。
  - 這個停下只在「有 open PR，而且 main 在上次 fetch 之後前進過」時才會出現。
  - 你回一句「fetch」，就會用你的授權去做。
- **如果不決定：** 依 (a) 實作。

## I137-C5：step 4b 會在 step 8 掃描 ref 名稱之前，先把分支名稱和 repo 名稱送到 GitHub API，你接受這個殘餘風險嗎？

- **問題：**
  - security 審查者指出：agent 不能自己接受殘餘風險，要由你決定（Core）。
  - 會送出去的是：要 push 的分支名稱，加上 profile 裡的 repo 名稱，送到 `github.com` 的 API。
  - 接下來的 push 本身也會把分支名稱送到同一個主機（推論：remote 就是那個 GitHub repo 時）。
- **選項：**
  - **(a) 接受。** 寫進 `push-scan.md`「Step 4b does not find / sends」那一段，註明是卡片 I137-C5 (a)。
  - **(b) 把 step 4b 移到 step 8 掃描之後、step 9 push 之前。** 這樣名稱先經過掃描，但如果 4b 才停下，前面跑過的掃描就白跑了，要重來。
- **建議：** (a)。
  - 送出去的名稱，push 本身也會送到同一個主機。
  - 確定性檢查放在昂貴的掃描之前，比較省。
- **如果不決定：** 依 (a) 實作。
