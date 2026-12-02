# Issue #120 決策卡片（第 1 組，設計審查第 2 輪後修訂；回答已記錄，含 C3-4 第二版）

繁體中文部分採白話寫作，不主張符合 ASD-STE100。卡片裡的英文規則原文依 ASD-STE100 原則編寫，尚未完成完整符合性驗證。

來源：Issue #120 內文與留言、`.dev/issue-120/plan.md`（SHA-256 `0c24ec1e527abcd88b1a435ba519b69b6444cbd0d524b63515034457d1051387`）、設計審查紀錄 `.dev/issue-120/reviews/design-round-1.md` 與 `.dev/issue-120/reviews/design-round-2.md`、`.dev/issue-119/cards-1.md` 的〈C1 第二版〉。

回答方式：每張卡片只問一個問題，各有自己的編號（C1-1 到 C3-4）和回答欄。請逐張回答，格式是「卡片編號 選項」，例如「C3-1 b」。C1-4 只在 C1-1 選 (a) 時有作用。卡片本身不授權任何動作，只有使用者的回答算數。卡片的回答也不是發布任何教訓的指示（`skills/dev-retro/SKILL.md:192-195`）。

## 回答紀錄（2026-12-01，由 orchestrator session 轉述）

使用者在 orchestrator session 的話（由 orchestrator session 轉述，2026-12-01；這次的 `dev-implementer` 沒有讀到原始訊息，未驗證）：

1. 「原則上全部照建議。」
2. 關於 C3-4：「原則上發行說明一定要寫（因為不能要求主管或用戶自己去看每個commit或MR/PR的change log），所以發行說明可以是和上一版之間所有chagelog或者Issus的重點總結，要說明新增了哪些功能、修正了哪些bug或者文件。但不是把所有的changelog再抄一遍，對嗎？」
3. orchestrator session 整理各卡答案之後：「可以，照這樣轉給子 session。」
4. 關於〈C3-4 第二版〉：「C3-4 a」（由 orchestrator session 轉述，2026-12-01；這次的 `dev-implementer`（node U4）沒有讀到原始訊息，未驗證）。orchestrator session 同時轉述：使用者沒有排除任何 agent 加的項目，所以第 4 條照卡片原文寫；選 (a) 表示使用者同意刪掉 REQ-030 Need 的半句 ", and its GitHub Release carries the matching section of `CHANGELOG.md`"，並取代 Issue #120 Decision 的 "REQ-030 does not change"；REQ-030 只改這半句（和 Related 的連結），`version` 和 manifest 不變。

orchestrator session 整理的各卡答案（轉述）：C1-1 e、C1-2 c、C1-3 a、C1-4 不適用（C1-1 選 e）、C2-1 a、C2-2 a、C2-3 a、C3-1 a、C3-2 a、C3-3 a。C3-4 沒有照建議：照使用者的話改寫成〈C3-4 第二版〉，回答欄當時留空；第二版的回答是 (a)（第 4 點）。

上面「來源」的 `plan.md` SHA-256 是卡片寫成時的版本；之後計畫記下了這些回答，內容已改。

名詞：

- tagged release：同時有 tag、有附 release notes 的 GitHub Release、`CHANGELOG.md` 有對應版本段的版本。這是你回答「C1 e」時選的定義（`.dev/issue-119/cards-1.md:78-79`）。
- 「C1 e」和「C1-1 (e)」不同：「C1 e」是你在 Issue #119 的卡片選的定義。「C1-1 (e)」是本組卡片 C1-1 新加的選項，講的是規則要怎麼寫。
- fix PR（修正 PR）：這個 repo（`jeffery777/claude-dev-skills`）裡完成修正的 pull request。
- fix commit（修正 commit）：fix PR merge 進 `main` 時產生的 commit。修正有好幾個 PR 時，是最後 merge 的那個 PR 的 commit。
- 「`main` 可達」：從 `main` 往回追，追得到這個 commit。意思是這個 commit 已經是 `main` 歷史的一部分。
- revert（撤銷）：後來的一個 commit 把修正改回去，可能是全部改回，也可能只改回一部分。
- prerelease（預先發行版）：GitHub 上標成「預先發行」的版本，例如 `v0.2.0-rc.1`。
- 標記：`dev-retro` 在安全教訓草稿上加的一句註記。現在的原文是 "publish only after the fix is released"（`skills/dev-retro/SKILL.md:197-198`）。
- 升級（promote）：把教訓寫進規則或記錄。發布（publish）：把教訓貼到公開的地方。
- 證據：agent 拿給你看的資料，例如 PR 連結和 tag。證據不是授權；要不要升級或發布，仍由你決定。
- 具名接受：你在卡片的回答裡寫明接受某個風險。只有這樣才算接受（Issue #114 卡片 C3 (a)，`.dev/followups.md` 的 FU-027 列）。
- 管理措施：靠人執行的流程。Core 要求它有實際負責人、可檢查的前提、可行的維持方式，以及失效時的停止或交接（`vendor/engineering-workflow-core/contracts/workflow.md:93`）。
- 審查發現的代號：DR 和 SR 是第 1 輪的 deep review 和 security review（`reviews/design-round-1.md`）；R2 和 SR2 是第 2 輪的 deep review 和 security review；RR 是第 2 輪的其他小事項（`reviews/design-round-2.md`）。

## C1 組：「released」的新規則原文

### C1 組的共同資訊

- **本組回答的審查發現：** C1-1 回答第 2 輪之後的 R-VER-2 重新評估，並列出 agent 加的條件（DR-007 要求這些條件要給你看）。C1-2 回答 DR-001 與 SR-005，並加上 R2-005 的「依路徑找」和 SR2-003 的嚴格做法。C1-3 回答 DR-002（依 R2-007 修正了說明）。C1-4 回答 SR-001 的 (c) 部分，並加上 R2-005 的「等你回覆」選項。SR-001 的其他部分、SR-002、SR-003、SR-004、DR-003，以及第 2 輪的 R2-001、R2-002、SR2-001、SR2-004 到 SR2-007，已在計畫裡修正，修正結果就在下面的原文裡。
- **為什麼要你決定：** 這是安全規則，也是公開發布的規則文字（R-RIG-1，`strict`）。原文裡有不在你原話裡的條件，這些條件要給你看（dev-plan 第 2 步）。C1-3 要改草稿標記的文字，這超出 Issue #120 的範圍（Issue #120 的 Out of scope：「Other changes to `dev-retro`」）。DR-001 與 DR-002 是 MUST-FIX，在你回答前維持開啟（R-REV-3）。agent 不能自己決定安全規則。
- **前提（推論，依 `docs/requirements/REQ-030-plugin-version-policy.md:37-40`）：** 安裝跟著 `main` 走。修正 merge 之後，安裝在下次更新時就會拿到修正，不必等 tag。修正的 PR、commit 和 CHANGELOG 條目，在 merge 時就公開描述了修正。所以「等 tagged release」只延後教訓文字的公開，不延後修正送到使用者。
- **影響：** 現在的規則讓本 pack 的安全教訓在修正 merge 到 `main` 之後就能公開。新規則改成要等 tagged release。原文寫錯時，可能把沒有 release 的修正誤判為 released，教訓就太早公開；也可能永遠過不了，教訓就一直等。

### 建議的原文（逐字；C1-1 選 (e)、C1-2 選 (c)、C1-3 選 (a) 時的版本）

`skills/dev-retro/SKILL.md`，取代基準 commit `22ad9a9` 的 `:196-201`：

```markdown
- A lesson from a security problem that is not fixed is promoted or
  published only after the fix is released. Mark its draft "publish only
  after the fix is released (`dev-retro`, Word-for-word review and
  posting)". There is no exemption. When the fix status is not known, the
  problem counts as not fixed. A residual risk that the user accepted in a
  card is not a security problem that is not fixed.
- For this pack, with its files under `vendor/`, a fix counts as released
  only when a tagged release contains it. A tagged release has all of
  these:
  - a tag of `jeffery777/claude-dev-skills` whose whole name matches
    `v[0-9]+\.[0-9]+\.[0-9]+`, on a commit that `main` reaches;
  - a GitHub Release of that tag that is not a draft or a prerelease and
    has release notes;
  - a `## [X.Y.Z]` section in the `CHANGELOG.md` of that tag.

  A fix that is merged to `main` but that no tagged release contains is
  not released. A fix that a later commit reverts is not released.
- Before an agent promotes or publishes a lesson from a security problem
  of this pack, it gives the user this evidence: each pull request of
  `jeffery777/claude-dev-skills` that makes the fix, with its link, title,
  state, base and merge commit; the tag; the link of its GitHub Release;
  the `## [X.Y.Z]` line of the `CHANGELOG.md` of that tag; and each later
  commit on `main` that changes a file of the fix, with the reason why it
  does not revert the fix. The agent does not promote or publish the
  lesson until the user confirms, in the user's own message, that a tagged
  release contains the fix. Without that confirmation, the lesson waits.
  The Notes of REQ-026 of `jeffery777/claude-dev-skills` give commands
  that help to collect this evidence; they are an aid, not a rule.
