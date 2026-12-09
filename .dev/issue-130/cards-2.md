# Issue #130 決策卡片（第 2 組，設計審查第 1 輪之後）

英文部分依 ASD-STE100 原則編寫，未完成完整符合性驗證；繁體中文部分採白話寫作，不主張符合 ASD-STE100。

狀態：已回答（2026-12-08）。

## 回答紀錄（2026-12-08，orchestrator session 轉述）

- 使用者的話（使用者在 orchestrator session 的回覆，由 orchestrator session 轉述到 Issue #130 session，2026-12-08；不是使用者在 Issue #130 session 自己的訊息；原始訊息這裡沒有讀到，未驗證）：「照建議選 a」
- 轉述的解讀（orchestrator session）：R1-C1 a，採用本卡修正後的開頭段；C2 (a) 的接受句不變。
- 主 agent 的判斷：R1-C1 不涉及風險接受，選的是建議選項，而且公開文字變得更保守，所以依轉述繼續；使用者可以在 Issue #130 session 更正。
- 套用的地方：`CHANGELOG.md` `[0.3.0]` 開頭段、`.dev/issue-130/release-notes-v0.3.0.md` 的〈已知限制〉、`plan.md`〈Card answers〉。

來源：`.dev/issue-130/reviews/design-round-1.md`（第 1 輪設計審查紀錄；deep 和 security 兩份審查的讀回都是 `PASS`，都算數）、`.dev/issue-130/cards-1.md` 卡片 C3、`skills/dev-core/SKILL.md`（R-DEL-2）、`skills/dev-core/references/model-effort-readback.md`、`vendor/engineering-workflow-core/contracts/workflow.md`、`.dev/issue-128/plan.md`、`.dev/issue-128/reviews/design-round-2.md`。行號都是基準 commit `005f3b88c7d1519a76b8a01caae92f1f45a0af2b` 的行號。

回答方式：「R1-C1 選項」，例如「R1-C1 a」。(a) 是建議的選項。這張卡片不涉及新的風險接受；你在 C2 (a) 的接受句仍然有效，內容沒有改變。

## 為什麼有這張卡片

你在 C3 選了 (a)，也就是逐字採用卡片裡那段英文開頭段。設計審查之後，有 5 個 finding 要改到這段文字，所以要再問你一次。其他 finding 只改計畫和交接步驟，不改公開文字，已經直接修正（見審查紀錄）。

## R1-C1：`[0.3.0]` 開頭段要不要改成修正後的文字？

回答：(a)。使用者的話：「照建議選 a」（orchestrator session 轉述，2026-12-08；見〈回答紀錄〉）

- **問題：** `[0.3.0]` 開頭段要用下面修正後的文字 (a)、只把第 3 項改窄的版本 (b)，還是維持 C3 (a) 的原文 (c)？
- **為什麼要你決定：** C3 (a) 是逐字選定的公開文字。改動它要你同意。
- **5 個 finding 各自改了什麼（白話）：**
  1. 第 4 項（DRS-003，SHOULD-FIX）：原文寫「在 Core #41 的讀法下，這部分不符合 Core v0.5.0」。但 pin 住的 Core v0.5.0 本身（`vendor/engineering-workflow-core/contracts/workflow.md:63`）可能就已經要求這個讀回（推論；`.dev/issue-128/plan.md:130-131` 和 MR129-01 的紀錄）。原文把依據說窄了；你的接受句「可能仍放寬 pin 住的 Core v0.5.0」沒有這個條件。改法：刪掉「在 Core #41 的讀法下」，改成「可能不符合」。
  2. 第 4 項（DRS-006，NIT）：補一句「這不是其他專案使用者的接受」。R-DEL-2 和 Issue #128 的條目都這樣寫（`skills/dev-core/SKILL.md:176`；`CHANGELOG.md:48-50`）。
  3. 第 5 項（DRS-005 和 RR-1，NIT）：原文只說「session 工具讀到的值可能是要求值，不是實際值」，好像 subagent 的讀回就是實際值。其實任何讀回都只拿到 host 記錄的值，實際值一律是 `unknown`（`skills/dev-core/references/model-effort-readback.md:522-523`；R-DEL-2 `:174`）。原文的來源也只有 merge gate 紀錄（審查摘要，不是原始證據）。改法：先講所有讀回，再講 session 工具，來源改成 R-DEL-2。
  4. 第 3 項第二句（DR-005，NIT）：原文說「Issue #128 之前沒更新的安裝仍是 DL-049 第 (2) 點」。對比 Issue #104 更舊的安裝不成立，因為 DL-049 是 Issue #104 才加的（`git show 23ed6dd:skills/dev-core/deltas.md` 有這一列，它的 parent 沒有）。Issue #130 的 Scope 也沒有列這句。改法：刪掉（第 6 項已經寫了 DL-052 取代 DL-049 第 (2) 點）。
  5. 第 2 項（RR-2，推論）：DL-052 讓每一次 subagent dispatch 都要讀回，但這在 Cowork 沒有驗證過。改法：補一句「未驗證」。
