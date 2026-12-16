## 繁體中文

### 這次 release 是什麼

`v0.4.0` 是 dev-skills pack 的第四個 tagged release。它依照 `engineering-workflow-core` v0.5.0；Core 的 pin 從 `v0.3.0` 之後沒有改變。這次的目標是減少不必要的停下和紀錄，讓 agent 少問你問題。**使用 `v0.3.0` 或更早版本的人建議更新**，原因見〈修正與安全〉。

### 放寬的規則

以下是本專案自己訂的規定，這次放寬了（DL-057、DL-058）。依本專案的判讀，放寬後仍不低於 Core；轉述那一項是推論（D-038），已啟動 session 的部分見〈已知限制〉：

- **model 和 effort：** 編排 session（orchestrator，也就是啟動其他 session 的那一個）可以自己調高或調低；它會告訴你，但不等你回答（Issue #123）。review、掃描，以及安全、資料、migration、對外契約的工作有規定的下限（floor），不能調到下限以下。其他工作沒有下限，調得太低時只有 review 可能發現（推論，D-038）。可選的 model 包含 `fable`，本 pack 沒有評估過它。
- **轉述你的決定：** orchestrator 忠實轉述時，就算是你的決定，不用你在另一個 session 再確認一次（Issue #123、#148）。轉述要附上你的原話、日期，以及你回答的問題與選項；你主動說的話沒有問題，也算。因此轉述也可以調低工作的 rigor 等級；`light` 等級的一般 review，下限比較低。轉述也可以核准保留一個「讀回沒有通過」的結果當作輸入；那個結果仍不算完成的證據。（「讀回」是主 agent 檢查 host 記錄的 model 和 effort 有沒有達到要求，不是審查的結論。）這些決定不能用轉述代替：無法復原的刪除、啟動新 session 之前的確認、放寬下限、reviewer 接受紀錄要求的決定，以及 `dev-retro` 發布安全教訓之前的確認。
- **讀回沒有通過：** 唯讀的 review、scan 或 explore 讀回沒有通過時，如果重做可能有用，主 agent 會自動重做一次並告訴你；重做沒有用，或第二次仍沒有通過，才問你（Issue #148）。
- **審查發現：** 沒有需求涵蓋的發現，只有「似乎缺了一條需求」的才問你。需要你決定的重大問題照舊會問你，例如安全問題要在授權範圍外修正。本 pack 自己的文字中，實際不會造成錯誤的措辭問題，只記成殘餘風險；這條措辭規則不適用於安全審查和掃描的發現（Issue #148）。
- **紀錄：** 不再要求每一份紀錄都引用你的原話（Issue #148）。

**沒有改變的部分：** 各項下限的數值、什麼時候需要安全審查或掃描、每種掃描檢查的內容，以及「讀回沒有通過的 review 或 scan 一律不算數」。

### 其他改變

- 主規則檔 `dev-core` 縮短，一次預設讀取又能讀完；規則沒有改變（Issue #146）。
- 合併前的完整審查要沿用先前的證據時，條件更嚴：除了只有身分或訊息不同的情況（E2），要先通過新指令 `fix_delta.py check`，再由獨立 reviewer 判斷。這個指令在其他專案不能用，見〈已知限制〉（Issue #134）。
- 新增停下、檢查、腳本或紀錄欄位時，必須有需求當作來源（Issue #148）。

### 新增

- 等待背景工作的 session 會每隔至少 5 分鐘自己檢查一次，最多九次，減少收到通知卻沒有繼續的情況（Issue #135、#140）。
- push 之前多一項檢查：擋下把 PR 審查紀錄加進同一個 PR 分支的 push（Issue #137）。它的限制見〈已知限制〉。

### 文件與紀錄（專案紀錄，不是 pack 的行為）

- README 中英文各改一句，配合轉述規則（Issue #123）。新增需求 REQ-032 和決策紀錄 D-034 到 D-040。REQ-009 記錄 2026-12-08 在較新版 Claude Code 上的重測結果（Issue #132）。

### 修正與安全

- **修正：** `v0.1.0` 到 `v0.3.0` 的 `dev-core` 太長，一次預設讀取會漏掉檔案結尾（推論：一個 75,815 bytes 的後續版本實測會漏掉結尾，這三個版本是 75,515 到 77,009 bytes）。漏掉的部分包含安全相關規則，例如不把秘密寫進狀態檔，以及只從 pack 自己的路徑讀規則。這一版已修正，建議更新（Issue #146）。
- 這次 release 沒有修正任何已回報的漏洞。

### 升級

沒有指定 tag 或分支的安裝，兩種升級方式裝到的都是當下最新的 `main`（Claude Code：官方 plugin 文件；Cowork：由維護者實測推論，FU-069）。它包含這個 release，也可能有之後的修改。沒有經過測試的方法可以只裝 tag `v0.4.0`（REQ-030）。更新或重裝可能會換掉你自己改過的 plugin 檔案，例如 `skills/dev-core/model-config.json`。

Cowork：按 Check for Updates，再移除 `dev-skills`，然後從同一個 marketplace 重新安裝（README）。移除 plugin 是否會刪掉 plugin 的資料，還沒有驗證。

