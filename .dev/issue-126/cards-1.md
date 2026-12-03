# Issue #126 決策卡片（第 1 組，設計審查第 3 輪修正後；已回答）

英文部分依 ASD-STE100 原則編寫，未完成完整符合性驗證；繁體中文部分採白話寫作，不主張符合 ASD-STE100。

狀態：已回答（2026-12-03，見〈回答紀錄〉；回答由 node U 的 `dev-implementer` 記錄）。dispatch P1 寫成，dispatch P2、P3、P4 依設計審查第 1、2、3 輪修正（2026-12-03）。審查紀錄在 `.dev/issue-126/reviews/design-round-1.md`、`design-round-2.md` 和 `design-round-3.md`。第 3 輪的修正不再另做確認，直接交給你回答；這些修正會在 node R（實作的 deep review 和 Security Diff Scan，涵蓋要 commit 的 `.dev/issue-126/` 紀錄）確認，在任何 commit 或 push 之前（R-REV-4）。

來源：Issue #126 內文、`.dev/issue-126/plan.md`（下稱 `plan.md`）、`CHANGELOG.md`、`README.md`、`.dev/followups.md`、`docs/requirements/` 的 REQ-005、REQ-018、REQ-026、REQ-030、REQ-031、`skills/dev-core/SKILL.md`、`skills/dev-core/deltas.md`、`skills/dev-gate/SKILL.md`、Issue #114 的卡片和設計審查紀錄，以及 `jeffery777/engineering-workflow-core` 的 Issue #40 與 PR #41（只讀）。行號都是基準 commit `d1f657fb42a9263aa6b61d3788ba485e1db52e79` 的行號。

回答方式：每張卡片只問一個問題，各有自己的回答欄。請逐張回答，格式是「卡片編號 選項」，例如「C1 a，C2 a，C3-1 a」。每張卡片的 (a) 是建議的選項。卡片本身不授權任何動作，只有你的回答算數。merge、建立 tag、建立 Release，都還要你在 orchestrator session 各自另外核准。英文原文是逐字的；換行只為了閱讀，寫進檔案時依該檔案原本的格式（例如 `.dev/followups.md` 的表格欄位是一行）。

## 回答紀錄（2026-12-03，使用者在 Issue #126 session 的訊息）

- 使用者的話（使用者在 Issue #126 session，也就是派出 node U 這次 `dev-implementer` 的 main session，自己的訊息，2026-12-03；不是 orchestrator session 轉述的；這次的 `dev-implementer` 沒有讀到原始訊息，原文由 main session 的 brief 給出，未驗證）：「全部照建議」
- 這句話回答的問題（main session 的 brief）：「C1–C11 全部照建議的 (a) 回答嗎？」
- 解讀（main session 的 brief）：每張卡片都選 (a)：C1 a、C2 a、C3-1 a、C3-2 a、C4 a、C5 a、C6 a、C7 a、C8 a、C9 a、C10 a、C11 a。
- C2 (a) 的延後（`Deferred`）欄位假設 C3-1 (a) 和 C3-2 (a)（設計審查 DR3-001）。兩張都選 (a)，所以不用在 node U 之前再問 C2。
- C2 (a) 的風險由你明確接受，原句寫進 `CHANGELOG.md` `[0.2.0]` 的 Issue #126 條目（"The user explicitly accepted this risk (card C2 (a)): …"）。
- C11 (a)：node G 之前，由你把 Issue #126 的主 session 的 effort 切到 `high` 以上；之後的回合由主 session 的 floor check 確認。這次的 `dev-implementer` 沒有做這個切換，也沒有確認它。
- 套用的地方：`CHANGELOG.md`、`README.md`、`.dev/followups.md`（FU-067、FU-027）、`.dev/issue-126/release-notes-v0.2.0.md`、`plan.md`〈Card answers〉、`reviews/design-round-1.md`（DR-001、DR-003 的處置）。

## 總覽（索引）

MUST-FIX、merge gate、Merge Review 等詞的白話說明在下一節〈名詞〉。

| 卡片 | 問題 | 建議 |
| --- | --- | --- |
| C1 | 版本號用哪一個？ | (a) `0.2.0` |
| C2 | DL-049 第 (2) 點可能放寬了 Core v0.5.0，這次 release 怎麼處理？（審查評為 MUST-FIX；沒回答前 merge gate 不會通過） | (a) 現在發布，寫明「可能放寬」，由你明確接受這個風險；這個 finding 記為延後（Deferred）到 FU-067 |
| C3-1 | FU-067 要不要判定觸發條件已經成立？ | (a) 記錄事實和兩種讀法，判定成立（推論） |
| C3-2 | FU-067 的下一步是什麼？ | (a) release 之後開新的 strict Issue，FU-067 維持 Open |
| C4 | `[0.2.0]` 的開頭段用哪段文字？ | (a) 完整的已知限制清單 |
| C5 | REQ-031 要不要移到 `### Added`？ | (a) 不移動 |
| C6 | `[0.2.0]` 的日期怎麼定？ | (a) 預定 merge 日；建立前再比一次，不同就停下來問你 |
| C7 | README 怎麼寫出 `v0.1.0`？ | (a) 只換兩個片語 |
| C8 | notes 用哪種語言？ | (a) 中英雙語，中文在前 |
| C9 | notes 裡 Claude Code 的升級步驟怎麼寫？ | (a) 給指令，標明未實測；所有選項共用一段「會裝到最新 `main`」的說明 |
| C10 | tag 用哪一種、用哪個指令建立？ | (a) 輕量 tag，一個指令建立；兩個核准都在指令之前；其他選項的步驟在你回答後再寫並審查 |
| C11 | node G（commit、push、開 PR）由誰執行？ | (a) 你把這個 session 的 effort 調到 `high` 以上 |

## 名詞

- MUST-FIX：審查 finding 最高的嚴重等級。它會擋住 merge，要修好，或由你決定怎麼處理（R-REV-3，`skills/dev-core/SKILL.md:114`）。
- merge gate：merge 之前的最後檢查（`dev-gate`）。有未處理的 MUST-FIX，或有還沒決定的「需要你決定」，它就不會通過（`skills/dev-gate/SKILL.md:73-76`）。
- Merge Review：merge 之前，由執行 merge 的 session（這次是 orchestrator session）派出的獨立審查，看的是從 base 到要 merge 的 head 的完整範圍（`dev-gate` 第 3 步，`skills/dev-gate/SKILL.md:60-72`）。
- tag：Git 裡指向一個 commit 的名字，例如 `v0.1.0`。
- 輕量 tag（lightweight tag）：只有名字和它指向的 commit。它沒有建立者、日期、訊息或簽章。`v0.1.0` 是輕量 tag（`git cat-file -t v0.1.0` 顯示 `commit`）。
- 附註 tag（annotated tag）：一個獨立的 Git 物件。它記錄建立者（tagger）的名字、email、時間與時區，以及一段訊息，也可以加上簽章。
- GitHub Release：GitHub 上掛在一個 tag 上的發行頁面。它有標題和發行說明（release notes，下稱 notes）。
- squash merge：GitHub 把一個 PR 的所有修改合成一個新的 commit，放到 `main` 上。
- `M`：release PR 以 squash merge 進 `main` 之後產生的那一個 commit。tag 要指向它。
- Keep a Changelog：CHANGELOG 的一種公開寫法慣例：每個版本一段，標題寫版本和日期，條目依種類（例如 Added、Changed、Fixed）分組。本專案依照它（`CHANGELOG.md:4`，REQ-018）。
- Semantic Versioning（SemVer）：版本號寫成三段數字 X.Y.Z 的公開慣例，依改變的種類決定加哪一段。本專案採用它（`CHANGELOG.md:5`）。這次沒有讀取它的原文。
- Core：`engineering-workflow-core`，三個 dev-skills 專案共用的流程規範。Core pin 是這個 pack 內附（vendor）的 Core 版本，現在是 v0.5.0（`vendor/engineering-workflow-core.lock.json:5-6`）。
- dispatch：主 agent 派出一個子代理（subagent）或子 session 去做一件事。
- 讀回（read-back）：從 host 的紀錄讀出一次 dispatch 實際記錄的 model 和 effort。
- DL-049：`skills/dev-core/deltas.md` 的一列。它的第 (2) 點規定：merge 之前只讀回三種 dispatch 的 model 和 effort，其他 dispatch 都記成 `unknown`。它的類型標成 `tighten`，意思是「比 Core 嚴格」（`deltas.md:72`）。
- Reading A／Reading B：Core #40 提出的兩種讀法。Reading A：每一次 dispatch 都是一次「操作」，每次都要依證據核對它的 model 和 effort。Reading B：核對是接口的責任，「只查本次操作相關」限制範圍，所以可以只查部分 dispatch，其他記成 `unknown`。
- FU-067：`.dev/followups.md` 的一列。它追蹤「主 session 讀回它啟動的子 session 的 model 和 effort」這件事。
- work floor：R-DEL-2 對安全、資料、遷移和公開契約工作的最低設定：tier 3 以上的 model，effort `high` 以上（`skills/dev-core/SKILL.md:172`）。
- UTC：世界協調時間。GitHub 的時間都用 UTC 表示（時間結尾的 `Z`）。

## C1：這次 release 的版本號要用哪一個？

回答：(a)。使用者的話：「全部照建議」（使用者在 Issue #126 session 自己的訊息，2026-12-03；見〈回答紀錄〉）