- **選項：**
  - **(a) 改成修正後的文字（建議）**
    - 做法：開頭段逐字如下（`<date>` 依 C4；只列出和 C3 (a) 不同的第 2 到 5 項，第 1、6、7 項和開頭句維持 C3 (a) 原文）：

      ```markdown
      - In Cowork, Check for Updates updates the marketplace but does not
        switch an installed plugin (inference from maintainer runs; FU-069
        item 5). The known way to get a new commit in Cowork is Check for
        Updates, then an uninstall and an install of `dev-skills` from the
        same marketplace (README; REQ-030). A reinstall installs the current
        HEAD of the marketplace copy, not a tag (inference from a maintainer
        run, relayed; FU-069). Not verified in Cowork (FU-069 items 1 to 4):
        a Cowork session in the cloud, a required review or scan, whether
        pack reads prompt, and `dev-retro`. The read-back of each subagent
        dispatch (DL-052) is not verified in Cowork either.
      - An install that has not been updated since Issue #120 keeps the
        older `dev-retro` text, which counts a fix of this pack as released
        when it is merged to `main`. The REQ-026 Notes give a measure for
        such sessions, with the user as owner.
      - No read-back gate for a started session (FU-067). The main agent
        reads back every subagent dispatch (DL-052), but this pack has no
        read-back gate yet for the model and effort of a session that the
        main agent starts. That part may not conform to the pinned Core
        v0.5.0 (inference; the Issue #128 entries below). Until FU-067 is
        done, only the started session's own floor check applies, and it
        covers only work under the floor; the main agent tells the user
        before such a session starts. The maintainer explicitly accepted
        this risk for this release (card C2 (a) of Issue #130); this is not
        an acceptance by the users of other projects.
      - A read-back gives the model and effort that the host records, not
        the effective setting, which stays `unknown` (R-DEL-2). For a
        session that it starts, the main agent reads these values with the
        host's session tool, and the value can be the requested value
        (R-DEL-2; this read is not tested in this pack).
      ```

    - 結果：5 個 finding 都在公開文字裡處理；你的接受句和文字一致。
    - 風險：低；第 5 項最後半句「not tested in this pack」是推論（Issue #128 的 smoke test 只讀回了 subagent，DL-052 那一列，`skills/dev-core/deltas.md:75`），node R 會再確認。
    - 成本：沒有額外工作。
  - **(b) 同 (a)，但第 3 項第二句改窄，不刪**
    - 做法：(a) 的文字，第 3 項保留第二句並改成：「An install that has Issue #104 but not Issue #128 (for example one at `v0.1.0` or `v0.2.0`) keeps DL-049 item (2), which reads back the model and effort of only three kinds of dispatch before a merge.」
    - 結果：明確告訴舊版使用者還沒有每次讀回。
    - 風險：句子較長；「`v0.1.0` 包含 Issue #104」來自審查者的指令結果（`git merge-base --is-ancestor 23ed6dd d986e57` exit 0），node U 前我會再跑一次確認。
    - 成本：沒有額外工作。
  - **(c) 維持 C3 (a) 的原文**
    - 做法：不改；5 個 finding 記成殘餘風險。
    - 結果：公開文字和你原本選的一字不差。
    - 風險：第 4 項把不符合的依據說窄了（審查評為 SHOULD-FIX）；第 5 項可能被讀成「subagent 讀回就是實際值」。
    - 成本：沒有。
- **建議：** (a)。理由：修正讓公開文字和你的接受句一致（DRS-003），也不再暗示讀回能證明實際值；刪掉第 3 項第二句是最小的改法，第 6 項已經說明 DL-049 被取代。
- **如果你不決定：** node U 不能寫開頭段和 notes 的〈已知限制〉。/ FU-067 的備註、CHANGELOG 的 Issue #130 條目和 notes 的其他部分可以先寫。
- **證據：**
  - 事實：`vendor/engineering-workflow-core/contracts/workflow.md:63`「Thread/session/schedule 是各接口獨立操作，另查公開契約、權限、回應與操作後讀回」；`.dev/issue-128/plan.md:129-131`；`skills/dev-core/references/model-effort-readback.md:522-523`「A recorded value is not the effective value; the effective setting stays `unknown`」；R-DEL-2（`skills/dev-core/SKILL.md:174`）「The transcript records the requested values; the effective setting stays `unknown`」；R-DEL-2（`:176`）「The value that it reads is the recorded value of the session」；`CHANGELOG.md:45-55`（Issue #128 的已知缺陷條目）。
  - 推論：`workflow.md:63` 本身就要求 session 的讀回（Issue #128 的紀錄也標成推論）；session 工具的讀取在本 pack 沒有測試。
  - 未驗證：DL-052 的讀回在 Cowork 的行為。