Claude Code：執行 `claude plugin marketplace update dev-skills`，再執行 `claude plugin update dev-skills@dev-skills`，然後重新啟動 Claude Code。這兩個指令取自 `claude` CLI 的說明文字；本專案沒有把它們當作升級流程實測過。

### 已知限制

- **已啟動的 session 沒有讀回 gate（FU-067）。** 主 agent 會讀回每一次 subagent dispatch，但對它啟動的 session，pack 還沒有機制在 model 或 effort 不對時擋下工作。這部分可能不符合 pin 住的 Core v0.5.0（推論）。這次 release 之後，orchestrator 還可以不問你就調低那個 session 的設定，最低到適用的下限。只有那個 session 自己的 floor check 會檢查，而且只涵蓋安全、資料、migration 和對外契約的工作。維護者決定把這個缺陷保留到 FU-067 完成；這不代表其他專案的使用者接受。
- 已啟動的 session 無法驗證 orchestrator 轉述的話是否正確。轉述錯誤造成的 merge、push 或發文，事後檢查無法復原。
- push 前的新檢查只涵蓋有 GitHub profile 的分支，也不會找到每一種紀錄。它也可能擋下不是紀錄的內容；這時你同意也不能放行，要先改掉那些 commit。它會在掃描之前，把分支名稱和 repository 名稱送到 GitHub API，push 到其他 host 時也一樣。維護者只為本 repository 接受送出這些名稱的風險。
- 沿用審查證據的 `fix-delta` 形式，只有 pack 位在被修改的 repository 裡才能用。其他專案只剩兩種形式：完整審查，或只有身分、訊息不同時的沿用（E2）。
- 後續回合讀 pack 的參考檔時，可能需要你允許，或要重新呼叫技能；讀取被拒時，工作會停下。
- 等待背景工作的規則只在一個桌面版本上測過，而且是在檢查間隔縮短之前。
- 兩個 manifest 都不設 `version`（REQ-030）；tag `v0.4.0` 標記一個審查過的快照。
- Cowork：Check for Updates 不會切換已安裝的 plugin（由維護者實測推論）。還沒有驗證：雲端的 session、必要的 review 或 scan、讀 pack 檔案時會不會跳出詢問、`dev-retro`（FU-069 第 1 到 4 項），以及每次 subagent dispatch 的讀回。
- 從 Issue #120 之後沒有更新過的安裝，仍是舊的 `dev-retro` 文字：修正 merge 到 `main` 就算 released。REQ-026 的 Notes 有給這種 session 的措施，由使用者負責。
- 讀回拿到的是 host 記錄的 model 和 effort，不是實際的設定；對已啟動的 session，可能只是要求的值。
- reviewer agent 保留 Bash，它們只讀不寫靠的是指示。執行時是否真的限制它們的工具清單，沒有測試（FU-004）。

### 完整條目