```

REQ-026 的 Acceptance，取代 `:275` 的 "A lesson from a security" 到 `:281` 結尾（同一項的其他文字不變）：

```markdown
A lesson from a security problem that is not fixed is promoted or
published only after the fix is released, and its draft has the mark
"publish only after the fix is released (`dev-retro`, Word-for-word
review and posting)". There is no exemption. When the fix status is not
known, the problem counts as not fixed (card D19-PR2-C1 (3a)). A residual
risk that the user accepted in a card is not a security problem that is
not fixed (review card V3 (a); card D19-PR4-C2 (2a); D-019 PR-4). For
this pack, with its files under `vendor/`, a fix counts as released only
when a tagged release contains it: a tag of
`jeffery777/claude-dev-skills` whose whole name matches
`v[0-9]+\.[0-9]+\.[0-9]+`, on a commit that `main` reaches; a GitHub
Release of that tag that is not a draft or a prerelease and has release
notes; and a `## [X.Y.Z]` section in the `CHANGELOG.md` of that tag. A
fix that is merged to `main` but that no tagged release contains is not
released, and a fix that a later commit reverts is not released (card C1
(e) of `.dev/issue-119/cards-1.md`; cards C1-1 and C1-2 of
`.dev/issue-120/cards-1.md`). Before an agent promotes or publishes a
lesson from a security problem of this pack, it gives the user the
evidence that `skills/dev-retro/SKILL.md` lists (section "Word-for-word
review and posting"). It does not promote or publish the lesson until the
user confirms, in the user's own message, that a tagged release contains
the fix; without that confirmation, the lesson waits (card C1-1 of
`.dev/issue-120/cards-1.md`). The Notes give commands that help to
collect the evidence; they are an aid, not a rule.
```

REQ-026 Notes 的新項目（只在 C1-1 選 (e) 時加入，放在 FU-027 註記之前；它是輔助，不是規則）：

```markdown
- How to collect the evidence of the security wait (an aid for the user
  and the agent, not a rule; card C1-1 of `.dev/issue-120/cards-1.md`).
  Use a clone of `jeffery777/claude-dev-skills`. Before a value goes into
  a command, check it in the text: a pull request number matches
  `[0-9]+`, a commit ID matches `[0-9a-f]{40}`, a tag name matches
  `v[0-9]+\.[0-9]+\.[0-9]+`, and a path matches `[A-Za-z0-9._/-]+`. Do
  not use a value that fails.
  1. `git remote get-url origin` prints the https or the ssh URL of
     `jeffery777/claude-dev-skills` on `github.com`, with or without
     `.git`. Compare it, and do not record a value that does not match.
  2. `git fetch origin --tags +refs/heads/main:refs/remotes/origin/main`.
  3. For each fix pull request `<n>` of this repository (a pull request or
     an Issue of another repository, for example of Core, is not one):
     `gh pr view <n> --repo github.com/jeffery777/claude-dev-skills
     --json url,title,state,baseRefName,mergeCommit,mergedAt,files`. Each
     one shows `MERGED` and the base `main`. The fix commit is the merge
     commit with the latest `mergedAt`.
  4. `git tag --merged refs/remotes/origin/main --contains <fix commit>`.
     Use a tag `vX.Y.Z` in the output whose whole name matches
     `v[0-9]+\.[0-9]+\.[0-9]+`.
  5. `gh release view vX.Y.Z --repo
     github.com/jeffery777/claude-dev-skills --json
     url,isDraft,isPrerelease,body` shows `false` for `isDraft` and
     `isPrerelease`, and a `body` that is not empty.
  6. `git show refs/tags/vX.Y.Z:CHANGELOG.md` has a line that starts with
     `## [X.Y.Z]`.
  7. `git log --pretty=oneline <fix commit>..refs/remotes/origin/main --
     <each path that a fix pull request changed>` lists the later commits
     that change a file of the fix. Read each one with
     `git show <commit> -- <those paths>`.
```

### 另一個完整原文（逐字；C1-1 選 (a)、C1-2 選 (c)、C1-3 選 (a)、C1-4 選 (a) 時的版本）

`skills/dev-retro/SKILL.md`，取代同一段：

```markdown
- A lesson from a security problem that is not fixed is promoted or
  published only after the fix is released. Mark its draft "publish only
  after the fix is released (`dev-retro`, Word-for-word review and
  posting)". There is no exemption. When the fix status is not known, the
  problem counts as not fixed. A residual risk that the user accepted in a
  card is not a security problem that is not fixed.
- For this pack, with its files under `vendor/`, a fix counts as released
  only when a tagged release contains it. A tagged release has all of
  these:
  - a tag of `jeffery777/claude-dev-skills` whose whole name matches
    `v[0-9]+\.[0-9]+\.[0-9]+`, on a commit that `main` reaches;
  - a GitHub Release of that tag that is not a draft or a prerelease and
    has release notes;
  - a `## [X.Y.Z]` section in the `CHANGELOG.md` of that tag.

  A fix that is merged to `main` but that no tagged release contains is
  not released. A fix that a later commit reverts is not released; the
  fix commit is then the commit that fixes the problem again.
- A fix pull request is a pull request of `jeffery777/claude-dev-skills`
  that the record of the fix names (the Issue, the finding or the
  follow-up row). A pull request or an Issue of another repository (for
  example of Core) gives no fix commit. Each pull request of the fix shows
  `MERGED` and the base `main`, and the fix commit is the merge commit of
  the one that was merged last. Otherwise the fix commit is not known.
- `dev-retro` does not do this check. Immediately before a lesson from a
  security problem of this pack is promoted or published, the user, or the
  agent that does that work on the user's separate instruction, does the
  check in a clone of `jeffery777/claude-dev-skills`. Before a value goes
  into a command, check it in the text: a pull request number matches
  `[0-9]+`, a commit ID matches `[0-9a-f]{40}`, a tag name matches
  `v[0-9]+\.[0-9]+\.[0-9]+`, and a path matches `[A-Za-z0-9._/-]+`.
  1. `git remote get-url origin` prints
     `https://github.com/jeffery777/claude-dev-skills`, or the ssh URL of
     the same repository on `github.com`, with or without `.git`. Compare
     it, and do not record a value that does not match.
  2. `git fetch origin --tags +refs/heads/main:refs/remotes/origin/main`.
  3. For each fix pull request `<n>`, `gh pr view <n> --repo
     github.com/jeffery777/claude-dev-skills --json
     state,baseRefName,mergeCommit,mergedAt,files` shows `MERGED` and the
     base `main`. The fix commit is the merge commit with the latest
     `mergedAt`, and `git cat-file -t <fix commit>` prints `commit`.
  4. `git tag --merged refs/remotes/origin/main --contains <fix commit>`.
     Use one tag `vX.Y.Z` in the output whose whole name matches
     `v[0-9]+\.[0-9]+\.[0-9]+`.
  5. `gh release view vX.Y.Z --repo
     github.com/jeffery777/claude-dev-skills --json
     isDraft,isPrerelease,body` shows `false` for `isDraft` and
     `isPrerelease`, and a `body` that is not empty.
  6. `git show refs/tags/vX.Y.Z:CHANGELOG.md` has a line that starts with
     `## [X.Y.Z]`.
  7. `git log --pretty=oneline <fix commit>..refs/remotes/origin/main --
     <each path that a fix pull request changed>`: for each commit in the
     output, `git show` shows that it does not revert the fix.

  When the fix commit is not known, a value fails its text check, a step
  does not show what it says, or a result is not clear, the fix counts as
  not released. Then the lesson is not promoted or published, and the
  agent tells the user. Before the agent promotes or publishes the lesson,
  it shows the user the check result: each fix pull request, the record
  that names it, the fix commit, the tag, and each commit that step 7
  lists, with the reason why it does not revert the fix. The result is
  evidence, not authority.
```

REQ-026 的 Acceptance，取代同一段：

```markdown
A lesson from a security problem that is not fixed is promoted or
published only after the fix is released, and its draft has the mark
"publish only after the fix is released (`dev-retro`, Word-for-word
review and posting)". There is no exemption. When the fix status is not
known, the problem counts as not fixed (card D19-PR2-C1 (3a)). A residual
risk that the user accepted in a card is not a security problem that is
not fixed (review card V3 (a); card D19-PR4-C2 (2a); D-019 PR-4). For
this pack, with its files under `vendor/`, a fix counts as released only
when a tagged release contains it: a tag of
`jeffery777/claude-dev-skills` whose whole name matches
`v[0-9]+\.[0-9]+\.[0-9]+`, on a commit that `main` reaches; a GitHub
Release of that tag that is not a draft or a prerelease and has release
notes; and a `## [X.Y.Z]` section in the `CHANGELOG.md` of that tag. A
fix that is merged to `main` but that no tagged release contains is not
released, and a fix that a later commit reverts is not released (card C1
(e) of `.dev/issue-119/cards-1.md`; cards C1-1 and C1-2 of
`.dev/issue-120/cards-1.md`). A fix pull request is a pull request of
`jeffery777/claude-dev-skills` that the record of the fix names; a pull
request or an Issue of another repository gives no fix commit. Each pull
request of the fix is merged to `main`, and the fix commit is the merge
commit of the one that was merged last; otherwise the fix commit is not
known. `dev-retro` does not do this check. Immediately before a lesson
from a security problem of this pack is promoted or published, the user,
or the agent that does that work on the user's separate instruction, does
the check with the steps of `skills/dev-retro/SKILL.md` (section
"Word-for-word review and posting"). When the fix commit is not known, a
value fails its text check, a step does not show what it says, or a
result is not clear, the fix counts as not released; the lesson is not
promoted or published, and the agent tells the user. Before the promotion
or the publication, the agent shows the user the check result (each fix
pull request, its record, the fix commit, the tag, and each commit that
the revert step lists, with the reason why it does not revert the fix);
the result is evidence, not authority (card C1-4 of
`.dev/issue-120/cards-1.md`).
```

選 (a) 時，REQ-026 Notes 不加輔助項目，因為步驟已經在 SKILL 裡。選其他答案時，原文怎麼變：見 `plan.md` D1 的 "Variants for the other answers to card C1"。

### C1 組的共同證據

- 事實：
  - 現在的規則在 `skills/dev-retro/SKILL.md:196-201`（基準 commit `22ad9a9`）："For this pack, a fix counts as released when it is merged to `main`"。這個舊定義來自 D-019 PR-4 的審查卡片 V3 (a)（`docs/requirements/log.md:90`）。
  - `git tag --merged origin/main --contains v0.1.0` 和 `git tag --merged origin/main --contains 'origin/main~2'` 都印出 `v0.1.0`（2026-12-01）。所以沒有文字檢查時，tag 名稱或運算式都能冒充 fix commit（SR-001）。
  - `gh pr view 124 --repo github.com/jeffery777/claude-dev-skills --json state,baseRefName,mergeCommit,mergedAt,url,files` 回傳 `MERGED`、`main`、`22ad9a9...`、merge 時間、PR 連結和 7 個檔案（2026-12-01）。
  - `man gitrevisions` 第 3 到 5 項：本機的 tag 和 branch 比 `refs/remotes/` 先被解析。
  - `git remote get-url origin` 在這個 worktree 的值，符合這個 repo 的 https 或 ssh 形式（用 shell `case` 比對，沒有記下值）。
  - Issue #120 的 Out of scope 有「Other changes to `dev-retro`」；Acceptance 草稿有「The rule says how a run checks this」。
- 推論：上面的前提段；撤銷後檢查仍找得到 tag；貼文的 agent 沒有載入 `dev-retro`；標記跟著草稿走。
- 未驗證：GitHub 的 Revert 按鈕產生的 commit 訊息是否一定含 "Revert"（沒有測試）；C1-1 (c) 的 GitHub API 做法；`git fetch` 加上 `main` 的 refspec 後，在只抓部分 branch 的 clone 裡能更新 `refs/remotes/origin/main`（SR2-006 的說法，這次沒有執行 fetch）。

### C1-1：規則要寫成「agent 給你證據、等你確認」(e)，還是「agent 自己跑完整檢查」(a)？

回答：(e)。使用者的話：「原則上全部照建議。」、「可以，照這樣轉給子 session。」（由 orchestrator session 轉述，2026-12-01；見〈回答紀錄〉）

- **問題：** 「released」的規則要用哪一種寫法？
- **為什麼要你決定：** 見本組共同資訊。另外，main agent 依 R-VER-2 重新評估後，建議改用新的寫法 (e)。(e) 會改變由誰判斷「已 released」，所以要你決定。
- **為什麼多了選項 (e)（R-VER-2 重新評估）：**
  - 連續兩輪設計審查，都在同一個機制上找到新的阻擋問題：第 1 輪是 DR-001、DR-002、SR-001，第 2 輪是 R2-001、SR2-001。
  - 這個機制是：公開的規則裡寫一串要 agent 自己跑的指令，而指令裡的值（PR 編號、commit ID、tag 名稱）要先在文字上檢查。每修一次，就出現新的漏洞。
  - main agent 依 R-VER-2 判斷：這是設計前提的問題，不是品質問題。所以不提高模型或推理程度，而是重新檢查前提。
  - 規則文字原本 6 行。第 2 輪審查的版本是 56 行；修完第 2 輪的問題後是 62 行（計畫 D1）。
  - 前提：教訓本來就只由你貼，或由 agent 照你另外的指示貼（`skills/dev-retro/SKILL.md:192-195`）。等待只保護教訓文字，因為安裝跟著 `main` 走（推論）。所以你本來就是每次貼文的關卡（推論）。
  - 因此 (e) 讓規則只寫定義和一個義務：agent 把證據給你看，等你確認。指令清單搬到 REQ-026 Notes，當作輔助。
- **agent 加的條件（不在你的原話裡）：**
  - 兩種寫法都有：
    - tag 要在「`main` 可達」的 commit 上。
    - tag 名稱要整個符合 `v數字.數字.數字`。
    - prerelease 和草稿（draft）Release 不算。
    - 「本 pack」包含 `vendor/` 底下的檔案，也就是隨 pack 發布的 Core 副本。理由：`vendor/` 是本 pack 公開發布的檔案之一（RR-11）。
    - 修正被撤銷就不算 released（怎麼找，由 C1-2 決定）。
    - 只適用本 pack 的安全問題。其他專案的教訓不受這個限制。
  - 只有 (e) 有：
    - agent 升級或發布前，要把證據給你看：每個 fix PR 的連結、標題、狀態、base、merge commit；tag；GitHub Release 的連結；那個 tag 的 `CHANGELOG.md` 版本行；修正之後改過同樣檔案的每個 commit，以及它為什麼不算撤銷。
    - 你在自己的訊息裡確認「有 tagged release 包含這個修正」之前，agent 不升級、不發布；沒有確認，教訓就等。
    - 指令清單放在 REQ-026 Notes，是輔助，不是規則。
  - 只有 (a) 有：
    - 先確認 clone 的 `origin` 是這個 repo（第 1 步）；比對後，不記下不相符的值。
    - 用 `git fetch` 取得遠端的 tag 和 `main`（第 2 步），並寫明 `main` 的 refspec。
    - 用完整的 `refs/remotes/origin/main` 和 `refs/tags/vX.Y.Z`，不用簡寫。
    - fix PR 必須是這個 repo 的 PR；別的 repo（例如 Core）的 PR 或 Issue 不算。每個 fix PR 都要是 `MERGED`、base 是 `main`。fix commit 是最後 merge 的那個 PR（看 `mergedAt`）的 merge commit。
    - fix commit 要是完整的 40 個小寫十六進位字元，而且 `git cat-file -t` 印出 `commit`。
    - 值放進指令之前先檢查文字：PR 編號只能是數字；commit ID 是 40 個小寫十六進位字元；tag 符合 `v數字.數字.數字`；路徑只含英文字母、數字和 `._/-`。
    - `gh` 指令用 `--repo github.com/jeffery777/claude-dev-skills`，固定 GitHub 主機。
    - 檢查由你做，或由照你另外指示做事的 agent 做，時間是升級或發布前一刻。
    - 任何值的文字檢查沒過、任何步驟沒有顯示它該顯示的結果、或結果不清楚，就算沒有 released。這時教訓不升級、不發布，agent 告訴你。
- **選項：**
  - **(a) 完整的指令步驟寫在 SKILL**
    - 做法：用上面的「另一個完整原文」。SKILL 有定義、fix PR 的來源、文字檢查和 7 個步驟；REQ-026 寫同樣的意思，並指向 SKILL 的步驟。
    - 結果：每個條件都有一個步驟可以檢查。agent 自己判斷「已 released」，不必等你。
    - 風險：兩輪審查都在這個做法上找到新的阻擋問題，可能還有沒找到的（推論）。公開規則文字 62 行；之後 `git` 或 `gh` 改變行為時，步驟可能要跟著改（推論）。第 7 步要 agent 自己判斷每個 commit 是否撤銷修正，可能判斷錯（SR2-003）。
    - 成本：U1 一個節點，加上 deep review 和 Security Diff Scan；之後還要維護這些步驟。
  - **(b) SKILL 只寫條件，步驟放進 REQ-026 Notes**
    - 做法：SKILL 留下 (a) 的定義、不算 released 的情況、fix PR 的來源和失敗處理。文字檢查和 7 個步驟搬到 REQ-026 的 Notes。
    - 結果：公開的規則文字比 (a) 短。仍由 agent 判斷「已 released」。
    - 風險：agent 讀 SKILL 時看不到步驟，可能只用 `git tag --contains`。這個指令也會列出不在 `main` 上的 tag（第一版計畫用合成 repo 測過）。
    - 成本：和 (a) 差不多。
  - **(c) 只用 GitHub API 檢查，不用本機 clone**
    - 做法：用 `gh release list` 和 `gh api .../compare/...` 做檢查。
    - 結果：不需要本機 clone。
    - 風險：這個做法沒有測試過，要再做一次設計審查。
    - 成本：多一輪設計審查和測試。
  - **(d) 同 (e)，但 prerelease 也算**
    - 做法：(e) 的原文拿掉 "or a prerelease"，tag 名稱允許後綴（例如 `-rc.1`）；Notes 的輔助拿掉 `isPrerelease`。
    - 結果：預先發行版也能解除等待。
    - 風險：預先發行版不是你說的「發行版本」（推論，依你的原話「release可以算是發行版本了」）。
    - 成本：和 (e) 一樣。
  - **(e) 定義加上「給你證據、等你確認」（main agent 建議）**
    - 做法：用上面的「建議的原文」。SKILL 只寫定義和一個義務：agent 升級或發布本 pack 的安全教訓之前，把證據給你看；你在自己的訊息裡確認之前，agent 不升級、不發布。指令清單放在 REQ-026 Notes，標明是輔助，不是規則。
    - 結果：公開規則文字 28 行，(a) 是 62 行。agent 不再自己判定「已 released」，要 agent 判斷的地方變少。判斷的人是你，而你本來就是每次貼文的關卡。
    - 風險：你可能沒看證據就確認（推論）。agent 可能給錯證據，例如把 Core 的 PR 編號當成這個 repo 的 PR（SR2-001 的情況）；但證據裡有 PR 的連結和標題、tag 和 Release 連結，錯的 PR 或 tag 你看得到。Notes 的指令不是規則，agent 可能用別的方法收集證據（推論）。
    - 成本：每次升級或發布本 pack 的安全教訓，你都要看證據，而且多一次來回。
- **建議：** (e)，這是 main agent 的建議。同一個機制連續兩輪出現新的阻擋問題；(e) 把判斷交給本來就是關卡的你，公開規則文字少一半以上，agent 自己判斷的地方也變少。代價是每次多一次來回。
- **如果你不決定：** U1、U2、U3 都會停住，因為 U2、U3 依賴 U1。/ 計畫、兩輪審查紀錄和這份卡片已經完成；C2、C3 組的卡片可以先回答。
- **證據：** 見本組的共同證據。本卡另有：
  - 事實：`gh pr view --help`（gh 2.88.1）的用法是 `gh pr view [<number> | <url> | <branch>]`，所以不是數字的值也會被當成 PR（R2-001）。`docs/core-feedback.md:89` 引用 `engineering-workflow-core#23`，這是 Core 的 PR。這個 repo 的 PR #23 是 `MERGED`、base `main`，而且 `v0.1.0` 包含它的 merge commit（`gh pr view 23 --repo github.com/jeffery777/claude-dev-skills ...` 與 `git merge-base --is-ancestor`，2026-12-01）。所以把 Core 的 PR 編號當成這個 repo 的 PR，會得到錯的「已 released」（SR2-001）。
  - 推論：你本來就是每次貼文的關卡；錯的 PR 或 tag 從連結和標題看得出來。
  - 未驗證：R-VER-2 重新評估的內容，來自 main session 給這次修訂（P3）的 brief（轉述，2026-12-01）；計畫的〈R-VER-2 re-evaluation〉一節記下了它。

