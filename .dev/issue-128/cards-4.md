# Issue #128 決策卡片（第 4 組，實作審查第 1 輪之後）

來源：`reviews/impl-round-1.md`，發現 IR1-S-01（REQ-GAP）。

回答（使用者在本 session 自己的訊息，2026-12-07，逐字）：「IR1-C1 a」

這張卡片要在本 session 由使用者自己回答，例如「IR1-C1 a」。轉述的答案不算。卡片本身不授權任何動作。

## I128-IR1-C1：讀 child session 的 model 和 effort，是否只能用 host 的 session 工具？

- 問題：R-DEL-2 現在寫「主 agent 可以用 host 的 session 工具讀」，也寫了「只取兩個值、其他欄位不寫進紀錄或公開文字」。但這兩項限制只綁住 session 工具的輸出。規則沒有寫「不用其他指令或工具讀」。
- 事實：
  - 卡片 I128-R2-C2 原本的選項 (a) 有兩段：一段是告知使用者；另一段是「主 agent 也不用其他指令或工具去讀 session 的 model 和 effort，也不從 host 的 session tool 輸出讀」（`cards-3.md`）。
  - 你的答覆保留了告知那一段，並把讀取那一段改成：「主 agent 可以用 host 的 session 工具讀 model 和 effort，只取這兩個值，其他欄位不寫進任何紀錄或公開文字」（`cards-3.md`）。你的答覆沒有提到其他指令或工具。
  - subagent 的讀回已經有「never with another command or tool」（`readback-gate.md`）。
  - R-DEL-2 另有一句：從 transcript 只讀 runtime 寫的 model 和 effort 欄位。
- 風險（推論）：主 agent 出錯時，可能改用 Bash 讀那個 session 的 transcript，或用列出 session 的工具找它。這些輸出會帶進其他 session 的標題、資料夾或訊息內容。目前的兩項限制管不到這些輸出。這屬於 agent 出錯的風險，在威脅範圍內。
- 選項：
  - (a) 加一句：主 agent 只用 host 的 session 工具讀那個 session 的 model 和 effort，不用其他指令或工具。工具不能用時，記 `unknown`，種類是 `not observable` 或 `read failed or restricted`。（建議）
  - (b) 不加。在紀錄裡寫明：你修改卡片時，原選項「不用其他指令或工具」那一段沒有保留。其他方法讀到的資料，仍由 R-DEL-2 的 transcript 句子和 R-REV-9 掃描把關。
  - (c) 這次不處理，留給 FU-067 決定。
- 建議 (a)。理由：
  - 你的修改是把「不從 session 工具讀」改成「可以從 session 工具讀」，沒有說要開放其他方法。
  - (a) 只多一個子句，而且是加嚴，和 subagent 讀回的寫法一致。
  - (b) 和 (c) 會留下一條讀到其他 session 資料的路。
- 不論選哪一個，IR1-S-02（紀錄還寫著卡片修改前的內容）都會照結果補註記。
