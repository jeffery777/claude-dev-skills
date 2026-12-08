# Issue #128 決策卡片（第 2 組，設計審查第 1 輪之後）

註（2026-12-07，實作審查發現 IR1-S-04）：本檔原本裸寫的 Core 變更請求編號，已改成完整形式；其他文字沒有改。

來源：`reviews/design-round-1.md`。

回答（使用者在本 session 自己的訊息，2026-12-07，逐字）：「R1-C1 a，R1-C2 a」

R1-C1 (a) 的 smoke test（2026-12-07，各派一個唯讀的 `dev-explorer`，讀回腳本 `--floor none`）：
`haiku`/`low` 得到 `WARN model=haiku tier=1 effort=low expected=haiku/low expected_tier=1 floor=none`，exit 4；
`sonnet`/`medium` 得到 `WARN model=sonnet tier=2 effort=medium expected=sonnet/medium expected_tier=2 floor=none`，exit 4。
兩者的 transcript 都有 effort 欄位，ID 沒有讓腳本停下；WARN 代表 model ID 沒有列在設定檔（not listed）。不需要回來再問。

兩張卡片都要在本 session 由使用者自己回答，例如「R1-C1 a，R1-C2 a」。轉述的答案不算。卡片本身不授權任何動作。

## I128-R1-C1：讀回沒過時，哪些 dispatch 的結果不能直接用？

- 問題：review 和 scan 讀回沒過就不算數，這點沒有爭議。兩份審查的分歧在其他 dispatch。security 審查（DR1-S-01，MUST-FIX）認為每一種都要擋，例如派給 subagent 的 verify node。deep 審查（DR1-D-02）則指出：Issue #93 原本只擋 floor 範圍內的工作；對 `--floor none` 的工作也擋，算是新增的停止點。
- 事實：
  - Issue #104 之前，`--floor none` 的 dispatch 會讀回，但讀回結果不擋使用（`git show 23ed6dd^:skills/dev-core/SKILL.md`，R-DEL-2）。
  - 設定檔只列了 `claude-opus-5-5`。Haiku 和 Sonnet 的讀回最好也只能得到 `WARN`（WARN 照現行規則算通過，但每次都要在回覆裡提醒）。如果 ID 不是版本號格式就會停（FU-060）。
  - Haiku 和 Sonnet 的 transcript 有沒有 effort 欄位，還沒驗證過。
  - 第 1 組卡片 C2 (a) 的字面是「explore／implement 節點停下來問你」。
- 選項：
  - (a) 全部都擋。不論哪一種 subagent dispatch（explore、implement、docs、verify 或其他），讀回沒過時，結果都只算未審的輸入，停下來問你。實作時先各跑一次 `haiku`/`low` 和 `sonnet`/`medium` 的讀回 smoke test；如果 transcript 沒有 effort 欄位，或 ID 會讓腳本停下，就回來再問你。（建議）
  - (b) 只擋 floor 範圍內的工作，以及 review 和 scan。其他 dispatch 照樣讀回，並記下 unknown 的種類；沒過時告訴你，但結果仍當資料使用，由主 agent 自己核對，之後的 review 會再審。依據是推論：非 floor 工作的 row value 不算 `jeffery777/engineering-workflow-core#41` 所說的「必要資格」。
- 建議 (a) 的理由：
  - 符合 C2 (a) 的字面。
  - `jeffery777/engineering-workflow-core#41` 寫「unknown 不免除必要資格」，而本 pack 的 row value 是每次 dispatch 都要傳的值。
  - (b) 的依據只是推論；推論不成立的話，仍然是放寬。
  - smoke test 能在上線前先看出 (a) 的成本。

## I128-R1-C2：child session 的缺口要怎麼記？

- 問題：你在 C3 (a) 接受了風險。deep 審查（DR1-D-04，REQ-GAP）指出，發布出去的規則不能一邊說「Core 為準」，一邊又寫一條放寬。security 審查（DR1-S-06）則指出，規則裡不能寫「the user accepted」，因為在其他安裝這個 pack 的專案裡，那裡的使用者什麼都沒有接受。
- 事實：
  - REQ-007 引用你的原話：「不能放寬或刪除義務」。
  - dev-core 開頭寫：Core 是唯一權威，寫得比較寬鬆的地方不會放寬 Core。
  - `deltas.md` 寫「Relaxing Core is always a defect」，而 delta 只允許 rephrase、compress、tighten 三種類型。
  - FU-067 原本的觸發條件已經觸發過了（DR1-D-05）。
- 選項：
  - (a) 記成「已知缺陷」，不寫成符合 Core：
    - R-DEL-2 寫：依 Core，started session 也要核對；本 pack 還沒有這個程序，這是已知缺陷，由 FU-067 負責。在那之前記 `unknown`，case `not read`，不算已核對。started session 自己的 floor check 只涵蓋 floor 範圍內的工作。
    - 規則裡寫「本 pack 維護者的決定（卡片 I128-C3 (a)）」，並寫明這不是其他專案使用者的接受。
    - REQ-007 加一筆 `sources`（你的 C3 原話）和一則 note。
    - DL-052 只記 subagent 的部分（`tighten`），session 缺口不放進 delta。
    - CHANGELOG `[Unreleased]` 寫明這個缺口。
    - FU-067 加新的觸發條件，以最早發生的為準：Issue #123 merge 後的下一個 strict Issue、含 `jeffery777/engineering-workflow-core#41` 的 Core release 的 pin 更新、或有紀錄顯示 child session 在 floor 下工作而沒有被擋。（建議）
  - (b) 把 session 部分也放進本 Issue，等於把 C3 改成 (b)。
- 建議 (a) 的理由：不重開 C3，只決定怎麼記錄，讓發布的文字不自相矛盾，也讓缺口有負責人和會觸發的條件。
