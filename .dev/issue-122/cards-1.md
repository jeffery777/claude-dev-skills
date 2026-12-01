# Issue #122 決策卡片（第 1 組）

繁體中文部分採白話寫作，不主張符合 ASD-STE100。

來源：Issue #122 內文、`docs/requirements/REQ-030-plugin-version-policy.md`、`.dev/followups.md` 的 FU-069 列、`plan.md`。
回答方式：例如「C1 a」。卡片本身不授權任何動作，只有使用者的回答算數。

回答：「C1 a」（使用者在 Issue #122 session 自己的訊息，2026-11-30）。

名詞：

- D2 (b)：Issue #119 的卡片答案（`.dev/issue-119/cards-1.md`，使用者原話「D1 a，D2 b」）。內容是：在 FU-069 第 5 項關閉之前，README 要叫 Cowork 使用者每次 Check for Updates 之後都移除 `dev-skills` 再安裝一次。
- 有期限的驗收條件：REQ-030 的 Acceptance 寫「Until FU-069 item 5 closes」，第 5 項關閉後，這一行就不再要求任何事。

## C1：FU-069 第 5 項關閉後，REQ-030 的重裝要求要怎麼寫？

- **問題：** REQ-030 那一行「在 FU-069 第 5 項關閉之前，README 要叫 Cowork 使用者重裝」，要改成不設期限的要求、讓它失效，還是保留原文？
- **為什麼要你決定：** 這一行的來源是你對 D2 (b) 的回答，而那個回答有期限。這次 Issue 會關閉第 5 項。把期限拿掉，等於把暫時的要求改成長期的要求，需求的意思會變。Issue #122 Scope 2 寫明：措辭改變需求的意思時，要有你的回答。agent 不能自己決定需求。
- **選項：**
  - **(a) 改成不設期限的要求（建議）**
    - 做法：REQ-030 Acceptance 那一行改為「README（zh 與 EN）說明：在 Cowork 取得新 commit 的已知方法是移除 `dev-skills` 再從同一個 marketplace 安裝；Check for Updates 不會切換已安裝的 plugin（FU-069 第 5 項，2026-11-18 與 2026-11-30 的結果）」。Need 段的「Cowork: not verified, FU-069」改為「Cowork: only after an uninstall and an install, FU-069 item 5」。加一個 source（你這次的回答）和一列 `log.md`。
    - 結果：README 的重裝步驟有需求可追。之後有人想刪掉這一步，審查會看到它違反 REQ-030。
    - 風險：以後若有測試證明別的更新方法（例如提高 `version`），要再改一次 REQ-030。
    - 成本：REQ-030 兩處、`log.md` 一列；同一個 PR，一輪審查。
  - **(b) 讓這一行失效**
    - 做法：REQ-030 刪掉這一行，或標註「FU-069 第 5 項已於 Issue #122 關閉，本行不再適用」。README 的重裝步驟留下，當作已驗證行為的說明文件，沒有對應的需求。
    - 結果：REQ-030 回到 Issue #119 之前的範圍。
    - 風險：README 的重裝步驟沒有需求保護。之後的修改可能把它刪掉而沒有審查擋下（推論）。
    - 成本：和 (a) 差不多。
  - **(c) 保留原文不動**
    - 做法：REQ-030 不改，只在 `log.md` 記一列「第 5 項已關閉」。
    - 結果：REQ-030 的文字和 FU-069、README 不一致：需求寫著「直到第 5 項關閉」，但第 5 項已經關了。
    - 風險：Issue #122 的驗收條件要求 REQ-030、FU-069、README 一致；這個選項不符合。
    - 成本：最少。
- **建議：** (a)。兩次實測都顯示重裝是唯一已知的 Cowork 更新方法。D2 (b) 當初設期限，是為了等 SHA-to-SHA 測試；現在測試結果確認了這個步驟要一直存在（推論）。
- **如果你不決定：** REQ-030 和 `log.md` 的修改、審查、commit 與 PR 都會停住。/ README 和 FU-069 的修改已經在工作目錄裡（尚未 commit），不受影響。
- **證據：**
  - 事實：`docs/requirements/REQ-030-plugin-version-policy.md:16`（source，D2 (b)）與 `:49`（Acceptance）寫「Until FU-069 item 5 closes」；`:33` 寫「Cowork: not verified, FU-069」（基準 commit `7bf1c7b`）。Issue #122 的 Scope 2 與 Acceptance。
  - 推論：Check for Updates 不會切換 Cowork 的已安裝 plugin（Issue #122 內文的推論，由兩次維護者實測得出）。
  - 未驗證：兩次實測本身（維護者在自己電腦上跑，由 orchestrator session 轉述）；提高 `version` 是否讓 Cowork 切換安裝。