### C1-2：修正被撤銷（revert）時，要怎麼找出來？（DR-001、SR-005）

回答：(c)。使用者的話：「原則上全部照建議。」、「可以，照這樣轉給子 session。」（由 orchestrator session 轉述，2026-12-01；見〈回答紀錄〉）

- **問題：** 修正之後又被改回去時，規則要用哪一種方法找出來？
- **為什麼要你決定：** DR-001 是 MUST-FIX。每種找法都有找不到的情況，要由你選擇接受哪一種（R-REV-3）。
- **現況：**
  - 檢查只看「tag 有沒有包含 fix commit」。修正被撤銷後，fix commit 仍然在歷史裡，所以檢查仍然找得到 tag（推論，DR-001）。
  - `main` 上 62 個 commit 裡沒有 merge commit，也沒有一個標題含 "revert"。標題寫的是主題，例如「Issue #122: ...」（2026-12-01）。
  - 所以若有人把修正改回去，最可能出現在一個寫主題的 commit 裡，而不是標題寫 "Revert" 的 commit（推論）。
- **兩種找法：**
  - 依訊息找：`git log -i --grep=revert`，找訊息含 "revert" 的 commit。
  - 依路徑找：`git log <fix commit>..refs/remotes/origin/main -- <修正改過的檔案>`，列出修正之後改過同樣檔案的每個 commit，不管訊息寫什麼。
