## 繁體中文

### 這次 release 是什麼

`v0.2.0` 是 dev-skills pack 的第二個 tagged release。它依照 `engineering-workflow-core` v0.5.0；Core 的 pin 從 `v0.1.0` 之後沒有改變。

### 改變

- `dev-retro`：本 pack 的修正，要等一個 tagged release 包含它，才算 released。tagged release 包含三樣：一個指向 `main` 走得到的 commit 的 tag；一個有 release notes、不是草稿（draft）也不是預先發行版（prerelease）的 GitHub Release；以及那個 tag 的 `CHANGELOG.md` 裡的版本段落。agent 要把本 pack 某個安全問題的教訓升級或發布之前，會先給你證據，並等你在那個 session 裡親自確認（Issue #120）。

### 新增（專案紀錄，不是 pack 的行為）

- REQ-031：這個 repository 的 release 政策。值不值得打 tag 是一個判斷；每次 release 由維護者決定；release notes 摘要上一個 tag 之後的改變（Issue #120）。

### 文件

- README（中英文）寫出 Cowork 的更新方法：按 Check for Updates，再移除 `dev-skills`、從同一個 marketplace 重新安裝（Issue #119、#122）。原本寫「這次 release」和 "the release commit" 的地方，現在寫明 `v0.1.0`（Issue #126）。
- 需求紀錄（專案紀錄，不是 pack 的行為）：REQ-026 定義本 pack 的「released」（Issue #120）；REQ-030 加上 Cowork 的更新步驟（Issue #119、#122），它的 Need 刪掉關於 Release 內容的半句（Issue #120）。

### 修正與安全

- 這次 release 沒有修正任何已回報的漏洞。`dev-retro` 有一條安全規則變得更嚴格（見〈改變〉）。

### 升級

沒有指定 tag 或分支的安裝，兩種升級方式裝到的都是當下最新的 `main`（Claude Code：官方 plugin 文件；Cowork：由維護者實測推論，FU-069）。它包含這個 release，也可能有之後的修改。沒有經過測試的方法可以只裝 tag `v0.2.0`（REQ-030）。和任何一次更新一樣，更新或重裝可能會換掉你自己改過的 plugin 檔案，例如 `skills/dev-core/model-config.json`。

Cowork：按 Check for Updates，再移除 `dev-skills`，然後從同一個 marketplace 重新安裝（README）。重裝會裝 marketplace 副本當下的 HEAD（由維護者實測推論；FU-069）。移除 plugin 是否會刪掉 plugin 的資料，還沒有驗證。

Claude Code：執行 `claude plugin marketplace update dev-skills`，再執行 `claude plugin update dev-skills@dev-skills`，然後重新啟動 Claude Code。這兩個指令取自 `claude` CLI 的說明文字；本專案沒有把它們當作升級流程實測過。

### 已知限制

- 兩個 manifest 都不設 `version`（REQ-030）。沒有指定 tag 或分支的安裝會跟著 `main`；tag `v0.2.0` 標記一個審查過的快照。
- Cowork：Check for Updates 不會切換已安裝的 plugin（由維護者實測推論）。在 Cowork 還沒有驗證：雲端的 session、必要的 review 或 scan、讀 pack 檔案時會不會跳出詢問，以及 `dev-retro`（FU-069 第 1 到 4 項）。
- 從 Issue #120 之後沒有更新過的安裝，仍是舊的 `dev-retro` 文字：修正 merge 到 `main` 就算 released。REQ-026 的 Notes 有給這種 session 的措施，由使用者負責。
- Core 的 `jeffery777/engineering-workflow-core#41`（在 Core 的 `main`，沒有進入任何 Core release）把 Core v0.5.0 的「只查本次操作相關」讀成查核範圍的限制，不是略過某次 dispatch 必要核對的例外。DL-049 第 (2) 點在 merge 之前只讀回三種 dispatch 的 model 和 effort，所以它可能放寬了 pin 住的 Core v0.5.0（推論）。這個 tag 裡的 DL-049 仍標成 `tighten`，這次 release 不重新評估它。維護者明確接受了這個風險（Issue #126 卡片 C2 (a)）；FU-067 追蹤 release 之後的重新評估。
- reviewer agent 保留 Bash，它們只讀不寫靠的是指示，在 Claude Code 和 Cowork 都一樣。執行時是否真的限制它們的工具清單，沒有測試（FU-004）。

