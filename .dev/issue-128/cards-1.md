# Issue #128 決策卡片（第 1 組）

註（2026-12-07，實作審查發現 IR1-S-04）：本檔原本裸寫的 Core 變更請求編號，已改成完整形式 `jeffery777/engineering-workflow-core#41`；其他文字沒有改。

卡片在 2026-12-07 寫在本 session 的回覆裡；當時本 session 的 floor check 沒有通過（effort `medium`），所以沒有寫檔。使用者切到 `xhigh` 之後，本檔照原文記錄卡片和回答。

回答（使用者在本 session 自己的訊息，2026-12-07，逐字）：「C1 a，C2 a，C3 a，C4 a。C3 a：我接受 child session 的 model／effort 在 FU-067 完成前可能仍放寬 Core 的風險。」

## 背景事實

- Core v0.5.0（固定版本）`contracts/workflow.md:47`：「接口只查本次操作相關的…model/provider/effort」；`:57`：「由各接口核對實際生效的 model/effort」。
- `jeffery777/engineering-workflow-core#41`（merge commit `7520ed325d4eeebc9ec7e2058b1e2047a15a09c1`，2026-11-14）在 `wf-delegation` 加了：各次委派（subagent 與 child session）都屬本次操作；「只查本次操作相關」限制範圍，不是略過的例外；「不能為省成本選擇不查後，以 unknown 視同已完成」。它允許重用仍有效的證據，但要先確認沒有漂移；案例 40-F：host 紀錄只證明 requested 值。這段文字在 Core `main`，不在任何 Core release；最新 release 是 v0.5.0（`gh release list --repo jeffery777/engineering-workflow-core`，2026-12-07）。
- DL-049 第 (2) 點：只讀回 Merge Review、merge 時需要的 security review、merge readiness scan；其他 dispatch 記 `unknown`，case `not read back`（`skills/dev-core/deltas.md:72`）。
- 讀回腳本已支援 `--floor` 值 `work`、`review-scan`、`review-routine`、`review-light`、`none`（`skills/dev-core/scripts/model_effort_readback.py:117-119`）。

## I128-C1：在 `jeffery777/engineering-workflow-core#41` 的讀法下，DL-049 第 (2) 點算不算放寬 Core v0.5.0？

- (a) 算（推論）。`jeffery777/engineering-workflow-core#41` 自稱 "clarifies"，是在解釋 v0.5.0 原有字句；第 (2) 點正好是 `jeffery777/engineering-workflow-core#41` 點名的「為省成本不查再記 unknown」。依 `deltas.md`，放寬 Core 一律是缺陷。（建議）
- (b) 不算：只認固定版本原文，`jeffery777/engineering-workflow-core#41` 未發布，沿用 I104-C1 的讀法。

## I128-C2：方向？

- (a) 每次 subagent dispatch（explore、implement、docs、每種 review 和 scan）都恢復讀回，`--floor` 依節點類型；讀回沒過時沿用 Issue #93、#95：review／scan 不算數，explore／implement 節點停下來問使用者。DL-049 其他 5 點不動，新增一列 delta。（建議）
- (b) 維持 merge 前讀回，把「兩值都傳、`check_pack` 釘 agent file、tested-host record」寫成重用依據。
- (c) 等含 `jeffery777/engineering-workflow-core#41` 的 Core release 再處理（需要使用者明確接受放寬風險）。

## I128-C3：FU-067 哪些部分放進本 Issue？

- (a) 本 Issue 只處理 subagent；session 讀回、host session tool 輸出的隱私規則、第一輪規則留在 FU-067，並註明在 FU-067 完成前 child session 部分可能仍放寬 Core，暫時只靠 child session 自己的 floor check。選 (a) 要使用者親口接受這個殘餘風險。（建議）
- (b) 全部一起做。

## I128-C4：和 Issue #123 的關係？

- (a) 分開處理；#123 在本 Issue 之後。（建議）
- (b) 合併成一次設計審查。
