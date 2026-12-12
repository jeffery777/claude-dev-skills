# Issue #135 決策卡片（第 1 組，共同設計審查第 1 輪之後）

來源：`reviews/design-round-1-security.md`、`reviews/design-round-1-deep.md`，分類見 `reviews/design-round-1-triage.md`（兩份報告後來依卡片 I135-IR1-C1 (b) 刪除，finding 由 triage 保留）。兩份審查都算數（讀回 `PASS`，opus／`xhigh`）。

名詞：
- task notification：主機通知「subagent 已經跑完」的訊息。讀回規則只把它當作跑完的證據（`skills/dev-core/references/readback-gate.md:18`）。
- wait line：結束回合時，最後一行寫的 `waiting for <dispatch>`，表示還在等哪一個派工。
- M2：由啟動 child session 的那個 session（編排者）負責檢查並叫醒 child。

本 session 剛好重現了這個問題（事實，記在 `plan.md` 的 Facts）：安全審查的 notification 只寫進 transcript，沒有開新回合，是編排者傳訊息後才繼續。

## 回答

使用者的原話：「全照建議」（2026-12-11，由編排 session 轉述；precedent：Issue #114 卡片 C1 「全照建議」，`.dev/issue-114/plan.md:45`）。編排者轉述時列出的建議行（資料，不是使用者的原話）：「I135-C1 a，C2 a，C3 a，C4 b，C5 a；I134-C1 a，C2 a，C3 a，C4 d，C5 a'」。

本檔的選擇：I135-C1 a，C2 a，C3 a，C4 b，C5 a。C5 (a): the channel is chosen when the draft is ready; the user leans to (a1).

為什麼轉述的回答在這裡就算數（主 agent 的判讀）：這些卡片沒有一張放寬 floor、放寬 pack 的收緊、選擇 model 或 effort，或調降 rigor；R-DEL-2 的 Relayed answers 規定和 R-RIG-2 要求本 session 確認的，只有這幾類。R-EVD-3 要求把轉述記成 relay，本段就是這筆紀錄。本檔原本寫「轉述的答案只當資料」，那是主 agent 自己的寫法，不是規則。

## I135-C1：要不要改「什麼才算跑完」？

- **問題：** 讀回是否要改成「交回報告加上 transcript」就算跑完，不必等 task notification？
- **為什麼要你決定：** 這會放寬 pack 自己的收緊 DL-042，依 `deltas.md` 只有你能決定。
- **選項：**
  - **(a) 不改**
    - 結果：讀回只在 notification 之後做；卡住的問題靠 C2 解決。
    - 風險：低。
    - 成本：無。
  - **(b) 改**
    - 結果：交回報告後就可以讀回。
    - 風險：script 取 transcript 裡的最低值；在跑完之前讀，可能漏掉之後才寫入的紀錄。交回報告本身是 subagent 寫的文字，不是主機的證據。transcript 也無法證明屬於本 session（FU-055）。
    - 成本：要改 script 讀新的欄位，而且需要一輪 strict 設計。
- **建議：** (a)。兩份審查都同意不改。
- **如果不決定：** 照 (a) 的現狀繼續，不影響其他卡片。
- **證據：** 事實：`skills/dev-core/scripts/model_effort_readback.py` 取最低值（DR-S 報告引用 `:58-59`、`:774-775`）；`readback-gate.md:36`。推論：沒有「跑完」的主機訊號，就不算完整的 transcript。

## I135-C2：用什麼方法叫醒，時限多長？

- **問題：** child 卡住時，要用什麼方法在多長時間內恢復？
- **為什麼要你決定：** Issue 驗收第 1 項要求「在寫明的時間內」恢復，並記錄是誰叫醒的。目前的設計只有 wait line 和編排者的下一個回合；如果編排者也閒著，就只能等你發現（DR-D-08，MUST-FIX）。
- **我在主機上找到的工具（事實：本 session 用 ToolSearch 載入的工具說明）：**
  - `CronCreate`：在指定時間把一段 prompt 排進 session，只在 session 閒置時觸發，只存在本 session。
  - `Bash` 的 `run_in_background`：指令結束時叫醒 session。
  - `Monitor`：把 script 的輸出當作通知送進來，最長 30 分鐘。
  - 這些工具能不能在 notification 沒開回合時叫醒 desktop 的 child，都還沒驗證。後兩者和 task notification 屬同一類通知（推論），可能有同樣的問題。
- **選項：**
  - **(a) child 自己設一次性的逾時備援，編排者當第二層，時限 15 分鐘**
    - 做法：真正的回呼是 task notification 本身，出問題的就是它。所以 child 在寫 wait line 之前，用 `CronCreate` 排一個只觸發一次的檢查（15 分鐘後），prompt 是固定字串，只說「檢查 `<dispatch>` 的 notification」。這不是輪詢：
      - notification 已經叫醒 session 時，這個檢查就取消；來不及取消的話，觸發時什麼都不做。
      - 觸發時派工還在跑，才再排一次，一次只排一個。
    - 編排者在自己的回合看到 wait line 時，也排一次同樣時限的一次性檢查（M2）。兩者都沒叫醒的話，編排者把 child 的連結交給你。
    - 結果：大多數情況下 15 分鐘內恢復；紀錄寫明是 notification、鬧鐘還是編排者叫醒的。
    - 風險：`CronCreate` 在 desktop child 上沒驗證過；排程字串是資料，不是授權。
    - 成本：每次等待多一個排程呼叫；需要做一次主機測試（見 C4）。
  - **(b) 只靠編排者的鬧鐘（不動 child）**
    - 做法：編排者派工或轉交工作後，用 `CronCreate` 排檢查。
    - 結果：只有一個負責人。
    - 風險：編排者 session 關掉，鬧鐘就沒了。
    - 成本：較低。
  - **(c) 縮小驗收第 1 項**：不寫時限，只要求偵測，最後的備援是你。
    - 結果：只有 wait line 和 M2。
    - 風險：可能再出現 3 小時的停頓。
    - 成本：最低，但這是需求變更。
