# Issue #153 決策卡修訂（設計審查第 2 輪之後）

依 ASD-STE100 原則編寫，未完成完整符合性驗證。

第 2 輪設計審查發現 `cards-1.md` 的 C1 與 C3 有不正確的地方（DR2-03、DR2-04，`.dev/issue-153/reviews/design-round-2.md`）。這份檔案取代那兩張卡。C2 不變；C4 也不變，只補一點：第 2 輪安全審查確認，SR2-01 修好之後（現在只有經文字檢查的十六進位 ID 會放進指令），版本維持 3 仍然成立。

### 決策卡 I153-C1（修訂）：第 3 點（NIT）的最後文字

- **問題：** 第 3 點要用哪一版？有三處要解讀：(1) "None of this applies" 排除的範圍；(2)「修 NIT 是選擇性的」怎麼寫；(3) Issue 寫「專案規則的違反先用 SHOULD-FIX 門檻評」，其中的 "first" 要不要刪。
- **為什麼要你決定：** 第 3 點是你在 2026-12-17 做的決定。這三處的解讀會改到你決定的字面範圍，而 orchestrator 指示過，改第 3 點要先問。
- **第 1 版卡片哪裡錯：** 原本的 (a) 說「安全與掃描 finding 的處理不變」，這不正確。照 (a) 的寫法，NIT 的新意思也會套用到 R-REV-9 掃描。結果是：掃描裡原本記成殘餘風險、不會擋的小項目，會變成 NIT finding，然後依 R-REV-9 擋住 commit 或 push，停下來的次數會變多（DR2-04）。
- **選項：**
  - **(a′) 建議版（新）**
    - 做什麼：
      - 「`in-scope` 包含專案規則」適用於所有審查，包括安全審查；第 1 點需要這一條。
      - NIT 的新意思（低於 SHOULD-FIX 的小問題）只用在 `dev-reviewer` 的 finding。`dev-security-reviewer` 的 finding（安全審查、Security Diff Scan、R-REV-9 掃描）維持舊的 NIT 意思，也就是只算變更造成的退化或不實文件；門檻以下照舊記成殘餘風險。
      - 四項放寬規則（單獨的 NIT 不需要修正輪、多項共用一個處置、不為 NIT 開新 head、沿用舊 ID）不適用於 `dev-security-reviewer` 的 finding。Core `:49` 那句「修必要問題時，能安全修的一起修」對安全 NIT 仍然有效。
      - 修正時機寫成：「單獨的 NIT 不需要修正輪。一輪本來就要修東西時，能在授權範圍內安全修好的 NIT 一起修；其他 NIT 可以共用一個處置（通常是 `Rejected`），並逐一列出 ID。」
      - 刪掉 "first"，改寫成「對這些門檻來說，專案文件規則算作需求」。這樣 Core blocker（例如專案規則寫「不要記錄 token」，而變更違反了）仍然是 MUST-FIX（SR2-04）。
      - 沒有任何需求、DoD 或專案規則涵蓋的項目，仍然是 `no-requirement`（`SCOPE-CREEP`），本輪不修。這是 Issue 第 3 點原本就有的句子（DR2-05）。
    - 結果：安全審查和掃描擋下的次數與現在相同；只有 `dev-reviewer` 的小問題會記成 NIT。
    - 風險：規則裡會有兩種 NIT 意思，依 reviewer 區分，文字比較長。
    - 成本：不需要額外的審查輪。
  - **(b) 照字面全部排除**：安全審查與掃描連「`in-scope` 包含專案規則」也不適用。風險：安全 reviewer 回報的專案規則違反只能算 `gap`，每一次都要開決策卡。
  - **(c) 第 1 版的 (a)**：NIT 的新意思套用到所有審查。風險：掃描會擋下更多次，和 Issue 寫的「不影響安全與掃描 finding」不一致。
- **建議：** (a′)。理由：它同時符合第 1 點、Issue 的「不影響安全與掃描 finding」和 Core `:49`，而且不會讓掃描多擋。
- **不決定時：** slice B（NIT 部分）不能開始；slice A 不受影響。
- **證據：**
  - 事實：Issue #153 第 3 點："None of this applies to a finding of a security review or of an R-REV-9 scan."、"A reproducible break of such a rule is rated by the SHOULD-FIX threshold first."
  - 事實：`skills/dev-core/SKILL.md:120`（門檻以下記成殘餘風險）、`:150`（掃描 finding 修好並重新掃描之前會一直擋）。
  - 事實：DR2-04、SR2-04（`.dev/issue-153/reviews/design-round-2.md`）。

### 決策卡 I153-C3（修訂）：專案規則要求的新機制算不算 SCOPE-CREEP（REQ-GAP，DR1-06）

- **問題與背景：** 和第 1 版相同。R-RIG-3 目前只接受 `REQ-…` 或 Core 安全義務作為新機制的來源（DL-003）。
- **第 1 版卡片哪裡錯：** 原本的 (a) 要把 R-REV-4 第二步的 "does a requirement cover it" 改成 "is it `in-scope`"。但這句是 `tests/test_rule_slimming.py:118` 釘住的文字，Issue 也要求被釘住的句子不變（DR2-03）。另外，中文寫的「需求或專案文件規則」和英文的 `in-scope` 不一樣，後者還包含 DoD。
- **選項：**
  - **(a′) 不放寬（建議，新寫法）**
    - 做什麼：R-REV-4 第二步保留原句，在後面加上括號：「does a requirement cover it (for this test, the DoD and a documented rule of the project count as one, R-REV-3)?」，也就是需求、DoD 或專案文件規則有沒有涵蓋。R-RIG-3 不改：新機制仍然需要 `REQ-…` 或 Core 安全義務；只有專案規則要求的新機制，照 `gap` 交給你決定。
    - 結果：CHANGELOG、文件、步驟寫法這類修正照常修；被釘住的句子不變，測試會通過。
    - 風險：專案規則要求的新機制，要多一張卡。
  - **(b) 放寬 R-RIG-3**：專案文件規則也算新機制的來源。風險：放寬了 DL-003。
  - **(c) 延後**：R-REV-4 和 R-RIG-3 都不改，另開 Issue。風險：R-REV-4 第二步會和新的 `in-scope` 不一致。
- **建議：** (a′)。理由：不放寬任何已有的收緊，也守住被釘住的文字。
- **不決定時：** slice B 裡 R-REV-4 的那一句不能定稿。
- **證據：** `skills/dev-core/SKILL.md:89`（R-RIG-3）、`:128`（R-REV-4）；`tests/test_rule_slimming.py:117-121`。
