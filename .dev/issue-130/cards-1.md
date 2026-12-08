# Issue #130 決策卡片（第 1 組，設計審查之前）

英文部分依 ASD-STE100 原則編寫，未完成完整符合性驗證；繁體中文部分採白話寫作，不主張符合 ASD-STE100。

狀態：已回答（2026-12-08，見〈回答紀錄〉）。依 orchestrator session 的 brief，先由你回答這組卡片，再做獨立設計審查（deep 和安全審查）。審查如果發現要你決定的事，會另外寫成第 2 組卡片。

來源：Issue #130 內文、`.dev/issue-130/plan.md`（下稱 `plan.md`）、`CHANGELOG.md`、`.dev/followups.md`、`docs/requirements/` 的 REQ-018、REQ-026、REQ-030、REQ-031、`skills/dev-core/SKILL.md`、`skills/dev-core/deltas.md`、Issue #126 的計畫和卡片（`.dev/issue-126/`），以及 PR #129 的 merge gate 紀錄（Issue #128 留言 `issuecomment-7502120803`）。行號都是基準 commit `005f3b88c7d1519a76b8a01caae92f1f45a0af2b` 的行號。

回答方式：每張卡片只問一個問題。請用「卡片編號 選項」回答，例如「C1 a，C3 a」。每張卡片的 (a) 是建議的選項。C2 選 (a) 時，還要你在這個 session 親口寫一句接受風險的話（範例在 C2）；「全部照建議」這類總括回答不算數。卡片本身不授權任何動作。merge、建立 tag、建立 Release，都還要你在 orchestrator session 各自另外核准。英文原文是逐字的；換行只為了閱讀。

## 回答紀錄（2026-12-08，使用者在 Issue #130 session 的訊息）

- 使用者的話（使用者在 Issue #130 session 自己的訊息，2026-12-08；不是轉述）：「C1 a，C2 a，C3 a，C4 a，C5 a，C6 a。C2 a：我接受 v0.3.0 在 FU-067 完成前發布：已啟動 session 的 model／effort 沒有讀回 gate，可能仍放寬 pin 住的 Core v0.5.0。」
- 解讀：每張卡片都選 (a)：C1 a、C2 a、C3 a、C4 a、C5 a、C6 a。
- C2 (a) 的風險接受：上面第二句是使用者自己寫、點名風險的句子，符合 C2 的要求（不是總括回答）。原句寫進 `CHANGELOG.md` `[0.3.0]` 的 Issue #130 條目。
- 套用的地方：`plan.md`〈Card answers〉，之後是 node U（`CHANGELOG.md`、`.dev/followups.md`、`.dev/issue-130/release-notes-v0.3.0.md`）。設計審查（node DR）在這之後進行；審查要求的新決定寫成第 2 組卡片。

## 總覽

| 卡片 | 問題 | 建議 |
| --- | --- | --- |
| C1 | 版本號用哪一個？ | (a) `0.3.0` |
| C2 | 要不要帶著 FU-067 的已知缺陷發布？ | (a) 現在發布，寫明缺陷，由你親口接受風險 |
| C3 | `[0.3.0]` 的已知限制清單用哪個版本？ | (a) 完整清單（7 項） |
| C4 | `[0.3.0]` 標題上的日期怎麼定？ | (a) 預定 merge 日；建立前再比一次，不同就停下來問你 |
| C5 | release notes 用哪種語言？ | (a) 中英雙語，中文在前 |
| C6 | tag 用哪一種、用哪個指令建立？ | (a) 輕量 tag，一個指令建立；兩個核准都在指令之前 |

## 名詞