- **問題：** 第二次 tagged release 的版本號，用 `0.2.0`、`0.1.1` 還是 `1.0.0`？
- **為什麼要你決定：** REQ-031 沒有版本號規則；它寫明由你決定版本（`docs/requirements/REQ-031-release-policy.md:113-115`，Issue #120 卡片 C3-3 (a)）。Issue #126 也寫「the user decides the version with the design-review cards」。
- **選項：**
  - **(a) `0.2.0`（建議）**
    - 做法：CHANGELOG 標題寫 `## [0.2.0] - <日期>`；tag 是 `v0.2.0`；Release 標題是 `dev-skills v0.2.0`（沿用 `v0.1.0` 的標題格式）。
    - 結果：版本號的第二位（minor）加一，表示規則有改變。
    - 風險：低。
    - 成本：沒有額外工作；Issue #126 的標題已經是 v0.2.0。
  - **(b) `0.1.1`**
    - 做法：上面三處都改成 `0.1.1`／`v0.1.1`。Issue #126 的標題也要改（貼文前先掃描）。
    - 結果：版本號的第三位（patch）加一。這通常表示只有修正。
    - 風險：讀者可能以為只是小修正，沒注意到 `dev-retro` 的規則變了（推論）。
    - 成本：多一次 Issue 標題更新。
  - **(c) `1.0.0`**
    - 做法：上面三處都改成 `1.0.0`／`v1.0.0`。Issue #126 的標題也要改。
    - 結果：表示公開的介面已經穩定。
    - 風險：FU-004、FU-067、FU-069 第 1 到 4 項都還沒完成；C2 的問題也還沒解決；現在宣稱穩定沒有依據（推論）。
    - 成本：多一次 Issue 標題更新。
- **建議：** (a)。理由：這次出貨的內容改了 `skills/dev-retro/SKILL.md` 的規則文字。公開 repository 裡 skill pack 規則文字的修改都算對外契約（R-RIG-1，`skills/dev-core/SKILL.md:81`）。所以這次不只是文件修正。專案採用 Semantic Versioning（`CHANGELOG.md:5`），版本還在 `0.y.z`。
- **如果你不決定：** CHANGELOG 標題、notes 和 tag 名稱都不能定稿，node U 停住。/ 其他卡片可以先回答。
- **證據：**
  - 事實：`git diff --stat v0.1.0 d1f657fb42a9263aa6b61d3788ba485e1db52e79` 顯示，出貨的檔案只有 `README.md`（12 行）和 `skills/dev-retro/SKILL.md`（新增 38 行、刪除 4 行）；`skills/dev-core`、`agents/`、`scripts/`、`.claude-plugin/`、`vendor/` 都沒有改。`dev-retro` 的新規則：本 pack 的修正，要等一個 tagged release 包含它才算 released；發布本 pack 安全問題的教訓之前，agent 要給你證據，並等你本人確認（`skills/dev-retro/SKILL.md`〈Word-for-word review and posting〉）。`v0.2.0` 符合 REQ-026 的 tag 名稱格式 `v[0-9]+\.[0-9]+\.[0-9]+`（`docs/requirements/REQ-026-lessons-skill.md:301-302`）。
  - 推論：`0.1.1` 會低估規則的改變；`1.0.0` 會宣稱穩定。
  - 未驗證：SemVer 2.0.0 的原文這次沒有讀取（`CHANGELOG.md:5` 有連結）。orchestrator 2026-12-02 的 release 評估建議 `0.2.0`（Issue #126 內文轉述；這次沒有讀評估本身）。

## C2：DL-049 第 (2) 點可能放寬了 Core v0.5.0，這次 release 要怎麼處理？

回答：(a)。DR-001 記為延後（`Deferred`）到 FU-067；你明確接受這個風險。使用者的話：「全部照建議」（使用者在 Issue #126 session 自己的訊息，2026-12-03；見〈回答紀錄〉）

- **問題：** 現在就發布 v0.2.0，寫明「DL-049 第 (2) 點可能放寬了 pin 住的 Core v0.5.0」並由你明確接受這個風險；先改 DL-049 再發布；不寫這一點就發布；還是先問 Core？
- **為什麼要你決定：**
  - 設計審查（deep）把這一點評為 MUST-FIX。規則說：不確定是否放寬了 Core 的義務時，評 MUST-FIX（R-REV-3，`skills/dev-core/SKILL.md:114`）。主 agent 把它歸為「需要你決定」。
  - 對 merge 的影響：這張卡片沒有回答之前，merge gate 不會通過。`dev-gate` 第 4 步寫明：未解決的 MUST-FIX，或還沒決定的「需要你決定」，都會擋住 gate（`skills/dev-gate/SKILL.md:73-76`）。修改 DL-049 不在 Issue #126 的範圍內（Scope 的「Out: Issue #123 and other rule changes」），所以依 R-REV-3，這個 blocker 要等你決定（`skills/dev-core/SKILL.md:112`）。
  - 規則寫明 "Relaxing Core is always a defect."（`skills/dev-core/deltas.md:4-5`）。帶著可能的缺陷發布，是風險和時機的取捨，只有你能決定。
- **兩種讀法（並列）：**
  - **讀法 1：DL-049 第 (2) 點可能放寬了 pin 住的 v0.5.0。**
    - #40 問的是 v0.5.0 現有兩句（`contracts/workflow.md:47`、`:57`）在委派工作上的本意："Which reading does Core intend for delegated work?"（Core #40 內文）。
    - #41 在 `wf-delegation` 加的一句，直接解讀 v0.5.0 `:47` 的用字：「「只查本次操作相關」限制查核範圍，不授予略過部分委派必要核對的例外。」v0.5.0 `:47` 的原文：「接口只查本次操作相關的當前公開能力與完整 schema、model/provider/effort……」（`vendor/engineering-workflow-core/contracts/workflow.md:47`）。
    - Core 的 CHANGELOG 說這次修改 "clarifies each-dispatch checks"。推論：這是在說明既有文字的意思，不只是新增要求。
    - DL-049 在 `deltas.md` 標成 `tighten`（`skills/dev-core/deltas.md:72`），也就是宣稱比 Core 嚴格。
    - R-EXH-5 只禁止在執行時讀取 Core `main`（"Do not fetch Core `main` at runtime"，`skills/dev-core/SKILL.md:164`）。它沒有說 Core 對 v0.5.0 本意的回答可以不管（推論）。上一版卡片用 R-EXH-5 當理由，範圍說得太大，已刪除。
    - v0.1.0 的卡片 C5 已經寫到：「#40 如果回答 Reading A，已發布的 v0.1.0 在 read-back 範圍上會比 Core 寬鬆，只能靠下一版修正。」（`.dev/issue-114/cards-1.md:137`）。v0.2.0 就是下一版。
    - DL-049 自己在 Core v0.5.0 時的複查（`skills/dev-core/deltas.md:72`）："Re-check at Core v0.5.0 (Issue #106 PR-2, inference): `wf-delegation` did not change; the new reviewer text (`review-and-security.md:21`, `:23`: 「在當次介面中」, 「接口須以當次支援且可核實的控制與生效證據」) supports "a duty of the interface", but its 「當次」 (for each run) does not support, and may weaken, "not of each dispatch". The reading stays an inference"。
    - #40 內文自己寫到：Issue #104 的決定 "did not cite :47"；"A later review of that PR noted that :47 says "本次操作", is the Core text closest to this question, and leans toward Reading A."
  - **讀法 2：在 pin 住的 v0.5.0 之下，還不能確定是放寬。**
    - DL-049 自己的讀法（卡片 I104-C1，標為推論）："the check of the effective model and effort is a duty of the interface (`workflow.md:65`), not of each dispatch"（`skills/dev-core/deltas.md:72`）。
    - #41 的 Core CHANGELOG 也寫："It adds no per-dispatch probe, fixed model/effort, gate, general receipt or qualification exemption."
    - #41 的文字在 Core 的 `main`，沒有進入任何 Core release；這個 pack 的 pin 是 v0.5.0。Core 的 CHANGELOG："This is an unreleased documentation update, not publication or runtime conformance evidence."
    - Core 的 source map（英文）："Later consumer pinning and conformance checks remain separate. This packet neither judges earlier consumer reviews nor proves runtime behavior, …"；中文段：「這不回溯判定 consumer 的既有審查，也不證明任何 runtime 已遵循；各 consumer 另核固定版本、清冊／digest／引用閉包及受影響遵循驗證。」
    - #41 允許重用仍然有效的證據：「每次核對不等於每次重新探測或強制讀取 host record」。DL-049 保留了其他控制：每次 dispatch 都傳 model 和 effort、`check_pack` 固定 agent 檔的值、REQ-009 的 host 測試紀錄、主 session 的 floor check（`deltas.md:72`）。這些算不算「涵蓋每次 dispatch 的有效證據」，是推論，沒有定論。
    - v0.1.0 的設計審查判定 #40「conditionally not blocking」：同一條規則已經在 `main` 上；打 tag 不改變使用者實際跑的內容；FU-067 涵蓋 Reading A 的回答；條件是 notes 寫明限定說明，並在建 tag 前由你決定（`.dev/issue-114/reviews/design-round-1.md:57-60`）。
