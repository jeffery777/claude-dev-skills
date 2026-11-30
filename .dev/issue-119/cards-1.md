# Issue #119 決策卡片（第 1 組）

繁體中文部分採白話寫作，不主張符合 ASD-STE100。

來源：Issue #119 內文、`.dev/followups.md` 的 FU-069 與 FU-027 兩列、`plan.md`。
回答方式：例如「C1 c」。卡片本身不授權任何動作，只有使用者的回答算數。

回答：「C1 e」（使用者在 orchestrator session 的回答，由 orchestrator session 轉述，2026-11-30）。(e) 是下面〈C1 第二版〉的選項。

名詞：

- 「released」定義：`skills/dev-retro/SKILL.md` 的一句規則。原文是 "For this pack, a fix counts as released when it is merged to `main`"。它決定「還沒修好的安全問題」的教訓什麼時候可以發布。
- SHA 版本：manifest 不設 `version` 時，plugin 以安裝時的 commit SHA 當版本（REQ-030）。
- SHA-to-SHA 測試：已安裝的 SHA 版本，在下一次 merge 到 `main` 之後，只按 Check for Updates 能不能換到新的 commit。

## C1：Cowork 使用者適用「merge 到 `main` 就算 released」嗎？（FU-027；第一版，由下面的第二版取代）

- **問題：** Cowork 的 Check for Updates 沒有把已安裝的 `0.1.0` 換到 release 的 commit。「released」定義要不要因此改？
- **為什麼要你決定：** 這是安全規則，也是公開發布的規則文字。改它是 `strict` 工作，要先做獨立設計審查（Issue #119 Process 行）。FU-069 第 5 項寫明：更新沒有送到時，要在發布任何安全教訓之前重開 FU-027（`.dev/issue-114/cards-1.md` 的 C2）。agent 不能自己決定安全規則。
- **選項：**
  - **(a) 保留定義，並在規則裡寫明 Cowork 使用者要重裝**
    - 做法：改 `skills/dev-retro/SKILL.md` 和 REQ-026 那一句，加上「Cowork 使用者每次 Check for Updates 之後都要移除再安裝」。
    - 結果：「released」定義不變；規則多一句 Cowork 使用者的重裝要求。
    - 風險：規則沒辦法讓使用者真的去重裝。使用者沒有重裝時，安全教訓仍可能比修正先送到。
    - 成本：新開一個 Issue 與 PR（`strict`，獨立設計審查、deep review、Security Diff Scan）。
  - **(b) 把定義限縮到 Claude Code，等 SHA-to-SHA 測試通過再放寬**
    - 做法：改那一句。Cowork 使用者的修正，在 SHA-to-SHA 測試通過前不算 released。
    - 結果：在測試通過前，所有安全教訓都要等，因為規則無法分辨讀者用的是哪個 host。
    - 風險：測試通過後要再改一次規則。在 manifest 設 `version` 時安裝的 Cowork 副本，測試通過也不會自己換到新 commit；README 的重裝步驟是它們唯一已知的方法（推論，見證據）。
    - 成本：兩次 `strict` 規則修改，各自要做設計審查與 deep review。
  - **(c) 規則文字先不改；等 SHA-to-SHA 測試結果再決定**
    - 做法：規則文字不改。FU-027 維持開啟。在 FU-027 關閉前，不發布依賴這個定義的安全教訓。下一次 merge 到 `main` 時，維護者在 Cowork 跑 SHA-to-SHA 測試（FU-069 第 5 項）。測試通過，再用一張新卡片決定是否關閉 FU-027。測試失敗，再回來在 (a) 和 (b) 之間選。
    - 結果：現在不改規則。
    - 風險：FU-027 開著的期間，安全教訓要多等。在 manifest 設 `version` 時安裝的 Cowork 副本，測試通過也不會自己換到新 commit；等待保護不到它們（推論）。這個措施只靠負責人（你）在發布前看 FU-027 的狀態；`dev-retro` 的發布等待規則不會檢查 FU-027 的狀態。負責人漏看時，沒有任何步驟會擋下發布，安全教訓可能比修正先送到 Cowork 使用者。所以這個措施沒有失效時的停止或交接，不符合 Core 對管理措施的要求（`workflow.md:93`：實際負責人、可檢查的前提、可行的維持方式，以及失效時的停止或交接）。
    - 成本：只有 FU-027 那一列要更新。可以放進這個 PR（會產生新 head，要重新審查），也可以之後另做。
  - **(d) 保留定義，你具名接受 Cowork 的缺口，關閉 FU-027（建議）**
    - 做法：規則文字不改。你在回答裡寫明接受這個風險：一個安全修正 merge 到 `main` 之後，它的教訓可能在修正送到某些 Cowork 安裝之前就發布。這些安裝是：在 manifest 設 `version` 時安裝、之後沒有重裝的副本；以及在 SHA-to-SHA 測試通過前，所有沒有重裝的 Cowork 副本。FU-027 記下你的接受並關閉。
    - 結果：之後的安全教訓照現有規則發布，不必等 SHA-to-SHA 測試。
    - 風險：FU-069 第 5 項仍然開著。跑 SHA-to-SHA 測試和重開 FU-027 都只靠維護者手動做，沒有規則會讓它們一定發生。測試沒跑時，你接受的這個缺口沒有期限。測試失敗而重開 FU-027 之後，等待的方式和 (c) 一樣，沒有失效時的停止或交接（推論）。
    - 成本：只有 FU-027 那一列要更新。