詳細條目見 [`CHANGELOG.md` 的 `[0.4.0]` 段落](https://github.com/jeffery777/claude-dev-skills/blob/v0.4.0/CHANGELOG.md#040---2026-12-16)。

## English

### What this release is

`v0.4.0` is the fourth tagged release of the dev-skills pack. It follows `engineering-workflow-core` v0.5.0. The Core pin did not change after `v0.3.0`. The aim is fewer unnecessary stops and records, so that the agent asks you fewer questions. **If you use `v0.3.0` or an earlier version, we recommend that you update**; see Fixed and security.

### Loosened rules

This release loosens these rules of this project (DL-057, DL-058). By this project's own reading, what stays is not below Core. For the relay this is an inference (D-038); for a started session, see Known limits:

- **Model and effort:** the orchestrator (the session that starts other sessions) can raise or lower them by itself. It tells you, but it does not wait for an answer (Issue #123). Reviews, scans, and work on security, data, migration or public contracts have floors (lowest settings), and the orchestrator cannot go below them. Other work has no floor; only its review can find a setting that is too low (inference, D-038). The models include `fable`, which this pack has not evaluated.
- **Relay of your decision:** a faithful relay by the orchestrator counts as your decision. You do not confirm it again in the other session (Issues #123 and #148). The relay gives your exact words, the date, and the question with its options; words that you gave without a question count too. So a relay can also lower the rigor tier of the work, and a routine review at the `light` tier has a lower floor. A relay can also approve that a result whose read-back did not pass is kept as input; that result is still not completion evidence. (In a read-back, the main agent checks that the model and effort that the host records meet the request. It is not the verdict of a review.) A relay never replaces these decisions: an irreversible deletion, the confirmation before a new session starts, a lower floor, a decision that the reviewer acceptance record asks for, and the confirmation of `dev-retro` before a security lesson is published.
- **Read-back that does not pass:** for a read-only review, scan or explore, the main agent does the work again once without a question and tells you, if that can help. It asks you when a second run cannot help, or when its read-back does not pass either (Issue #148).
- **Review findings:** when no requirement covers a finding, the agent asks you only if a requirement seems to be missing. The serious problems that need your decision still come to you, for example a security problem that needs a fix outside the authorized scope. In the text of this pack, a wording problem that causes no realistic error is only recorded as residual risk. This wording rule never applies to a finding of a security review or scan (Issue #148).
- **Records:** not every record must quote your words (Issue #148).

**Not changed:** the values of the floors, when a security review or a scan is needed, what each scan checks, and the rule that a review or scan whose read-back does not pass never counts.

### Other changes

- The main rule file `dev-core` is shorter, and one default read returns all of it again. No rule changes (Issue #146).
- The complete review before a merge can reuse earlier evidence only under stricter conditions. Apart from reuse when only identities or messages differ (E2), the new command `fix_delta.py check` must pass first, and then the independent reviewer decides. Other projects cannot use this command; see Known limits (Issue #134).
- A new stop, check, script or record field needs a requirement as its source (Issue #148).

### Added

- A session that waits for background work checks again by itself, each time after at least 5 minutes and at most nine times. This makes it less likely that a session gets a notification and does not continue (Issues #135 and #140).
- One more check before a push: it stops a push that adds the review records of a pull request to the branch of that pull request (Issue #137). See Known limits.

### Documents and records (project records, not pack behavior)

- One README sentence changes in each language, for the relay rule (Issue #123). REQ-032 and the decision records D-034 to D-040 are new. REQ-009 records the re-test of 2026-12-08 on newer versions of Claude Code (Issue #132).

### Fixed and security

- **Fixed:** `dev-core` in `v0.1.0` to `v0.3.0` is too long, so one default read misses the end of the file (inference: a later version of 75,815 bytes lost its end in a test, and these three versions have 75,515 to 77,009 bytes). The missing part has rules that matter for security, for example that no secret goes into a state file, and that rules are read only from the paths of the pack. This version fixes it, and we recommend the update (Issue #146).
- No reported vulnerability is fixed in this release.

### Upgrade

For an install that pins no tag or branch, both upgrade paths install the current latest `main` (Claude Code: official plugin docs; Cowork: inference from maintainer runs, FU-069). It contains this release and can also hold later changes. No tested way installs only the tag `v0.4.0` (REQ-030). An update or a reinstall can replace your own edits to the plugin files, for example `skills/dev-core/model-config.json`.

Cowork: select Check for Updates, then uninstall `dev-skills` and install it again from the same marketplace (README). Whether an uninstall deletes plugin data is not verified.

Claude Code: run `claude plugin marketplace update dev-skills`, then `claude plugin update dev-skills@dev-skills`, then restart Claude Code. These commands come from the help text of the `claude` CLI; this project did not test them as an upgrade path.

### Known limits

- **No read-back gate for a started session (FU-067).** The main agent reads back every subagent dispatch. For a session that it starts, this pack has nothing yet that stops the work when the model or the effort is wrong. That part may not conform to the pinned Core v0.5.0 (inference). From this release on, the orchestrator can also lower the setting of that session without a question, down to each floor that applies. Only the session's own floor check applies, and it covers only security, data, migration and public-contract work. The maintainer keeps this defect until FU-067 is done; this is not an acceptance by the users of other projects.
- A started session cannot verify that the words that the orchestrator relays are right. A later check does not undo a merge, a push or a post that a wrong relay caused.
- The new check before a push covers only branches with a GitHub profile, and it does not find every kind of record. It can also stop a push for lines that are no record; your approval does not let that push continue, and the commits must change first. It sends the branch name and the repository name to the GitHub API before the scan, also when the push goes to another host. The maintainer accepted the risk of this transfer for this repository only.
- The form `fix-delta`, which reuses review evidence, works only where the pack lies inside the repository of the change. Other projects have two forms: the full review, or reuse when only identities or messages differ (E2).
- In a later turn, the read of a pack reference can need your approval or a new skill call. A denied read stops the work.
- The rule for waiting on background work was tested on one desktop version only, before the interval became shorter.
- The plugin manifests set no `version` (REQ-030); the tag `v0.4.0` marks a reviewed snapshot.
- Cowork: Check for Updates does not switch an installed plugin (inference from maintainer runs). Not verified: a Cowork session in the cloud, a required review or scan, whether pack reads prompt, `dev-retro` (FU-069 items 1 to 4), and the read-back of each subagent dispatch.
- An install that has not been updated since Issue #120 keeps the older `dev-retro` text, which counts a fix of this pack as released when it is merged to `main`. The REQ-026 Notes give a measure for such sessions, with the user as owner.
- A read-back gives the model and effort that the host records, not the effective setting. For a started session, the value can be only the requested value.
- The reviewer agents keep Bash, so their read-only use rests on their instructions. Runtime enforcement of their tool lists is not tested (FU-004).

### Full entries

The detailed entries are in [`CHANGELOG.md`, section `[0.4.0]`](https://github.com/jeffery777/claude-dev-skills/blob/v0.4.0/CHANGELOG.md#040---2026-12-16).

---

繁體中文部分採白話寫作，不主張符合 ASD-STE100。English part: written per ASD-STE100 principles; full conformance not verified.
