## 繁體中文

### 這次 release 是什麼

`v0.3.0` 是 dev-skills pack 的第三個 tagged release。它依照 `engineering-workflow-core` v0.5.0；Core 的 pin 從 `v0.2.0` 之後沒有改變。

### 改變

- 主 agent 重新對每一次 subagent dispatch 讀回 host 記錄的 model 和 effort（Issue #128；DL-052，取代 DL-049 第 (2) 點）。必要的 review 或 scan，讀回沒有通過就不算數。其他 dispatch 讀回沒有通過時，結果只是未審查的輸入，主 agent 會停下來問你。讀回結果只當作那一次 dispatch 的證據；每個 `unknown` 都標明原因，沒有一種算作已完成的檢查。
- 對它啟動的 session，主 agent 只能用 host 的 session 工具讀那個 session 的 model 和 effort，而且只取這兩個值；其他欄位不寫進任何紀錄或公開文字（Issue #128）。這部分還沒有讀回 gate，見〈已知限制〉。

### 新增

- 這次 release 沒有新增功能。

### 文件與紀錄（專案紀錄，不是 pack 的行為）

- REQ-007、REQ-009、REQ-011 和需求 log 記錄 DL-052；`docs/design-proposal.md` 記錄 D-033；FU-055、FU-060、FU-067 加上備註，FU-067 多一個觸發條件；新增測試，檢查每次 dispatch 讀回的規則文字（Issue #128）。
- FU-067 加上 PR #129 merge gate 紀錄的兩個 NIT：MR129-01 和 SEC129-01（Issue #130）。README 沒有改變。

### 修正與安全

- 這次 release 沒有修正任何已回報的漏洞。R-DEL-2 這條安全規則變得更嚴格：`[0.2.0]` 已知限制裡 DL-049 的落差，在 subagent dispatch 這部分不再存在（見〈改變〉）。已啟動 session 的部分仍是已知缺陷（見〈已知限制〉）。

### 升級

沒有指定 tag 或分支的安裝，兩種升級方式裝到的都是當下最新的 `main`（Claude Code：官方 plugin 文件；Cowork：由維護者實測推論，FU-069）。它包含這個 release，也可能有之後的修改。沒有經過測試的方法可以只裝 tag `v0.3.0`（REQ-030）。和任何一次更新一樣，更新或重裝可能會換掉你自己改過的 plugin 檔案，例如 `skills/dev-core/model-config.json`。

Cowork：按 Check for Updates，再移除 `dev-skills`，然後從同一個 marketplace 重新安裝（README）。重裝會裝 marketplace 副本當下的 HEAD（由維護者實測推論；FU-069）。移除 plugin 是否會刪掉 plugin 的資料，還沒有驗證。

Claude Code：執行 `claude plugin marketplace update dev-skills`，再執行 `claude plugin update dev-skills@dev-skills`，然後重新啟動 Claude Code。這兩個指令取自 `claude` CLI 的說明文字；本專案沒有把它們當作升級流程實測過。

### 已知限制

- 兩個 manifest 都不設 `version`（REQ-030）。沒有指定 tag 或分支的安裝會跟著 `main`；tag `v0.3.0` 標記一個審查過的快照。
- Cowork：Check for Updates 不會切換已安裝的 plugin（由維護者實測推論）。在 Cowork 還沒有驗證：雲端的 session、必要的 review 或 scan、讀 pack 檔案時會不會跳出詢問、`dev-retro`（FU-069 第 1 到 4 項），以及每次 subagent dispatch 的讀回（DL-052）。
- 從 Issue #120 之後沒有更新過的安裝，仍是舊的 `dev-retro` 文字：修正 merge 到 `main` 就算 released。REQ-026 的 Notes 有給這種 session 的措施，由使用者負責。
- 已啟動的 session 沒有讀回 gate（FU-067）。主 agent 會讀回每一次 subagent dispatch，但對它啟動的 session 的 model 和 effort，pack 還沒有讀回 gate。這部分可能不符合 pin 住的 Core v0.5.0（推論）。FU-067 完成前，只有那個 session 自己的 floor check，而且只涵蓋 floor 範圍的工作；這種 session 啟動前，主 agent 會告訴你。維護者為這次 release 明確接受了這個風險（Issue #130 卡片 C2 (a)）；這不代表其他專案的使用者接受。
- 讀回拿到的是 host 記錄的 model 和 effort，不是實際的設定；實際設定一律是 `unknown`（R-DEL-2）。主 agent 用 host 的 session 工具讀它啟動的 session 時，讀到的值可能是要求的值；這個讀法本 pack 沒有測試。
- Core 的 `jeffery777/engineering-workflow-core#41` 在 Core 的 `main`，沒有進入任何 Core release；這次 release 仍 pin 在 v0.5.0。`[0.2.0]` 裡 DL-049 的那項限制不再適用：DL-052 取代了 DL-049 第 (2) 點（Issue #128）。
- reviewer agent 保留 Bash，它們只讀不寫靠的是指示，在 Claude Code 和 Cowork 都一樣。執行時是否真的限制它們的工具清單，沒有測試（FU-004）。

