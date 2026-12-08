# Issue #128 決策卡片（第 3 組，設計審查第 2 輪之後）

來源：`reviews/design-round-2.md`。

回答（使用者在本 session 自己的訊息，2026-12-07，逐字）：「R2-C1 a，R2-C2 照 (a) 的告知部分，但改成主 agent 可以用 host 的 session 工具讀 model 和 effort，只取這兩個值，其他欄位不寫進任何紀錄或公開文字；R2-C3 a」

R2-C2 的 smoke test（2026-12-07）：host 的 session 工具（`get_session`，工具說明寫 "Metadata only — no conversation content"，並列出 model 和 effort）讀本 session，得到 model `claude-opus-5-5`、effort `xhigh`，和本 session transcript 當時記錄的值相同。其他欄位沒有寫進任何紀錄。

三張卡片都要在本 session 由使用者自己回答，例如「R2-C1 a，R2-C2 a，R2-C3 a」。轉述的答案不算。卡片本身不授權任何動作。

為什麼停下來：設計審查連續兩輪都有新的 MUST-FIX（第 1 輪是 DR1-S-01，第 2 輪是 DR2-D-01），R-VER-2 規定這種情況要重新評估，而且有 MUST-FIX 時必須停下來問你。重新評估的結果：spec 和驗收條件不變。兩個 MUST-FIX 的原因相同：rev 2 把「讀回沒過就不能用」的 dispatch 範圍拆成兩段，兩段用了不同的詞，中間留了缺口。rev 3 改成只用一個範圍：「每一次 subagent dispatch」。

## I128-R2-C1：「不是必要審查」的 review 讀回沒過時怎麼處理？

- 問題：rev 2 有兩條規則。一條是「不是 review 或 scan 的 dispatch，讀回沒過時結果不能用」，另一條是「required review 和 scan 讀回沒過時不算數」。有一類 review 兩條都不適用：`dev-retro` 第 5 步派出的 deep review（`skills/dev-retro/SKILL.md:284`），以及只算額外一輪的 review（`skills/dev-review/SKILL.md:116`）。這些 review 會被讀回，但讀回沒過時，沒有任何一句話禁止使用它們的結果。
- 選項：
  - (a) 把它們納入「結果只算未審的輸入，停下來問你」那一類。也就是說，除了 required review 和 R-REV-9 scan 之外，任何 subagent dispatch（explore、implement、docs、`dev-retro` 的 review、額外的 review 或其他）讀回沒過時都這樣處理。不需要修改 `dev-retro`。FU-067 另加註：「C3 被 DL-049 取代」的理由已經不成立了。（建議）
  - (b) 把它們當成 required review 處理：讀回沒過就不算數。
- 建議 (a)。理由：這就是你在 R1-C1 (a) 選的「不論哪一種…或其他」；(a) 的規則是單一的一句話，不會再留下缺口。(b) 實際效果差不多，但會讓「required」這個詞的意思變得模糊。

## I128-R2-C2：其他專案開 child session 前，要不要先告訴使用者？

- 問題：rev 2 寫了「本 pack 維護者的決定，不代表其他專案使用者的接受」，但沒有說在其他專案裡 agent 該怎麼做。依 REQ-017，那裡的使用者會在開 session 前被問要不要開，但他不會知道這個 pack 不會讀回那個 session 的 model 和 effort（security 審查 DR2-S-02，REQ-GAP）。
- 選項：
  - (a) 加上這段規則：開這種 session 之前，主 agent 先告訴使用者，這個 pack 不會讀回那個 session 的 model 和 effort（已知缺陷，FU-067）。在 FU-067 完成之前，主 agent 也不用其他指令或工具去讀 session 的 model 和 effort，也不從 host 的 session tool 輸出讀（這些輸出的隱私規則還在 FU-067）。（建議）
  - (b) 不加，維持 rev 2 的寫法。
- 建議 (a)。理由：成本只有在詢問時多一行字，卻能讓每一位使用者在確認開 session 時都知道這個缺陷。後半段可以防止 agent 自己臨時補做讀回，因為那會讀到還沒有隱私規則保護的輸出。

## I128-R2-C3：rev 3 要怎麼檢查？

- 背景：rev 3 要修的是上面兩張卡片，再加上措辭、位置、測試計畫和紀錄的修正（`reviews/design-round-2.md` 的表格）。這些都是文字層級的修改。
- 選項：
  - (a) 不再做第 3 輪設計審查。直接實作，由實作審查（deep 和 security，opus／xhigh，會讀回）對照真正的 diff，逐項檢查 rev 3 的每一個修正，以及兩輪設計審查的每一項發現。Issue #96 PR-3 用過同樣的做法（卡片 I96-P3-R2-C1 (a)）。（建議）
  - (b) 先做窄範圍的第 3 輪設計審查，通過之後再實作。
- 建議 (a)。理由：剩下的問題都在文字的精確度，用真正的規則文字審，比再審一次 plan 更有效；(a) 也能少一輪成本。