- **誰判斷找到的 commit：** 選 C1-1 (e) 時，每個找到的 commit 都列在證據裡，由你判斷。選 C1-1 (a) 時，由 agent 用 `git show` 判斷；只有選這張卡片的 (b) 時，改成找到就停、由你決定。
- **選項：**
  - **(a) 依訊息找**
    - 做法：規則加上 "A fix that a later commit reverts is not released"，並依訊息找；每個找到的 commit 附上它為什麼不算撤銷。
    - 結果：GitHub「Revert」按鈕產生的撤銷會被找到（按鈕產生的訊息是否一定含 "Revert"：未驗證）。
    - 風險：在寫主題的 commit 裡改回修正，找不到（推論）。Issue #120 自己 merge 之後，它的 commit 訊息很可能含 "revert"，因為它寫的就是撤銷的規則；之後每次都會找到它（推論，RR-1）。選 C1-1 (a) 時，agent 可能把「只改回一部分」的撤銷誤判為無關，結果就是錯的「已 released」（SR2-003）。
    - 成本：規則多約 3 行。
  - **(b) 依訊息找，但只要找到就停，由你決定（嚴格做法）**
    - 做法：同 (a)，但只要找到任何 commit，就算沒有 released，agent 告訴你，由你決定。
    - 結果：選 C1-1 (a) 時，agent 不用自己判斷撤銷。選 C1-1 (e) 時，和 (a) 一樣，因為本來就由你判斷。
    - 風險：和 (a) 一樣找不到寫主題的撤銷（推論）。Issue #120 merge 之後，它自己的 commit 很可能讓每次檢查都停下來（推論，RR-1）。
    - 成本：和 (a) 一樣，加上由你決定的一次來回。
  - **(c) 依路徑找（建議）**
    - 做法：規則加上那一句，並依路徑找；每個找到的 commit 附上它為什麼不算撤銷。
    - 結果：不管訊息怎麼寫，改回修正的 commit 都會被列出來。
    - 風險：清單很長。用 `main` 上過去 4 個 merge commit 試，依路徑找分別列出之後 8 個中的 8 個、9 個中的 8 個、11 個中的 9 個、26 個中的 26 個 commit（2026-12-01），幾乎是全部；原因應該是大部分 PR 也改共用的記錄檔（推論）。透過別的檔案把舊行為改回來，找不到（推論）。選 C1-1 (a) 時，agent 要判斷很多 commit，判斷錯的機會變多（推論）。
    - 成本：規則多約 3 行；要讀的 commit 比較多，但只有本 pack 的安全教訓在等時才要讀。
  - **(d) 只加那一句，不找**
    - 做法：規則寫明被撤銷就不算，但不給找法。
    - 結果：規則比較短。
    - 風險：做檢查的人要自己記得去查撤銷；照步驟做的 agent 可能不會去查（推論）。
    - 成本：一句。
  - **(e) 都不加，你具名接受「檢查看不到撤銷」這個限制**
    - 做法：REQ-026 Notes 的 FU-027 註記寫下你接受的限制。
    - 結果：規則最短。
    - 風險：修正被撤銷後，問題其實還在，但教訓可能已經發布。
    - 成本：Notes 一句。
- **建議：** (c)。第 2 輪之前建議的是依訊息找；第 2 輪審查（R2-005）指出漏了依路徑找。這個 repo 的 commit 標題寫主題，沒有一個含 "revert"，所以依訊息找，幾乎找不到真正可能發生的撤銷（推論）。依路徑找的清單長，但只在本 pack 的安全教訓等待時才要讀；選 C1-1 (e) 時，你會看到每個 commit 和它的理由。
- **如果你不決定：** U1 會停住。/ 其他卡片可以先回答。
- **證據：** 見本組的共同證據。本卡另有：
  - 事實：`git rev-list --count refs/remotes/origin/main` 是 62；`git log --merges --oneline refs/remotes/origin/main` 沒有輸出；commit 標題含 "revert" 的數量是 0（`grep -i -c revert`）。`git log --oneline d986e57..refs/remotes/origin/main -- CHANGELOG.md` 列出 `22ad9a9`、`7bf1c7b`。4 個 merge commit 的路徑搜尋數字如上（`9d17e9c`、`1ae24b5`、`6f7a817`、`fc86b98`；只看 `skills/`、`agents/`、`scripts/`、`vendor/`、`.claude-plugin/` 時是 1、2、4、5 個）。以上都是 2026-12-01。
  - 推論：撤銷最可能出現在寫主題的 commit 裡；Issue #120 自己的 commit 訊息會含 "revert"。
  - 未驗證：GitHub Revert 按鈕產生的訊息。

### C1-3：照你指示貼文的 agent，怎麼知道這條規則？（DR-002）

回答：(a)。使用者的話：「原則上全部照建議。」、「可以，照這樣轉給子 session。」（由 orchestrator session 轉述，2026-12-01；見〈回答紀錄〉）

- **問題：** 草稿的標記要不要寫出規則所在的段落，讓照你指示貼文的 agent 找得到規則？
- **為什麼要你決定：** DR-002 是 MUST-FIX。改標記文字超出 Issue #120 的範圍。
- **現況：**
  - 只有你能叫用 `dev-retro`，其他 skill 不會叫用它（`skills/dev-retro/SKILL.md:35-40`）。
  - 教訓由你自己貼，或由 agent 照你另外的指示貼（`:192-195`）。
  - 所以貼文的 agent 通常沒有載入 `dev-retro`，沒有任何東西把規則交給它（推論，DR-002）。
  - 現在的標記 "publish only after the fix is released" 沒有說規則在哪裡。
- **每個選項都有的部分：** C1-1 的兩種原文都已經有停止句。(e) 是 "Without that confirmation, the lesson waits."；(a) 是 "Then the lesson is not promoted or published, and the agent tells the user."。所以停止句不是任何一個選項獨有的好處（R2-007）。
- **選項：**
  - **(a) 標記指向規則（建議）**
    - 做法：標記改成 "publish only after the fix is released (`dev-retro`, Word-for-word review and posting)"。這是審查者的選項 (a)。
    - 和審查者例句的差別：審查者的例句是 "publish only after a tagged release contains the fix"（第 1 輪審查者的例句，由 main session 在 brief 裡轉述；審查報告沒有讀，未驗證）。建議版保留 "the fix is released"，只加出處。理由：其他專案的安全教訓也用這個標記；寫成 tagged release，會把本 pack 的定義套到其他專案（推論，DR-003）。
    - 結果：標記跟著草稿走，所以貼文的 agent 看得到規則的位置（推論）。
    - 風險：agent 看到出處，仍可能沒去讀那一節（推論）。
    - 成本：標記多幾個字。
  - **(b) capture 卡片寫明規則和執行者**
    - 做法：標記不改。`dev-retro capture` 為有標記的草稿出卡片時，卡片寫明要給你哪些證據（C1-1 (e)）或要做哪個檢查（C1-1 (a)），以及由誰做。
    - 結果：你回答卡片時看得到規則。
    - 風險：卡片的回答不是貼文的指示（`:192-195`）。貼文的 agent 可能從來沒看過那張卡片（推論）。
    - 成本：改 capture 的文字，改完要再給你看一次。
  - **(c) 只靠管理措施**
    - 做法：標記不改。負責人是你：你下貼文指示時，寫明 SKILL 的那一節。REQ-026 Notes 記下這個措施。這和 C2-3 的措施是同一種；兩張都選時，Notes 只記一個措施。
    - 結果：規則文字不改。
    - 風險：要靠你每次都記得寫（推論）。
    - 成本：Notes 一段。
  - **(d) 不改，你具名接受風險**
    - 做法：標記不改，也不加措施。REQ-026 Notes 記下你接受的風險：照你指示貼文的 agent，可能不知道這條規則。
    - 結果：修改最少。
    - 風險：本 pack 的安全教訓，可能在修正進入 tagged release 之前就被貼出。
    - 成本：Notes 一句。
- **建議：** (a)。標記是唯一一定跟著草稿走的文字，所以讓標記指向規則（推論）。
- **如果你不決定：** U1 會停住。/ 其他卡片可以先回答。
- **證據：** 見本組的共同證據。

### C1-4：選 C1-1 (a) 時，檢查結果要不要給你看？（SR-001 的 (c) 部分）

回答：不適用，因為 C1-1 選了 (e)（orchestrator session 的整理，使用者回覆「可以，照這樣轉給子 session。」；由 orchestrator session 轉述，2026-12-01）。