- tagged release：REQ-026 定義的「已發布」：一個名稱像 `v1.2.3` 的 tag，指向 `main` 走得到的 commit；這個 tag 有一個不是草稿（draft）、不是預先發行版（prerelease）、而且有 release notes 的 GitHub Release；這個 tag 的 `CHANGELOG.md` 有 `## [1.2.3]` 段落（`docs/requirements/REQ-026-lessons-skill.md:300-305`）。
- release notes（下稱 notes）：GitHub Release 頁面上的說明文字，給使用者和他們的主管看（REQ-031 Acceptance 4）。
- `[Unreleased]`：`CHANGELOG.md` 裡還沒有發布的改變（`CHANGELOG.md:15`）。release 時，它改名成版本段落。
- Core：`engineering-workflow-core`，本 pack 依照的流程規範。Core pin 是本 pack 內附的 Core 版本，現在是 v0.5.0（`vendor/engineering-workflow-core.lock.json:5-7`）。
- dispatch：主 agent 派出一個子代理（subagent）或子 session 去做一件事。
- 讀回（read-back）：從 host 的紀錄讀出一次 dispatch 實際記錄的 model 和 effort，和要求的值比對。
- DL-049、DL-052：`skills/dev-core/deltas.md` 的兩列（`:72`、`:75`）。DL-049 第 (2) 點只在 merge 前讀回三種 dispatch；Issue #128 的 DL-052 改回「每次 subagent dispatch 都讀回」，取代了 DL-049 第 (2) 點。
- FU-067：`.dev/followups.md:78` 的一列。它追蹤「主 session 讀回它啟動的子 session 的 model 和 effort」的 gate，還沒有做。
- 輕量 tag：只有名字和它指向的 commit，沒有建立者、時間、訊息或簽章。`v0.1.0` 和 `v0.2.0` 都是輕量 tag（`gh api .../git/ref/tags/v0.2.0` 的 `type` 是 `commit`）。
- 附註 tag：一個獨立的 Git 物件，記錄建立者的名字、email、時間與時區和一段訊息，也可以加簽章。
- `M`：release PR 以 squash merge 進 `main` 之後產生的 commit。tag 要指向它。
- UTC：世界協調時間。GitHub 的時間都用 UTC。

## C1：這次 release 的版本號要用哪一個？

回答：(a)。使用者的話：「C1 a，C2 a，C3 a，C4 a，C5 a，C6 a。C2 a：我接受 v0.3.0 在 FU-067 完成前發布：已啟動 session 的 model／effort 沒有讀回 gate，可能仍放寬 pin 住的 Core v0.5.0。」（使用者在 Issue #130 session 自己的訊息，2026-12-08；見〈回答紀錄〉）

- **問題：** 第三次 tagged release 的版本號，用 `0.3.0`、`0.2.1` 還是 `1.0.0`？
- **為什麼要你決定：** REQ-031 沒有版本號規則，由你決定版本（`docs/requirements/REQ-031-release-policy.md:113-115`）。Issue #130 也寫：版本由你用卡片決定。
- **選項：**
  - **(a) `0.3.0`（建議）**
    - 做法：CHANGELOG 標題 `## [0.3.0] - <日期>`；tag `v0.3.0`；Release 標題 `dev-skills v0.3.0`（沿用 `v0.2.0` 的格式）。
    - 結果：版本號第二位（minor）加一，表示規則有改變。
    - 風險：低。
    - 成本：沒有額外工作；Issue #130 的標題已經是 v0.3.0。
  - **(b) `0.2.1`**
    - 做法：上面三處改成 `0.2.1`／`v0.2.1`；Issue #130 的標題和 Done when 也要改（貼文前先掃描）。
    - 結果：版本號第三位（patch）加一，通常表示只有修正。
    - 風險：讀者可能以為只是小修正，沒注意到 R-DEL-2 的讀回規則變了（推論）。
    - 成本：多一次 Issue 更新。
  - **(c) `1.0.0`**
    - 做法：上面三處改成 `1.0.0`／`v1.0.0`；Issue 也要改。
    - 結果：宣告公開介面穩定（Semantic Versioning 的慣例；這次沒有讀原文，推論）。
    - 風險：pack 還有已知缺陷（C2）和未驗證項目（FU-069、FU-004），宣告穩定過早（推論）。
    - 成本：多一次 Issue 更新。
