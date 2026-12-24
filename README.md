# claude-dev-skills

[繁體中文](#zh-tw) · [English](#english)

<a id="zh-tw"></a>

## 這是什麼

給 Claude Code 與 Cowork 使用的軟體開發技能包。它把一項有明確範圍的工作帶過這些步驟：釐清需求、規劃、實作、驗證、獨立審查、文件同步、交付關卡與接續。

它參考了 [codex-dev-skills](https://github.com/jeffery777/codex-dev-skills) 與 [engineering-workflow-core](https://github.com/jeffery777/engineering-workflow-core)，但不操作 Codex。工程義務以 vendor 進來的 Core v0.5.0 原文為唯一權威；`dev-core` 是 vendored Core 與本專案加嚴規則的索引：各 skill 依階段讀 Core 原文。

技能主要由 agent 依需求自動選用；人也可以手動指定，例如 `/dev-skills:dev-review`。

設計與決策紀錄：[docs/design-proposal.md](docs/design-proposal.md)。本專案自己的需求：[docs/requirements/](docs/requirements/index.md)。

## 安裝

**尚未發行的版本 5** 改變審查設定的決策規則。更新到含此變更的版本時，先核對實際載入的可信版本與其中的接受程式及條文，再由本人在各 clone 重新執行 `accept`。舊紀錄會顯示 `STOP VERSION`。下列 v0.5.0 的固定值只適用於該標籤。

升級至 v0.5.0 前請先讀[版本 4 升級步驟](#upgrade-v4-zh)。

Plugin 名稱是 `dev-skills`。Claude 保留 `claude-` 開頭的 plugin 名稱，所以 plugin 名稱和 repo 名稱不同。

Claude Code：

```bash
claude plugin marketplace add jeffery777/claude-dev-skills
```

```bash
claude plugin install dev-skills@dev-skills
```

在本機的 checkout 測試時，改用 `claude plugin marketplace add ./`。

安裝到用戶層級時，pack 檔案在工作目錄之外。每個技能宣告兩條範圍很窄的 Read 規則（CB-7），所以在呼叫技能的那一回合，技能讀自己的 pack 檔案不會跳出權限詢問。之後的回合可能再次詢問：再呼叫一次技能（例如 `/dev-skills:dev-continue`），或同意該詢問。不需要改設定。不要改在設定裡加入範圍更大的 Read 規則。這些行為只在 headless 執行中測過；互動 session 與實際安裝的測試尚待進行（FU-031）。

Cowork：到 Customize > Plugins > Add > Add marketplace，輸入 `jeffery777/claude-dev-skills`，再安裝 `dev-skills`。

Cowork 更新：到 Settings > Customize > Plugins > Manage Marketplaces > dev-skills，按 Check for Updates。之後每次都移除 `dev-skills` plugin，再從同一個 marketplace 安裝一次。marketplace 本身不必移除。原因：在兩次實測裡，Check for Updates 更新了 marketplace，但沒有把已安裝的 plugin 換到新的 commit（見下方的更新實測）。目前已知在 Cowork 取得新 commit 的方法只有移除後重新安裝。Cowork 在哪裡顯示目前載入的 commit，還沒有確認。重裝和任何一次更新一樣，可能會換掉你自己改過的 plugin 檔案，例如 `skills/dev-core/model-config.json`。

Cowork 實測（FU-001，Issue #3）：2026-11-13 在維護者電腦上的 Cowork 桌面版 session 測過版本 `0.1.0`、commit `e37a990`（早於 `v0.1.0` 的 commit `d986e57`）。plugin 可以從 marketplace 安裝；`dev-plan` 可以執行，被呼叫的技能裡 `${CLAUDE_SKILL_DIR}` 會換成技能資料夾，技能也讀到了 `dev-core` 與 Core 檔案；`python3` 與 `graph.py` 可以執行；四個 plugin agent 都可用，`dev-explorer` 實際跑過。沒有測：雲端的 Cowork session，以及在 Cowork 裡跑必要的 review 或 scan（reviewer 的唯讀只靠指示約束，和 Claude Code 相同）。未驗證：使用 `${CLAUDE_PLUGIN_ROOT}` 的 `allowed-tools` 規則在 Cowork 裡能否讓技能讀 pack 檔案時不跳出詢問（該次測試沒有回報）。尚未完成的項目記在 FU-069。沒有 shell 時，技能依文件手動操作。路徑無法解析時，技能會停下並回報，不會改讀工作目錄裡的同名檔案，也不會在沒有規則的情況下繼續（CB-6）。

版本：兩個 manifest 都不設 `version`（REQ-030）。所以 Claude Code 以安裝時的 commit SHA 當版本，更新時會拿到最新的 `main`（Claude Code 官方 plugin 文件的版本說明）。`v0.1.0` 這類 tag 是審查過的快照，附 release notes；沒有指定 tag 或分支（ref）的安裝不會停在 tag 上。

Cowork 更新實測（FU-069 第 5 項）：2026-11-18 在維護者電腦上的 Cowork 桌面版測過。原本安裝的是 `0.1.0`、commit `e37a990`，當時 manifest 還設有 `version`。按 Check for Updates 之後，marketplace 的副本換到了 `v0.1.0` 的 commit `d986e57`，但已安裝的 plugin 仍指向舊的 `0.1.0`。完全關閉再重開 app 也沒有改變。移除 `dev-skills` 再從同一個 marketplace 安裝後，載入的 commit 才變成 `d986e57`。2026-11-30 再測一次從一個 commit SHA 版本到下一個的更新。原本安裝的是 commit `d986e57`（2026-11-18 重裝的結果）。按 Check for Updates 之後，marketplace 的副本換到了 `7bf1c7b`，但安裝紀錄仍指向 `d986e57`，安裝路徑和版本都沒有變。Plugins 清單裡 `dev-skills` 有 Update 按鈕，但按鈕無法點選。推論：原因不是版本從字串換成 commit SHA；Cowork 的 Check for Updates 會更新 marketplace，但不會切換已安裝的 plugin。未驗證：提高 manifest 的 `version`（例如從 `0.1.0` 到 `0.1.1`）是否會讓 Cowork 切換安裝，或讓 Update 按鈕可以點選；Sync automatically 是否改變結果；移除 plugin 是否會刪掉 plugin 的資料；Cowork 在哪裡顯示目前載入的 commit。

## 技能

| 技能 | 用途 |
| --- | --- |
| `dev-core` | 共用規則。每條規則都對應到 Core 的錨點 |
| `dev-plan` | 釐清需求並 ingest 成 REQ 檔，決定風險等級，產出 task graph |
| `dev-implement` | 實作一個有界修改，驗證後自查 diff |
| `dev-review` | 派獨立的唯讀 reviewer。finding 有 ID、與需求的關係、嚴重度（含 `SCOPE-CREEP`、`REQ-GAP`）與處置；需要使用者決定的事項用決策卡片 |
| `dev-gate` | commit／push／PR／merge 前的正式關卡。content、platform、授權三項分開判定 |
| `dev-docs` | 依已驗證的行為同步文件，並檢查 code 與文件是否一致 |
| `dev-continue` | 存 checkpoint；工作項目完成時評估是否換對話（D-012）；接續時從 repo 狀態重建 |
| `dev-deliver` | 外層編排：依 task graph 派工、整合、審查，再跑關卡 |
| `dev-retro` | 教訓：`/dev-skills:dev-retro capture` 把使用者指定的問題寫成分層級（L1–L4）的教訓草稿與決策卡片；`/dev-skills:dev-retro review` 派唯讀 reviewer 審查有新證據的教訓及其指向的規則。只能由使用者呼叫，不寫檔（skill 規則；`disable-model-invocation` 只擋 Skill tool 呼叫，不是技術保證）；只支援 Claude Code |

Subagents：`dev-explorer`、`dev-implementer`、`dev-reviewer`，以及 `dev-security-reviewer`。每個 agent 檔的 model 與 effort 是設定檔裡它 `agent_default` 角色的家族與最低 effort（見下面「模型設定檔」）。兩個 reviewer 沒有 Edit 和 Write 工具，但保留 Bash 以便跑測試，並在 R-REV-9 掃描以外執行固定的 `check` 和 `show`。唯讀靠指示約束，Bash 仍可能寫入。接受紀錄無法保證技術上的唯讀或隔離。

## 模型設定檔

- 模型與 effort 的值只有一個來源：`skills/dev-core/model-config.json`（Issue #96）。檔裡有家族（`haiku`、`sonnet`、`opus`、`fable`），每個家族有等級（tier）與本 pack 觀察過的 model ID；也有角色（例如 `implement`、`review-deep`、`scan`），每個角色有家族與 effort 範圍。
- `dev-deliver` 與 `dev-review` 的路由表只寫角色名，不寫數值；派工用該角色的家族與最低 effort。
- 本 repo 的 `scripts/check_pack.py` 完全釘住家族的等級、角色的值與 agent 檔的值，並檢查規則檔不寫家族名、路由表只寫設定檔裡的角色名。
- 地板（安全、資料、migration 與對外契約的工作，以及審查與掃描）寫在 R-DEL-2，用等級表示。低於地板的角色值不生效，派工仍用地板。改自己副本的等級，會改變什麼算是達到地板；這是使用者自己的選擇與責任。agent 不會為了通過停下而改這個檔。
- 讀回 script 用路徑執行時（pack repo 以外的專案），會先檢查自己的副本在哪裡（Issue #96 PR-3）。會停下的情形：
  - 專案不在 Git repository 裡，而 pack 是從 Git clone 載入：`STOP REPO_CHECK`。
  - 家目錄本身是 Git repository（dotfiles），安裝的副本在家目錄底下，而工作目錄不在它自己的 repository 裡：`STOP IN_REPO`，或 git 失敗時 `STOP REPO_CHECK`。
  - git 拒絕這個 repository（dubious ownership），或 git 不跨檔案系統找 repository：`STOP REPO_CHECK`。
  - pack 以一般子資料夾放在專案的 repository 裡：`STOP IN_REPO`；改用 stdin 形式後，讀的是 repository 根目錄的設定檔，結果通常是 `unknown`。
  - 解法：用不在任何 Git repository 裡的安裝副本，或在 Git 專案裡工作。

## PR 審查核驗（#163）

PR 核驗入口只支援 `github.com`。

`dev-gate` 的 `merge_gate.py --help` 說明各步驟。從受審儲存庫及其所有工作樹以外的套件執行，受審工作樹須乾淨。使用 Claude Code 原生 `CLAUDE_CODE_SESSION_ID` 核對派遣。缺少識別碼就不能採計。原生完成通知、PR 文字、處置理由與合併授權仍由主代理核對。

`~/.local/state/claude-dev-skills/review-gate` 以 PR 和 head 區分本機私有紀錄。換工作階段須重新核驗，先前的發現仍待處置。紀錄含必要識別摘要、版本、核驗結果、發現編號和等級，不含對話、報告正文、原始工作階段 ID 或報告路徑。保存和清理沿用 R-EVD-2 與 R-AUTH-7。這項核驗只涵蓋 PR 入口，未改動其他讀回程序。

目前只支援預設的 projects 目錄。CLI 自動帶入工作階段 ID 的實測仍為 `BLOCKED`。若 ID 缺失，PR 合併核驗會在 `start` 停止。可在能取得原生 ID 的 Desktop 工作階段重新派遣審查，不能手動代填 ID 或沿用其他工作階段的結果。沒有可用的原生工作階段就無法放行。一般實作、審查和提交不需執行這個 PR 入口。

## 專案的程式碼檢查與格式驗證（#165）

主代理先核對專案的 linter 和格式化工具會執行哪些程式、是否有權執行，以及會不會寫檔。無法確認時就跳過並說明。審查者核對受審版本、設定與證據後，省去已驗證項目的人工重查。適用但缺少工具證據的風格規則標為 `not tool-verified`。必要檢查仍須通過。[簡報與報告範例](.dev/issue-165/plan.md#worked-examples)

## 合併審查使用先前的報告（#159）

主代理使用工作樹外的[報告核對工具](skills/dev-review/references/earlier-reports.md)，在派發或恢復審查前及交回後核對路徑與版本。需要 Python 3.9.6 以上、支援目錄描述符的 POSIX 主機，以及支援 `--no-lazy-fetch` 的 Git。macOS 的 `TMPDIR` 必須是非空的絕對路徑，解析後指向 Git 工作樹與 Git 目錄之外、目前使用者擁有且權限為 `0700` 的現有目錄。審查者只用原生 Read 讀指定的 Markdown 檔，或用 Git 讀指定 commit 的已核對物件。無法完整核對時記為未讀。此流程不擷取平台留言，已知留言一律列為未讀。

## 核對專案規則（#156）

一般、深入審查和獨立安全審查使用[外部規則工具](skills/dev-review/references/project-rules.md)。安全審查只採用與安全相關的判準。R-REV-9 掃描不使用這套工具，也不採用專案規則。工具讀取整體變更合併基準的規則，審查者須核對完整清單、引用及每一頁。專案文件不能授權命令或豁免檢查。

<a id="upgrade-v4-zh"></a>

### 升級到審查者設定版本 4

**從舊版升級到 v0.5.0 時，請先更新外掛並核對來源，再由本人在每個 clone 接受審查者設定版本 4。** 舊版紀錄會得到 `STOP VERSION`，缺少紀錄則是 `STOP NO_RECORD`。在檢查通過前，必要審查和掃描都不能計入。同一個 clone 的工作樹共用紀錄。每次工具內容變更都要提高接受版本並重新接受。

只有環境和適用規則維持不變，才能沿用有效紀錄。相關工具、權限、受保護資源、替代偵測方式或適用規則變更時，即使同一個 clone 的相同版本仍顯示 `PASS`，也須停止並重新取得本人接受。

更新前請確認系統提供符合要求的 Python 3.9.6 以上版本，以及支援所有必要選項（包括 `--no-lazy-fetch`）的 Git。兩者都須位於 `/usr/bin` 或 `/bin`。

1. 先備份本機修改與資料。更新可能覆蓋修改，移除外掛對資料的影響尚未驗證。未指定版本或分支時，更新可能取得比這個標籤更新的 `main`。
   - Claude Code 依序執行 `claude plugin marketplace update dev-skills` 和 `claude plugin update dev-skills@dev-skills`。這兩個指令來自 CLI 說明，尚未完整實測這套升級流程。
   - Cowork 先按 Check for Updates，再移除 `dev-skills`，從同一個 marketplace 重新安裝。維護者測試時，只按更新並未切換已安裝的外掛。
2. 更新後，在執行安裝或接受程式、讀取接受條文或使用工具前，兩種載入方式都請主代理先核對可信外部套件的四個檔案。規則工具位於 `skills/dev-core/scripts/project_rules.py`。主代理確認檔案是一般檔案，路徑沒有符號連結，擁有者可信，上層目錄不允許不受信任者寫入，且位於所有工作樹和共用 Git 目錄之外。系統設有 sticky bit 的暫存目錄可容納私有目錄。
3. 主代理從 `/` 用 `env -i`、`PATH=/usr/bin:/bin`、`LC_ALL=C`，確認 Git 解析為 `/usr/bin/git` 或 `/bin/git` 後，對每個檔案執行 `git hash-object --no-filters -- <已核對的絕對路徑>`。macOS 另須設定經核對的私有 `TMPDIR`。此步不執行工具。下方固定值只供 v0.5.0 交叉核對。先從發行說明或標籤目錄取得下列四個 Git blob ID，逐一核對相符後再讀取條文。若未完成任一核對，或版本、位置或內容不符，請停止並回報，不要接受。標籤是未簽署的輕量標籤，套件和固定值來自同一來源。若取得較新的 main，請改查該版可信套件的升級說明與接受條文。
   - `skills/dev-core/scripts/install_project_rules.py` — `26eed477a69fb941da57037a6e4c4533e6a3fef2`
   - `skills/dev-core/scripts/project_rules.py` — `6625c44cda73e39aa48c426513240ed12b60abdf`
   - `skills/dev-core/references/reviewer-acceptance.md` — `81a1fc973878890f948e74ec22abed6706e2f539`
   - `skills/dev-core/scripts/reviewer_acceptance.py` — `77dd1d9f7b907014262864de7d3e49a47755161c`
4. **建議先依第 2、3 步核對四個檔案，再切換到外部快取。** 這是本版較嚴格的建議，從快取載入就不用另裝工具。若維持從受審儲存庫載入，現行規則支援 `installed` 模式，須使用 `/usr/bin/python3 -I -S -B` 依[獨立安裝說明](skills/dev-review/references/project-rules.md#separate-installation-only)從可信外部套件另行安裝工具，改對 `<root>/<pin>/project_rules.py` 做上述核對。主代理代裝須先取得你對確切固定值和安裝根目錄的明確授權。安裝程式從自己的套件讀取固定值，顯示 `VERIFIED` 和完整固定值後，主代理仍須獨立核對。
5. 重新啟動 Claude Code 或 Cowork，請主代理確認 `${CLAUDE_SKILL_DIR}/../..` 指向預期的套件根目錄。以下兩種方式都由你本人執行 `accept`，主代理從同一份載入的套件執行 `check`。
   - **建議使用外部快取。** `<pack root>` 是外部快取根目錄。不要以工作樹代替快取。
   - **若維持從儲存庫載入**，先確認第 4 步已完成。`<pack root>` 是實際載入的儲存庫套件根目錄。獨立安裝目錄只提供規則工具。Git 狀態檢查依賴索引、檔案時間和 Git 設定，可能在檔案核對前啟動檔案系統監控程式或執行 clean 篩選器。未追蹤檔案快取、換行轉換和 `core.fileMode` 也會影響結果。
     - 在即將執行 `accept` 時，主代理先在實際載入的套件根目錄執行以下兩個指令，環境中不得設定 `GIT_*` 變數。兩個指令都必須以狀態碼 0 結束。用 `git --no-replace-objects rev-parse --verify 'HEAD^{commit}'` 核對完整提交 ID，必須與 GitHub 上 `v0.5.0` 標籤指向的提交（與第 3 步相同的未簽署來源）一致。再執行 `git --no-replace-objects --no-optional-locks status --porcelain=v1 --untracked-files=all --ignore-submodules=none`，輸出必須為空。若有本機變更，包括 Git 列出的未追蹤檔案，請停止。
     - Git 狀態不列出忽略或排除的未追蹤檔案，也可能漏掉標有 `assume-unchanged` 或 `skip-worktree` 的變更。這些內容無法靠狀態檢查核實（CB-6）。
     - 接著由主代理確認以下兩個檔案是一般檔案且路徑不含符號連結，再依第 3 步用 `git hash-object --no-filters` 核對實際載入的 `<pack root>/skills/dev-core/scripts/reviewer_acceptance.py` 和 `<pack root>/skills/dev-core/references/reviewer-acceptance.md`。逐一比對第 3 步列出的 v0.5.0 完整 Git blob ID。
     - 提交、狀態、路徑或檔案內容任一檢查未完成或未通過時，請停止、回報，且不要執行 `accept`。若副本在檢查後有變動，須重新執行這四類檢查。請保留你的變更與檔案。可改用第 4 步的外部快取或另一份乾淨的 v0.5.0 副本，從第 2 步重新核對。原副本的本機變更不會套用到新來源。
   - **兩種方式都適用。** 第 2、3 步只核對四個外部檔案。從儲存庫載入時，另核對已載入的接受腳本和條款檔，並檢查提交和工作樹狀態。這些檢查無法證明 `<pack root>` 就是該提交所屬工作樹的頂層目錄。其餘檔案（包括代理定義、規則和其他腳本）仍須信任實際載入的版本（CB-6）。
     - 若主代理無法確認實際載入的套件根目錄及其來源、路徑不明，或載入的是未審查的候選版本，請停止。請在 Claude 以外、沒有設定 `GIT_*` 變數的終端機進入目標 clone 的工作樹頂層，用 `git rev-parse --show-toplevel` 確認位置，再將上述根目錄代入 `python3 -I "<pack root>/skills/dev-core/scripts/reviewer_acceptance.py" accept`。即使代理能開啟終端機，也不得授權它代為接受。
6. 對照[v0.5.0 的接受條文](https://github.com/jeffery777/claude-dev-skills/blob/v0.5.0/skills/dev-core/references/reviewer-acceptance.md#accepted-text-version-4)閱讀全文，確認標題與第一個非空白行如下。不符就停止並回報。若同意，請用自己的話寫下決定，再輸入 `yes`。成功時顯示 `ACCEPTED`。紀錄只存版本、決定和日期，無法證明你讀到哪一份條文。

```text
## Accepted text (version 4)

Project rule pin: sha1 6625c44cda73e39aa48c426513240ed12b60abdf skills/dev-core/scripts/project_rules.py
```

## Reviewer 的寫入通道（環境和規則不變時，每個 clone、每個接受版本的一次性接受）

engineering-workflow-core v0.5.0 要求必要的 reviewer 沒有有效的寫入通道，否則要由使用者對自己的環境做一次性接受。本 pack 的 `dev-reviewer` 和 `dev-security-reviewer` 保留 Bash，在環境與適用規則不變時，每位使用者須為每個 clone 和每個接受版本接受一次。這是配合 Claude Code 原生功能的妥協，不是省略防護：

- 為什麼保留 Bash：reviewer 要跑測試和掃描用的 Git 指令，也要在 repo 裡搜尋，並在 R-REV-9 掃描以外執行固定的 `check` 和 `show`。在部分主機上 subagent 沒有獨立的 Grep、Glob 工具（subagent 自己的回報，未經主機工具清單驗證），拿掉 Bash 就只剩 Read。
- 為什麼不用唯讀 sandbox：Claude Code 的 sandbox 預設關閉，由使用者用 `/sandbox` 或 settings 的 `sandbox.enabled` 對 session 開啟（[sandboxing](https://code.claude.com/docs/en/sandboxing.md)）。subagent 的 frontmatter 沒有 sandbox 欄位，plugin 的 subagent 也會忽略 `hooks`、`mcpServers` 和 `permissionMode`（[sub-agents](https://code.claude.com/docs/en/sub-agents.md)）。所以 pack 沒辦法只讓 reviewer 唯讀。
- 殘餘風險：reviewer 的 Bash 可以寫檔、寫 `.git`、寫網路。pack 在每次審查前後用 CB-4 比對 HEAD、status 和 diff hash，但它偵測不到的範圍不少，完整清單在 [`skills/dev-core/references/reviewer-acceptance.md`](skills/dev-core/references/reviewer-acceptance.md)。
- 怎麼接受：版本 5 請依本頁安裝說明核對受信任版本。v0.5.0 請依[版本 4 升級步驟](#upgrade-v4-zh)核對來源並親自執行。接受程式會印出你要接受的全文，請你寫下自己的話，打 `yes` 才寫入。必要審查因為沒有紀錄而停下時，主代理會在對話裡給你含 pack 根目錄的完整指令。建議使用外部快取。若維持從儲存庫載入，請使用實際載入的套件根目錄。兩種方式都依第 5 步確認路徑。環境或適用規則改變時，包括權限、受保護資源、替代偵測方式或 Git、Python、Command Line Tools 有實質變動，即使顯示 `PASS` 也須重新接受。紀錄存在 `~/.claude/dev-skills/reviewer-acceptance/`，每個 clone 一份，不放進 repo。搬移或重新 clone、還原家目錄、換電腦後要再接受一次（在會重用 inode 編號的檔案系統上，重新 clone 到同一路徑是否需要重新接受，未驗證）；pack 提高接受版本時也要。用磁碟複製或映像檔還原時，紀錄可能被一起帶到另一台電腦，在那裡檢查仍會印 `PASS`；換電腦時請在新電腦重新接受。
- 沒有紀錄時，每個必要審查和掃描都會停下（`STOP NO_RECORD`）。雲端、CI 或每次重建的環境裡沒有你的紀錄，也會停下。
- 選用的自保做法（自行負責）：在自己的 settings 開啟 sandbox（`/sandbox` 或 `sandbox.enabled`）。官方文件寫明，主 session 開啟 sandbox 時，subagent 裡的 Bash 指令也會被 sandbox（[sandboxing 的 Scope 一節](https://code.claude.com/docs/en/sandboxing.md)）。它作用於整個 session，主代理也受影響；它不會讓 reviewer 變成唯讀，也不能代替接受紀錄。
- Claude Code 若提供單一 subagent 的唯讀隔離，這個做法會重新評估。

## 適度嚴謹

- `light`：低風險的局部修改，不建 graph 檔。若要 commit、push 或開 PR，仍須先經獨立 review 與 commit gate。
- `standard`：一般功能。要有 task graph 和獨立 reviewer。
- `strict`：涉及安全（包括修改安全規則）、資料、migration、對外契約、打包或 release。公開 repository 中 skill pack 規則文字的任何修改都算對外契約。實作前要先對設計做深入與安全審查，有程式碼後盡早做深入的程式碼 review，並通過 exact-head 關卡與 human gate。
- Discover 是工作的第一個階段：讀專案指示、README、相關程式碼、需求與 Git 狀態，並分開事實、推論與未知（`dev-plan` 第 1 步）。在 Discover 之前寫好的等級（例如寫在 Issue 或 brief 裡）只是提議。Discover 時要重新評估：可以調高，調低要由使用者決定（R-RIG-2）。
- 所有等級：每次 commit 與 push 之前，由 `dev-security-reviewer` 掃描已 stage 的 diff 與 commit 的身分和訊息，或 push 要送出的全部內容（D-015；R-REV-9 列出掃描不涵蓋的情況）。

每個寫入任務都要對應到需求（`REQ-…`）。對應不到需求的新增，會成為 `SCOPE-CREEP` finding。

## 原生能力對照（D-005）

| 需求 | 使用的原生能力 | 本技能包補上的部分 |
| --- | --- | --- |
| 程式審查 | `/code-review`、`/security-review` | finding ID、處置、需求追溯、`SCOPE-CREEP`、正式關卡 |
| 規劃 | plan mode | REQ 錨點、風險等級、task graph |
| 隔離與並行 | worktree、Agent subagent、Workflow | ownership 不重疊檢查、brief 與 receipt 契約 |
| 程式簡化 | `/simplify` | 不另做 |
| 交接 | 原生 session 交接 | checkpoint 格式、偏移檢查 |
| 程式影響範圍 | GitNexus（`impact`、`detect-changes`） | 只查詢，結果只供參考 |

## 驗證

```bash
./scripts/validate.sh
```

這支腳本依序執行：

1. Core 檔案與集合 digest 比對。
2. Core 錨點覆蓋檢查。
3. 技能、agent 與 REQ 的結構檢查，也檢查 plugin 的封閉清單（closed world）：根目錄與 `.claude-plugin/` 只能有清單上的名稱，所以根目錄的本機檔案（例如 `.DS_Store`）也會讓檢查失敗；`skills/` 只能放含 `SKILL.md` 的非隱藏技能目錄，`agents/` 只能放非隱藏的 `*.md` 檔案。錯誤訊息會說明兩種原因：新的 plugin 元件需要修改 `check_pack.py` 並經過審查；`.DS_Store` 這類本機檔案則應移除。
4. Ruff 0.17.8（E9、F，Python 3.9 語法目標）和 ShellCheck 0.12.0（預設規則）。
5. 單元測試，包含 graph 的正反 fixtures。
6. `claude plugin validate`。

請在可信的 Git 工作樹使用 Python 3（標準庫）、上述工具與 Claude CLI。檢查 Git 追蹤的 `*.py` 和 `*.sh` 工作檔，含未暫存修改，排除 `vendor/` 和未追蹤檔。先暫存新檔再驗證。保留原始碼內的停用指示，不自動修正。缺少 linter 或版本不符時仍執行後兩項。工具缺漏時在末行列出未完成的檢查，顯示 INCOMPLETE 並以 2 結束，其他檢查失敗則提早停止。

<a id="lint-tools"></a>

若要自行取得工具，在 Linux x86_64 或 macOS arm64 的專案根目錄用 Bash 執行下列範例。它會印出並保留私人暫存目錄，核對 GitHub 發行檔的 SHA-256 後才解壓，只對本次驗證設定搜尋路徑。驗證腳本不會自行安裝工具。

```bash
(
  set -eu
  repo=$PWD
  dir=$(mktemp -d)
  echo "$dir"
  cd "$dir"
  case "$(uname -sm)" in
    "Linux x86_64")
      r=ruff-x86_64-unknown-linux-gnu
      s=shellcheck-v0.12.0.linux.x86_64
      rh=eb8f0373b712c82e328f85665d1db98ca3442c7e3a7bf6ba64bc9cbaaf94d5d5
      sh=11b3672390576d2dc9d7172d52d51a90f917100b07e0f840a1a96bcc6bc9294e
      ;;
    "Darwin arm64")
      r=ruff-aarch64-apple-darwin
      s=shellcheck-v0.12.0.darwin.aarch64
      rh=4a03725c823daa642e533db3a50b8d76b11149626ec39b0bcc1ad4b356704f5b
      sh=c014f7e5f766d68c9ce6f2cd322f8c2b7e531dc7ad7f008b30ec76b6d606a307
      ;;
    *) exit 2 ;;
  esac
  curl -q -fsSL --proto '=https' -o r.tar.gz "https://github.com/astral-sh/ruff/releases/download/0.17.8/$r.tar.gz"
  curl -q -fsSL --proto '=https' -o s.tar.gz "https://github.com/koalaman/shellcheck/releases/download/v0.12.0/$s.tar.gz"
  printf '%s  r.tar.gz\n%s  s.tar.gz\n' "$rh" "$sh" > hashes
  if [ "$(uname)" = Darwin ]; then
    shasum -a 256 --check --strict hashes
  else
    sha256sum --check --strict hashes
  fi
  tar -xzf r.tar.gz --strip-components=1 "$r/ruff"
  tar -xzf s.tar.gz --strip-components=1 shellcheck-v0.12.0/shellcheck
  cd "$repo"
  PATH="$dir:$PATH" ./scripts/validate.sh
)
```

### CI

`.github/workflows/ci.yml` 在送往 `main` 的每個 pull request 與每次 push 到 `main` 時執行兩個 job（D-017）：

- `validate`：安裝固定版本的 Claude CLI（不登入），核對並解壓兩個靜態檢查工具，再執行 `scripts/validate.sh`。
- `gitleaks`：下載固定版本的 gitleaks，先核對 SHA-256，再掃描從 checkout 的 commit 可到達的每個 commit。輸出會遮蔽 secret。

限制：gitleaks 不掃 merge commit 本身的 patch，也不讀 commit 身分、訊息與 PR 文字。PR 可以修改 workflow、`.gitleaks.toml`、`.gitleaksignore`，進而改變掃描內容，所以 review 要檢查這類變更。CI 在 push 之後才執行：CI 找到的值已經公開，必須更換（rotate）。

Workflow 只有 `contents: read` 權限，不用任何 secret；每個 action 都用完整 commit SHA 固定。CI 不取代每次 commit 與 push 前的獨立安全審查（D-015）。

把兩個 check 設成必要檢查（由維護者在 GitHub 上設定）：

1. 先讓 CI 在 `main` 或某個 PR 上至少跑完一次，GitHub 才列得出 check 名稱。
2. 開啟 repo 的 Settings → Rules → Rulesets → New ruleset → New branch ruleset。
3. Ruleset name 填 `main`，Enforcement status 選 Active。Bypass list 保持空白，規則也適用於維護者自己。
4. Target branches → Add target → Include default branch。
5. 勾選 Require status checks to pass，按 Add checks，加入 `validate` 與 `gitleaks`（來源 GitHub Actions）。
6. 按 Create。之後 `main` 只接受通過這兩個 check 的變更，所以變更要經由 PR 合併。通過的 check 只證明它實際檢查到的內容（見上面的限制）。
7. 讀回確認：`gh api repos/<owner>/<repo>/rules/branches/main` 的輸出要有 `required_status_checks`，並列出這兩個 check。
8. 專案用 `.dev/config.json` 的 `platform_profile` 選定平台設定（provider profile，REQ-021）。`dev-gate` 只從 PR 的 base commit 讀這個設定，並在 merge gate 讀回 GitHub 上的必要檢查：只有 `success` 算通過；結果是 `VERIFIED`、`UNVERIFIED` 或 `BLOCKED`。沒有這個設定時結果是 `NOT_CONFIGURED`；但讀不到 PR，或 PR 的 base 或 head 不是受審的版本時，結果是 `UNVERIFIED`。格式與限制見 `skills/dev-gate/references/platform-profile.md`。這個 repo 的設定列出 `validate` 與 `gitleaks`（GitHub Actions，app 15368）。GitHub 用 PR 自己的 workflow 跑 check，所以 `VERIFIED` 一律標註「checks ran this PR's own definitions」，gate 也會列出 PR 改到的 check 相關檔案（FU-008，只回報、不阻擋）。

## 授權

MIT。`vendor/engineering-workflow-core/` 保留原 LICENSE 與上游 notices。

<a id="english"></a>

<details>
<summary>English</summary>

This English text is written per ASD-STE100 principles; full conformance is not verified.

## What it is

A software development skill pack for Claude Code and Cowork. It takes a bounded objective through these steps: requirements, planning, implementation, verification, independent review, docs sync, delivery gates and continuation.

It is modeled on [codex-dev-skills](https://github.com/jeffery777/codex-dev-skills) and [engineering-workflow-core](https://github.com/jeffery777/engineering-workflow-core). It does not operate Codex. The vendored Core v0.5.0 text is the only authority for engineering obligations. `dev-core` is the index of the vendored Core and the project's tightenings: each skill reads the original Core text for its stage.

Agents select the skills as needed. People can also invoke one by name, for example `/dev-skills:dev-review`.

Design and decisions: [docs/design-proposal.md](docs/design-proposal.md). This project's own requirements: [docs/requirements/](docs/requirements/index.md).

## Install

**Unreleased setup version 5** changes the setup decision rule. When you
upgrade to a build with this change, verify the loaded package, script
and acceptance text against that trusted revision. Then run `accept`
yourself in each clone. Old records give `STOP VERSION`. The v0.5.0
values below apply only to that tag.

Before updating to v0.5.0, read the [version 4 upgrade steps](#upgrade-v4-en).

The plugin name is `dev-skills`. Claude reserves plugin names that start with `claude-`, so the plugin name differs from the repository name.

Claude Code:

```bash
claude plugin marketplace add jeffery777/claude-dev-skills
```

```bash
claude plugin install dev-skills@dev-skills
```

To test from a local checkout, use `claude plugin marketplace add ./` instead.

In a user-level install, the pack files are outside the working directory. Each skill declares two narrow Read rules for them (CB-7), so in the turn that invokes a skill, the skills read their pack files without a permission prompt. A later turn can prompt again: invoke a skill again (for example `/dev-skills:dev-continue`) or approve the prompt. No settings change is needed. Do not add a broad Read rule to your settings instead. This was tested in headless runs only; tests in interactive sessions and with a real install are pending (FU-031).

Cowork: open Customize > Plugins > Add > Add marketplace, enter `jeffery777/claude-dev-skills`, then install `dev-skills`.

Cowork update: open Settings > Customize > Plugins > Manage Marketplaces > dev-skills and select Check for Updates. Then, each time, uninstall the `dev-skills` plugin and install it again from the same marketplace. You do not need to remove the marketplace. Reason: in two tests, Check for Updates updated the marketplace but did not move the installed plugin to the new commit (see the update test below). An uninstall and an install is the only known way to get a new commit in Cowork. Where Cowork shows the loaded commit is not verified. Like any update, a reinstall can replace your own edits to the plugin files, for example `skills/dev-core/model-config.json`.

Cowork test (FU-001, Issue #3): on 2026-11-13, a Cowork desktop session on the maintainer's computer tested version `0.1.0` at commit `e37a990` (earlier than the `v0.1.0` commit `d986e57`). The plugin installs from the marketplace; `dev-plan` runs, `${CLAUDE_SKILL_DIR}` is replaced with the skill folder in the invoked skill, and the skill read `dev-core` and the Core files; `python3` and `graph.py` run; the four plugin agents are available, and `dev-explorer` ran. Not tested: a Cowork session in the cloud, and a required review or scan in Cowork (reviewer read-only rests on instructions, as in Claude Code). Not verified: whether the `allowed-tools` rules with `${CLAUDE_PLUGIN_ROOT}` keep pack reads in Cowork free of prompts (the test does not report it). The open items are in FU-069. Without a shell, the skills use the written procedures. When a path does not resolve, a skill stops and reports it; it does not read a file with the same name from the working directory and does not continue without the rules (CB-6).

Version: the two manifests set no `version` (REQ-030). So Claude Code uses the commit SHA of the install as the version, and an update gets the latest `main` (the version section of the official Claude Code plugin docs). A tag such as `v0.1.0` marks a reviewed snapshot with release notes; an install that does not name a tag or branch (a ref) does not stay at a tag.

Cowork update test (FU-069 item 5): on 2026-11-18, the update was tested in the Cowork desktop app on the maintainer's computer. The installed plugin was `0.1.0` at commit `e37a990`, from a time when the manifest set `version`. After Check for Updates, the marketplace copy moved to the `v0.1.0` commit `d986e57`, but the installed plugin still pointed to the old `0.1.0`. A full quit and restart of the app did not change this. After an uninstall of `dev-skills` and an install from the same marketplace, the loaded commit was `d986e57`. On 2026-11-30, the update from one commit SHA version to the next was tested. The install was at commit `d986e57` (from the reinstall of 2026-11-18). After Check for Updates, the marketplace copy moved to `7bf1c7b`, but the install record still pointed to `d986e57`; the install path and the version did not change. In the plugin list, `dev-skills` showed an Update button, but the button could not be selected. Inference: the cause is not the change of the version from a string to a commit SHA; Check for Updates in Cowork updates the marketplace and does not switch an installed plugin. Not verified: whether a higher manifest `version` (for example `0.1.0` to `0.1.1`) makes Cowork switch the install or makes the Update button selectable; whether Sync automatically changes the result; whether an uninstall deletes plugin data; where Cowork shows the loaded commit.

## Skills

| Skill | Purpose |
| --- | --- |
| `dev-core` | Shared rules. Each rule cites a Core anchor |
| `dev-plan` | Clarify needs and ingest them as REQ files, choose the rigor tier, produce the task graph |
| `dev-implement` | Implement one bounded change, verify it, and check the diff |
| `dev-review` | Dispatch an independent read-only reviewer. Findings have IDs, a requirement relation, severities (including `SCOPE-CREEP` and `REQ-GAP`) and dispositions; decisions for the user use a decision card |
| `dev-gate` | Formal gate before a commit, push, PR or merge. Content, platform and authority are decided separately |
| `dev-docs` | Sync the docs with verified behavior and check that code and docs agree |
| `dev-continue` | Save a checkpoint, evaluate a session handoff when a work item is complete (D-012), and rebuild from repository state when resuming |
| `dev-deliver` | Outer loop: dispatch work from the task graph, integrate it, review it, then run the gates |
| `dev-retro` | Lessons: `/dev-skills:dev-retro capture` turns a problem that the user names into a lesson draft with a level (L1 to L4) and a decision card; `/dev-skills:dev-retro review` dispatches the read-only reviewer to review the lessons with new evidence and the rules that they point to. Only the user invokes it; it writes no file (skill rule; `disable-model-invocation` blocks only the Skill tool call; not a technical guarantee); it supports only Claude Code |

Subagents: `dev-explorer`, `dev-implementer`, `dev-reviewer` and `dev-security-reviewer`. The model and effort of each agent file are the family and the lowest effort of its `agent_default` role in the configuration file (see "Model configuration file" below). Neither reviewer has the Edit or Write tool. They keep Bash for tests and the fixed `check` and `show` commands outside R-REV-9 scans. Instructions alone limit Bash to read-only use. Bash can still write. Acceptance gives no technical guarantee of read-only access or isolation.

## Model configuration file

- The model and effort values have one source: `skills/dev-core/model-config.json` (Issue #96). It holds the families (`haiku`, `sonnet`, `opus`, `fable`), each with a tier and the model IDs that this pack observed, and the roles (for example `implement`, `review-deep`, `scan`), each with a family and an effort range.
- The routing tables of `dev-deliver` and `dev-review` name roles only, never values; a dispatch uses the family and the lowest effort of the role.
- In this repository, `scripts/check_pack.py` pins the tiers of the families, the values of the roles and the values of the agent files exactly, and checks that the rule files name no family and that the routing tables name only roles of the file.
- The floors (security, data, migration and public-contract work, and the reviews and scans) are in R-DEL-2, in tiers. A role value below a floor has no effect; the dispatch still uses the floor. Editing the tiers of your own copy changes what meets a floor; that is your own choice and responsibility. An agent never edits this file to get past a stop.
- When the read-back script runs by its path (in a project outside the pack repository), it first checks where its copy lies (Issue #96 PR-3). The cases that stop:
  - The project is not in a Git repository, and the pack loads from a Git clone: `STOP REPO_CHECK`.
  - The home folder is itself a Git repository (dotfiles), the installed copy is under it, and the working directory is not in a repository of its own: `STOP IN_REPO`, or `STOP REPO_CHECK` when `git` fails there.
  - `git` refuses the repository (dubious ownership), or does not look for a repository across a file system boundary: `STOP REPO_CHECK`.
  - The pack is a plain subfolder of the project repository: `STOP IN_REPO`; the stdin form then reads the configuration file at the root of the repository, and the outcome is usually `unknown`.
  - The remedy: use an installed copy that lies in no Git repository, or work in a Git project.

## PR review verification (Issue #163)

The PR gate supports only `github.com`.

Run the external pack's `merge_gate.py --help` for the PR workflow.
Use a clean worktree. Load the pack outside the repository and all of
its worktrees. It checks dispatches in the native Claude Code session. A missing
`CLAUDE_CODE_SESSION_ID` blocks verification. The main agent checks
completion notices, PR text, dispositions and merge authority.

Private state under `~/.local/state/claude-dev-skills/review-gate` keeps
the necessary digests, revision, results and finding IDs and levels by PR
and head. It does not store conversations, report text, report paths or
raw session IDs. A new session needs new verification. Findings remain.
R-EVD-2 and R-AUTH-7 apply. Other read-back paths have not changed.

Only the default projects folder is supported. CLI automatic session ID testing is `BLOCKED`. Without an ID, PR merge
verification stops at `start`. You can dispatch new reviews in a Desktop
session with a native ID. Do not supply an ID or reuse another session's
results. Without a native session the PR gate cannot pass. Ordinary implementation, review and commit do not use this entry point.

## Project linters and formatters (Issue #165)

The main agent verifies authority, what runs and whether it can write
files. If uncertain, it skips the check and explains why. Reviewers check
the candidate, settings and evidence before omitting duplicate manual
work. They mark applicable style rules without tool evidence as
`not tool-verified`. Required checks still apply.
[Brief and report examples](.dev/issue-165/plan.md#worked-examples)

## Earlier reports in Merge Reviews (Issue #159)

The main agent uses the external [report helper](skills/dev-review/references/earlier-reports.md)
before dispatch or resume and after hand-back. It requires Python 3.9.6 or
later, a POSIX host with directory descriptors and Git with `--no-lazy-fetch`.
On macOS, `TMPDIR` must be a nonempty absolute path that resolves outside
Git worktrees and Git directories. The directory must exist, belong to
the current user and have mode `0700`.
The reviewer uses native Read on the specified Markdown file or Git on the
verified blob from a named commit. An incomplete check means not read.
The main agent does not fetch platform comments for this step. It marks
each known comment as not read.

## Review project rules (Issue #156)

Routine, deep and separate security reviews use the [external rule tool](skills/dev-review/references/project-rules.md).
Security reviews apply only security criteria. R-REV-9 scans exclude the tool and project rules.
The reviewer verifies the full list, references and every page against the merge base.
Repository text cannot authorize commands or waive checks.

<a id="upgrade-v4-en"></a>

### Upgrade to reviewer setup version 4

**When upgrading to v0.5.0, update and verify the plugin first. Then accept reviewer setup version 4 yourself in each clone.** An old record gives `STOP VERSION`. A missing record gives `STOP NO_RECORD`. Required reviews and scans cannot count until the check passes. Worktrees of one clone share a record. Each new tool blob requires a new acceptance version and renewed acceptance.

A valid record applies only while the environment and applicable rules stay the same. If relevant tools, permissions, protected resources, alternative detection methods or applicable rules change, stop and accept again yourself. This applies even if the same clone and version still give `PASS`.

Before updating, check for system Python 3.9.6 or later and Git with all required options, including `--no-lazy-fetch`. Both must be eligible programs in `/usr/bin` or `/bin`.

1. Back up local edits and data. An update can overwrite edits. The effect of removal on plugin data is unverified. Without a pinned ref, an update can fetch a later `main`.
   - In Claude Code, run `claude plugin marketplace update dev-skills`, then `claude plugin update dev-skills@dev-skills`. The commands come from CLI help. The full upgrade sequence is untested.
   - In Cowork, select Check for Updates. Remove `dev-skills` and reinstall it from the same marketplace. In maintainer tests the update check alone left the installed plugin unchanged.
2. After updating, ask the main agent to verify all four external pack files in both layouts before installation, acceptance, reading the terms or running the tool. The rule tool is at `skills/dev-core/scripts/project_rules.py`. The main agent checks that each file is a regular file with no symlinks in its path, a trusted owner and no ancestors writable by untrusted users. A sticky system temporary directory can contain a private directory. Keep all four files outside all worktrees and the common Git directory.
3. From `/`, the main agent uses `env -i`, `PATH=/usr/bin:/bin`, `LC_ALL=C` and verifies that Git resolves to `/usr/bin/git` or `/bin/git`. For each file the main agent runs `git hash-object --no-filters -- <verified absolute path>`. On macOS also set the verified private `TMPDIR`. This does not execute the tool. Compare all four Git blob IDs with the Release or tag tree before reading the terms. These values apply only to v0.5.0. If any check is missing or incomplete, or the version, location or contents differ, stop, report and do not accept. The lightweight tag is unsigned. The pack and pins share one source. For a later main consult that approved version's upgrade instructions and Accepted text.
   - `skills/dev-core/scripts/install_project_rules.py` — `26eed477a69fb941da57037a6e4c4533e6a3fef2`
   - `skills/dev-core/scripts/project_rules.py` — `6625c44cda73e39aa48c426513240ed12b60abdf`
   - `skills/dev-core/references/reviewer-acceptance.md` — `81a1fc973878890f948e74ec22abed6706e2f539`
   - `skills/dev-core/scripts/reviewer_acceptance.py` — `77dd1d9f7b907014262864de7d3e49a47755161c`
4. **We recommend switching to the external cache after checking the four files in steps 2 and 3.** This stricter recommendation avoids a separate installation. If you keep loading the pack from the reviewed repository, the shipped rules support the `installed` layout. In that case follow the [separate installation instructions](skills/dev-review/references/project-rules.md#separate-installation-only) using `/usr/bin/python3 -I -S -B` and a trusted external pack. Apply the checks above to `<root>/<pin>/project_rules.py`. The main agent needs your explicit permission for the exact pin and installation root to install for you. The installer reads its own pack's pin. After it prints `VERIFIED` and the full pin, the main agent must still verify the result independently.
5. Restart Claude Code or Cowork. Ask the main agent to confirm that `${CLAUDE_SKILL_DIR}/../..` resolves to the intended pack root. You run `accept` yourself. The main agent runs `check` from the same loaded pack.
   - **Recommended external cache.** Use the external cache root for `<pack root>`. Never substitute a worktree for the cache.
   - **If you keep the repository load**, confirm that step 4 succeeded. Use the loaded repository pack root for `<pack root>`. The separate installation contains only the rule tool. Git status relies on the index, file times and Git settings. It can start a file system monitor or run a clean filter before file verification. The untracked cache, line ending conversion and `core.fileMode` can also affect results.
     - Immediately before you run `accept`, the main agent runs the following two commands at the loaded pack root with no `GIT_*` variables set. Both commands must exit with status 0. The full ID from `git --no-replace-objects rev-parse --verify 'HEAD^{commit}'` must match the commit the `v0.5.0` tag on GitHub points to (the same unsigned source as in step 3). Then `git --no-replace-objects --no-optional-locks status --porcelain=v1 --untracked-files=all --ignore-submodules=none` must produce no output. Stop on local changes, including any untracked files Git lists.
     - Git status omits ignored or excluded untracked files and can miss changes to files marked `assume-unchanged` or `skip-worktree`. The status check leaves these unverified (CB-6).
     - Next the main agent verifies that the following two files are regular files with no symlinks in their paths. The main agent uses the `git hash-object --no-filters` procedure in step 3 on the loaded copies of `<pack root>/skills/dev-core/scripts/reviewer_acceptance.py` and `<pack root>/skills/dev-core/references/reviewer-acceptance.md`. Compare each result with its full v0.5.0 Git blob ID in step 3.
     - If any commit, status, path or content check is incomplete or fails, stop, report it and do not run `accept`. If the checkout changes after verification, repeat all four checks. Keep your edits and files. You can switch to the external cache in step 4 or a separate clean v0.5.0 checkout and repeat the checks starting at step 2. Local edits in the original checkout do not carry over.
   - **For both layouts**, steps 2 and 3 check only four external files. A repository load adds checks of the loaded acceptance script and terms, the commit and the working tree status. These checks do not establish that `<pack root>` is the top of the worktree whose HEAD they read. The remaining files, including agent definitions, rules and other scripts, are trusted as loaded (CB-6).
     - Stop if the main agent cannot confirm the loaded pack root and its source, the path is unknown or the loaded copy is an unreviewed candidate. In a terminal outside Claude with no `GIT_*` variables, go to the top of a worktree of the intended clone. Confirm the location with `git rev-parse --show-toplevel`. Substitute the root above in `python3 -I "<pack root>/skills/dev-core/scripts/reviewer_acceptance.py" accept`. Never authorize an agent to accept for you, even if it can open a terminal.
6. Compare the full text with the [v0.5.0 acceptance terms](https://github.com/jeffery777/claude-dev-skills/blob/v0.5.0/skills/dev-core/references/reviewer-acceptance.md#accepted-text-version-4). Check the heading and first nonblank line below. Stop and report any mismatch. If you agree, state the decision in your own words and type `yes`. Expect `ACCEPTED`. The record stores only the version, decision and date. It cannot prove which text you saw.

```text
## Accepted text (version 4)

Project rule pin: sha1 6625c44cda73e39aa48c426513240ed12b60abdf skills/dev-core/scripts/project_rules.py
```

## Reviewer write channel (one-time acceptance per clone and version while the environment and rules stay unchanged)

engineering-workflow-core v0.5.0 asks that a required reviewer has no effective write channel, or that the user accepts the residual risk once for their own environment. The `dev-reviewer` and `dev-security-reviewer` agents of this pack keep Bash, so each user accepts once per clone and acceptance version while the environment and applicable rules stay unchanged. This is a compromise with the native features of Claude Code, not a skipped safeguard:

- Why the reviewers keep Bash: they run tests and the Git commands of the scans, and they search the repository. Outside R-REV-9 scans they also run the fixed `check` and `show` commands. On some hosts a subagent has no separate Grep or Glob tool (a subagent's own report, not checked against the host's tool list), so without Bash it keeps only Read.
- Why no read-only sandbox: the Claude Code sandbox is off by default; the user turns it on for a session with `/sandbox` or with `sandbox.enabled` in settings ([sandboxing](https://code.claude.com/docs/en/sandboxing.md)). A subagent's front matter has no sandbox key, and plugin subagents ignore `hooks`, `mcpServers` and `permissionMode` ([sub-agents](https://code.claude.com/docs/en/sub-agents.md)). So the pack cannot make only its reviewers read-only.
- Residual risk: the reviewers' Bash can write files, `.git` and to the network. Before and after each review the pack compares HEAD, status and a diff hash (CB-4), but much stays outside that check; the full list is in [`skills/dev-core/references/reviewer-acceptance.md`](skills/dev-core/references/reviewer-acceptance.md).
- How to accept: for setup version 5, verify the trusted revision as described under Install. For v0.5.0, follow the [version 4 upgrade steps](#upgrade-v4-en) to verify the source and run the script yourself. The script prints the full text that you accept, asks for your own words, and writes only after you type `yes`. When a required review stops for a missing record, the main agent gives you the full command, with the pack root, in the chat. We recommend the external cache. For a repository load, use the loaded pack root. Use step 5 for the path checks in either layout. Use the script and text of the verified revision. Accept again when the environment or applicable rules change, including material changes to permissions, protected resources, alternative detection methods, Git, Python or Command Line Tools, even with `PASS`. The record is in `~/.claude/dev-skills/reviewer-acceptance/`, one per clone, in no repository. Accept again after you move or re-clone the repository, restore your home folder or change machines (on file systems that reuse inode numbers, whether a re-clone at the same path needs a new acceptance is not verified), and when the pack raises the acceptance version. A disk copy or an image restore can bring the record to another machine, where the check still prints `PASS`; when you change machines, accept again on the new one.
- Without a record, every required review and scan stops (`STOP NO_RECORD`). Cloud, CI or rebuilt environments have no record of yours and stop too.
- Optional self-protection (at your own risk): turn on the sandbox in your own settings (`/sandbox` or `sandbox.enabled`). The official page says that Bash commands inside a subagent are sandboxed when sandboxing is enabled in the parent session ([sandboxing, section Scope](https://code.claude.com/docs/en/sandboxing.md)). It acts on the whole session, the main agent included; it does not make the reviewers read-only and does not replace the record.
- This design is assessed again when Claude Code offers read-only isolation for one subagent.

## Proportionate rigor

- `light`: a low-risk local change, with no graph file. Before a commit, push or PR, it still needs an independent review and the commit gate.
- `standard`: a normal feature. It needs a task graph and an independent reviewer.
- `strict`: security work (a change to a security rule included), data, migration, public contract, packaging or release. Every change to the rule text of a skill pack in a public repository is public-contract work. It needs an early deep and security review of the design before implementation, an early deep code review as soon as code exists, the exact-head gate and a human gate.
- Discover is the first stage of the work: it reads the project instructions, the README, the relevant code, the requirements and the Git state, and keeps facts apart from inferences and unknowns (`dev-plan` step 1). A tier written before Discover (for example in an Issue or a brief) is a proposal. Discover re-assesses it: it may go up, and only the user's decision lowers it (R-RIG-2).
- Every tier: before every commit and push, `dev-security-reviewer` scans the staged diff and the commit identity and message, or everything the push sends (D-015; R-REV-9 lists what the scans do not cover).

Every write task must trace to a requirement (`REQ-…`). An addition that no requirement covers becomes a `SCOPE-CREEP` finding.

## Native capability map (D-005)

| Need | Native capability used | What this pack adds |
| --- | --- | --- |
| Code review | `/code-review`, `/security-review` | Finding IDs, dispositions, requirement trace, `SCOPE-CREEP`, formal gate |
| Planning | Plan mode | REQ anchors, rigor tier, task graph |
| Isolation and parallel work | Worktrees, Agent subagents, Workflow | Disjoint ownership checks, brief and receipt contracts |
| Code simplification | `/simplify` | Nothing |
| Handoff | Native session handoff | Checkpoint format, drift checks |
| Code impact | GitNexus (`impact`, `detect-changes`) | Queries only; results are advisory |

## Verification

```bash
./scripts/validate.sh
```

The script runs these checks in order:

1. Core file and set digests.
2. Core anchor coverage.
3. Structure of skills, agents and REQ files, and the plugin's closed-world layout: the root and `.claude-plugin/` may hold only the listed names, so a local file at the root such as `.DS_Store` makes the check fail; `skills/` may hold only non-hidden skill directories with a `SKILL.md`, and `agents/` only non-hidden `*.md` files. The error names both causes: a new plugin component needs a change of `check_pack.py` with review; a local file such as `.DS_Store` must be removed.
4. Ruff 0.17.8 (E9 and F, target Python 3.9) and ShellCheck 0.12.0 (default rules).
5. Unit tests including positive and negative graph fixtures.
6. `claude plugin validate`.

Use a trusted Git checkout, Python 3 (standard library), these tools and the Claude CLI. Lint checks tracked working copies of `*.py` and `*.sh` including unstaged edits. It excludes `vendor/` and untracked files. Stage new files first. Source suppressions apply. No automatic fixes. If a linter is absent or incompatible, checks 5 and 6 still run. For missing tools, the last line lists incomplete checks with INCOMPLETE and the script exits 2 unless another check fails first.

To obtain the tools, run the [Bash example](#lint-tools) from the repository root on Linux x86_64 or macOS arm64. It prints and keeps a private temporary directory, checks GitHub release SHA-256 hashes before extraction and sets PATH for one run. Validation itself never installs tools.

### CI

`.github/workflows/ci.yml` runs two jobs on every pull request to `main` and every push to `main` (D-017):

- `validate`: installs the Claude CLI at an exact version (no login), verifies and extracts both linters, then runs `scripts/validate.sh`.
- `gitleaks`: downloads an exact gitleaks version, checks its SHA-256, and scans every commit reachable from the checked-out commit. The output redacts secrets.

Limits: gitleaks does not scan the patch of a merge commit, and it does not read the commit identity, the message or PR text. A PR can change the workflow, `.gitleaks.toml` or `.gitleaksignore` and so change what is scanned, so the review must examine such changes. CI runs after the push: a value that CI finds is already public and must be rotated.

The workflow has only the `contents: read` permission and uses no secrets; every action is pinned by full commit SHA. CI does not replace the independent security review before every commit and push (D-015).

To make the two checks required (the maintainer does this on GitHub):

1. Let CI finish at least once on `main` or on a PR, so that GitHub can list the check names.
2. Open the repository's Settings → Rules → Rulesets → New ruleset → New branch ruleset.
3. Set Ruleset name to `main` and Enforcement status to Active. Keep the bypass list empty, so the rules also apply to the maintainer.
4. Target branches → Add target → Include default branch.
5. Select Require status checks to pass, click Add checks, and add `validate` and `gitleaks` (source GitHub Actions).
6. Click Create. From then on `main` accepts only changes that passed both checks, so changes go in through PRs. A passed check proves only what it actually examined (see the limits above).
7. Read it back: the output of `gh api repos/<owner>/<repo>/rules/branches/main` must contain `required_status_checks` with both checks.
8. A project selects a provider profile with `platform_profile` in `.dev/config.json` (REQ-021). `dev-gate` reads this setting only from the PR's base commit and, at the merge gate, reads the required checks back from GitHub: only `success` passes, and the result is `VERIFIED`, `UNVERIFIED` or `BLOCKED`. Without the setting the result is `NOT_CONFIGURED`, but `UNVERIFIED` when the PR read fails or shows another base or head than the reviewed one. The format and the limits are in `skills/dev-gate/references/platform-profile.md`. This repository's setting lists `validate` and `gitleaks` (GitHub Actions, app 15368). GitHub runs the checks from the PR's own workflow, so `VERIFIED` always says "checks ran this PR's own definitions", and the gate lists the check-related files that the PR changed (FU-008, report only, no block).

## License

MIT. `vendor/engineering-workflow-core/` keeps its original LICENSE and upstream notices.

</details>