- **問題：** 選 C1-1 (a) 時，agent 升級或發布教訓之前，要不要把檢查結果給你看，以及要不要等你回覆？
- **選 C1-1 (e) 時：** 這張卡片沒有作用，可以不回答。(e) 本身就要 agent 把證據給你看，並等你確認。
- **為什麼要你決定：** 給你看或等你回覆，會改變由誰在貼出前把關（SR-001 的 (c) 部分；R2-005）。
- **檢查結果的內容：** 每個 fix PR、指名它的記錄、fix commit、tag、第 7 步列出的每個 commit 和它為什麼不算撤銷（SR2-001、SR2-003）。
- **選項：**
  - **(a) 給你看，不等你回覆（選 C1-1 (a) 時建議）**
    - 做法：規則加兩句：升級或發布前，agent 把檢查結果給你看；這個結果是證據，不是授權。
    - 結果：你看得到 agent 用了哪些 PR、哪個記錄、哪個 commit 和 tag。指令本身無法證明 agent 選對了記錄。
    - 風險：規則不要求 agent 等你回覆，所以你可能在貼出之後才讀到（推論）。它主要是一筆可以事後查核的紀錄。
    - 成本：兩句。
  - **(b) 不加**
    - 做法：拿掉那兩句。
    - 結果：規則比較短。
    - 風險：agent 選錯記錄時，沒有人看得到（推論）。
    - 成本：無。
  - **(c) 給你看，並等你確認後才升級或發布**
    - 做法：規則寫「agent 在你用自己的訊息確認結果之前，不升級、不發布」。
    - 結果：你在貼出之前看得到結果，並由你決定。這等於把 C1-1 (e) 的等待加到 (a) 上。
    - 風險：你可能沒看就確認（推論）。
    - 成本：每次多一次來回。
- **建議：** 選 C1-1 (a) 時建議 (a)。選 C1-1 (a) 的用意是讓 agent 自己完成檢查；(a) 不增加來回，又留下一筆可以事後查核的紀錄。想在貼出前由你把關，可以選 (c)，或在 C1-1 直接選 (e)。
- **如果你不決定：** 選 C1-1 (a) 時，U1 會停住。選 C1-1 (e) 時，沒有影響。
- **證據：** 見本組的共同證據。

## C2 組：Cowork 與沒有更新的安裝

### C2 組的共同資訊

- **本組回答的審查發現：** C2-1 回答 DR-008、SR-006；C2-2 回答 DR-008 的 FU-070 部分；C2-3 回答 SR-007。「保留舊規則文字的安裝」只由 C2-3 處理，不在 C2-1 要接受的原文裡（R2-003、SR2-002）。
- **為什麼要你決定：** 只有你在卡片裡具名接受的風險才算接受（Issue #114 卡片 C3 (a)）。「C1 e」沒有點名這個風險，當時的卡片只把它列為風險（`.dev/issue-119/cards-1.md:81`）。管理措施的負責人是你，所以要你同意（Core `workflow.md:93`）。FU-070 的觸發條件已經觸發，它的去留由你決定。
- **現況：**
  - 新定義只決定「教訓什麼時候可以公開」。修正什麼時候送到某一份安裝，由那份安裝的更新決定。
  - Claude Code：沒有指定 ref 的安裝，下次更新時會拿到最新的 `main`（`README.md:41`）。
  - 釘在舊 tag 或某個 branch 的安裝，拿不到之後的 commit（`docs/requirements/REQ-026-lessons-skill.md:622-623`，出自官方文件）。
  - Cowork：只按 Check for Updates 不會切換已安裝的 plugin。已知的方法是 Check for Updates 之後，移除再安裝（Issue #120 的留言；這是兩次維護者實測的推論，由 orchestrator session 轉述）。
  - 這次修改 merge 之後，沒有更新的安裝仍保留舊的規則文字「merge 到 `main` 就算 released」。在那些安裝裡工作的 agent，可能照舊定義做（推論，SR-007）。這件事由 C2-3 處理。
- **共同證據：**
  - 事實：
    - FU-027 列的 Status 寫明：Issue #120 完成時關閉這一列（`.dev/followups.md:39`）。
    - FU-070 的 Promotion trigger 有「the design review of Issue #120 starts」，Status 是「Open」（`.dev/followups.md:81`）。
    - REQ-026 Notes：釘在 tag 或 branch 的安裝拿不到之後的修正（`docs/requirements/REQ-026-lessons-skill.md:622-623`）。
    - README：沒有指定 ref 的安裝會拿到最新的 `main`（`README.md:41`）；Cowork 使用者每次 Check for Updates 之後要移除再安裝（`README.md:37`）。
    - Core 對管理措施的要求（`vendor/engineering-workflow-core/contracts/workflow.md:93`）。
  - 推論：Cowork 只能靠重裝（兩次實測的推論）；保留舊文字的 agent 可能照舊定義做；沒有任何選項能讓沒有更新的安裝拿到修正。
  - 未驗證：2026-11-18、2026-11-30、2026-12-01 三次 Cowork 實測本身（維護者在自己的電腦上跑，由 orchestrator session 轉述）；Cowork 的 Sync automatically 設定會不會改變結果；提高 `version` 能不能讓 Cowork 切換安裝（FU-070）。

### C2-1：要不要具名接受下面的風險，並關閉 FU-027？

回答：(a)，具名接受下面的英文原文寫的風險，FU-027 關閉。使用者的話：「原則上全部照建議。」、「可以，照這樣轉給子 session。」（由 orchestrator session 轉述，2026-12-01；見〈回答紀錄〉）

- **問題：** 你要不要具名接受下面這段英文原文寫的風險，讓 FU-027 關閉？
- **為什麼要你決定：** 見本組共同資訊。
- **要接受的英文原文（逐字；會寫進 FU-027 列和 REQ-026 Notes 的 FU-027 註記）：**

```text
A fix that a tagged release contains reaches an install only after
that install's next update. A lesson of that fix can be published before
the fix reaches these installs: a Claude Code install that is not
updated; an install pinned to an older tag or a branch; and a Cowork
install that is not uninstalled and installed again after Check for
Updates. This acceptance does not cover a fix that no tagged release
contains.
```

- **中文說明：** 一個已經進入 tagged release 的修正，要等某份安裝下次更新，才會送到那份安裝。在那之前，這個修正的教訓可能已經公開。受影響的安裝有三種：沒有更新的 Claude Code 安裝；釘在舊 tag 或某個 branch 的安裝；Check for Updates 之後沒有移除再安裝的 Cowork 安裝。最後一句限定範圍：還沒進入 tagged release 的修正，不在這個接受的範圍內。
- **影響：** FU-027 能不能關閉、Issue #120 的驗收條件「FU-027 is closed by this work」能不能成立，取決於你是否具名接受。接受之後，本 pack 的安全教訓可能比修正先送到上面三種安裝。
- **選項：**
  - **(a) 具名接受上面的風險，關閉 FU-027（建議）**
    - 做法：FU-027 列和 REQ-026 Notes 記下原文和你的回答，FU-027 關閉。
    - 結果：符合 Issue #120 的驗收條件「FU-027 is closed by this work」。
    - 風險：上面三種安裝在下次更新前沒有修正，教訓卻可能已經公開。原文最後一句讓 agent 不能把它讀成「不用等 tag」（DR-008）。
    - 成本：FU-027 列和 REQ-026 Notes 各一段。
  - **(b) 同 (a)，再要求含安全修正的 release notes 提醒 Cowork 使用者**
    - 做法：REQ-031 加一條：release 含安全修正時，release notes 要寫「先 Check for Updates，再移除並重新安裝」。這要 C3-1 選 (a)；C3-1 選別的時，這一條放進 C3-1 選定的地方（RR-8）。
    - 結果：只讀 release notes、不讀 README 的使用者，也會知道這一步。
    - 風險：多一條目前沒有需求的發布義務。這是 agent 加的，不在你的原話裡。
    - 成本：REQ-031 一條；每次 release 的 notes 多一段。
  - **(c) 不接受，FU-027 維持開啟**
    - 做法：定義照 C1 組改，但 FU-027 繼續開著，等 FU-070 有結果或你之後接受。
    - 結果：Issue #120 的驗收條件「FU-027 is closed by this work」不成立。
    - 風險：FU-027 開著的期間，本 pack 的安全教訓要不要多等，規則沒有寫（推論）。
    - 成本：FU-027 列改一段。
  - **(d) 關閉 FU-027，把 Cowork 的送達風險移到 FU-070**
    - 做法：FU-027 因為定義已改而關閉。FU-070 的 Remaining risk 加上「tagged release 的修正送不到沒有重裝的 Cowork 安裝」。
    - 結果：風險有地方追蹤，但沒有具名接受。
    - 風險：延後（Deferred）不是接受（Issue #114 卡片 C3 (a)）。所以 Issue #120 的問題「規則涵蓋缺口，或你具名接受」沒有被滿足（推論）。
    - 成本：兩列各改一段。
- **建議：** (a)。沒有任何選項能讓沒有更新的安裝拿到修正（`.dev/issue-119/cards-1.md:42` 理由 1；推論）。所以要做的是把風險寫清楚，由你具名接受。原文只涵蓋「已進入 tagged release 的修正」。
- **如果你不決定：** U1 裡 REQ-026 Notes 的 FU-027 註記，以及 U3（FU-027、FU-069、FU-070 列與 CHANGELOG）都會停住。/ U1 的 SKILL 原文和 REQ-026 Acceptance 只要有 C1 組的回答就能先做。
- **證據：** 見本組的共同證據。

### C2-2：FU-070 要不要繼續開著？

回答：(a)。使用者的話：「原則上全部照建議。」、「可以，照這樣轉給子 session。」（由 orchestrator session 轉述，2026-12-01；見〈回答紀錄〉）

