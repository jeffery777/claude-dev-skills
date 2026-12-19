# Issue #153 決策卡（設計審查第 1 輪之後）

依 ASD-STE100 原則編寫，未完成完整符合性驗證。

四張卡。C1 到 C3 可以由 orchestrator 轉述回答。C4 必須是使用者本人在 Issue #153 session 打的訊息，轉述不算（`skills/dev-core/references/reviewer-acceptance.md` 的 Setup change 一節；R-AUTH-1）。

### 決策卡 I153-C1：第 3 點（NIT）的最後文字

- **問題：** 第 3 點的兩處文字要用哪一版？(1)「None of this applies」排除的範圍；(2)「修 NIT 是選擇性的」的寫法。
- **為什麼要你決定：** 第 3 點是你 2026-12-17 的決定；Issue 文字有兩處要解讀，解讀會改到你決定的字面範圍（orchestrator 的指示：改第 3 點要先問）。
- **背景（白話）：**
  - Issue 第 3 點最後一句：「以上都不適用於安全審查或 R-REV-9 掃描的 finding」。如果照字面，「in-scope 包含專案規則」也不適用；但第 1 點要安全 reviewer 也回報違反專案規則，這些 finding 需要 `in-scope`。兩點互相牽動（DR1-07、SR1-03）。
  - Issue 寫「修 NIT 是選擇性的，跟本輪本來就要做的修正一起修」。Core `review-and-security.md:49` 說：修 blocker 時，其他能安全修的 finding 一併處理。「選擇性」可能被讀成比 Core 鬆（DR1-04）。
- **選項：**
  - **(a) 建議版**
    - 做什麼：
      - NIT 的新意思（低於 SHOULD-FIX 的小問題）與「in-scope 包含專案規則」適用於所有審查。
      - 四項處理規則（批次處置、修正時機、不為 NIT 開新 head、沿用舊 ID）不適用於 `dev-security-reviewer` 的任何 finding（安全審查、Security Diff Scan、R-REV-9 掃描）。
      - 加一句：R-REV-9 掃描的 finding 不論嚴重度，照 R-REV-9 擋住 commit、push 或貼文。
      - 修正時機改為：「單獨的 NIT 不需要修正輪。一輪本來就要修時，能在授權範圍內安全修的 NIT 一起修；其他 NIT 可共用一個來源與理由給處置（通常 `Rejected`），逐一列 ID。」
    - 結果：與 Core 一致；安全與掃描 finding 的處理不變。
    - 風險：安全 reviewer 的小問題也會記成 NIT（有 ID、要處置），但不能批次放過。
    - 成本：無額外審查輪。
  - **(b) 照字面全排除**
    - 做什麼：安全審查與掃描的 finding 維持舊的 NIT 意思（只限退化或不實文件），門檻以下記殘餘風險；「in-scope 包含專案規則」也不適用於它們。修正時機用 (a) 的寫法。
    - 結果：規則裡同時有兩套 NIT 定義。
    - 風險：安全 reviewer 回報的專案規則違規只能算 `gap`，每次都要決策卡。
    - 成本：規則文字較長，決策卡變多。
  - **(c) 照 Issue 原句**
    - 做什麼：只排除四項處理規則；「修 NIT 是選擇性的」原句保留；加上 R-REV-9 掃描照常擋的那一句。
    - 結果：最貼近 Issue 字面。
    - 風險：「選擇性」可能被讀成比 Core `:49` 鬆（不確定時算 MUST-FIX）。
    - 成本：低。
- **建議：** (a)。理由：它同時滿足第 1 點與 Core `:49`，安全與掃描的處理維持現狀，兩位設計 reviewer 都建議這個方向。
- **不決定時：** NIT 那一部分（slice B）不能開始；slice A 不受影響。
- **證據：**
  - 事實：`docs/requirements/REQ-012-review-convergence.md` 的 Issue #153 驗收句寫「None of this applies to a finding of a security review or of an R-REV-9 scan」；計畫第 1 版只排除四句（`.dev/issue-153/reviews/design-round-1.md`，SR1-03、DR1-07）。
  - 事實：Core `review-and-security.md:49`、`:51`（可安全修正的其他 finding 一併處理，限已授權範圍）。
  - 推論：R-REV-9（`skills/dev-core/SKILL.md:150`）說掃描 finding 在修正並重掃前一直擋；加那一句是讓兩條規則不衝突。

### 決策卡 I153-C2：之後的審查能不能送給已經存在的 reviewer（REQ-GAP，DR1-05）

- **問題：** 下一輪審查，能不能用 follow-up 訊息送給上一輪那個 reviewer，而不是重新派一個？
- **為什麼要你決定：** 沒有需求規定這件事。`dev-deliver` step 5 寫「reviewer 拿到全新的 context」，但下游實例 39 次審查有 36 次是 follow-up（orchestrator 轉述，未驗證）。Issue #153 把「reviewer 獨立性」列為範圍外。REQ-GAP 只有你能決定新增、延後或不採納。
- **選項：**
  - **(a) 新增需求：每輪必要審查、每次 Merge Review 都是新派送**
    - 結果：獨立性最清楚。風險：成本較高。成本：另一個 Issue。
  - **(b) 新增需求：只有「確認自己上一輪 finding 的窄範圍確認」可用 follow-up；Merge Review 一律新派送**
    - 結果：兼顧成本與獨立性（深入 reviewer 傾向此項）。風險：要定義「窄範圍」。成本：另一個 Issue。
  - **(c) 新增需求：每次都可以 follow-up**
    - 風險：Merge Review 的 reviewer 帶著自己上一輪的結論，與 `dev-gate` step 2「不重用上一個 head 的結論」衝突（推論）。
  - **(d) 延後（建議）**
    - 做什麼：本 PR 只寫內容規則：「每次審查請求，不論用什麼管道送出，都帶齊 task-brief 的欄位」，不寫能不能重用。另開 follow-up Issue 討論 (a) 到 (c)。
    - 結果：本 PR 不擴大範圍，下游失敗（brief 沒帶 Core 準則）仍被擋。
    - 風險：在新 Issue 決定前，重用與否維持現在的模糊狀態。
  - **(e) 不採納**：不開 Issue，維持現狀。