- **建議：** (a)，時限 15 分鐘。兩層防護可以互相補位；15 分鐘是我的推論，比觀察到的停頓短得多。
- **如果不決定：** #135 的規則文字停在 M1；#134 不受影響。
- **證據：** 事實：Issue #135 本文（#132 的 child 約 3 次，最長約 3 小時；#128 的 child 4 次）；本 session 的 transcript-only 紀錄（`plan.md`）。未驗證：上面三種工具在 desktop child 上的行為。

## I135-C3：M2（編排者的責任）要寫進哪個需求？

- **問題：** 「編排者要檢查並叫醒自己啟動的 child」這條新責任，需求來源是什麼？
- **為什麼要你決定：** 目前沒有需求包含這項責任。依 R-RIG-3，新增機制要有需求來源（DR-D-10，REQ-GAP）。
- **選項：**
  - **(a) 新增需求**：寫進 REQ-017（它已經涵蓋啟動 session），來源是你對這張卡片的回答。
    - 結果：M2 進入發布的 pack。
    - 風險：低。
    - 成本：一個需求項目和一行 log。
  - **(b) 只發布 M1**：M2 不進 pack，只在這個 repo 的工作方式裡做。
    - 結果：其他專案只有 wait line。
    - 風險：其他專案仍會卡住。
    - 成本：低。
  - **(c) 延後**：開 follow-up。
    - 結果：這次只做 M1。
    - 風險：同 (b)。
    - 成本：之後再做一次。
- **建議：** (a)。卡住的問題就發生在 child session 上，M2 是 C2 的一半。
- **如果不決定：** M2 不寫進規則。
- **證據：** 事實：`docs/requirements/REQ-009-subagent-model-effort.md` 的 Need 是 model／effort；REQ-017 的 non_goals 有「Starting a new session without the user's confirmation」。

## I135-C4：#135 什麼時候算完成？

- **問題：** 只有規則文字、主機行為還沒驗證時，PR 可以寫 `Closes #135` 嗎？
- **為什麼要你決定：** 驗收第 1 項要看主機的實際行為。沒驗證就關 Issue，等於沒有證據就宣告完成（DR-S-10，MUST-FIX）。
- **選項：**
  - **(a) PR 寫 `Refs #135`，Issue 保持開啟**：另開 follow-up 做主機測試，測試通過後再關。
    - 結果：證據齊了才關。
    - 風險：低。
    - 成本：多一步。
  - **(b) merge 前先在本 child session 做主機測試**：例如用 C2 (a) 的鬧鐘實際等一次背景掃描，記錄結果；通過就寫 `Closes #135`，沒通過就改用 (a)。
    - 結果：一個 PR 完成。
    - 風險：一次測試只證明那一次的結果。
    - 成本：一次背景派工，加上最多 15 分鐘等待。
  - **(c) 你改寫驗收第 1 項**：屬於需求變更。
- **建議：** (b)。本 session 本身就是 child，正好能測；測不過就退回 (a)。
- **如果不決定：** PR 不寫 `Closes #135`（照 (a) 處理）。
- **證據：** 事實：`plan.md` 的驗收第 1 項；graph 節點 G 原本寫 `Closes #135`。

## I135-C5：要回報主機的問題嗎？

- **問題：** 要不要把「notification 只寫進 transcript、沒有開回合」回報給主機（Claude desktop）？
- **為什麼要你決定：** Issue 第 4 項寫明由維護者回報、不由代理回報。而且，代表你把內容送到外部服務，需要你明確同意。
- **可以由代理代送嗎（你問的）：**
  - 事實（本 session 的操作規則）：代表你把內容送到外部服務，等於公開發布，要先取得你明確的同意；有你的同意就可以做。
  - 事實：`/feedback` 是 Claude Code 內建的互動指令，代理沒有工具可以觸發它，只能由你自己輸入。
- **選項：**
  - **(a) 我先寫草稿 `.dev/issue-135/host-report-draft.md`，送出時再由你選管道**
    - **(a1) 你自己用 `/feedback` 送出**
      - 結果：不公開。未驗證：`/feedback` 可能附上只有 Anthropic 看得到的 session 資料。
      - 風險：低。
      - 成本：你要自己貼一次。
    - **(a2) 你核准最終文字後，由編排者用 `gh` 以你的帳號在 `anthropics/claude-code` 開一個公開 issue**
      - 結果：公開，任何人都看得到。
      - 風險：草稿不能含 session ID、路徑或帳號資料；送出前要先做 R-REV-9 的文字掃描。發出後就公開了，即使之後刪除，也可能已被快取。
      - 成本：一次掃描加一次發文。另外，Issue #135 第 4 項要從「made by the maintainer (not by an agent)」改成「只有在維護者核准最終文字和管道後，才由代理送出」；這次修改 Issue 本身也是發文，要另外掃描。
  - **(b) 不回報**
    - 結果：只靠本 pack 的規則繞過這個問題。
    - 風險：主機的問題一直存在。
    - 成本：無。
- **建議：** (a)。管道等草稿寫好、你看過最終文字之後再決定；我傾向 (a1)，因為不公開，也不用改 Issue。
- **如果不決定：** 不寫草稿，其他工作照常。
- **證據：** 事實：Issue #135 本文第 4 項「made by the maintainer (not by an agent)」。未驗證：`/feedback` 會附上哪些資料。