- **選項：**
  - **(a) 現在發布；DL-049 不改；寫明「可能放寬」，並由你明確接受這個風險（建議）**
    - 做法：`[0.2.0]` 開頭段的第 4 點（C4 (a) 有全文）和 notes 的已知限制寫明下面這段的意思。tag 裡的 DL-049 仍標成 `tighten`，這次不重新評估。FU-067 記下一步（C3-1、C3-2）。

      ```text
      Core's answer to #40 (#41) reads the v0.5.0 words 「只查本次操作相關」
      ("only checks relevant to this operation") as a limit on the scope of
      the checks, not as an exception that skips a needed check of a
      dispatch. So DL-049 item (2) may relax the pinned Core v0.5.0
      (inference). In this tag, DL-049 keeps the type `tighten`; this
      release does not re-assess it (FU-067).
      ```

    - 你明確接受的風險。CHANGELOG 的 Issue #126 條目會原樣寫進下面這一句（`plan.md` 的 D2 草稿用同一句）；`plan.md` 的 Card answers 和設計審查紀錄也引用它：

      ```text
      The user explicitly accepted this risk (card C2 (a)): DL-049 item (2)
      may relax the pinned Core v0.5.0 (inference from
      `jeffery777/engineering-workflow-core#41`); `v0.2.0` is released with
      this risk stated as a known limit, and FU-067 tracks the re-assessment.
      ```

    - 設計審查 finding DR-001 的處置（選 (a) 時）：記為延後（`Deferred`）。R-REV-3 要求延後的處置寫出以下各項（`skills/dev-core/SKILL.md:121`），來源是你的明確接受：
      - 長期追蹤對象：FU-067（`.dev/followups.md`）。
      - 負責人：你；新 Issue 由 orchestrator session 在你核准後開。
      - 理由：修改 DL-049 不在 Issue #126 的範圍內；你明確接受了這個風險。
      - 剩下的風險：三種以外的 dispatch 不讀回；那些 dispatch 的 model 或 effort 設錯，讀回不會發現（Core #40 舉的 PR #109 例子）。
      - 驗證計畫：新的 strict Issue 依 #41 重新評估 DL-049 第 (2) 點，有設計審查、卡片、deep review 和 Security Diff Scan。
      - 提升的觸發條件：C3-2 (a) 的新 strict Issue 開始（v0.2.0 發布之後）。
      - 驗證計畫和提升的觸發條件會依 C3-1、C3-2 的答案寫進 FU-067 的下一步。這些欄位假設 C3-1 選 (a)、C3-2 選 (a)。C3 選其他答案時，主 agent 在 node U 之前再問你一次 C2（設計審查 DR3-001）。
    - 對 merge gate 的影響（選 (a) 時；推論）：Core 規定每個 finding 都要有一個處置，延後的處置要寫出追蹤對象、負責人、理由、剩餘風險、驗證計畫和提升條件（Core v0.5.0 `contracts/review-and-security.md:41`）。R-REV-3 說，要在範圍外修正的 blocker 會一直開著，直到你決定（`skills/dev-core/SKILL.md:112`）。所以紀錄寫上你的決定和這個處置之後，DR-001 應該不再擋 gate（推論）。是否通過，由執行 merge 那個 session 的 gate 判定。同一個 PR 的 Merge Review 如果再提出同一點，那個 session 的主 agent 把它記成這個延後處置，來源是你的明確接受；不另開一個未處理的 MUST-FIX。
    - 結果：v0.2.0 照計畫發布。讀者從開頭段和 notes 知道這個可能的放寬。
    - 風險：tag 裡帶著一個可能放寬 Core 的已知問題，而規則說放寬 Core 一律是缺陷（`deltas.md:4-5`）。用這個 release 的 session，仍然不讀回其他 dispatch 的 model 和 effort；這些 dispatch 設定錯了，讀回不會發現（Core #40 內文舉了 PR #109 的例子）。
    - 成本：沒有額外工作。
  - **(b) 先改 DL-049，再發布**
    - 做法：先開一個 strict Issue，依 #41 重新評估 DL-049 第 (2) 點、它的類型 `tighten` 和 FU-067。它 merge 之後才做 v0.2.0。
    - 結果：v0.2.0 不帶這個問題（前提是那個 Issue 改成更嚴格的讀回，或證明不是放寬）。
    - 風險：release 延後，時間未定。擴大讀回範圍會增加每次 dispatch 的成本；Issue #104 當初就是為了降低成本才縮小範圍（Core #40 內文："In Issue #104 the pack took Reading B to cut cost"）。
    - 成本：一整個 strict Issue（設計審查、卡片、實作審查、掃描）。
  - **(c) 現在發布，不寫這一點（不建議）**
    - 做法：`[0.2.0]` 不提 #40 和 #41。只剩 `[0.1.0]` 的舊說法「#40 asks Core」。
    - 結果：release 文字比較短。
    - 風險：MUST-FIX 沒有處理；`[0.1.0]` 的說法已經過時，讀者看不到問題。這等於一個沒有限定的「跟隨 Core」宣稱（和 Issue #114 設計審查 DR-D-07 是同一類問題）。
    - 成本：沒有。
  - **(d) 先問 Core：#41 是不是 v0.5.0 本來的意思**
    - 做法：在 Core 的 #40（已關閉）留言，或開一個新的 Core Issue，問 #41 的說明是否適用於 v0.5.0。貼文要你核准，貼文前先做 R-REV-9 文字掃描。這個 session 不貼文（brief 把對其他 Issue 和 PR 的貼文列在範圍外）。等 Core 回答後，再回答這張卡片。
    - 結果：讀法有 Core 的明確答案。
    - 風險：Core 什麼時候回答不知道；release 要等。
    - 成本：一則貼文和一次掃描，加上等待的時間。也可以和 (a) 一起選（「C2 a+d」）：現在發布並寫明，同時問 Core。
- **建議：** (a)。理由：
  1. 這次 release 沒有改 DL-049。`skills/dev-core/` 從 `v0.1.0` 到基準 commit 沒有任何修改。跟著 `main` 安裝的使用者，現在跑的已經是同一條規則（REQ-030 Need；推論）。不打 tag 也不會讓他們少跑這條規則。
  2. (a) 不否認可能放寬。它把這一點公開寫明，由你明確接受，修正放到新的 strict Issue（C3-2）。
  3. 和 v0.1.0 的做法一致：限定說明，加上你在建 tag 前的決定（`.dev/issue-114/reviews/design-round-1.md:57-60`）。
  - 如果你不希望任何 tag 帶著可能放寬 Core 的已知問題，選 (b)。
- **如果你不決定：** merge gate 不會通過（見上面「對 merge 的影響」）。C4 第 4 點、notes 的已知限制和 FU-067 都不能定稿，node U 停住。/ 其他卡片可以先回答；C3-1、C3-2、C4 會跟著這張卡片的答案調整。
- **證據：**
  - 事實：Core #40 的狀態是 `CLOSED`（`COMPLETED`），2026-11-14T05:51:18Z 由 PR #41 關閉，沒有留言（`gh issue view 40 --repo jeffery777/engineering-workflow-core`）。PR #41 在 2026-11-14T05:51:16Z merge 進 Core 的 `main`，merge commit 是 `7520ed325d4eeebc9ec7e2058b1e2047a15a09c1`（`gh pr view 41`）。它在 Core `contracts/workflow.md` 的 `wf-delegation` 加了兩段（`gh pr diff 41`）。其他原文摘錄：「各次委派（含 subagent 與 child session）均屬本次操作，接口須核對本次 model／effort、繼承／覆寫與必要資格的證據是否適用。」「不能為省成本選擇不查後，以 unknown 視同已完成。」最新的 Core release 是 v0.5.0（`gh release list --repo jeffery777/engineering-workflow-core`）。Core 的 `main` 比 v0.5.0 的 commit 多 2 個 commit（`gh api` 的 compare）。DL-049 第 (2) 點（`skills/dev-core/deltas.md:72`）只讀回 Merge Review、merge 時 head 需要的每個安全審查、merge readiness scan。`git diff --stat v0.1.0 d1f657fb42a9263aa6b61d3788ba485e1db52e79 -- skills/dev-core` 沒有輸出。
  - 推論：#41 對 #40 的第 1、2 題採用 Reading A，但允許重用仍然有效的證據。#41 是在說明 v0.5.0 的用字，所以 DL-049 第 (2) 點可能放寬了 pin 住的 v0.5.0，不只是比 Core 的新文字寬鬆。
  - 未驗證：Core 維護者的意圖（#40 沒有留言，只有 PR 的文字）。之後的 Merge Review 是否再提出這一點，由那次審查判斷。

## C3-1：FU-067 要不要判定觸發條件已經成立？

回答：(a)。使用者的話：「全部照建議」（使用者在 Issue #126 session 自己的訊息，2026-12-03；見〈回答紀錄〉）

- **問題：** FU-067 的 Status 欄記下 #40、#41 的事實和兩種讀法，並判定觸發條件已經成立（推論）；只記事實、不判定；還是判定還沒成立？
- **為什麼要你決定：** FU-067 的觸發條件之一是 "engineering-workflow-core#40 answers Reading A (each dispatch is checked)"（`.dev/followups.md:78`）。條件是否成立是推論，不是事實。判定成立，FU-067 就要排下一步（C3-2）。Issue #126 Scope 要求 FU-067 記下 #40 的回答。
- **選項：**
  - **(a) 記錄事實和兩種讀法，判定觸發成立（推論）；FU-067 維持 Open（建議）**
    - 做法：FU-067 的 Status 欄改成下面的英文，`<next step>` 換成 C3-2 的那一句；其他欄位不改。Status 欄寫明 Reason deferred 欄是舊文字（和 FU-027 那一列的寫法一樣）。

      ```text
      Open. Trigger fired (inference; Issue #126, 2026-12-03; card C3-1 (a)
      of `.dev/issue-126/cards-1.md`; the user's answer: 「<answer>」, <relay
      or own message>, <date>). `jeffery777/engineering-workflow-core#40`
      asked which reading Core v0.5.0 intends for `contracts/workflow.md:47`
      and `:57` in delegated work. `jeffery777/engineering-workflow-core#41`
      (merge commit `7520ed325d4eeebc9ec7e2058b1e2047a15a09c1`) closed it as
      completed on 2026-11-14. #41 adds to Core `contracts/workflow.md`,
      section `wf-delegation`: 「各次委派（含 subagent 與 child session）均屬本次操作，接口須核對本次 model／effort、繼承／覆寫與必要資格的證據是否適用。「只查本次操作相關」限制查核範圍，不授予略過部分委派必要核對的例外。」
      and 「不能為省成本選擇不查後，以 unknown 視同已完成。」 It also allows
      the reuse of evidence that is still valid: a check of each dispatch is
      not a new probe or a forced read of the host record each time. This
      answers questions 1 and 2 of #40 as Reading A (inference). The text is
      on Core `main` and in no Core release (the newest Core release is
      v0.5.0, `gh release list --repo jeffery777/engineering-workflow-core`,
      2026-12-03); the Core changelog says that it "clarifies each-dispatch
      checks". Because #41 reads the words of v0.5.0 `:47`, DL-049 item (2)
      may relax the pinned Core v0.5.0 (inference; `skills/dev-core/deltas.md`:
      "Relaxing Core is always a defect."). The Core source map of #41 also
      says: "Later consumer pinning and conformance checks remain separate.
      This packet neither judges earlier consumer reviews nor proves runtime
      behavior, …". #40 says: "If Core intends Reading A, the pack reopens
      the read-back scope in a new Issue." The cell Reason deferred is older
      text: #40 is closed. <next step>
      ```

    - 結果：FU-067 寫明現況、兩種讀法和判定。
    - 風險：判定是推論；Core 維護者沒有留言確認。
    - 成本：這次只改一個欄位。
  - **(b) 只記事實，不判定**
    - 做法：Status 欄只記 #40 已關閉、#41 的引文和 Core release 的狀態。不寫 "Trigger fired"，也不寫下一步。C3-2 不用回答。
    - 結果：紀錄最短。
    - 風險：觸發條件成立與否沒有人判斷；這一列失去「什麼時候做」的資訊。
    - 成本：最少。
  - **(c) 判定還沒成立：等 Core 發行含 #41 的版本**
    - 做法：Status 欄記下 (a) 的事實，並寫 "Trigger not fired yet: the #41 text is in no Core release; this row waits for a Core release that contains it." C3-2 不用回答。
    - 結果：等 Core 發行後再處理。
    - 風險：依 C2 讀法 1，#41 是在說明 v0.5.0 的用字；這樣判定會把一個可能放寬 Core 的問題延後，而且時間未定。觸發條件的字面是「#40 answers」，#40 已經關閉。
    - 成本：最少。
- **建議：** (a)。理由：#40 已經由 #41 關閉，觸發條件的字面是「#40 answers Reading A」；#41 的文字明確包含 child session，正是 FU-067 要做的 session 讀回。
- **如果你不決定：** FU-067 這一列和 CHANGELOG 的 Issue #126 條目不能定稿，node U 停住。/ 其他卡片可以先回答。
- **證據：**
  - 事實：FU-067 的觸發條件、Reason deferred 欄和 Status（`.dev/followups.md:78`；Reason deferred 欄寫 "engineering-workflow-core#40 may change the scope (Reading A), so a design now could need a redesign (inference)"）。#40 內文："The pack keeps DL-049 as it is until Core answers. If Core intends Reading A, the pack reopens the read-back scope in a new Issue."。#41 的引文和 Core release 的狀態見 C2。FU-027 寫舊文字的方式："The cells Reason deferred, Verification plan and Promotion trigger are older text."（`.dev/followups.md:39`）。
  - 推論：觸發條件成立。DL-049 第 (2) 點和 FU-067 是同一個問題的兩部分（子代理的讀回和子 session 的讀回）。

## C3-2：FU-067 的下一步是什麼？

回答：(a)。使用者的話：「全部照建議」（使用者在 Issue #126 session 自己的訊息，2026-12-03；見〈回答紀錄〉）

- **問題：** v0.2.0 發布之後開一個新的 strict Issue 重新評估；等 Core 發行含 #41 的版本再處理；還是關閉 FU-067、把內容搬到新 Issue？
- **為什麼要你決定：** 要不要開新 Issue、什麼時候開，是範圍和外部寫入（開 Issue）的決定。Issue #126 Scope 要求 FU-067 附一張「接下來怎麼做」的卡片。C3-1 選 (b) 或 (c) 時，這張不用回答。
- **和 C2 的關係：** 下面 (a) 的英文是 C2 選 (a) 時的版本。C2 選其他答案時，`<next step>` 用下面對應的英文（這時這張卡片只問你同不同意這句）：
  - C2 (b)：

    ```text
    Next step (card C2 (b) and card C3-2 of `.dev/issue-126/cards-1.md`;
    the user's answers: 「<answer>」, <relay or own message>, <date>):
    before the `v0.2.0` release, a new `strict` Issue re-assesses DL-049
    item (2), its type `tighten`, and the session read-back of this row
    against the #41 text. The orchestrator session opens it after the user
    approves it. The `v0.2.0` release waits for it.
    ```

  - C2 (d)：

    ```text
    Next step (card C2 (d) of `.dev/issue-126/cards-1.md`; the user's
    answer: 「<answer>」, <relay or own message>, <date>): the orchestrator
    session asks `jeffery777/engineering-workflow-core` whether the #41
    text applies to v0.5.0, after the user approves the post. Card C2 is
    asked again after the Core answer; the `v0.2.0` release waits.
    ```

  - C2 a+d：(a) 的英文之後再加這一句：

    ```text
    The orchestrator session also asks
    `jeffery777/engineering-workflow-core` whether the #41 text applies to
    v0.5.0, after the user approves the post; the answer goes to the new
    Issue.
    ```
- **選項：**
  - **(a) release 之後開新的 strict Issue；FU-067 維持 Open（建議）**
    - 做法：C3-1 (a) 文字最後的 `<next step>` 換成下面這句。v0.2.0 發布之後，orchestrator session 在你核准後開新 Issue。

      ```text
      Next step (card C3-2 (a) of `.dev/issue-126/cards-1.md`; the user's
      answer: 「<answer>」, <relay or own message>, <date>): after the
      `v0.2.0` release, a new `strict` Issue re-assesses DL-049 item (2), its
      type `tighten`, and the session read-back of this row against the #41
      text. The orchestrator session opens it after the user approves it. A
      Core pin update waits for a Core release that contains #41.
      ```

    - 結果：新 Issue 一起處理子代理（DL-049）和子 session（FU-067）的讀回。
    - 風險：新 Issue 的範圍和成本要等它的設計才知道。在它完成之前，問題一直存在（C2）。
    - 成本：這次只加一句。新 Issue 是之後的 strict 工作。
  - **(b) 等 Core 發行含 #41 的版本，換 pin 時一起處理**
    - 做法：`<next step>` 換成："Next step (card C3-2 (b) of `.dev/issue-126/cards-1.md`; the user's answer: 「<answer>」, <relay or own message>, <date>): when Core releases a version that contains #41, the Core pin update re-assesses DL-049 item (2), its type `tighten`, and this row. No new Issue before that."
    - 結果：只做一次（換 pin 時一起做）。
    - 風險：Core 什麼時候發行不知道。依 C2 讀法 1，#41 是在說明 v0.5.0 的用字，等待會把一個可能放寬 Core 的問題延後。#40 內文對 Core 說 pack 會「in a new Issue」重開讀回範圍；(b) 把這件事延後（推論）。
    - 成本：現在最少。
  - **(c) 關閉 FU-067，把內容移到新 Issue**
    - 做法：先開新 Issue。FU-067 的 Status 改成 "Moved to Issue #n"。
    - 結果：只剩一個追蹤物件。
    - 風險：`.dev/followups.md` 的規則是「以解決它的變更來關閉」（`:3-5`）；搬走不是解決。FU-021、FU-045、FU-052、FU-055、FU-057、FU-059 都指向 FU-067（`.dev/followups.md:78`），關閉後要逐一改指向。
    - 成本：要改好幾列，而且新 Issue 要在這個 PR 之前開好。
- **建議：** (a)。理由：
  1. 讓 pack 比 Core 更嚴格（多讀回）不需要先換 Core pin，所以不必等 Core 發行。
  2. #40 內文已經對 Core 說，pack 會用新 Issue 重開讀回範圍。
  3. 新 Issue 在 release 之後做，不會擋住這次 release（配合 C2 (a)）。
- **如果你不決定：** FU-067 這一列不能定稿，node U 停住。/ 其他卡片可以先回答。
- **證據：**
  - 事實：`.dev/followups.md:3-5`："Close an entry by linking the change that resolved it; never delete it."。FU-067 的指向（`.dev/followups.md:78`）。
  - 未驗證：新 Issue 的範圍和成本（要等它的設計）。
  - 附帶觀察（不用在這張卡片決定）：#41 也關閉了 `engineering-workflow-core#38`（reviewer 路徑的定義）。`docs/core-feedback.md` 沒有 Core #38 和 #40 的列。新 Issue 要不要一起處理 #38 和這兩列，之後再決定（`plan.md` 的 Open questions 記為後續候選）。

## C4：`[0.2.0]` 的開頭段要用哪段文字？

回答：(a)。使用者的話：「全部照建議」（使用者在 Issue #126 session 自己的訊息，2026-12-03；見〈回答紀錄〉）

- **問題：** `## [0.2.0] - <日期>` 下面的開頭段，用 (a) 的英文全文，還是比較短的版本？
- **為什麼要你決定：** 這段文字會原樣留在 tag 裡，也是 notes 已知限制的來源。Issue #126 Scope 要求「a short lead (Core pin unchanged, later entries replace earlier ones, known limits)」，但沒有給字句。已知限制是對使用者的公開說明，字句要你同意。
- **選項：**
  - **(a) 完整的已知限制清單（建議）**
    - 做法：用下面的英文取代 `CHANGELOG.md:17`（`[Unreleased]` 的 pin 句）。三條條目不動。

      ```markdown
      The second tagged release (tag `v0.2.0`). It follows
      `engineering-workflow-core` v0.5.0, the pin in
      `vendor/engineering-workflow-core.lock.json`. The pin did not change
      after `v0.1.0`. The entries of this section are grouped by kind, not by
      date. Where two entries differ, the entry of the later merged change
      supersedes the earlier one. Known limits:

      - The plugin manifests set no `version` (REQ-030). In Claude Code, an
        install that does not pin a tag or branch follows the commits of
        `main` and gets the latest `main` at its next update (official Claude
        Code plugin docs). The tag `v0.2.0` marks a reviewed snapshot.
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
        such sessions, with the user as owner.
      - `jeffery777/engineering-workflow-core#40` asked which reading Core
        v0.5.0 intends for two sentences of `contracts/workflow.md` (`:47`
        and `:57`) in delegated work.
        `jeffery777/engineering-workflow-core#41` closed it on 2026-11-14.
        Its new text says that each dispatch, a subagent or a child session,
        is an operation, and that the interface checks whether the evidence
        of its model and effort applies. It reads the v0.5.0 words
        「只查本次操作相關」 ("only checks relevant to this operation") as a
        limit on the scope of the checks, not as an exception that skips a
        needed check of a dispatch. It also says that a consumer does not
        skip a check to save cost and then count `unknown` as done, and it
        allows the reuse of evidence that is still valid. This text is on
        the `main` branch of Core and in no Core release; this release keeps
        the pin v0.5.0. DL-049 (`skills/dev-core/deltas.md`) still reads back
        the model and effort of only three kinds of dispatch before a merge:
        the Merge Review, each security review that the head needs at the
        merge, and the merge readiness scan. So DL-049 item (2) may relax the
        pinned Core v0.5.0, not only the newer Core text (inference). In this
        tag, DL-049 keeps the type `tighten`; this release does not
        re-assess it (FU-067).
      - The reviewer agents keep Bash, so their read-only use rests on their
        instructions, in Claude Code and in Cowork. Runtime enforcement of
        their tool lists is not tested (FU-004).
      ```

    - 結果：這個段落自己就完整，讀者不必對照 `[0.1.0]`。notes 的已知限制直接從這裡摘要。
    - 風險：段落比較長（Scope 說「short」）。第 2、4 點含推論，已標明。
    - 成本：同一輪審查。
  - **(b) 只列和 `[0.1.0]` 不同的地方**
    - 做法：用下面的英文取代 `CHANGELOG.md:17`。

      ```markdown
      The second tagged release (tag `v0.2.0`). It follows
      `engineering-workflow-core` v0.5.0 (no change of the pin). The entries of
      this section are grouped by kind, not by date. Where two entries differ,
      the entry of the later merged change supersedes the earlier one. The
      known limits of the `[0.1.0]` section still apply, with these changes:
      the Cowork update path is now known (README; FU-069 item 5); and
      `jeffery777/engineering-workflow-core#40` was answered by
      `jeffery777/engineering-workflow-core#41`, which reads the words of
      v0.5.0, so DL-049 item (2) may relax the pinned Core v0.5.0, not only
      the newer Core text (inference; FU-067).
      ```

    - 結果：段落短。
    - 風險：讀者要回頭對照 `[0.1.0]`；`[0.1.0]` 有幾句已經過時（例如 #40 那一點、「Cowork 只測過一個 session」）。notes 的已知限制要從兩個段落拼出來，比較容易出錯（推論）。
    - 成本：同一輪審查。
  - **(c) 只寫版本、pin、條目順序，不寫已知限制**
    - 做法：(a) 的第一段，不加清單。
    - 結果：段落最短。
    - 風險：不符合 Issue #126 Scope（要寫 known limits）。notes 仍然要寫已知限制（REQ-031 第 4 項），但 CHANGELOG 裡沒有對應的來源。C2 的限定說明也會消失。
    - 成本：同一輪審查。
- **建議：** (a)。理由：每個 release 段落自己完整，讀者不必對照舊段落。它也是 notes 已知限制的唯一來源，可以降低 notes 和 CHANGELOG 不一致的風險。
- **其他卡片的影響：** C1 不選 (a) 時，版本號跟著改。(a) 第 4 點的英文是 C2 選 (a) 時的版本；C2 選其他答案時，第 4 點改成：
  - C2 (b)：`<n>` 和 `<result>` 在那個 Issue 完成後填入：

    ```markdown
    - `jeffery777/engineering-workflow-core#40` asked which reading Core
      v0.5.0 intends for two sentences of `contracts/workflow.md` (`:47`
      and `:57`) in delegated work. `jeffery777/engineering-workflow-core#41`
      closed it on 2026-11-14. Before this release, Issue #<n> re-assessed
      DL-049 item (2) against the #41 text: <result>.
    ```

  - C2 (c)：刪掉第 4 點。
  - C2 (d)：現在不寫。Core 回答後再問你一次 C2，第 4 點跟著那次的答案。
  - C2 a+d：(a) 第 4 點最後再加這一句：

    ```markdown
      This release also asks Core whether the #41 text applies to v0.5.0
      (<link of the post>, <date>); Core had not answered at the release.
    ```
- **如果你不決定：** `[0.2.0]` 和 notes 都不能定稿，node U 停住。/ 其他卡片可以先回答。
- **證據：**
  - 事實：`CHANGELOG.md:119-144`（`[0.1.0]` 的開頭段和 4 點限制；`:131-137` 是 #40 那一點）；`:17`（`[Unreleased]` 的 pin 句）；`vendor/engineering-workflow-core.lock.json:5-6`（Core `0.5.0`、`v0.5.0`）；FU-069 第 1 到 4 項仍未完成，該列也記錄了 orchestrator session 的推論 "a reinstall installs the current HEAD of the marketplace clone, not a tag"（`.dev/followups.md:80`，轉述）；README `:37`、`:186`（Cowork 更新步驟）；REQ-026 Notes 的措施（`docs/requirements/REQ-026-lessons-skill.md:727-739`）；FU-004 仍是 Open（`.dev/followups.md:16`）；Issue #120 的 merge commit `d1f657f` 的 committer 時間是 2026-12-02T07:34:16Z。#40、#41 的事實見 C2。
  - 推論：第 2 點「Check for Updates 不會切換已安裝的 plugin」和「重裝會裝 marketplace 副本的 HEAD」都是推論（FU-069）。第 4 點的「may relax」是推論（C2）。
  - 未驗證：第 1 點引用的 Claude Code 官方 plugin 文件，這次沒有重讀（同一句已在 `[0.1.0]` 與 README `:41`、`:190`）。

## C5：REQ-031 要不要移到 `### Added`？

回答：(a)。使用者的話：「全部照建議」（使用者在 Issue #126 session 自己的訊息，2026-12-03；見〈回答紀錄〉）

- **問題：** REQ-031（新的 release 政策需求）留在 Issue #120 那條 `### Changed` 條目裡，還是另外在 `### Added` 列出？
- **為什麼要你決定：** Issue #126 Scope 寫「The entries keep their text」。移動句子或新增條目，都會改變 CHANGELOG 的內容。Keep a Changelog 把新東西放在 Added。哪一種讀法符合你對 CHANGELOG 的要求，由你決定。
- **選項：**
  - **(a) 不移動，也不新增條目（建議）**
    - 做法：`### Changed` 的三條原文不動。notes 把 REQ-031 寫在「新增（專案紀錄）」那一項。
    - 結果：條目原文完整保留，符合 Scope。
    - 風險：只看分類標題的人，在 Added 下面找不到 REQ-031。
    - 成本：沒有。
  - **(b) 新增一條指向用的 `### Added` 條目**
    - 做法：在 `### Changed` 前面加上：

      ```markdown
      ### Added

      - REQ-031, the release policy of this repository (Issue #120). The
        Issue #120 entry under `### Changed` gives its content.
      ```

    - 結果：Added 下面看得到 REQ-031；原條目不動。
    - 風險：同一件事寫在兩處。
    - 成本：一小段文字，同一輪審查。
  - **(c) 把 REQ-031 的句子搬到新的 `### Added` 條目**
    - 做法：`CHANGELOG.md:94-109` 的句子原文搬到 `### Added`，再從原條目刪掉。
    - 結果：分類最符合 Keep a Changelog。
    - 風險：改動條目原文，超出 Issue #126 Scope，要先更新 Issue 的範圍。原條目「This entry supersedes ...」那句（`:110-113`）的上下文會改變。
    - 成本：Issue 更新（貼文前掃描），審查範圍也變大。
- **建議：** (a)。理由：REQ-031 是這個 repository 自己的需求紀錄，不是 pack 給使用者的新功能（REQ-031 Need："It applies only to the releases of this repository."，`docs/requirements/REQ-031-release-policy.md:52`）。保留條目原文最符合 Scope。
- **如果你不決定：** 照 Scope 的字面做，也就是 (a)。/ 其他工作不受影響。
- **證據：**
  - 事實：`CHANGELOG.md:19`（`[Unreleased]` 只有 `### Changed`）；`:94-109`（REQ-031 的句子）；`:110-113`（supersede 那句）；Issue #126 Scope 第 1 點。
  - 推論：REQ-031 不會讓使用者看到 pack 的行為改變。

## C6：`[0.2.0]` 標題上的日期怎麼定？

回答：(a)。node U 寫入的日期是 2026-12-03（`date -u +%F`，2026-12-03T02:49Z 執行）；orchestrator 在建立指令之前再比一次（`plan.md` D6 第 5 步）。使用者的話：「全部照建議」（使用者在 Issue #126 session 自己的訊息，2026-12-03；見〈回答紀錄〉）

- **問題：** 日期寫成預定 merge 的那一天（UTC），orchestrator 同一天 merge、建 tag、建 Release；日子不一樣時要怎麼處理？
- **為什麼要你決定：** 日期會寫進 tag 指向的內容裡。tag 建好之後，內容不能改；要改只能移動 tag，而移動 tag 是破壞性操作。REQ-026 和 REQ-031 都沒有規定日期；Keep a Changelog 的格式要日期。日子不一樣時怎麼處理，要先由你定。
- **選項：**
  - **(a) 寫預定 merge 日；建立前再比一次，不一樣就停下來問你（建議）**
    - 做法：
      - `dev-implementer` 在最後一次 commit 之前，把預定 merge 的 UTC 日期寫進 `CHANGELOG.md` 的標題和 notes 連結的錨點（主 session 低於 floor 時，它不能自己寫；這個修改要經過審查，之後的任何修改都要重新審查）。
      - orchestrator 在你的核准之後、建立指令之前，比較 `M` 上 CHANGELOG 標題的日期和當下的 UTC 日期（`plan.md` D6 第 5 步的建立前檢查）。一樣就繼續。不一樣就停下來問你：開一個小的修正 PR，或接受差異（日期代表內容定稿的那一天）。
      - 修正 PR 要同時改 CHANGELOG 標題的日期和 notes 連結的錨點（`#020---<date>`）。tag 改成指向那個 PR 的 merge commit；`M`、審查過的 head、notes 的 SHA-256、所有掃描，以及 tag 和 Release 的核准，都改綁到那個 PR（D6 第 9 步）。
      - 建立之後，如果讀回發現 Release 的 `publishedAt` 日期和標題日期不一樣（建立時剛好跨過 UTC 午夜），就停下來向你回報。tag 一律不自動移動。
      - 日期檢查不通過時，如果 tag 已經存在，工作會停下來問你；這時修正 PR 要先刪除或移動 tag，那一步會在當時另外問你（`plan.md` D6 第 10 步）；C6 (b) 只適用於 tag 還不存在的時候。
    - 結果：大多數情況下，日期等於 Release 的發布日。
    - 風險：審查或你的核准跨過 UTC 午夜時，要多做一次決定。
    - 成本：日子一樣時沒有額外成本。修正 PR 要再跑一輪審查和 merge。
  - **(b) 同 (a)，但建立前發現日子不一樣時，一律開修正 PR**
    - 做法：同 (a)，只是建立前不問你，直接走修正 PR（同樣改標題和錨點，並且全部改綁）。這只適用於 tag 還不存在的時候；建立後的不一致仍然停下來回報。
    - 結果：日期一定等於發布日（建立時跨過午夜的情況除外）。
    - 風險：同 (a)。
    - 成本：日子不一樣時，一定多一個 PR。
  - **(c) 標題不寫日期：`## [0.2.0]`**
    - 做法：標題只寫版本。notes 連結的錨點變成 `#020`（推論，沒有驗證）。建立前檢查的日期那一項不再需要。
    - 結果：REQ-026 仍然成立（它只要求一行以 `## [0.2.0]` 開頭）。
    - 風險：不符合 Keep a Changelog 的格式（REQ-018 要求依照它），也和 `[0.1.0]` 不一致。
    - 成本：沒有。
- **建議：** (a)。理由：沿用 `v0.1.0` 的做法（`.dev/issue-114/plan.md:196-199`：計畫的發布日用 UTC；建 tag 前比較；不一樣時由你決定修正 PR 或接受），並把比較移到建立指令之前，所以中間經過的時間不會漏掉。`v0.1.0` 的標題日期 2026-11-14 和 Release 的發布時間 2026-11-14T10:14:42Z 是同一天。
- **如果你不決定：** 最後一次 commit 前不能定稿日期，node G 停住。/ node U 可以先用預定日期寫，審查照常進行。
- **證據：**
  - 事實：immutable releases（Release 發布後，它的 tag 不能修改或刪除）在 2026-12-03 是關閉的：`gh api -i repos/jeffery777/claude-dev-skills/immutable-releases` 回 `{"enabled":false,"enforced_by_owner":false}`。所以目前移動 tag 雖然是破壞性操作，但做得到；如果建立時這個設定已經打開，發布後就不能再修改（`gh release create --help` 的〈Immutable Releases〉）。`CHANGELOG.md:119`（`## [0.1.0] - 2026-11-14`）。`v0.1.0` Release 的 `created_at` 是 2026-11-14T08:05:06Z，`published_at` 是 2026-11-14T10:14:42Z（`gh api`）。`d986e57` 的 committer 時間是 2026-11-14T08:05:06Z。`d986e57` 是修正 PR #118 的 merge commit（`git log -1`），所以 `v0.1.0` 的 tag 也指向一個修正 PR 的 merge commit。GitHub 給 `[0.1.0]` 標題的 id 是 `user-content-010---2026-11-14`（`gh api` 的 HTML 輸出）。REQ-026：`## [X.Y.Z]` 段落（`docs/requirements/REQ-026-lessons-skill.md:304-305`），輔助指令第 6 步只找以 `## [X.Y.Z]` 開頭的一行（`:692-693`）。REQ-018 要求 Keep a Changelog（`docs/requirements/REQ-018-changelog.md:32`）。REQ-031 全文沒有日期規則。R-DEL-2 把紀錄行和用指令做的修改都算成寫入（`skills/dev-core/SKILL.md:175`）。
  - 推論：Release 的 `created_at` 取自 tag 指向的 commit，不是發布的時間（兩個值相同），所以比較時用 `published_at`。輕量 tag 本身沒有日期。
  - 未驗證：Keep a Changelog 1.1.0 的原文這次沒有讀取（`CHANGELOG.md:4` 有連結）。

## C7：README 要怎麼寫出 `v0.1.0`？

回答：(a)。使用者的話：「全部照建議」（使用者在 Issue #126 session 自己的訊息，2026-12-03；見〈回答紀錄〉）

- **問題：** README 有四處寫「這次 release」或 "the release commit"。改成指名 `v0.1.0` 時，只換這兩個片語，還是順便說明「版本 `0.1.0`」是當時 manifest 的版本字串？
- **為什麼要你決定：** README 是給人看的公開文件，中英文要一致（REQ-005）。(b) 超出 Issue #126 Scope 的字面（Scope 只說 "name `v0.1.0` where the text says "this release" or "the release commit""）。
- **選項：**
  - **(a) 只換兩個片語（建議）**
    - 做法（只列改動的片段；其他字不變）：
      - zh `README.md:39`：「（早於這次 release 的 commit）」改為「（早於 `v0.1.0` 的 commit `d986e57`）」。
      - EN `README.md:188`: "(earlier than the release commit)" becomes "(earlier than the `v0.1.0` commit `d986e57`)".
      - zh `README.md:43`：「marketplace 的副本換到了 release 的 commit `d986e57`」改為「marketplace 的副本換到了 `v0.1.0` 的 commit `d986e57`」。
      - EN `README.md:192`: "the marketplace copy moved to the release commit `d986e57`" becomes "the marketplace copy moved to the `v0.1.0` commit `d986e57`".
    - 結果：v0.2.0 發布後，讀者不會把「這次 release」讀成 v0.2.0。README 只指名已經存在的 `v0.1.0`，不提 `v0.2.0`。
    - 風險：`:39`／`:188` 同一句有「版本 `0.1.0`」和「`v0.1.0`」兩個很像的名字。括號裡的「早於 `v0.1.0` 的 commit」已經說明兩者不同（推論）。`:43`／`:192` 已經寫「當時 manifest 還設有 `version`」。
    - 成本：四個片段，同一輪審查。
  - **(b) 再說明「版本 `0.1.0`」是當時 manifest 的版本字串**
    - 做法：`:43`／`:192` 同 (a)。`:39`／`:188` 改成：
      - zh：「測過版本 `0.1.0`、commit `e37a990`（早於這次 release 的 commit）」改為「測過 commit `e37a990`（當時 manifest 的 `version` 是 `0.1.0`；早於 `v0.1.0` 的 commit `d986e57`）」。
      - EN: "tested version `0.1.0` at commit `e37a990` (earlier than the release commit)" becomes "tested commit `e37a990` (the manifest `version` was `0.1.0` at that time; earlier than the `v0.1.0` commit `d986e57`)".
    - 結果：兩個名字不會混淆。
    - 風險：超出 Scope 的字面，要先更新 Issue #126 的範圍（貼文前掃描）。
    - 成本：一次 Issue 更新；README 改得稍多。
  - **(c) README 不改**
    - 做法：不動。
    - 結果：沒有修改。
    - 風險：v0.2.0 發布後，「這次 release」和 "the release commit" 會被讀成 v0.2.0 的 commit，但 `d986e57` 是 `v0.1.0` 的 commit。這不符合 Issue #126 Scope。
    - 成本：沒有。
- **建議：** (a)。理由：改動最小，在 Scope 之內。README 不提 `v0.2.0`，所以從 merge 到建立 tag 之間，README 不會指名一個還不存在的 tag。
- **如果你不決定：** README 的修改停住，node U 停住。/ 其他卡片可以先回答。
- **證據：**
  - 事實：README `:39`、`:43`、`:188`、`:192` 的原文（見上）。`git rev-parse v0.1.0` 是 `d986e57537e878b39edee72e74aec26a433caa30`。FU-001 列記錄 2026-11-13 的測試是「version `0.1.0` at commit `e37a990`」（`.dev/followups.md:13`）。README `:41`、`:190` 已經用 `v0.1.0` 當 tag 的例子。
  - 推論：括號裡的說明足以分開兩個名字。

## C8：release notes 用哪種語言？

回答：(a)。使用者的話：「全部照建議」（使用者在 Issue #126 session 自己的訊息，2026-12-03；見〈回答紀錄〉）

- **問題：** v0.2.0 的 notes 用中英雙語（中文在前或英文在前）、只用英文，還是只用中文？
- **為什麼要你決定：** REQ-005 只要求 README 和設計文件雙語，沒有需求規定 notes 的語言。`v0.1.0` 的 notes 是英文（整段 CHANGELOG）。
- **選項：**
  - **(a) 中英雙語，中文在前（建議）**
    - 做法：一個檔案 `.dev/issue-126/release-notes-v0.2.0.md`。先繁體中文，後英文；兩段的小標題和內容一致（和 README 的順序相同）。兩段都連到同一個 CHANGELOG 段落（英文）。
    - 結果：中文和英文讀者都能直接讀。這也符合 REQ-005 的理由「方便中、英語系的人閱讀」（推論：這個理由也適用於 notes）。
    - 風險：兩種語言可能不一致。審查要逐點比對重要資訊（R-WRT-1）。
    - 成本：文字大約變兩倍；審查和發布前掃描的文字也變兩倍。
  - **(b) 只用英文**
    - 做法：一個英文檔案。
    - 結果：和 `v0.1.0`、CHANGELOG 一致。
    - 風險：只讀中文的主管或使用者看不懂。
    - 成本：最少。
  - **(c) 只用中文**
    - 做法：一個中文檔案。
    - 結果：中文讀者容易讀。
    - 風險：英文讀者看不懂；用詞要另外和英文的 CHANGELOG 對照。
    - 成本：和 (b) 差不多。
  - **(d) 中英雙語，英文在前**
    - 做法：同 (a)，但先英文，後繁體中文。
    - 結果：和英文的 CHANGELOG、`v0.1.0` 的 notes 銜接；GitHub 的 Release 列表預覽先顯示英文（推論）。
    - 風險：和 README 的順序不同；兩種語言不一致的風險同 (a)。
    - 成本：同 (a)。
- **建議：** (a)。理由：REQ-031 第 4 項說 notes 的讀者是使用者和他們的主管；README 已經是雙語；中文在前和 README 一致。
- **如果你不決定：** notes 不能開始寫，node U 停住。/ CHANGELOG、README、FU 列可以先做。
- **證據：**
  - 事實：`v0.1.0` Release 的內文是英文，和 `d986e57` 上 `CHANGELOG.md` 的 `[0.1.0]` 段落逐位元組相同（SHA-256 比對）。REQ-005 的原話（`docs/requirements/REQ-005-language.md:8`）和 Acceptance（`:24`）。REQ-031 第 4 項（`docs/requirements/REQ-031-release-policy.md:80-88`）。README `:3`（「[繁體中文](#zh-tw) · [English](#english)」）。
  - 推論：REQ-005 的理由也適用於 notes。

## C9：notes 裡 Claude Code 的升級步驟要怎麼寫？

回答：(a)。使用者的話：「全部照建議」（使用者在 Issue #126 session 自己的訊息，2026-12-03；見〈回答紀錄〉）

- **問題：** notes 給 Claude Code 使用者兩個 CLI 指令（標明本專案沒有實測）、不給指令只說明下次更新的結果，還是先實測再寫？
- **為什麼要你決定：** REQ-031 第 4 項要求 notes 寫出升級步驟。README 只有 Cowork 的更新步驟，沒有 Claude Code 的更新指令。把沒有實測的指令公開給使用者，是要你決定的取捨。REQ-030 也曾因為沒有實測，不在 README 寫釘選（pin）指令（REQ-030 non_goals 第 2 點）。
- **所有選項共用的文字（設計審查 DR-002、DRS-003）：** 升級步驟裝到的是當下最新的 `main`，不是 tag `v0.2.0`；它包含 v0.2.0，也可能有之後的修改。沒有經過測試的方法可以只裝這個 tag。下面兩段放在升級步驟的開頭（英文段落和中文段落各一）：

  ```text
  For an install that pins no tag or branch, both upgrade paths install
  the current latest `main` (Claude Code: official plugin docs; Cowork:
  inference from maintainer runs, FU-069). It contains this release and
  can also hold later changes. No tested way
  installs only the tag `v0.2.0` (REQ-030). Like any update, an update or a reinstall can
  replace your own edits to the plugin files, for example
  `skills/dev-core/model-config.json`.

  Cowork: select Check for Updates, then uninstall `dev-skills` and install
  it again from the same marketplace (README). The reinstall installs the
  current HEAD of the marketplace copy (inference from maintainer runs;
  FU-069). Whether an uninstall deletes plugin data is not verified.
  ```

  ```text
  沒有指定 tag 或分支的安裝，兩種升級方式裝到的都是當下最新的 `main`（Claude Code：
  官方 plugin 文件；Cowork：由維護者實測推論，FU-069）。它包含這個 release，也可能有之後的修改。
  沒有經過測試的方法可以只裝 tag `v0.2.0`（REQ-030）。和任何一次更新一樣，更新或重裝
  可能會換掉你自己改過的 plugin 檔案，例如 `skills/dev-core/model-config.json`。

  Cowork：按 Check for Updates，再移除 `dev-skills`，然後從同一個 marketplace 重新安裝
  （README）。重裝會裝 marketplace 副本當下的 HEAD（由維護者實測推論；FU-069）。
  移除 plugin 是否會刪掉 plugin 的資料，還沒有驗證。
  ```

- **選項（只差 Claude Code 那一段）：**
  - **(a) 給兩個指令，標明來源和沒有實測（建議）**
    - 做法：notes 的升級步驟在共用文字之後寫：

      ```text
      Claude Code: run `claude plugin marketplace update dev-skills`, then
      `claude plugin update dev-skills@dev-skills`, then restart Claude Code.
      These commands come from the help text of the `claude` CLI; this
      project did not test them as an upgrade path.
      ```

      ```text
      Claude Code：執行 `claude plugin marketplace update dev-skills`，再執行
      `claude plugin update dev-skills@dev-skills`，然後重新啟動 Claude Code。
      這兩個指令取自 `claude` CLI 的說明文字；本專案沒有把它們當作升級流程實測過。
      ```

    - 結果：使用者有具體的步驟；共用文字寫明會裝到最新的 `main`，「沒有實測」寫明事實狀態。
    - 風險：指令沒有實測，可能不適用；使用者照做時，裝到的是最新的 `main`，不一定是 v0.2.0 的內容（共用文字已寫明）。
    - 成本：沒有額外工作。
  - **(b) 不給指令**
    - 做法：notes 的升級步驟在共用文字之後寫：

      ```text
      Claude Code: an install that does not pin a tag or branch gets the
      latest `main`, which contains this release, at its next plugin update
      (official Claude Code plugin docs; README, section Install).
      ```

      ```text
      Claude Code：沒有指定 tag 或分支的安裝，下次更新 plugin 時會拿到最新的 `main`，
      其中包含這個 release（Claude Code 官方 plugin 文件；README 的〈安裝〉）。
      ```

    - 結果：notes 只寫已經有來源的事實。
    - 風險：使用者要自己找更新方法；REQ-031 的「升級步驟」只做到一部分（推論）。
    - 成本：沒有。
  - **(c) 先實測，再寫 (a) 但拿掉「沒有實測」那句**
    - 做法：維護者在自己的電腦上，從 `v0.1.0` 或更早的安裝跑一次這兩個指令，記下載入的 commit。結果由你轉述，記在 node U 的紀錄（標明是轉述）。紀錄只寫 commit ID 和結果，不寫安裝路徑、快取資料夾名稱或當地時間。
    - 結果：步驟有實測依據。
    - 風險：這個 session 不能自己跑（它會改動安裝，超出授權），結果只能靠轉述。
    - 成本：一次手動測試；release 要等測試結果。
- **建議：** (a)。理由：REQ-031 要求具體的升級步驟；指令來自 CLI 自己的說明文字；「沒有實測」那句和共用文字讓事實狀態清楚。
- **如果你不決定：** notes 的 Claude Code 升級步驟不能定稿，node U 停住。/ 其他部分可以先寫。
- **證據：**
  - 事實：`claude plugin marketplace --help`："update [options] [name] Update marketplace(s) from their source"。`claude plugin update --help`："Update a plugin to the latest version (restart required to apply)"（本機 CLI，2026-12-03）。README `:21-29`（Claude Code 的安裝指令；marketplace 名稱和 plugin 名稱都是 `dev-skills`）。`.claude-plugin/marketplace.json` 的 `"name": "dev-skills"`。REQ-030 Need："an install follows the commits of `main`"（`docs/requirements/REQ-030-plugin-version-policy.md:40-41`）；non_goals 第 2 點（`:29`）。README `:41`、`:190`（沒有指定 ref 的安裝，更新時拿到最新的 `main`）。README `:37`、`:186`（重裝可能換掉自己改過的檔案，例如 `skills/dev-core/model-config.json`）。README `:43`、`:192`（「移除 plugin 是否會刪掉 plugin 的資料」沒有驗證）。FU-069 列的轉述推論："a reinstall installs the current HEAD of the marketplace clone, not a tag"（`.dev/followups.md:80`）。
  - 未驗證：這兩個指令在實際安裝上的效果。

## C10：tag 要用哪一種、用哪個指令建立？

回答：(a)。使用者的話：「全部照建議」（使用者在 Issue #126 session 自己的訊息，2026-12-03；見〈回答紀錄〉）

- **問題：** `v0.2.0` 照 `v0.1.0` 的做法，由 `gh release create --target <M>` 一個指令建立輕量 tag 和 Release；先建輕量 tag、再建 Release；還是在本機建立附註 tag 再推上去？
- **為什麼要你決定：**
  - 附註 tag 會公開建立者的身分資訊（名字、email、時區）；加簽章時還會公開簽章金鑰的身分。簽章的身分能不能公開，依規則由你決定（`skills/dev-core/references/push-scan.md` 第 5 步）。
  - Issue #126 要求 tag 和 Release 各自由你核准。`gh release create --target <M>` 用一個指令同時建立兩者（設計審查 DRS-001），所以兩個核准的時間點也是你要決定的。
- **核准時列出的內容（所有選項都一樣，設計審查 DRS3-003）：** 問你核准 tag 時，列出 tag 名稱 `v0.2.0` 和完整的 `M`。問你核准 Release 時，列出 Release 標題、notes 的 SHA-256 和 tag 名稱。(a) 的兩個核准在同一次詢問裡，各自列出自己的內容。
- **建立前的檢查（`plan.md` D6 第 5 步）：** 這是 (a) 的檢查。你核准之後、執行建立指令之前，orchestrator 再檢查一次。先 fetch，也就是從 GitHub 下載最新的 `main` 和 tag。確認 `M` 在 `main` 上。確認 tag `v0.2.0` 還不存在：只有 GitHub 回 404 才繼續。最後做 C6 的日期檢查。任何一項不通過就停。
- **選 (a2)、(b)、(c) 時：** 計畫現在只寫好 (a) 的完整步驟。你選了其他選項，`dev-implementer` 在你回答之後寫出那個選項的 D6 步驟，經過 deep review 和安全審查，才進 node T（設計審查第 3 輪的 R-VER-2 重新評估）。
- **選項：**
  - **(a) 輕量 tag，一個指令建立；兩個核准都在指令之前（建議）**
    - 做法：orchestrator 在執行指令之前問你 tag 和 Release 的核准（內容見上）。任何一個不核准，就不執行。兩個都核准、檢查也通過之後，執行 `gh release create v0.2.0 --repo jeffery777/claude-dev-skills --target <M> --title '<掃描過的標題>' --notes-file <notes 檔>`。不用 `--generate-notes`、`--notes-from-tag`、`--notes`、`--draft`、`--prerelease`。
    - 結果：tag 只有名字和 `M`，沒有建立者、時間、訊息或簽章，和 `v0.1.0` 一樣。
    - 風險：tag 和 Release 一起建立，不能只建其中一個。tag 本身沒有說明文字，說明都在 Release 上。`git describe` 預設只看附註 tag（推論；加 `--tags` 才會看輕量 tag）。
    - 成本：最低。發布前掃描的輸入只有三個文字檔：標題檔、notes 檔、tag 檔（tag 名稱和目標）。
  - **(a2) 輕量 tag，先建 tag，再建 Release**
    - 做法：你先核准 tag。orchestrator 用 GitHub 的 API 建立指向 `M` 的輕量 tag，再讀回確認。然後你核准 Release，orchestrator 在這個已經存在的 tag 上建立 Release。
    - 結果：兩個核准在時間上分開；tag 和 `v0.1.0` 一樣是輕量 tag。
    - 風險：用 API 先建 tag 的做法本專案沒有實測過。你不核准 Release 時，tag 已經存在而沒有 Release；保留或刪除要你決定（刪除是破壞性操作，R-AUTH-3）。兩個核准之間的等待可能跨過 UTC 午夜。日期檢查不通過時，如果 tag 已經存在，工作會停下來問你；這時修正 PR 要先刪除或移動 tag，那一步會在當時另外問你（`plan.md` D6 第 10 步）；C6 (b) 只適用於 tag 還不存在的時候。
    - 成本：多一個步驟和一次讀回；步驟要在你回答之後另外寫出並審查。
  - **(b) 附註 tag，不簽章**
    - 做法：在本機建立附註 tag，經過 push 掃描（含 tag 物件的建立者和訊息）。你核准後推上 tag。你再核准 Release，在這個 tag 上建立 Release。
    - 結果：tag 帶有訊息和建立時間；兩個核准分開。
    - 風險：建立者的名字、email、時區會公開，要先確認 email 是 noreply。步驟多，出錯的地方也多。日期檢查不通過時，如果 tag 已經存在，工作會停下來問你；這時修正 PR 要先刪除或移動 tag，那一步會在當時另外問你（`plan.md` D6 第 10 步）；C6 (b) 只適用於 tag 還不存在的時候。
    - 成本：多一次 push 掃描和一個 push 步驟；步驟要在你回答之後另外寫出並審查。
  - **(c) 附註 tag，加簽章**
    - 做法：同 (b)，tag 加上簽章。
    - 結果：別人可以驗證 tag 是誰建立的。
    - 風險：簽章會公開簽章金鑰的身分；push 掃描會把簽章列成要你決定的 finding。日期檢查不通過時，如果 tag 已經存在，工作會停下來問你；這時修正 PR 要先刪除或移動 tag，那一步會在當時另外問你（`plan.md` D6 第 10 步）；C6 (b) 只適用於 tag 還不存在的時候。
    - 成本：比 (b) 多一次你的決定，也需要簽章的設定。
- **建議：** (a)。理由：REQ-026 只要求 tag 名稱、tag 指向 `main` 走得到的 commit、Release 和 CHANGELOG 段落，不要求附註 tag。(a) 不公開任何個人身分資訊，步驟最少，也和 `v0.1.0` 一樣是實際用過的指令；兩個核准仍然各自問你，只是都在指令之前。如果你希望核准 tag 之後先看到 tag，再決定 Release，選 (a2)。
- **如果你不決定：** orchestrator 不能建立 tag 和 Release（node T）。/ 這個 session 的工作到 PR 為止都不受影響。
- **證據：**
  - 事實：`git cat-file -t v0.1.0` 顯示 `commit`（輕量 tag）。REQ-026 的條件（`docs/requirements/REQ-026-lessons-skill.md:300-305`）。Core v0.5.0 `review-and-security.md:95`：「tag 檢查須含實際 tag object 與隨附簽章／證書中的公開資訊」。`gh release create --help`：tag 不存在時，"one will automatically get created from the latest state of the default branch"；"Use `--target` to point to a different branch or commit for the automatic tag creation"。`.dev/issue-114/plan.md:314-319`（`v0.1.0` 的建立指令和附註 tag 的掃描要求）。immutable releases 在 2026-12-03 是關閉的（`gh api -i repos/jeffery777/claude-dev-skills/immutable-releases` 回 `{"enabled":false,"enforced_by_owner":false}`）。打開時，Release 發布後它的 tag 不能修改或刪除（`gh release create --help` 的〈Immutable Releases〉）。
  - 推論：`gh release create --target` 建立的 tag 沒有 tag 物件（`v0.1.0` 的事實符合）。tag 已經存在時，`--target` 不起作用（help 說它只用在自動建立 tag），所以建立前要確認 tag 不存在（`plan.md` D6 第 5 步）。
  - 未驗證：(a2) 先建 tag 的做法（沒有實測）。

## C11：node G（commit、push、開 PR）由誰執行？

回答：(a)。node G 之前，由你把主 session 的 effort 切到 `high` 以上。使用者的話：「全部照建議」（使用者在 Issue #126 session 自己的訊息，2026-12-03；見〈回答紀錄〉）

- **問題：** 在 node G 之前，你把這個 session（Issue #126 的主 session）的 effort 調到 `high` 以上，讓它自己 commit、push、開 PR；改由 orchestrator session 做 node G；還是你自己執行這些指令？
- **為什麼要你決定：**
  - 主 session 的 transcript 記錄的是 `claude-opus-5-5`、effort `medium`（主 agent 讀取，P1 的 brief 轉述；這次的 dispatch 不讀 transcript，未驗證）。這次工作在 work floor 的範圍內（`plan.md`〈Model and effort〉），floor 是 tier 3 以上、effort `high` 以上（R-DEL-2，`skills/dev-core/SKILL.md:172`）。
  - R-DEL-2 把紀錄行、commit message、Issue 和 PR 的文字，以及主 session 用指令做的修改，都算成寫入（`skills/dev-core/SKILL.md:175`）。主 session 的 floor check 沒通過時，它不能自己做這些寫入（設計審查 DR-003）。
  - 主 agent 不能自己改自己的 model 或 effort（`skills/dev-core/SKILL.md:176`），只有你能切換。
  - `dev-implementer` 可以把文字寫成檔案，但它不能 commit、push 或開 PR（`agents/dev-implementer.md:46`："Never commit, push, open PRs, …"）。所以這三個動作要由 floor check 通過的 session，或由你自己執行。
- **不管選哪一個：** 主 session 的 floor check 通過之前，commit message、PR 標題和內文、Issue #126 內文的更新、gate 紀錄和 merge 卡片的文字，都由 `dev-implementer` 寫成檔案（放在 worktree 之外，紀錄只寫它們的用途，不寫路徑）。C6 的日期不是這種檔案：`dev-implementer` 在最後一次 commit 之前，把它寫進 `CHANGELOG.md` 的標題和 notes 連結的錨點，並依 C6 經過審查。orchestrator session 在 node H（merge）和 node T（tag、Release）寫入之前，也要做它自己的 floor check（R-DEL-2；推論：merge、tag、Release 屬於同一個公開契約工作）。commit、push、開 PR 的授權來源，是 orchestrator session 的任務（P2 的 brief 轉述："push and open the PR … stop at the PR card"）；這張卡片在 node G 之前問你由誰執行。
- **選項：**
  - **(a) 你把這個 session 的 effort 調到 `high` 以上（建議）**
    - 做法：node G 之前，你在這個 session 把 effort 切到 `high` 或更高（model 維持 `claude-opus-5-5`，設定檔把它列在 tier 3 的 `opus` 下）。之後的回合，主 agent 的 floor check 通過，再用掃描過的檔案 commit、push、開 PR。
    - 結果：照計畫的順序做；審查和掃描都在同一個 session，不用重做。
    - 風險：切換後的值要在之後的回合由 floor check 確認；確認不到就停下來再問你。
    - 成本：你做一次切換。
  - **(b) 改由 orchestrator session 做 node G**
    - 做法：這個 session 停在 node R（實作審查通過）。orchestrator session 拿到檔案，做自己的 floor check、完整性檢查、掃描、commit、push、開 PR。
    - 結果：這個 session 不用切換。
    - 風險：依 R-DEL-2，接手的 session 要重做它用到的審查（`skills/dev-core/SKILL.md:182`），所以 node R 的審查要在 orchestrator session 再跑一次（推論）。orchestrator session 的 model 和 effort 這裡不知道。
    - 成本：多一輪 deep review 和 Security Diff Scan。
  - **(c) 你自己執行 commit、push、開 PR 的指令**
    - 做法：這個 session 給你掃描過的檔案和逐條指令；你在自己的終端機執行；這個 session 在每一步之間派出唯讀的掃描。
    - 結果：主 session 不做寫入。
    - 風險：手動步驟多，容易漏掉一步。commit 的作者（author）、提交者（committer）和簽章設定來自你的 git 設定。commit 之前就要檢查預定的 author／committer、message、trailers 和簽章設定（Core v0.5.0 `contracts/review-and-security.md:93`）。這個檢查要在你執行 commit 的同一個環境裡做；或者在 commit 之後、push 之前，讀回實際的 commit 物件來檢查（設計審查 DRS3-005）。push 掃描時再查一次。
    - 成本：你要做好幾個步驟。
- **建議：** (a)。理由：成本最低，不用重做審查；model 已經是設定檔 tier 3 的 ID，只差 effort。
- **如果你不決定：** node G 停住。/ node U 和 node R 照常進行；這張卡片要在 node G 之前回答。
- **證據：**
  - 事實：`skills/dev-core/model-config.json`（基準 commit）：`opus` 是 tier 3，ID `claude-opus-5-5`；role `implement` 是 `opus`、effort `high` 到 `max`。R-DEL-2 的規定見上面的引用。
  - 推論：(b) 要重做 node R 的審查。
  - 未驗證：主 session 的 model 和 effort（轉述）；orchestrator session 的 model 和 effort；orchestrator session 任務的原文（P2 的 brief 轉述，這次沒有讀原文）。

## 給你參考，不需要決定

- notes 放在 `.dev/issue-126/release-notes-v0.2.0.md`，和 PR 一起 commit。原因：notes 會經過實作審查和 commit 掃描；orchestrator 發布的是 `M` 上的那個檔案，所以發布的文字和審查過的文字逐位元組相同（`plan.md` 的 D5、D6）。`v0.1.0` 時，notes 草稿放在 repository 外面，而且那個資料夾的路徑含有帳號名稱（Issue #114 設計審查 DR-S-09）。
- merge 卡片會附上 notes 的全文，讓你在核准 merge、tag、Release 之前看到 Release 會發布的文字。
- Release 標題：`dev-skills v0.2.0`（沿用 `v0.1.0`）。
- FU-027 那一列要補的英文引用（MR125-01）見 `plan.md` 的 D4。這只是補上你在 Issue #120 已經給的回答，沒有選項；V1 到 V5 的解讀寫明是 orchestrator session 的解讀。
- CHANGELOG 的 Issue #126 條目草稿見 `plan.md` 的 D2；定稿時會引用你對這組卡片的回答。
- CHANGELOG 檔頭（`:7-13`）不改，因為每一句都仍然正確。
- 這個 session 不 merge、不建 tag、不建 Release；它停在 PR 和 merge 卡片。