- **建議：** (d)。理由：Issue #153 把獨立性列為範圍外；內容規則已能修正這次的原因 2。
- **不決定時：** slice A 用 (d) 的寫法也能做；只有 follow-up Issue 不會開。
- **證據：**
  - 事實：`skills/dev-deliver/SKILL.md:127`；`skills/dev-gate/SKILL.md` step 2；Issue #153 Out of scope。
  - 未驗證：36／39 的觀察（orchestrator 轉述）。

### 決策卡 I153-C3：專案規則要求的新機制算不算 SCOPE-CREEP（REQ-GAP，DR1-06）

- **問題：** 專案文件規則讓 finding 成為 `in-scope` 之後，修它而需要新增「機制」（檢查、validator、設定等）時，R-RIG-3 是否也接受專案規則當來源？
- **為什麼要你決定：** R-RIG-3 目前只接受 `REQ-…` 或 Core 安全義務（DL-003，你決定的收緊）。改它是放寬；不改則要明說。REQ-GAP 由你決定。
- **選項：**
  - **(a) 不放寬（建議）**
    - 做什麼：R-REV-4 第二步改讀「需求或專案文件規則有沒有涵蓋」（與 `in-scope` 一致）；R-RIG-3 不改：新機制仍要 `REQ-…` 或 Core 安全義務；只有專案規則要求的新機制，照 `gap` 交給你決定。
    - 結果：CHANGELOG、文件、步驟寫法這類修正照常修（它們不是機制）；新機制仍受 DL-003 管。
    - 風險：專案規則要求的機制要多一張卡。
  - **(b) 放寬 R-RIG-3**：專案文件規則也算機制的來源。風險：放寬 DL-003；受審變更以外的規則也可能引入機制。
  - **(c) 延後**：本 PR 不改 R-REV-4 也不改 R-RIG-3，另開 Issue。風險：R-REV-4 第二步與新的 `in-scope` 不一致。
- **建議：** (a)。理由：不放寬任何收緊；Issue #153 的下游例子（介面規格、步驟寫法、CHANGELOG）都不是機制。
- **不決定時：** slice B 的 R-REV-4 那一句不能定稿。
- **證據：**
  - 事實：`skills/dev-core/SKILL.md:89`（R-RIG-3）、`:128`（R-REV-4）；Core `workflow.md:91`、`review-and-security.md:43`（Core 接受「其他有效專案要求」）。

### 決策卡 I153-C4：改 reviewer agent 檔之後，審查與掃描能不能算數（setup change）

**這張卡必須由你本人在 Issue #153 session 回答；轉述不算。**

- **問題：** 這次變更會改 `agents/dev-reviewer.md` 與 `agents/dev-security-reviewer.md`。你是否同意：這次變更的審查與掃描，在 `reviewer_acceptance.py check` 印出 `PASS` 時算數，acceptance 版本維持 3？
- **為什麼要你決定：** `reviewer-acceptance.md` 的 Setup change 規則：變更改到 reviewer agent 檔時，它的審查與掃描只有在 `PASS` 加上你對這次變更的新決定時才算數；決定要說明版本是否提高。
- **這次改了什麼（白話）：**
  - reviewer 會讀專案的指令檔（例如 `AGENTS.md`、`CLAUDE.md`）與它們要求的文件，用 base 版當審查準則。這讓「repo 控制的文字」進入 reviewer 判斷的範圍變大（prompt injection 的面變大），但檔案內容仍只是 data：不能叫 reviewer 執行指令、寫檔、停止、改範圍、降嚴重度或豁免檢查。
  - `dev-reviewer` 可用的唯讀指令多一個 `git ls-tree`（不是 `tools` 行，`tools`／`disallowedTools` 不變）。
  - 寫入通道（Bash）、理由、受保護資源與偵測方式都不變，所以 accepted text 仍正確。
- **選項：**
  - **(a) 同意，版本維持 3（建議）**：你在本 session 回覆例如「I153-C4 a，版本維持 3」。
  - **(b) 同意，但提高版本**：你要在自己的終端機重跑 `accept`；`ACCEPTANCE_VERSION` 與測試要一起改（範圍變大，另需審查）。
  - **(c) 不同意**：本變更的審查與掃描不算數，PR 不能 commit／push。
- **建議：** (a)。理由：兩位設計 reviewer 都確認被 digest 釘住的文字不變（`tests/test_reviewer_acceptance.py:44-57`），accepted text 仍描述得正確。
- **還需要：** merge 時，orchestrator session 派 Merge Review、安全審查與 merge readiness 掃描，它也需要你在 **orchestrator session** 本人打的同樣決定。PR 建立後，決定記在經掃描、經授權的 PR comment（不 commit 到 PR 分支）。
- **不決定時：** slice A 可以先寫，但實作審查與 commit 掃描不算數，所以不能 commit。
- **證據：**
  - 事實：`skills/dev-core/references/reviewer-acceptance.md` "Setup change"；R-AUTH-1（轉述不能取代這項決定）。
  - 推論：兩位設計 reviewer 的結論（`.dev/issue-153/reviews/design-round-1.md`，Open point 5）。