### 完整條目

詳細條目見 [`CHANGELOG.md` 的 `[0.2.0]` 段落](https://github.com/jeffery777/claude-dev-skills/blob/v0.2.0/CHANGELOG.md#020---2026-12-03)。

## English

### What this release is

`v0.2.0` is the second tagged release of the dev-skills pack. It follows `engineering-workflow-core` v0.5.0. The Core pin did not change after `v0.1.0`.

### Changed

- `dev-retro`: a fix of this pack counts as released only when a tagged release contains it. A tagged release has a tag on a commit that `main` reaches, a GitHub Release with release notes that is not a draft or a prerelease, and a version section in the `CHANGELOG.md` of the tag. Before an agent promotes or publishes a lesson from a security problem of this pack, it gives you the evidence and waits for your own confirmation in that session (Issue #120).

### Added (project records, not pack behavior)

- REQ-031, the release policy of this repository: whether a release is worth a tag is a judgment, the maintainer decides each release, and the release notes summarize the changes since the previous tag (Issue #120).

### Documents

- The README (zh and EN) gives the update path for Cowork: Check for Updates, then an uninstall of `dev-skills` and an install from the same marketplace (Issues #119 and #122). It now names `v0.1.0` where it said "this release" or "the release commit" (Issue #126).
- Requirement records (project records, not pack behavior): REQ-026 defines "released" for this pack (Issue #120). REQ-030 gets the Cowork update step (Issues #119 and #122), and its Need loses a half sentence about the content of the Release (Issue #120).

### Fixed and security

- No reported vulnerability is fixed in this release. One `dev-retro` security rule is stricter (see Changed).

### Upgrade

For an install that pins no tag or branch, both upgrade paths install the current latest `main` (Claude Code: official plugin docs; Cowork: inference from maintainer runs, FU-069). It contains this release and can also hold later changes. No tested way installs only the tag `v0.2.0` (REQ-030). Like any update, an update or a reinstall can replace your own edits to the plugin files, for example `skills/dev-core/model-config.json`.

Cowork: select Check for Updates, then uninstall `dev-skills` and install it again from the same marketplace (README). The reinstall installs the current HEAD of the marketplace copy (inference from maintainer runs; FU-069). Whether an uninstall deletes plugin data is not verified.

Claude Code: run `claude plugin marketplace update dev-skills`, then `claude plugin update dev-skills@dev-skills`, then restart Claude Code. These commands come from the help text of the `claude` CLI; this project did not test them as an upgrade path.

### Known limits

- The plugin manifests set no `version` (REQ-030). An install that does not pin a tag or branch follows `main`; the tag `v0.2.0` marks a reviewed snapshot.
- Cowork: Check for Updates does not switch an installed plugin (inference from maintainer runs). Not verified in Cowork: a Cowork session in the cloud, a required review or scan, whether pack reads prompt, and `dev-retro` (FU-069 items 1 to 4).
- An install that has not been updated since Issue #120 keeps the older `dev-retro` text, which counts a fix of this pack as released when it is merged to `main`. The REQ-026 Notes give a measure for such sessions, with the user as owner.
- `jeffery777/engineering-workflow-core#41` (on Core `main`, in no Core release) reads the Core v0.5.0 words 「只查本次操作相關」 ("only checks relevant to this operation") as a limit on the scope of the checks, not as an exception that skips a needed check of a dispatch. DL-049 item (2) reads back the model and effort of only three kinds of dispatch before a merge, so it may relax the pinned Core v0.5.0 (inference). In this tag, DL-049 keeps the type `tighten`; this release does not re-assess it. The maintainer explicitly accepted this risk (card C2 (a) of Issue #126); FU-067 tracks the re-assessment after this release.
- The reviewer agents keep Bash, so their read-only use rests on their instructions, in Claude Code and in Cowork. Runtime enforcement of their tool lists is not tested (FU-004).

### Full entries

The detailed entries are in [`CHANGELOG.md`, section `[0.2.0]`](https://github.com/jeffery777/claude-dev-skills/blob/v0.2.0/CHANGELOG.md#020---2026-12-03).

---

繁體中文部分採白話寫作，不主張符合 ASD-STE100。English part: written per ASD-STE100 principles; full conformance not verified.