## C2：REQ-030 的 Acceptance 那一行，要不要恢復「每次 Check for Updates 之後」的順序？

回答：「C2 a」（使用者在 Issue #122 session 自己的訊息，2026-11-30）。

- **問題：** 依 C1 (a) 改寫的 REQ-030 Acceptance 那一行，少了 D2 (b) 原文的順序和「每次」（"after every Check for Updates"）。要把這兩點加回去，還是保留 C1 (a) 的措辭？
- **為什麼要你決定：** routine review 第 1 輪的 R1-005（REQ-GAP）指出這個差異。C1 的問題只問要不要拿掉期限，但 C1 (a) 的做法寫出的措辭也拿掉了順序和「每次」（本檔 C1 (a) 的「做法」）。哪一種措辭才是需求，要由你決定，agent 不能自己決定需求。
- **選項：**
  - **(a) 恢復順序（建議）**
    - 做法：REQ-030 Acceptance 那一行改為「README（zh 與 EN）告訴 Cowork 使用者：每次 Check for Updates 之後，移除 `dev-skills` 再從同一個 marketplace 安裝一次，這是在 Cowork 取得新 commit 的已知方法；並說明 Check for Updates 不會切換已安裝的 plugin」，引用卡片 C2 (a)。加一個 source（你這次的回答）和一列 `log.md`。
    - 結果：REQ-030 和 D2 (b) 的原意一致，也和 README 現在的步驟一致（`README.md:37`「之後每次都移除」、`:186` "Then, each time"）。
    - 風險：和 C1 (a) 相同：以後若有測試證明別的更新方法，要再改一次 REQ-030。
    - 成本：REQ-030 一行與一個 source、`log.md` 一列；同一個 PR，由第 2 輪 routine review 一起看。
  - **(b) 保留 C1 (a) 的措辭**
    - 做法：REQ-030 不改，只在 `log.md` 記一列：你接受 C1 (a) 的措辭，不要求順序和「每次」。
    - 結果：REQ-030 只要求 README 說明重裝是已知方法，不要求 README 寫出「每次 Check for Updates 之後」這個步驟。
    - 風險：之後 README 若刪掉步驟的順序，只留說明，審查依 REQ-030 擋不下來（推論）。
    - 成本：`log.md` 一列。
- **建議：** (a)。C1 問的是期限，不是步驟本身；恢復順序後，REQ-030 只改了你在 C1 決定的部分（推論）。
- **如果你不決定：** REQ-030 和 `log.md` 的修改、Security Diff Scan、第 2 輪審查、commit 與 PR 都會停住。/ README 和 FU-069 的修改已經在工作目錄裡（尚未 commit），不受影響。
- **證據：**
  - 事實：基準 commit `7bf1c7b2e06ddd5ede91900f7a902391fc9b90b4` 的 `docs/requirements/REQ-030-plugin-version-policy.md:49-51` 寫 "Until FU-069 item 5 closes, the README (zh and EN) tells a Cowork user to uninstall `dev-skills` and install it again from the same marketplace after every Check for Updates"。依 C1 (a) 改寫的新 Acceptance 行（C2 之前的工作目錄）寫 "tells a Cowork user that the known way to get a new commit in Cowork is to uninstall `dev-skills` and install it again from the same marketplace, and that Check for Updates does not switch an installed plugin"，沒有 "after every Check for Updates"。
  - 推論：沒有先按 Check for Updates、marketplace 的副本還沒更新就重裝，可能載入舊的 commit（沒有測試過）。
  - 未驗證：R1-005 的內容來自 main session 給 `dev-implementer` dispatch 的 brief；review 回執本身在該 dispatch 裡沒有讀（`plan.md` 的 Review record）。