- **問題：** FU-070 的觸發條件「Issue #120 的設計審查開始」已經觸發。FU-070 要繼續開著、現在就做，還是關閉？
- **為什麼要你決定：** FU-070 的觸發條件是 agent 提的，不是你決定的；它的去留由你決定（`.dev/followups.md:81`）。
- **現況：** FU-070 要測的是：manifest 提高 `version` 之後，Cowork 的 Check for Updates 會不會切換安裝（`.dev/followups.md:81`）。這個測試需要 manifest 有 `version`，但 REQ-030 禁止（同一列的 Reason deferred）。新定義不依賴 FU-070 的結果（計畫 D4）。
- **選項：**
  - **(a) 繼續開著，拿掉已經用掉的觸發條件（建議）**
    - 做法：FU-070 記下「Issue #120 的設計審查已觸發並考量過這一列」。拿掉這個觸發條件，保留「決定在 manifest 重新設 `version`」和「你要求」兩個觸發條件。負責人和理由不變。
    - 結果：這個測試仍有追蹤，不會被遺忘。
    - 風險：沒有期限；Cowork 使用者仍然只能靠重裝（推論）。
    - 成本：FU-070 列改一段。
  - **(b) 現在就做**
    - 做法：另開一個 Issue，先決定 `version` 的需求（REQ-030），再用測試分支或測試 marketplace 實測。
    - 結果：知道提高 `version` 有沒有用。
    - 風險：要動 REQ-030，而 Issue #120 寫明 REQ-030 不變，所以不能放在 Issue #120 裡。
    - 成本：一個新 Issue、一個需求決定、一次 Cowork 實測。
  - **(c) 關閉，不測**
    - 做法：FU-070 關閉，風險只留在 C2-1 的接受裡。
    - 結果：少一列追蹤。
    - 風險：以後若有人在 manifest 重新設 `version`，沒有測試紀錄可以參考（推論）。
    - 成本：FU-070 列改一段。
- **建議：** (a)。這個測試要先動 REQ-030，不適合放進 Issue #120；保留追蹤的成本很低。
- **如果你不決定：** U3 的 FU-070 列會停住。/ 其他節點可以繼續。
- **證據：** 見本組的共同證據。

### C2-3：過渡期和保留舊文字的安裝，要不要用這個管理措施？

回答：(a)，負責人是使用者。使用者的話：「原則上全部照建議。」、「可以，照這樣轉給子 session。」（由 orchestrator session 轉述，2026-12-01；見〈回答紀錄〉）

- **問題：** 新規則 merge 之前，以及 merge 之後仍有安裝保留舊文字的期間，要不要用下面的管理措施，並由你當負責人？
- **為什麼要你決定：** 這個措施的維持方式是你的動作，負責人是你（Core `workflow.md:93`）。保留舊文字的 session 讀不到新定義，所以只能由你在指示裡寫明（R2-004）。
- **要寫進 REQ-026 Notes 的英文原文（逐字）：**

```markdown
- Measure for sessions whose installed rule text is older than Issue #120
  (card C2-3 of `.dev/issue-120/cards-1.md`; Core `workflow.md`, section
  `wf-assumptions-and-options`). Owner: the user. Premise: the FU-027 row
  of `.dev/followups.md` records card C1 (e) of
  `.dev/issue-119/cards-1.md` and Issue #120. Upkeep: when the user
  instructs a session to promote or post a lesson from a security problem
  of this pack, the instruction names the tagged-release definition of
  card C1 (e) of `.dev/issue-119/cards-1.md` and the section
  "Word-for-word review and posting" of `skills/dev-retro/SKILL.md` on
  `main`. Stop and handover: a session that cannot apply them does not
  promote or post the lesson, and it tells the user. When the user does
  not name them, a session with the old rule text can post such a lesson
  before a tagged release contains the fix (inference).
```

- **中文說明：**
  - 負責人：你。只有你能貼教訓，或下另外的指示讓 agent 貼（`skills/dev-retro/SKILL.md:192-195`）。
  - 可檢查的前提：FU-027 列記著「C1 e」和 Issue #120（`.dev/followups.md:39`）。
  - 維持方式：你要求某個 session 升級或貼出本 pack 的安全教訓時，你的指示要寫明「C1 e」的定義，以及 `main` 上 `skills/dev-retro/SKILL.md` 的 "Word-for-word review and posting" 那一節。這是你的動作，不是 session 的動作。
  - 停止與交接：做不到的 session 不升級、不貼，並告訴你（SR-007）。
  - 失效時：你沒有寫明時，保留舊文字的 session 可能在修正進入 tagged release 之前就貼出教訓（推論）。
- **選項：**
  - **(a) 用這個措施（建議）**
    - 做法：計畫 D8 照上面寫；REQ-026 Notes 記下上面的英文原文。這是 U1 對需求檔的修改。這和 C1-3 (c) 的措施是同一種；兩張都選時，Notes 只記一個措施。
    - 結果：措施寫出 Core 要求的四個部分。維持方式靠你每次下指示時寫明，沒有任何指令能檢查你有沒有寫（推論）。
    - 風險：在其他 session 或其他電腦上，你沒有寫明時，agent 仍可能照舊文字做（推論）。
    - 成本：規則文字不改；REQ-026 Notes 一段；你每次下這類指示時多寫一句。
  - **(b) 不用措施，你具名接受過渡期的風險**
    - 做法：REQ-026 Notes 記下你接受：新規則送到每一份安裝之前，舊文字仍可能被使用。
    - 結果：少一個要記得的步驟。
    - 風險：本 pack 的安全教訓可能在修正進入 tagged release 之前就被貼出；這和現在公開規則允許的情況一樣（推論）。
    - 成本：Notes 一句。
- **建議：** (a)。你本來就是唯一能下貼文指示的人，所以由你當負責人不會增加新的角色。
- **如果你不決定：** U1 裡 REQ-026 Notes 的這一段會停住。/ U1 的 SKILL 原文和 REQ-026 Acceptance 只要有 C1 組的回答就能先做。
- **證據：** 見本組的共同證據。

## C3 組：「值得打 tag」的需求放在哪裡、怎麼寫？

### C3 組的共同資訊

- **本組回答的審查發現：** C3-2 回答 DR-005 的門檻部分；C3-3 回答 DR-006；C3-4 回答 DR-004 的選項部分。DR-004 的主體，以及 DR-005 與 SR-008 的分類清單，已在計畫裡修正：REQ-031 第 1 條改成引用 REQ-026 的定義；清單加上 `vendor/`，拿掉不存在的 `hooks/`。第 3 條只用一個詞 "main agent" 稱呼派出評估的 agent（RR-7）。
- **為什麼要你決定：** Issue #120 Scope 3 說放在哪裡由設計審查決定，但新增需求要有你的回答（dev-plan 第 2 步）。在你回答前，REQ-031 是 `status: proposed`。C3-2、C3-3、C3-4 的內容不在你的原話裡，是 agent 加的（計畫的 source trace）。
- **你的原話：** 「所以正常的release必須要滿足發行版本的價值」（2026-11-19，引用自 `.dev/issue-119/cards-1.md:70`）；「我希望Orchestrator可以（派子代理）幫我評估是否值得發行版本，並給我建議。因為這些其實都有方法論的」（2026-12-01，由 orchestrator session 轉述）。第 3 條把 "Orchestrator" 寫成 "the main agent of the orchestrator session"。
- **影響：** 這份需求決定之後每次發行前，評估怎麼判斷「值得打 tag」。寫得太鬆，只改文件也會建議發行；寫得太緊，安全修正可能等太久才進入 tagged release，它的教訓也跟著等。
- **如果你不決定（整組）：** U2（REQ-031、`index.md`、`log.md`）會停住；U3 的 CHANGELOG 條目要等 U2。/ U1 不依賴 C3 組：U1 要的是 C1 組、C2-1 和 C2-3 的回答，因為 U1 會寫 REQ-026 的 Notes（R2-004）。C2-1 選 (b) 時，那一條要等 C3-1 的回答（RR-8）。
- **共同證據：**
  - 事實：
    - `git diff --stat v0.1.0 origin/main` 只有 `.dev/`、`CHANGELOG.md`、`README.md` 和 `docs/requirements/` 的改動（計畫的 Facts）。
    - repo 沒有 `hooks/`（`ls -d hooks`：No such file or directory）；`vendor/` 存在。
    - `CHANGELOG.md:5` 寫本專案使用 SemVer；`:8` 寫 Core pin 的每次改動都有自己的條目。
    - `skills/dev-core/model-config.json` 有 `review-deep` 這個角色。
    - Issue #123 的 Scope 第 4 項提到「the requirement or decision record that holds the current rule」（`gh issue view 123`，2026-12-01）。
  - 推論：Issue #123 可能新增需求而撞號；判斷式的評估可能前後不一致。
  - 未驗證：2026-12-01 評估的內容與建議（由 orchestrator session 轉述）；SemVer 2.0.0 第 4 項的原文（審查者引用）。

### 建議的 REQ-031 Acceptance（逐字；C3-1 到 C3-4 都選 (a) 時的版本）

```markdown
1. A tagged release of this pack is a tagged release as REQ-026 defines
   it. Its version is the tag name and the matching `CHANGELOG.md`
   section; the manifests keep no `version` (REQ-030).
2. Whether a release is worth a tag is a judgment, not a threshold. Its
   inputs are the changes since the newest tag, each in one class: a
   security fix; a change of behavior or rule text (`skills/`,
   `agents/`, `scripts/`, `.claude-plugin/`, `vendor/`); a change of
   user-facing text (`README.md`, `LICENSE`); a change of records or
   checks only (`.dev/`, `docs/`, `tests/`, `.github/`, `.gitignore`,
   `CHANGELOG.md`). A merged security fix that no tagged release contains
   weighs most, because `dev-retro` holds the lessons of a security
   problem of this pack until a tagged release contains the fix
   (REQ-026).
3. Before a release, the main agent of the orchestrator session may
   dispatch a read-only subagent to assess whether a release is worth a
   tag now and which version. That main agent chooses the subagent, its
   model and its effort by R-DEL-2 (for example the role `review-deep`).
   The assessment lists each change since the newest tag with its class,
   each merged security fix that no tagged release contains, the `strict`
   work that is not done, whether the CHANGELOG `[Unreleased]` section
   lists every change, and the CI result. It recommends whether to release
   now and which version, with the reason for each. The assessment is
   advice; the user decides each release (the tag and the Release are
   external writes, R-AUTH-2; release work is `strict`, R-RIG-1).
```

選其他答案時，文字怎麼變：見 `plan.md` D5 的 "Variants for the other answers to card C3"。

### C3-1：放在哪裡？

回答：(a)。使用者的話：「原則上全部照建議。」、「可以，照這樣轉給子 session。」（由 orchestrator session 轉述，2026-12-01；見〈回答紀錄〉）