- **建議：** (a)。理由：這次是一條安全規則（R-DEL-2）的改變，不只是修正；`v0.1.0` 到 `v0.2.0` 也是因為規則改變而升 minor（Issue #126 卡片 C1 (a)）。Issue #130 引用的 release 評估也建議 `0.3.0`（轉述）。
- **如果你不決定：** node U 不能寫標題和 notes。/ 設計審查可以先用 `0.3.0` 進行。
- **證據：**
  - 事實：`CHANGELOG.md:5`（採用 Semantic Versioning）；REQ-031 `:31`、`:113-115`（沒有版本號規則）；`git log --oneline v0.2.0..main` 只有 `005f3b8`（Issue #128）。
  - 推論：Semantic Versioning 在 `0.y.z` 階段沒有穩定承諾，minor 加一表示有實質改變。

## C2：要不要帶著 FU-067 的已知缺陷發布 `v0.3.0`？

回答：(a)。使用者的話：「C1 a，C2 a，C3 a，C4 a，C5 a，C6 a。C2 a：我接受 v0.3.0 在 FU-067 完成前發布：已啟動 session 的 model／effort 沒有讀回 gate，可能仍放寬 pin 住的 Core v0.5.0。」（使用者在 Issue #130 session 自己的訊息，2026-12-08；見〈回答紀錄〉）

- **問題：** `v0.3.0` 要不要現在發布，並寫明「pack 還沒有對已啟動 session 的 model／effort 讀回 gate」這個已知缺陷？
- **為什麼要你決定：**
  - 這個缺陷在 Core #41 的讀法下，表示這部分不符合 pin 住的 Core v0.5.0（推論；`CHANGELOG.md:45-55`）。`skills/dev-core/deltas.md:4-5` 寫明放寬 Core 一律是缺陷。
  - 你在 Issue #128 已經親口接受過這個風險（卡片 I128-C3 (a)，原話：「C3 a：我接受 child session 的 model／effort 在 FU-067 完成前可能仍放寬 Core 的風險。」，`CHANGELOG.md:28`）。那次接受的是 `main` 上的狀態。tagged release 會把這個狀態標成「審查過的快照」公開給其他使用者，所以這次 release 要你再明確接受一次。這沿用 Issue #126 卡片 C2 的做法：帶著已知的 Core 落差發布，要你親口接受。
  - orchestrator 的 brief 也要求：需要明確接受風險的卡片，要你在這個 session 親口說，總括回答不算。