- **建議：** (d)。理由：
  1. 沒有任何選項能讓一份沒有重裝的安裝拿到修正。(a)、(b)、(c) 都擋不住在 manifest 設 `version` 時安裝的副本（推論）。
  2. (c) 的等待只在 SHA-to-SHA 測試之前有作用，而且它的管理措施沒有失效時的停止或交接，不符合 Core。
  3. (d) 把風險寫清楚，由你具名接受；agent 不替你接受風險。
  4. README 已改成 Cowork 使用者每次 Check for Updates 之後都移除再安裝（卡片 D2 (b)），這會減少沒有拿到修正的安裝（推論）。
  5. (a)、(b) 要做 `strict` 規則修改，成本高，也消除不了第 1 點的風險。
- **如果你不決定：** FU-027 維持開啟，不發布依賴這個定義的安全教訓。FU-069 第 5 項的原文只說「發布任何安全教訓之前要重開 FU-027」；「FU-027 開著時就不發布」是這張卡片的讀法（推論）。README、FU-069 紀錄和這個 PR 的其他部分不受影響。
- **你的回答會做什麼：** 選 (d) 時，回答要寫出你接受的風險（可以直接說「接受 (d) 寫的風險」）。選 (a) 或 (b) 時，規則修改另開一個 `strict` Issue，先做獨立設計審查。選 (c) 或 (d) 時，只改 FU-027 那一列。
- **證據：**
  - 事實：
    - 規則原文在 `skills/dev-retro/SKILL.md`（〈### L4 lines〉前一條）。REQ-026 的 Acceptance 有同一句。
    - 更新結果見 Issue #119 內文的 Result 1 到 4（維護者 2026-11-18 的測試，由 orchestrator session 轉述）：Check for Updates 之後，marketplace 的副本換到 `d986e57`，但安裝紀錄仍指向 `0.1.0`；重開 app 沒有改變；移除再安裝後，載入 `d986e57`。
    - 重新安裝後，這份安裝的版本是 `d986e57537e8`（一個 SHA 版本）（Issue #119 內文 Result 4）。
    - Issue #114 之前，兩個 manifest 都設 `0.1.0`（`docs/requirements/REQ-030-plugin-version-policy.md` 的 Notes）。
    - Issue #114 的卡片 C3 (a)：只有你在卡片裡點名接受的風險才算接受（`.dev/followups.md` 的 FU-027 列）。
  - 推論：
    - 原因可能是「版本字串換成 SHA」，也可能是「Cowork 的 Check for Updates 本來就不會切換已安裝的 plugin」。這次測試分不出來（Issue #119 內文 Inference）。
    - 不論選哪個選項，規則都無法讓使用者真的去重裝。
    - SHA-to-SHA 測試只用已經是 SHA 版本的安裝，所以它說明不了在 manifest 設 `version` 時安裝的副本。如果測試通過，原因大概是「版本字串換成 SHA」，那這些副本就會停在舊 commit，直到重裝。
  - 未驗證：
    - 現在有沒有等待發布的安全教訓草稿。草稿可能只在 session 的報告和卡片裡，所以搜尋 repo 證明不了這件事。
    - SHA-to-SHA 的更新。
    - Cowork 的「Sync automatically」設定會不會改變結果（設定名稱出自 `docs/requirements/REQ-030-plugin-version-policy.md` 的 Notes）。
    - plugin 本身有沒有顯示 Update 按鈕（這次測試沒有回報）。
    - Claude Code 裡，在 `0.1.0` 時安裝的副本會不會換到 SHA 版本。這只有官方文件的說法（REQ-026 的 Notes），沒有測試紀錄。
    - 公開的使用者回報說，Cowork 對個人 marketplace 不會切換已安裝的 plugin（Issue #119 內文提到；這裡沒有讀過那些回報）。

## C1 第二版：「released」要不要改成「包含在 tagged release 裡」？（已回答）