- **問題：** 「值得打 tag」的標準和評估，要放在哪一份需求？
- **為什麼要你決定：** 見本組共同資訊。
- **選項：**
  - **(a) 新的 REQ-031（建議）**
    - 做法：新增一份只屬於這個 repo 的需求，不是 pack 的規則。
    - 結果：標準只管這個 pack 自己的發行，不綁使用 pack 的其他專案。
    - 風險：Issue #123 可能也新增需求，兩邊的編號可能撞號（推論）；U2 寫入前會重新讀下一個可用編號。
    - 成本：一份新需求、`index.md` 一列、`log.md` 一列。
  - **(b) 放進 REQ-018（CHANGELOG）**
    - 做法：在 REQ-018 加一段。
    - 結果：不用新檔。
    - 風險：REQ-018 的主題是 CHANGELOG，發行判斷放在那裡不好找（推論）。
    - 成本：REQ-018 一段、`log.md` 一列。
  - **(c) 放進 REQ-030（版本政策）**
    - 做法：在 REQ-030 加一段。
    - 結果：發行和版本放在一起。
    - 風險：Issue #120 的 Decision 寫明「REQ-030 does not change」；選這個等於改掉那句。
    - 成本：REQ-030 一段、`log.md` 一列。
  - **(d) 寫成 pack 的規則（`dev-core` 或 `dev-deliver`）**
    - 做法：改公開的 skill 文字。
    - 結果：所有使用 pack 的專案都會受這條規則約束。
    - 風險：沒有需求要求這件事，而且會綁住所有專案（R-RIG-3）。
    - 成本：公開規則的修改，要 `strict` 審查。
- **建議：** (a)。這個標準只適用這個 pack 的發行；新檔最清楚，也不違反「REQ-030 不變」。
- **如果你不決定：** 見本組共同資訊。
- **證據：** 見本組的共同證據。

### C3-2：「值得打 tag」用判斷，還是用門檻？（DR-005）

回答：(a)。使用者的話：「原則上全部照建議。」、「可以，照這樣轉給子 session。」（由 orchestrator session 轉述，2026-12-01；見〈回答紀錄〉）

- **問題：** 要讓評估依改動的分類做判斷並給建議，還是設一條固定門檻？
- **為什麼要你決定：** 見本組共同資訊；門檻和分類都不在你的原話裡。
- **現況：** 第一版的第 2 條說：只要有使用者拿得到的改動，就值得打 tag，包括只改 README。`v0.1.0` 之後只改了 `.dev/`、`CHANGELOG.md`、`README.md` 和 `docs/requirements/`（`git diff --stat v0.1.0 origin/main`）。照第一版，現在就值得打 tag；但 2026-12-01 的評估建議現在不發行（由 orchestrator session 轉述，未驗證）。兩者互相矛盾（DR-005）。
- **選項：**
  - **(a) 分類當輸入，評估給建議（建議）**
    - 做法：每個改動分成四類：安全修正；行為或規則文字（`skills/`、`agents/`、`scripts/`、`.claude-plugin/`、`vendor/`）；使用者看得到的文字（`README.md`、`LICENSE`）；只改記錄或檢查（`.dev/`、`docs/`、`tests/`、`.github/`、`.gitignore`、`CHANGELOG.md`）。還沒進入 tagged release 的安全修正權重最高。評估依這些輸入給建議並寫理由，你決定。
    - 結果：只改 README 時，評估可以建議不發行，並說明理由。
    - 風險：判斷沒有固定標準，兩次評估可能給不同建議（推論）。
    - 成本：REQ-031 一條。
  - **(b) 固定門檻**
    - 做法：至少要有一個安全修正，或一個行為或規則文字的改動（含 `vendor/`），才值得打 tag。只有其他改動時，要評估寫出理由才算值得。
    - 結果：判斷比較一致。
    - 風險：門檻是 agent 定的，不在你的原話裡；特殊情況要靠「寫出理由」這個例外處理（推論）。
    - 成本：REQ-031 一條。
- **建議：** (a)。你要的是「評估並給建議」，不是自動的門檻；分類加權重已經能讓安全修正優先。
- **如果你不決定：** 見本組共同資訊。
- **證據：** 見本組的共同證據。

### C3-3：版本號規則要不要寫進需求？（DR-006）

回答：(a)。使用者的話：「原則上全部照建議。」、「可以，照這樣轉給子 session。」（由 orchestrator session 轉述，2026-12-01；見〈回答紀錄〉）

- **問題：** 要不要在 REQ-031 寫一條 `0.y.z` 的升號規則？
- **為什麼要你決定：** 這條規則不在你的原話裡（DR-006，SCOPE-CREEP）。
- **現況：** 第一版第 3 條寫：安全修正或規則改動升 `y`，只改文件升 `z`，並說這是 SemVer 的規定。審查者指出，SemVer 2.0.0 第 4 項說 `0.y.z` 期間「任何東西都可能改」，並沒有這條規則（這次沒有讀 semver.org，未驗證）。
- **選項：**
  - **(a) 拿掉（建議）**
    - 做法：不寫升號規則。評估建議一個版本號並寫理由，你決定。
    - 結果：CHANGELOG 已經寫明本專案使用 SemVer（`CHANGELOG.md:5`），不必另寫。
    - 風險：每次的升號理由要看評估寫得好不好（推論）。
    - 成本：無。
  - **(b) 保留，標明是 agent 加的本專案規則**
    - 做法：寫成「本專案的規則：安全修正或行為、規則文字的改動升 `y`；只有其他改動升 `z`。SemVer 在 `0.y.z` 期間允許任何改動」。這也回答了第一版留下的問題：沒有改規則文字的安全修正也升 `y`。
    - 結果：升號一致、可預測。
    - 風險：一條不在你原話裡的規則。
    - 成本：REQ-031 一條。
- **建議：** (a)。沒有你的原話支持，也沒有需求要求；評估已經會建議版本號並寫理由。
- **如果你不決定：** 見本組共同資訊。
- **證據：** 見本組的共同證據。

### C3-4（第一版，已由〈C3-4 第二版〉取代）：release notes 一定要等於 CHANGELOG 的版本段嗎？（DR-004 的選項）

回答（第一版）：沒有照建議 (a)，也沒有選 (b)。使用者的話：「原則上發行說明一定要寫（因為不能要求主管或用戶自己去看每個commit或MR/PR的change log），所以發行說明可以是和上一版之間所有chagelog或者Issus的重點總結，要說明新增了哪些功能、修正了哪些bug或者文件。但不是把所有的changelog再抄一遍，對嗎？」（由 orchestrator session 轉述，2026-12-01；見〈回答紀錄〉）。orchestrator session 要求依這段話改寫成第二版（轉述）。第一版的內容留在下面，只作紀錄，不再回答。

- **問題：** 要不要在 REQ-031 加一條發布工作的義務：GitHub Release 的 notes 就是 `CHANGELOG.md` 對應的版本段？
- **為什麼要你決定：** 這是一條新的發布義務，不在你的原話裡。
- **現況：** REQ-030 的 Need 已經寫：tag 的 GitHub Release 帶著 `CHANGELOG.md` 的對應段落（`docs/requirements/REQ-030-plugin-version-policy.md:41-42`）。CHANGELOG 開頭也寫：每個版本段就是該 tag 的 release notes（`CHANGELOG.md:10-11`）。新定義只要求 Release「有 release notes」。
- **選項：**
  - **(a) 不加新義務（建議）**
    - 做法：REQ-031 第 1 條只引用 REQ-026 的定義。
    - 結果：「tagged release」只有一個定義（REQ-026 和 SKILL），不會有兩個版本互相矛盾（DR-004）。
    - 風險：notes 和 CHANGELOG 不一致時，沒有驗收條件會擋下（推論）；目前只有 REQ-030 的 Need 和 CHANGELOG 開頭的說明。
    - 成本：無。
  - **(b) 加一條發布工作的義務**
    - 做法：REQ-031 第 1 條加上 "The notes of the GitHub Release are the matching `CHANGELOG.md` section"。
    - 結果：發布時有一條可以檢查的驗收條件。
    - 風險：「released」的定義仍只要求「有 notes」，兩處的要求不同，但不矛盾（推論）。
    - 成本：REQ-031 一句。
- **建議：** (a)。REQ-030 和 CHANGELOG 已經寫了這件事；這次只處理 DR-004 指出的重複定義。
- **如果你不決定：** 見本組共同資訊。
- **證據：** 見本組的共同證據。

### C3-4 第二版：你說的發行說明寫法，要用哪一種方式寫進需求？

回答：(a)。使用者的話：「C3-4 a」（由 orchestrator session 轉述，2026-12-01；見〈回答紀錄〉第 4 點）。沒有排除任何 agent 加的項目；使用者同意刪掉 REQ-030 Need 的那半句。

- **問題：** 你說發行說明是「和上一版之間的重點總結，不是把 changelog 再抄一遍」。這個寫法要用下面哪一種方式寫進需求？
- **為什麼要你決定：**
  - 這是一條新的發行工作義務。新增需求要有你的回答（dev-plan 第 2 步）。
  - 現在有兩處文字說「Release notes 就是 CHANGELOG 的版本段」：REQ-030 的 Need 和 `CHANGELOG.md` 開頭（見下面的事實）。你的寫法和這兩處照字面不一致。
  - Issue #120 的 Decision 寫 "REQ-030 does not change"。要改 REQ-030 的那一句，需要你在這張卡片明確同意。agent 不能自己改掉 Issue 的決定。
- **你的問題「對嗎？」：** 對（推論）。發行說明寫給主管和用戶看，只寫重點；每個改動的細節留在 `CHANGELOG.md`。這和你 2026-10-20 的話也一致：「…後續處理版本發行時，也可以直接從changelog取出所需的訊息。」（REQ-018 的來源，`docs/requirements/REQ-018-changelog.md:8`）。
- **和「released」定義的關係（C1-1 (e)）：** 定義只要求 GitHub Release「has release notes」，也就是 notes 不是空的；它沒有規定 notes 的內容（`skills/dev-retro/SKILL.md` 的 "Word-for-word review and posting" 一節）。REQ-026 Notes 的輔助指令第 5 步也只檢查 `body` 不是空的。總結式的 notes 一樣滿足定義，所以定義不變，SKILL 和 REQ-026 都不用改。
- **和 DR-004 的關係：** 下面的第 4 條不重新定義 tagged release，只規定 notes 寫什麼。所以 DR-004 指出的「兩個定義」問題不會回來（推論）。
- **新的發行說明寫法（英文原文，逐字；(a) 和 (b) 寫進 REQ-031 的 Acceptance，當第 4 條）：**