- **選項：**
  - **(a) 現在發布，寫明缺陷，由你親口接受風險（建議）**
    - 做法：`[0.3.0]` 的已知限制和 notes 寫明這個缺陷（C3 的第 4 項），並寫「The maintainer explicitly accepted this risk for this release (card C2 (a) of Issue #130).」。你的原話引用在 CHANGELOG 的 Issue #130 條目。
    - 你需要寫的句子（範例，可以用自己的話，但要點名這個風險）：「C2 a：我接受 v0.3.0 在 FU-067 完成前發布：已啟動 session 的 model／effort 沒有讀回 gate，可能仍放寬 pin 住的 Core v0.5.0。」
    - 結果：Issue #128 的規則收緊（每次 subagent dispatch 都讀回）成為 released；`[0.2.0]` 的 DL-049 限制不再適用。
    - 風險：使用者裝到的 tag 仍有 session 部分的落差；只靠 notes 告知。
    - 成本：沒有額外工作。
  - **(b) 等 FU-067 做完再發布**
    - 做法：這個 Issue 先停。FU-067 是 `strict` 工作，還沒開始設計（`.dev/followups.md:78`）。
    - 結果：發布時沒有這個缺陷。
    - 風險：在這之前，Issue #128 的安全規則收緊沒有被任何 tag 包含，依 REQ-026 不算 released；`dev-retro` 會一直把相關教訓壓著（推論）。`v0.2.0` 的使用者仍停在 DL-049 較窄的讀回。
    - 成本：release 延後到 FU-067（以及排在前面的 Issue #123）之後，時間未知。
  - **(c) 現在發布，不寫這個缺陷（不建議）**
    - 做法：已知限制只寫其他項目。
    - 結果：notes 較短。
    - 風險：notes 暗示符合 Core，但實際上 session 部分可能放寬 Core；違反 REQ-031 Acceptance 4「寫出已知限制」。
    - 成本：沒有。
- **建議：** (a)。理由：這次 release 的主要價值是把「每次 subagent dispatch 都讀回」這條安全收緊變成 released；它比 `v0.2.0` 嚴格，剩下的落差（session 部分）已經在 `main` 上公開寫明，也有你在 Issue #128 的接受。等 FU-067 會讓這個收緊一直不算發布。
- **如果你不決定：** node U 不能寫已知限制的最後文字，merge gate 也不會通過。/ 設計審查可以先依 (a) 進行。
- **證據：**
  - 事實：`CHANGELOG.md:22-55`（Issue #128 的兩個條目，含已知缺陷和你的原話）；`skills/dev-core/deltas.md:75`（DL-052）；PR #129 的 merge gate 紀錄「Residual risks (accepted or disclosed): until FU-067 is done the pack has no read-back gate for a started session (card I128-C3 (a), the maintainer's decision, not an acceptance by users of other projects)」（Issue #128 留言 `issuecomment-7502120803`）；Issue #126 卡片 C2 (a)（`.dev/issue-126/cards-1.md` 〈C2〉）。
  - 推論：Core #41 的讀法下，session 部分不符合 v0.5.0；(b) 的延後時間。
  - 未驗證：沒有。

## C3：`[0.3.0]` 開頭段的已知限制清單要用哪個版本？

回答：(a)。使用者的話：「C1 a，C2 a，C3 a，C4 a，C5 a，C6 a。C2 a：我接受 v0.3.0 在 FU-067 完成前發布：已啟動 session 的 model／effort 沒有讀回 gate，可能仍放寬 pin 住的 Core v0.5.0。」（使用者在 Issue #130 session 自己的訊息，2026-12-08；見〈回答紀錄〉）

- **問題：** `[0.3.0]` 的開頭段（取代 `CHANGELOG.md:17-18` 的 pin 句子）要列哪些已知限制？notes 的〈已知限制〉是它的簡短版。
- **為什麼要你決定：** 已知限制是公開給使用者的承諾範圍。Issue #130 的 Scope 列出了應包含的項目；寫法和取捨（例如要不要把審查的 NIT 也列進去）由你決定。
- **選項：**
  - **(a) 完整清單，7 項（建議）**
    - 做法：開頭段逐字如下（`<date>` 依 C4；C2 不是 (a) 時，刪掉第 4 項最後一句）：

      ```markdown
      The third tagged release (tag `v0.3.0`). It follows
      `engineering-workflow-core` v0.5.0, the pin in
      `vendor/engineering-workflow-core.lock.json`. The pin did not change
      after `v0.2.0`. Where two entries differ, the entry of the later merged
      change supersedes the earlier one. Known limits:

      - The plugin manifests set no `version` (REQ-030). In Claude Code, an
        install that does not pin a tag or branch follows the commits of
        `main` and gets the latest `main` at its next update (official Claude
        Code plugin docs). The tag `v0.3.0` marks a reviewed snapshot.
      - In Cowork, Check for Updates updates the marketplace but does not
        switch an installed plugin (inference from maintainer runs; FU-069
        item 5). The known way to get a new commit in Cowork is Check for
        Updates, then an uninstall and an install of `dev-skills` from the
        same marketplace (README; REQ-030). A reinstall installs the current
        HEAD of the marketplace copy, not a tag (inference from a maintainer
        run, relayed; FU-069). Not verified in Cowork (FU-069 items 1 to 4):
        a Cowork session in the cloud, a required review or scan, whether
        pack reads prompt, and `dev-retro`.
      - An install that has not been updated since Issue #120 keeps the
        older `dev-retro` text, which counts a fix of this pack as released
        when it is merged to `main`. The REQ-026 Notes give a measure for
        such sessions, with the user as owner. An install that has not been
        updated since Issue #128 keeps DL-049 item (2), which reads back the
        model and effort of only three kinds of dispatch before a merge.
      - No read-back gate for a started session (FU-067). The main agent
        reads back every subagent dispatch (DL-052), but this pack has no
        read-back gate yet for the model and effort of a session that the
        main agent starts. Under the reading of
        `jeffery777/engineering-workflow-core#41`, that part does not conform
        to the pinned Core v0.5.0 (inference; the Issue #128 entries below).
        Until FU-067 is done, only the started session's own floor check
        applies, and it covers only work under the floor; the main agent
        tells the user before such a session starts. The maintainer
        explicitly accepted this risk for this release (card C2 (a) of
        Issue #130).
      - When the main agent reads a started session's model and effort with
        the host's session tool, the value can be the requested value and
        not the effective one (residual risk in the PR #129 merge gate
        record).
      - `jeffery777/engineering-workflow-core#41` is on the `main` branch of
        Core and in no Core release; this release keeps the pin v0.5.0. The
        DL-049 limit of `[0.2.0]` no longer applies: DL-052 supersedes
        DL-049 item (2) (Issue #128).
      - The reviewer agents keep Bash, so their read-only use rests on their
        instructions, in Claude Code and in Cowork. Runtime enforcement of
        their tool lists is not tested (FU-004).
      ```

    - 結果：使用者不用回頭看 `[0.2.0]` 就知道所有限制；第 1、2、7 項沿用 `[0.2.0]` 的原文；第 3 項多一句 Issue #128 之前的舊安裝；第 4、5、6 項是新的。
    - 風險：開頭段較長。
    - 成本：沒有額外工作。
  - **(b) 只列改變的限制**
    - 做法：只列 (a) 的第 4、5、6 項，再加一句「The other known limits of `[0.2.0]` still apply.」。
    - 結果：開頭段短。
    - 風險：讀 notes 的人要再去看 `[0.2.0]`；REQ-031 要求 notes 寫出已知限制，跳轉會讓 notes 不完整（推論）。
    - 成本：沒有。
  - **(c) (a) 再加上審查的兩個 NIT**
    - 做法：(a) 的 7 項，再加一項：session 規則沒有限定只查那一個 session，用列表型的工具會把其他 session 的資料帶進本機 context（SEC129-01）。MR129-01 是紀錄裡的依據說明問題，不影響使用者，不列。
    - 結果：公開更多細節。
    - 風險：SEC129-01 是本機、agent 出錯的情況，R-REV-9 掃描仍會擋住紀錄和公開文字；放進 release 的已知限制可能讓讀者誤以為有資料外洩（推論）。
    - 成本：沒有。
- **建議：** (a)。理由：Issue #130 的 Scope 列出的已知限制，(a) 全部涵蓋（FU-067 缺陷、session 工具的值可能是要求值、Core #41 不在任何 Core release、FU-004、FU-069 第 1 到 4 項、Issue #120 之前的安裝、DL-049 限制已被取代）；兩個 NIT 依 merge gate 紀錄放進 FU-067 的備註（`plan.md` D4），不在使用者層級。
- **如果你不決定：** node U 不能寫開頭段和 notes 的〈已知限制〉。/ 設計審查可以先依 (a) 進行。
- **證據：**
  - 事實：`CHANGELOG.md:59-105`（`[0.2.0]` 的開頭段和 5 項限制）；`:83-102`（DL-049 那一項）；`skills/dev-core/deltas.md:75`（DL-052 取代 DL-049 第 (2) 點）；`skills/dev-core/references/model-effort-readback.md:522`（「A recorded value is not the effective value」）；PR #129 merge gate 紀錄的 Residual risks 與 MR129-01、SEC129-01（Issue #128 留言 `issuecomment-7502120803`）；Core 最新 release 仍是 v0.5.0（`gh release list --repo jeffery777/engineering-workflow-core`，2026-12-08）。
  - 推論：Issue #128 之前的安裝仍是 DL-049 第 (2) 點（依 Issue #120 那一項的同樣機制推論）。
  - 未驗證：「session 工具的值可能是要求值」只有 merge gate 紀錄寫到，本 session 沒有實測 host 的 session 工具。

## C4：`[0.3.0]` 標題上的日期怎麼定？

回答：(a)。使用者的話：「C1 a，C2 a，C3 a，C4 a，C5 a，C6 a。C2 a：我接受 v0.3.0 在 FU-067 完成前發布：已啟動 session 的 model／effort 沒有讀回 gate，可能仍放寬 pin 住的 Core v0.5.0。」（使用者在 Issue #130 session 自己的訊息，2026-12-08；見〈回答紀錄〉）

- **問題：** 日期寫成預定 merge 的那一天（UTC），orchestrator 同一天 merge、建 tag、建 Release；日子不一樣時要怎麼處理？
- **為什麼要你決定：** 日期會寫進 tag 指向的內容。tag 建好之後內容不能改；要改只能移動 tag，而移動 tag 是破壞性操作。REQ-026 和 REQ-031 沒有日期規則；Keep a Changelog 格式要日期（REQ-018）。
- **選項：**
  - **(a) 寫預定 merge 日；建立前再比一次，不一樣就停下來問你（建議）**
    - 做法：
      - node U 把預定 merge 的 UTC 日期寫進 CHANGELOG 標題和 notes 連結的錨點（`#030---<date>`）。如果 commit 前日期已經過了，主 agent 先改日期，並做一次 narrow 確認審查（R-REV-4）。
      - orchestrator 在你核准之後、建立指令之前，比較 `M` 上的標題日期和當下的 UTC 日期（`plan.md` D6 第 5 步）。一樣就繼續；不一樣就停下來問你：開一個小的修正 PR（同時改標題和錨點，所有掃描和核准改綁到新的 `M`），或接受差異（日期代表內容定稿那天）。
      - 這個比較在 tag 還不存在時做（Issue #126 的教訓）。建立之後讀回時，如果 Release 的 `publishedAt` 日期和標題不同（剛好跨過 UTC 午夜），就停下來回報；tag 一律不自動移動。
    - 結果：大多數情況下，日期等於 Release 的發布日。
    - 風險：審查或核准跨過 UTC 午夜時，要多做一次決定。
    - 成本：日子一樣時沒有額外成本；修正 PR 要再跑一輪審查和 merge。
  - **(b) 同 (a)，但日子不一樣時一律開修正 PR，不問你**
    - 做法：同 (a)，建立前發現不一樣就直接走修正 PR（只在 tag 還不存在時）。
    - 結果：日期一定等於發布日（跨午夜的情況除外）。
    - 風險：同 (a)。
    - 成本：日子不一樣時一定多一個 PR。
  - **(c) 同 (a)，但日子不一樣時直接繼續，不問你**
    - 做法：建立前不比日期；日期的意思是「內容定稿那天」。
    - 結果：步驟最少。
    - 風險：CHANGELOG 的日期可能早於 Release 的發布日，和 `v0.1.0`、`v0.2.0`（兩者都是同一天）不一致。
    - 成本：沒有。
  - **(d) 標題不寫日期：`## [0.3.0]`**
    - 做法：標題只寫版本；錨點變成 `#030`（推論，未驗證）。
    - 結果：REQ-026 仍成立（它只要求一行以 `## [0.3.0]` 開頭）。
    - 風險：不符合 Keep a Changelog（REQ-018），也和前兩版不一致。
    - 成本：沒有。
- **建議：** (a)。理由：沿用 `v0.2.0` 實際用過、也成功的做法（`CHANGELOG.md:57` 的日期 2026-12-03 等於 Release 的發布日 2026-12-03T09:40:50Z），並保留由你決定的那一步。
- **如果你不決定：** 最後一次 commit 前不能定稿日期，node G 停住。/ node U 可以先用預定日期寫。
- **證據：**
  - 事實：`CHANGELOG.md:57`；`gh release view v0.2.0` 的 `publishedAt` 是 2026-12-03T09:40:50Z；immutable releases 在 2026-12-08 是關閉的（`gh api repos/jeffery777/claude-dev-skills/immutable-releases` 回 `{"enabled":false,"enforced_by_owner":false}`），所以移動 tag 做得到但具破壞性；Issue #126 卡片 C6 (a)（`.dev/issue-126/cards-1.md`）。
  - 推論：GitHub 給標題的 id 是 `user-content-030---<date>`（依 `[0.2.0]` 的形式推論，D6 第 7 步讀回確認）。

## C5：release notes 用哪種語言？

回答：(a)。使用者的話：「C1 a，C2 a，C3 a，C4 a，C5 a，C6 a。C2 a：我接受 v0.3.0 在 FU-067 完成前發布：已啟動 session 的 model／effort 沒有讀回 gate，可能仍放寬 pin 住的 Core v0.5.0。」（使用者在 Issue #130 session 自己的訊息，2026-12-08；見〈回答紀錄〉）

- **問題：** `v0.3.0` 的 notes 用中英雙語（中文在前）、只用英文，還是只用中文？
- **為什麼要你決定：** REQ-031 只規定 notes 的內容，沒有規定語言；notes 的讀者是你的使用者和主管。
- **選項：**
  - **(a) 中英雙語，中文在前（建議）**
    - 做法：和 `v0.2.0` 相同：`## 繁體中文`、`## English` 兩部分，內容一致，最後一行說明寫作風格。
    - 結果：兩種讀者都能讀。
    - 風險：兩種語言可能不一致；node R 逐項比對。
    - 成本：寫兩次、審兩次。
  - **(b) 只用英文**
    - 做法：只有 English 部分。
    - 結果：較短，和 CHANGELOG 同語言。
    - 風險：中文讀者要自己讀英文。
    - 成本：較低。
  - **(c) 只用中文**
    - 做法：只有繁體中文部分。
    - 結果：較短。
    - 風險：repository 其他公開文字是英文（README 例外，是雙語）；英文讀者看不懂。
    - 成本：較低。
- **建議：** (a)。理由：和 README（雙語）、`v0.2.0` 的 notes 一致（`.dev/issue-126/release-notes-v0.2.0.md`，Issue #126 卡片 C8 (a)）。
- **如果你不決定：** node U 不能寫 notes。/ CHANGELOG 和 FU-067 可以先寫。
- **證據：**
  - 事實：`.dev/issue-126/release-notes-v0.2.0.md`（中文在前，英文在後）；REQ-031 Acceptance 4（`docs/requirements/REQ-031-release-policy.md`）。

## C6：tag 要用哪一種、用哪個指令建立？

回答：(a)。使用者的話：「C1 a，C2 a，C3 a，C4 a，C5 a，C6 a。C2 a：我接受 v0.3.0 在 FU-067 完成前發布：已啟動 session 的 model／effort 沒有讀回 gate，可能仍放寬 pin 住的 Core v0.5.0。」（使用者在 Issue #130 session 自己的訊息，2026-12-08；見〈回答紀錄〉）

- **問題：** `v0.3.0` 照 `v0.2.0` 的做法，用 `gh release create --target <M>` 一個指令建立輕量 tag 和 Release；先建輕量 tag 再建 Release；還是建附註 tag？
- **為什麼要你決定：** 附註 tag 會公開建立者的名字、email 和時區；加簽章還會公開簽章金鑰的身分，這要你決定（`skills/dev-core/references/push-scan.md` 第 5 步）。tag 和 Release 各自要你核准（Issue #130 Scope），一個指令同時建兩者，兩個核准的時間點也要你定。
- **核准時列出的內容（所有選項相同）：** 核准 tag 時，列出 tag 名稱 `v0.3.0` 和完整的 `M`。核准 Release 時，列出 Release 標題、notes 的 SHA-256 和 tag 名稱。
- **選項：**
  - **(a) 輕量 tag，一個指令建立；兩個核准都在指令之前（建議）**
    - 做法：orchestrator 在執行前同時問你 tag 和 Release 的核准，任何一個不核准就不執行。兩個都核准、建立前檢查也通過之後，執行 `gh release create v0.3.0 --repo jeffery777/claude-dev-skills --target <M> --title '<掃描過的標題>' --notes-file <notes 檔>`。不用 `--generate-notes`、`--notes-from-tag`、`--notes`、`--draft`、`--prerelease`。
    - 結果：tag 只有名字和 `M`，和 `v0.1.0`、`v0.2.0` 一樣。
    - 風險：tag 和 Release 一起建立，不能只建其中一個。
    - 成本：最低；`v0.2.0` 實際用過。
  - **(a2) 輕量 tag，先建 tag，再建 Release**
    - 做法：你先核准 tag，orchestrator 用 GitHub API 建立指向 `M` 的輕量 tag 並讀回；你再核准 Release，在這個 tag 上建 Release。
    - 結果：兩個核准在時間上分開。
    - 風險：本專案沒有實測過先建 tag；你不核准 Release 時，tag 已存在而沒有 Release，保留或刪除要你決定（刪除是破壞性操作）。
    - 成本：多一步和一次讀回；步驟要在你回答後另外寫並審查。
  - **(b) 附註 tag，不簽章**
    - 做法：在本機建立附註 tag，經過 push 掃描（含建立者和訊息），你核准後推上去，再核准並建立 Release。
    - 結果：tag 帶訊息和建立時間。
    - 風險：建立者的名字、email、時區會公開；步驟多。
    - 成本：多一次 push 掃描和 push；步驟要另外寫並審查。
  - **(c) 附註 tag，加簽章**
    - 做法：同 (b)，加簽章。
    - 結果：別人可以驗證 tag 是誰建立的。
    - 風險：公開簽章金鑰的身分；push 掃描會把簽章列成要你決定的 finding。
    - 成本：比 (b) 多一次決定，也要簽章設定。
- **建議：** (a)。理由：REQ-026 不要求附註 tag；(a) 不公開任何個人身分資訊，步驟最少，`v0.2.0` 用過且讀回全部通過；兩個核准仍各自問你，只是都在指令之前。
- **如果你不決定：** orchestrator 不能建立 tag 和 Release（node T）。/ 這個 session 到 PR 為止都不受影響。
- **證據：**
  - 事實：`gh api repos/jeffery777/claude-dev-skills/git/ref/tags/v0.2.0` 的 `type` 是 `commit`（輕量 tag）；REQ-026 的條件（`docs/requirements/REQ-026-lessons-skill.md:300-305`）；Issue #126 卡片 C10 (a) 和 `.dev/issue-126/plan.md` D6。
  - 推論：tag 已存在時 `--target` 不起作用，所以建立前要確認 tag 不存在（D6 第 5 步）。

## 給你參考，不需要決定

- README 不改：它只把 `v0.1.0` 當測試事實或 tag 的例子，沒有寫 `v0.2.0`；Issue #130 的 Scope 也沒有列 README（`plan.md` D3）。
- FU-067 加上 MR129-01 和 SEC129-01 的備註：英文原文在 `plan.md` D4。這是 Issue #130 的 Scope，merge gate 紀錄也寫明要加，不需要卡片。
- notes 的升級步驟沿用 `v0.2.0` 的文字（Issue #126 卡片 C9 (a)，你當時回答「全部照建議」），只把 `v0.2.0` 換成 `v0.3.0`；Claude Code 的兩個指令仍標明「沒有實測」。
- CHANGELOG 新增一個 Issue #130 條目，補上 Issue #128 改到的專案紀錄（REQ-007、REQ-009、REQ-011、log、D-033、tests），草稿在 `plan.md` D2。
- 這個 session 停在 PR 卡片；merge、tag、Release 由 orchestrator session 在你逐項核准後執行。