- **為什麼有第二版：** 使用者在這個 session 裡指出（2026-11-19）：「merge到main不見得滿足release，但要寫change log」，而且「release可以算是發行版本了，要打上tag、要寫release note並標上release version」，「所以正常的release必須要滿足發行版本的價值」。(a) 到 (d) 都沒有這個方向，所以第二版的 (e)、(f)、(g) 取代 (a) 到 (d)。
- **事實：**
  - 這句規則決定還沒修好的安全問題，它的教訓什麼時候可以發布（`skills/dev-retro/SKILL.md:196-201`）。
  - Issue #114 的卡片 C2 (a) 保留了「merge 到 `main` 就算 released」，理由是卡片 C1 (c) 拿掉了 manifest 的 `version`，安裝改成跟著 `main` 走（REQ-026 的 sources，Issue #114 那一筆；REQ-030 的 Need）。
  - FU-027 出自 PR #61 的 merge 卡片 D19-PR4-M1：在 tagged release 時重新評估「released」定義（REQ-026 的 sources）。
  - 一個 tag 標示一個審查過的快照，它的 GitHub Release 帶著 `CHANGELOG.md` 的對應段落（REQ-030 的 Need）。REQ-030 把「穩定版通道」列為不做的事（non_goals）。
  - 發布一份教訓，是使用者自己發，或由 agent 照使用者另外的指示發；卡片的回答不算這個指示（`skills/dev-retro/SKILL.md:192-195`）。
- **選項：**
  - **(e) 改成「修正已包含在一個 tagged release 裡」才算 released（建議）**
    - 做法：tagged release 指有 tag、GitHub Release notes 和 `CHANGELOG.md` 版本段的版本。版本號只用 tag 名稱和 CHANGELOG 版本段，不改 manifest，REQ-030 不變。規則修改另開一個 `strict` Issue，先做獨立設計審查，再改 `skills/dev-retro/SKILL.md` 和 REQ-026。「什麼時候值得打 tag」也放進那個 Issue。
    - 結果：安全教訓要等下一次 release 才能發布，比現在嚴。修正是否包含在某個 tag 裡，可以用 `git tag --contains <commit>` 檢查（推論）。
    - 風險：release 少時，教訓要等很久。Cowork 的缺口還在：tagged release 一樣要重裝才拿得到（推論，依 Issue #119 內文的 Result 1 到 4）。安裝仍然跟著 `main` 走，使用者會拿到還沒 release 的 merge（REQ-030）。新規則上線前，規則文字仍是「merge 到 `main`」；這段期間只靠上面那條發布規則，由使用者把關（推論）。
    - 成本：一個 `strict` Issue 與 PR。這個 PR 只記錄回答。
  - **(f) 同 (e)，再把 `version` 加回 manifest，讓安裝跟著 release 走**
    - 做法：重開 REQ-030。
    - 風險：Claude Code 的安裝會停在舊副本，直到改號（Issue #114 卡片 C1 引用的官方文件）。所有修正，包括安全修正，都要等 release 才送到使用者。Cowork 上，版本字串從 `0.1.0` 變成 SHA 也沒有切換，所以改號不一定有用（推論，依 Issue #119 內文的 Result 1 到 4）。
    - 成本：兩個 `strict` 修改（規則與 REQ-030）。
  - **(g) 只改用詞，行為不變**
    - 做法：merge 到 `main` 之後就可以發布教訓。規則裡的 "released" 改成「下次更新拿得到」之類的說法，「release」只留給 tagged release。
    - 風險：Cowork 的缺口和 (d) 相同。
    - 成本：一個 `strict` 的用詞修改。
- **建議：** (e)。理由：它就是使用者的定義；規則變嚴，沒有變鬆；不必重開 REQ-030。
- **回答：** 「C1 e」（使用者在 orchestrator session 的回答，由 orchestrator session 轉述，2026-11-30）。所以：這個 PR 不改 `skills/dev-retro/SKILL.md` 和 REQ-026；規則修改在 Issue #120（`strict`，先做獨立設計審查）；FU-027 維持開啟，等 Issue #120 完成。

## D1、D2：Security Diff Scan 之後的兩張卡片（已回答）

Security Diff Scan S1 找到 S1-001、S1-002（MUST-FIX，卡片 C1）和 S1-003（REQ-GAP，README）。審查連續兩輪都有新的 blocker，所以依 R-VER-2 停下，問了兩張卡片（全文在 session 的報告裡）：

- D1：卡片 C1 怎麼修。(a) 用刪減改寫，點名在 manifest 設 `version` 時安裝的副本，並寫明 (c) 的管理措施沒有失效時的停止或交接。(b) 同 (a)，再加一個停止機制。(c) 不改。
- D2：README 的觸發條件「載入的 commit 沒有改變」沒辦法檢查（S1-003）。(a) 之後補上 Cowork 顯示 commit 的位置。(b) 在 FU-069 第 5 項關閉前，Cowork 使用者每次 Check for Updates 之後都移除再安裝。(c) 延後到 FU-069。(d) 不採納。

回答：「D1 a，D2 b」（使用者在這個 session 裡的回答，2026-11-19）。所以：卡片 C1 照 D1 (a) 改寫（上面的 C1 第一版是改寫後的版本）；D2 (b) 成為新的需求，寫進 REQ-030。