```markdown
4. The GitHub Release of each tag has release notes for users and their
   managers. The notes summarize the changes since the previous tag: what
   was added, what changed, which bugs and security problems were fixed,
   and which documents changed. They give the upgrade steps (for example,
   in Cowork: Check for Updates, then uninstall `dev-skills` and install
   it again) and the known limits, and they link to the matching section
   of `CHANGELOG.md`. The notes do not copy every entry of that section;
   the `CHANGELOG.md` section keeps the detailed entry of each change
   (REQ-018).
```

- **中文說明：** 每個 tag 的 GitHub Release 都有寫給用戶和主管看的發行說明。內容是和上一個 tag 之間的改動重點：新增了什麼、改了什麼、修正了哪些 bug 和安全問題、改了哪些文件。另外寫升級步驟（例如 Cowork：先 Check for Updates，再移除 `dev-skills` 並重新安裝）和已知限制，並連到 `CHANGELOG.md` 的對應段落。發行說明不抄那一段的每個條目；每個改動的詳細條目留在 `CHANGELOG.md`。
- **哪些來自你的話：** 發行說明一定要寫；讀者是主管和用戶；內容是和上一版之間的重點總結；寫新增了哪些功能、修正了哪些 bug、改了哪些文件；不把 changelog 再抄一遍。
- **agent 加的（不在你的原話裡；來自 orchestrator session 轉述的改寫要求；orchestrator 整理給你看的內容有沒有這些細項：未驗證）：**
  - 安全問題的修正單獨寫出來。理由：REQ-031 第 2 條把還沒進入 tagged release 的安全修正看得最重。
  - 升級步驟，例如 Cowork 的順序。這和 C2-1 (b) 接近，但你在 C2-1 選了 (a)。這裡的差別是：每次發行都寫，不只是含安全修正的發行，而且只是發行說明的內容，不是新的停止條件。
  - 已知限制。`[0.1.0]` 段開頭已經有 "Known limits"（基準 `22ad9a9` 的 `CHANGELOG.md:56-57`）。
  - 連到 `CHANGELOG.md` 的對應段落；`CHANGELOG.md` 保留每個改動的詳細條目。
  - 不要其中某一項時，回答時一起說，例如「C3-4 a，不寫升級步驟」。
- **`CHANGELOG.md` 開頭那句（(a) 和 (b) 都要改；(c) 只把結尾的 "(REQ-031)" 換成 "(REQ-030)"；英文原文，逐字）：** `CHANGELOG.md:10-11` 的 "Each release section serves as the release notes of its tag." 換成：

```text
Each release section keeps the detailed entries of its tag. The GitHub
Release notes of `v0.1.0` are its whole section; from the next release
on, the notes summarize the section and link to it (REQ-031).
```

- **選項：**
  - **(a) 寫進 REQ-031；刪掉 REQ-030 Need 裡和它不一致的半句（建議）**
    - 做法：
      - REQ-031 的 Acceptance 加上面的第 4 條。
      - REQ-030 的 Need（`docs/requirements/REQ-030-plugin-version-policy.md:41-42`）刪掉 ", and its GitHub Release carries the matching section of `CHANGELOG.md`"，變成 "A tag (for example `v0.1.0`) marks a reviewed snapshot."。REQ-030 的 Related 加 `[[REQ-031]]`。`version`、manifest 和「安裝跟著 `main` 走」都不變。
      - `CHANGELOG.md` 開頭那句照上面改。
      - `log.md` 為 REQ-030 和 REQ-031 各加一列。main session 更新 Issue #120 內文的 Decision 和 Scope（REQ-030 只改這半句）。
    - 結果：發行說明的規定只在一處（REQ-031）。REQ-030、REQ-031 和 `CHANGELOG.md` 開頭不互相矛盾。
    - 風險：改了 Issue #120 寫明不變的 REQ-030（只改這半句），根據只有你在這張卡片的明確同意。REQ-030 的這次修改也要進 node V 的審查。
    - 成本：REQ-030 刪半句、加一個連結；REQ-031 一條；`CHANGELOG.md` 一句；`log.md` 兩列；Issue #120 內文更新。
  - **(b) 寫進 REQ-031；REQ-030 不改，REQ-031 加一段說明**
    - 做法：REQ-031 的 Acceptance 加第 4 條，Notes 加下面這段（英文原文，逐字）。`CHANGELOG.md` 開頭那句照上面改。

      ```markdown
      - REQ-030 Need says that the GitHub Release of a tag carries the matching
        section of `CHANGELOG.md`. Under item 4, the notes carry that section by
        a summary and a link (card C3-4 (b) of `.dev/issue-120/cards-1.md`).
        REQ-030 does not change (Issue #120, Decision).
      ```

    - 結果：照字面守住 "REQ-030 does not change"。
    - 風險：REQ-030 照字面仍說 Release「帶著」CHANGELOG 的對應段，和第 4 條讀起來不一樣。只讀 REQ-030 的 agent 可能像 `v0.1.0` 那樣再貼一次整段（推論）。「用總結和連結帶著」只是對 "carries" 的一種讀法（推論）。
    - 成本：REQ-031 一條加一段說明；`CHANGELOG.md` 一句；`log.md` 一列。
  - **(c) 改寫 REQ-030 的那一句，義務留在 REQ-030**
    - 做法：REQ-030 Need 的 ", and its GitHub Release carries the matching section of `CHANGELOG.md`." 改成 "."，並在後面接上第 4 條從 "The GitHub Release of each tag" 到 "(REQ-018)." 的全文（不含編號）。REQ-031 不加第 4 條。`CHANGELOG.md` 開頭那句照上面改，結尾寫 "(REQ-030)"。
    - 結果：發行說明的規定留在原本那句話的位置。
    - 風險：和 (a) 一樣要改 REQ-030，而且改得比 (a) 多。發行工作的規定分在 REQ-030 和 REQ-031 兩處；REQ-031 是你在 C3-1 選的發行需求。
    - 成本：REQ-030 一段；`CHANGELOG.md` 一句；`log.md` 一列；Issue #120 內文更新。
  - **(d) 維持現況：notes 仍是 CHANGELOG 的整段（第一版的 (a)）**
    - 做法：不加義務。REQ-030 和 `CHANGELOG.md` 開頭都不改。
    - 結果：下次發行的 notes 仍是 CHANGELOG 的整段。
    - 風險：和你這次的話不一致。主管和用戶要讀很長的整段（`[0.1.0]` 段有 1091 行）。
    - 成本：無。
- **建議：** (a)。理由：
  - 你的寫法和 REQ-030 那半句照字面不一致。刪掉半句是消除不一致最小的修改（R-REV-4：優先用刪減）。
  - (b) 留下兩段讀起來不同的需求，要靠一段說明調和。`v0.1.0` 的 notes 就是整段貼上（見事實），同樣的事可能再發生（推論）。
  - Issue #120 的 "REQ-030 does not change" 是跟著「不在 manifest 加 `version`」（選項 (f) 沒選）寫的。(a) 不碰 `version` 和 manifest（推論，依 Issue #120 Decision 的原文）。但它仍然改了 REQ-030 的半句，所以要你明確同意。
  - 發行說明放在 REQ-031，和你在 C3-1 選的發行需求放在一起。
- **如果你不決定：** REQ-031 不加發行說明的條文，REQ-030 和 `CHANGELOG.md` 開頭都不改；REQ-031 的 Notes 寫明這一條在等這張卡片。下一次發行（例如 `v0.2.0`）之前要先回答，不然那次的 notes 會照現在的文字貼整段（推論）。/ 其他已回答卡片的實作（U1、U2、U3）不依賴這張卡片，已經寫好，還沒有獨立審查。
- **證據：**
  - 事實：
    - `CHANGELOG.md:10-11`："Each release section serves as the release notes of its tag."
    - `docs/requirements/REQ-030-plugin-version-policy.md:41-42`（Need）："A tag (for example `v0.1.0`) marks a reviewed snapshot, and its GitHub Release carries the matching section of `CHANGELOG.md`."
    - `CHANGELOG.md` 的 `[0.1.0]` 段從第 51 行（`## [0.1.0] - 2026-11-14`）到檔尾第 1141 行，共 1091 行（`awk 'NR>=51' CHANGELOG.md | wc -l`，基準 `22ad9a9`，2026-12-01）。
    - `v0.1.0` 的 GitHub Release notes 是這一段去掉標題行的全文：`gh release view v0.1.0 --repo github.com/jeffery777/claude-dev-skills --json body` 的 `body`，和 `git show refs/tags/v0.1.0:CHANGELOG.md` 的 `[0.1.0]` 段去掉標題行後比對（`diff`），只差最後一個空行（2026-12-01）。
    - Issue #120 的 Decision："The manifests keep no `version`, and REQ-030 does not change (card option (f) was not chosen)."（`gh issue view 120 --repo jeffery777/claude-dev-skills`，2026-12-01）。Issue #119 的〈C1 第二版〉(e) 的做法也寫「不改 manifest，REQ-030 不變」（`.dev/issue-119/cards-1.md`）。
    - REQ-018 的來源引用你 2026-10-20 的話：「…後續處理版本發行時，也可以直接從changelog取出所需的訊息。」（`docs/requirements/REQ-018-changelog.md:8`）。
    - README 只說 tag 是附 release notes 的審查快照（`README.md:41`、`:190`），沒有說 notes 就是 CHANGELOG 段。
  - 推論：1091 行對主管和用戶太長；REQ-030 的 "carries the matching section" 照字面是「帶著整段」；Issue #120 的「REQ-030 不變」是為了 `version`。
  - 未驗證：orchestrator session 整理給你看的內容；「發行說明一般怎麼寫」的外部慣例（這次沒有查）。