### 完整條目

詳細條目見 [`CHANGELOG.md` 的 `[0.3.0]` 段落](https://github.com/jeffery777/claude-dev-skills/blob/v0.3.0/CHANGELOG.md#030---2026-12-08)。

## English

### What this release is

`v0.3.0` is the third tagged release of the dev-skills pack. It follows `engineering-workflow-core` v0.5.0. The Core pin did not change after `v0.2.0`.

### Changed

- The main agent again reads back the model and effort that the host records for every subagent dispatch (Issue #128; DL-052, which supersedes DL-049 item (2)). A required review or scan whose read-back does not pass does not count. For every other dispatch, a result whose read-back does not pass is unreviewed input, and the main agent stops and asks you. A read-back result is evidence for its own dispatch only. Each `unknown` names its kind, and no kind counts as a check that was done.
- For a session that it starts, the main agent may read that session's model and effort only with the host's session tool, and it copies only these two values; no other field goes into a record or public text (Issue #128). This part has no read-back gate yet; see Known limits.

### Added

- This release adds no feature.

### Documents and records (project records, not pack behavior)

- REQ-007, REQ-009, REQ-011 and the requirements log record DL-052. `docs/design-proposal.md` records D-033. FU-055, FU-060 and FU-067 get notes, and FU-067 gets a new trigger. New tests check the rule text of the read-back of each dispatch (Issue #128).
- FU-067 gets two NITs of the PR #129 merge gate record, MR129-01 and SEC129-01 (Issue #130). The README does not change.

### Fixed and security

- No reported vulnerability is fixed in this release. One security rule, R-DEL-2, is stricter: the DL-049 gap of the `[0.2.0]` known limits no longer exists for subagent dispatches (see Changed). The started-session part stays a known defect (see Known limits).

### Upgrade

For an install that pins no tag or branch, both upgrade paths install the current latest `main` (Claude Code: official plugin docs; Cowork: inference from maintainer runs, FU-069). It contains this release and can also hold later changes. No tested way installs only the tag `v0.3.0` (REQ-030). Like any update, an update or a reinstall can replace your own edits to the plugin files, for example `skills/dev-core/model-config.json`.

Cowork: select Check for Updates, then uninstall `dev-skills` and install it again from the same marketplace (README). The reinstall installs the current HEAD of the marketplace copy (inference from maintainer runs; FU-069). Whether an uninstall deletes plugin data is not verified.

Claude Code: run `claude plugin marketplace update dev-skills`, then `claude plugin update dev-skills@dev-skills`, then restart Claude Code. These commands come from the help text of the `claude` CLI; this project did not test them as an upgrade path.

### Known limits

- The plugin manifests set no `version` (REQ-030). An install that does not pin a tag or branch follows `main`; the tag `v0.3.0` marks a reviewed snapshot.
- Cowork: Check for Updates does not switch an installed plugin (inference from maintainer runs). Not verified in Cowork: a Cowork session in the cloud, a required review or scan, whether pack reads prompt, `dev-retro` (FU-069 items 1 to 4), and the read-back of each subagent dispatch (DL-052).
- An install that has not been updated since Issue #120 keeps the older `dev-retro` text, which counts a fix of this pack as released when it is merged to `main`. The REQ-026 Notes give a measure for such sessions, with the user as owner.
- No read-back gate for a started session (FU-067). The main agent reads back every subagent dispatch, but this pack has no read-back gate yet for the model and effort of a session that the main agent starts. That part may not conform to the pinned Core v0.5.0 (inference). Until FU-067 is done, only the started session's own floor check applies, and it covers only work under the floor; the main agent tells you before such a session starts. The maintainer explicitly accepted this risk for this release (card C2 (a) of Issue #130); this is not an acceptance by the users of other projects.
- A read-back gives the model and effort that the host records, not the effective setting, which stays `unknown` (R-DEL-2). When the main agent reads a started session with the host's session tool, the value can be the requested value; this read is not tested in this pack.
- `jeffery777/engineering-workflow-core#41` is on the `main` branch of Core and in no Core release; this release keeps the pin v0.5.0. The DL-049 limit of `[0.2.0]` no longer applies: DL-052 supersedes DL-049 item (2) (Issue #128).
- The reviewer agents keep Bash, so their read-only use rests on their instructions, in Claude Code and in Cowork. Runtime enforcement of their tool lists is not tested (FU-004).

### Full entries

The detailed entries are in [`CHANGELOG.md`, section `[0.3.0]`](https://github.com/jeffery777/claude-dev-skills/blob/v0.3.0/CHANGELOG.md#030---2026-12-08).

---

繁體中文部分採白話寫作，不主張符合 ASD-STE100。English part: written per ASD-STE100 principles; full conformance not verified.
