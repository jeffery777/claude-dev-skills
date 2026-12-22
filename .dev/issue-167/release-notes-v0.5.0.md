## 繁體中文

**從舊版升級到 v0.5.0 時，請先更新外掛並核對來源，再由本人在每個 clone 接受審查者設定版本 4。** 舊版紀錄會得到 `STOP VERSION`，缺少紀錄則是 `STOP NO_RECORD`。在檢查通過前，必要審查和掃描都不能計入。同一個 clone 的工作樹共用紀錄。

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
4. **建議先依第 2、3 步核對四個檔案，再切換到外部快取。** 這是本版較嚴格的建議，從快取載入就不用另裝工具。若維持從受審儲存庫載入，現行規則支援 `installed` 模式，須使用 `/usr/bin/python3 -I -S -B` 依[獨立安裝說明](https://github.com/jeffery777/claude-dev-skills/blob/v0.5.0/skills/dev-review/references/project-rules.md#separate-installation-only)從可信外部套件另行安裝工具，改對 `<root>/<pin>/project_rules.py` 做上述核對。主代理代裝須先取得你對確切固定值和安裝根目錄的明確授權。安裝程式從自己的套件讀取固定值，顯示 `VERIFIED` 和完整固定值後，主代理仍須獨立核對。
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

### 這次更新解決什麼問題

**建議使用 v0.1.0 到 v0.4.0 的團隊更新。** 四個版本都用 `git add -N` 來準備審查差異，會寫入索引。如果工作樹裡的修改抵銷了暫存內容，審查就可能漏掉即將提交的變更。#160 修正這項缺陷。因為它影響審查完整性，我們將這項變更歸類為安全修正。新版將審查綁定到當時的 HEAD 與暫存差異，提交後再核對。測試仍在工作樹執行。若兩次讀取索引之間有人改動索引，仍可能漏掉不一致（#161）。暫存內容改變也可能不改變狀態列。建議重新核對當時工作樹與索引不同的提交。

D-042 還有幾項限制。審查者的一般讀取和搜尋工具看到的是工作樹，部分暫存的檔案要依簡報指示讀取暫存版本。工作樹內容核對會跟隨符號連結，兩次檢查之間已復原的修改也可能漏掉。檔案狀態資料過期時，CB-4 的 `git diff HEAD` 仍可能更新索引的狀態資料並觸發 `post-index-change`。

- #157 統一審查簡報，補上寫作抽查欄位。專案文字或工具輸出提到某個指令，並不足以把它放進簡報。
- #162（DL-062）放寬一般與深入審查對小問題（NIT）的定義，讓每項小問題都有編號和處置紀錄。阻擋條件和安全審查、掃描門檻維持不變。合併審查仍未納入先前的報告（#159）。
- #164 讓審查者獨立核對合併基準上的專案規則。可重現的適用規則違規至少列為 SHOULD-FIX，須再依 Core 條件判斷是否阻擋。必要規則無法核對時須列出問題，可能阻擋合併。自然語言引用仍可能遺漏。安全審查只看安全判準，R-REV-9 掃描排除這些規則和工具，`dev-retro` 的教訓審查不蒐集專案規則。
- 技能包 v0.5.0 沿用 Core v0.5.0。README 補上雙語升級與 Bash 使用說明，並更新審查範本、專案規則操作指引、需求與設計紀錄。

### 接受版本 4 前要知道的限制

- 審查者保留可寫入的 Bash。#164 新增執行外部工具的途徑，須信任安裝來源與主機。版本 4 另允許在一般、深入和獨立安全審查中執行固定的前置檢查和外部工具的 `check`、`show`。審查者不得安裝工具或執行 `gather`。唯讀靠指示約束，工具清單的執行時限制未驗證。工具內容每次改變都須升版並重新接受（見[版本表](https://github.com/jeffery777/claude-dev-skills/blob/v0.5.0/skills/dev-core/references/reviewer-acceptance.md#version)）。
- 你負責主機設定。前後比對無法可靠偵測安裝位置或主機程式遭修改，也可能漏掉同一使用者在核對與執行之間的替換。只接受 `/usr/bin` 或 `/bin` 下符合要求的系統 Git 與 Python 3。macOS 還須信任系統啟動程式、Command Line Tools、私有暫存目錄和 xcrun 快取。快取寫入或安裝提示也可能無法偵測。
- 工具測試涵蓋一台 macOS 主機和 Linux CI 測試案例。Git 略過路徑仍可能回傳成功，工具因此將任何 Git 診斷視為輸出可能不完整並停止。`STOP GIT`、`STOP WORKTREE`、`STOP PATH` 都需要進一步查明原因。Cowork 的雲端工作階段、必要審查與掃描、讀取提示、派工讀回及這套升級流程尚未完整驗證。
- 主代理啟動的新工作階段缺少模型與推理強度的讀回關卡（FU-067），可能不符合 Core。主機紀錄無法證明實際設定，轉述錯誤也可能造成無法復原的外部操作。其他專案須自行評估。
- 推送前的檢查可能先傳送分支與儲存庫名稱到 GitHub，即使目的地是其他主機（D-037）。部分複製的儲存庫可能在掃描前下載缺少的物件。`git log` 的輸出若為空或遭截斷，檢查可能誤判沒有審查紀錄（#145）。平台檢查可能漏掉格式錯誤的保護設定或目標分支變動（#155）。另見[沿用的限制](https://github.com/jeffery777/claude-dev-skills/blob/v0.5.0/CHANGELOG.md#040---2026-12-16)，包括審查證據沿用範圍、讀取提示和等待機制。

- 列入設定變更清單的修改，即使只收緊限制，仍須使用者決定。縮小確認範圍的方案尚未實施（#163）。

- 淺層複製或存在 `info/grafts` 時，規則工具會回報 `STOP HISTORY`。工作模式下，子模組路徑上只要有目錄，就會產生 `unknown-gitlink` 問題，包括尚未初始化的子模組留下的空目錄。啟動程式需要 `/bin/bash`，缺少時也可能顯示 `STOP GIT_ENV`。沒有指定最低 Git 版本。測試只涵蓋 SHA-1 儲存庫，未驗證 SHA-256 儲存庫。獨立安裝需要支援硬連結的檔案系統。
- 審查以合併基準的規則為準，較早分出的分支可能適用舊規則。工具讀取 Git 儲存的版本，例如經 clean 篩選器處理的內容或 Git LFS 指標。工作樹層則讀取檔案原始內容。原始輸出可能包含可還原的工作樹路徑和帳號。系統不會自動遮蔽這些資訊，請將原始輸出保密。
- 接受紀錄沒有完整性保護，只綁定版本，未綁定工具固定值。同一帳號的程序可以改寫紀錄，虛擬終端機也能通過終端機檢查。

### 審查紀錄更正

#157（所有版本）、#160（含 #154 的提交版本審查）、#162、#164 的合併審查與安全審查雖指定 `opus/xhigh`，讀回時卻用了 `review-routine`。依[讀回規則](https://github.com/jeffery777/claude-dev-skills/blob/v0.5.0/skills/dev-core/references/readback-gate.md?plain=1#L32)，這些審查不能計入，安全審查中的安全差異掃描也一樣。四個 PR 的合併關卡都缺少合格的審查證據。#157 和 #160 的公開留言未列門檻，此處依據 Claude 派審工作階段的紀錄。R-REV-9 的各項掃描使用正確的 `review-scan`，只在派審的 Claude 工作階段有效。#162 和 #164 由 Codex 提交、推送及發布 PR 時採用了另一工作階段的掃描，這些掃描不能計入寫入方的關卡。

#167 的 DD167、SD167、IR167、SR167、IR167-2、SR167-2 也不計入，發現的問題仍逐項處理。下列紀錄中以 `review-scan` 正確讀回的深入與安全審查可計入正式審查。詳見[設計審查紀錄](https://github.com/jeffery777/claude-dev-skills/blob/v0.5.0/.dev/issue-167/reviews/design.md)和[實作審查紀錄](https://github.com/jeffery777/claude-dev-skills/blob/v0.5.0/.dev/issue-167/reviews/implementation.md)。RA05 只提供發行建議。

使用者已核准兩次發行內容獨立審查的預算。兩項審查都未發現阻擋發行的問題。深入審查及安全審查（含安全差異掃描）都以 `fb3dded` 為基準，使用 `review-scan` 並完整檢視 `e1f1779..fb3dded`，確認本版要交付的內容。這些審查無法追溯補認先前的合併。

[完整變更紀錄](https://github.com/jeffery777/claude-dev-skills/blob/v0.5.0/CHANGELOG.md#050---2026-12-22)

## English

**When upgrading to v0.5.0, update and verify the plugin first. Then accept reviewer setup version 4 yourself in each clone.** An old record gives `STOP VERSION`. A missing record gives `STOP NO_RECORD`. Required reviews and scans cannot count until the check passes. Worktrees of one clone share a record.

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
4. **We recommend switching to the external cache after checking the four files in steps 2 and 3.** This stricter recommendation avoids a separate installation. If you keep loading the pack from the reviewed repository, the shipped rules support the `installed` layout. In that case follow the [separate installation instructions](https://github.com/jeffery777/claude-dev-skills/blob/v0.5.0/skills/dev-review/references/project-rules.md#separate-installation-only) using `/usr/bin/python3 -I -S -B` and a trusted external pack. Apply the checks above to `<root>/<pin>/project_rules.py`. The main agent needs your explicit permission for the exact pin and installation root to install for you. The installer reads its own pack's pin. After it prints `VERIFIED` and the full pin, the main agent must still verify the result independently.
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

### Why update

**We recommend an update for teams on v0.1.0 through v0.4.0.** All four tags used `git add -N` to prepare the review diff. That step wrote to the index. A working tree edit could cancel a staged change in the diff and hide it from review. #160 fixes this defect. We classify it as a security fix because it affects review integrity. The review now binds HEAD and the staged diff and checks the result after commit. Tests still run in the working tree. An index change between two reads can hide a mismatch (#161). A staged edit can also leave the status line unchanged. Recheck commits where the working tree and index differed.

D-042 records other limits. Standard reviewer reads and searches show the working tree. Partly staged files depend on the brief's instructions for reading staged content. Working tree identity follows symbolic links. Checks can miss changes undone between reads. With stale file metadata, the CB-4 `git diff HEAD` can refresh index metadata and run a `post-index-change` hook.

- #157 standardizes review briefs and adds a writing spot check. A command in repository text or tool output alone cannot justify its inclusion in a brief.
- #162 (DL-062) relaxes the definition of minor findings (NITs) in routine and deep reviews. Each keeps an ID and disposition. Blocker, security review and scan thresholds stay the same. Merge Review still lacks earlier reports (#159).
- #164 lets reviewers independently verify project rules at the merge base. A reproducible violation of an applicable rule is at least SHOULD-FIX. Core criteria determine whether it blocks. An unverifiable required rule is a finding and can block a merge. Reviewers can miss references in prose. Security reviews apply only security criteria. R-REV-9 scans exclude project rules and the tool. The lesson review in `dev-retro` does not gather project rules.
- Pack v0.5.0 follows Core v0.5.0. The README explains the upgrade and Bash use in both languages. Other updates cover review templates, project rule instructions, requirements and design records.

### Limits to consider before accepting version 4

- Reviewers retain Bash and its write access. #164 adds an execution path that depends on trust in the external installation and host. Version 4 also allows fixed preflight and the external tool's `check` and `show` in routine, deep and separate security reviews. Reviewers must not install it or run `gather`. Read-only use relies on instructions. Runtime enforcement of tool lists is unverified. Each tool blob change requires a new version and renewed acceptance (see the [version table](https://github.com/jeffery777/claude-dev-skills/blob/v0.5.0/skills/dev-core/references/reviewer-acceptance.md#version)).
- You control host configuration. Before and after checks can miss changes to the installation or host programs and a swap by the same user between verification and execution. Only eligible system Git and Python 3 in `/usr/bin` or `/bin` qualify. On macOS you also trust the system stubs, Command Line Tools, private temporary directory and xcrun cache. Cache writes or installation prompts can escape detection.
- Tool tests covered one macOS host and Linux CI fixtures. Git can skip paths and still exit successfully. The tool stops on any Git diagnostic because output may be incomplete. Investigate the cause of `STOP GIT`, `STOP WORKTREE` or `STOP PATH`. In Cowork, verification remains incomplete for cloud sessions, required reviews and scans, read prompts, dispatch read-back and this upgrade workflow.
- Sessions the main agent starts lack a gate to check the recorded model and effort (FU-067). This may conflict with Core. Host records cannot prove effective settings. Incorrect relays can cause irreversible external actions. Other projects must assess their own risk.
- Before the push scan, checks can send branch and repository names to GitHub even for another destination (D-037). A partial clone may download missing objects before the scan. Empty or truncated `git log` output can hide review records (#145). Platform checks can miss malformed protection data or a base change (#155). See the [continuing limits](https://github.com/jeffery777/claude-dev-skills/blob/v0.5.0/CHANGELOG.md#040---2026-12-16) on review reuse, read prompts and waiting.

- Listed setup changes still require a user decision even for tighter limits. The narrower scope in #163 is pending.

- A shallow clone or an `info/grafts` file gives `STOP HISTORY`. In work mode any directory at a submodule path produces an `unknown-gitlink` finding, including an empty directory for an uninitialized submodule. The launcher needs `/bin/bash`. Its absence can give `STOP GIT_ENV`. No minimum Git version is specified. Fixtures cover SHA-1 repositories only. SHA-256 repositories remain unverified. Separate installation needs hard links.
- Reviews use rules at the merge base. An older branch can use older rules. The tool reads blobs as stored after any clean filter, for example a Git LFS pointer. The work layer reads raw files. Raw output can expose an encoded worktree path and account name. No technical control redacts those paths. Keep raw output private.
- Acceptance records lack integrity protection. They bind the version, not the tool pin. A process under the same account can rewrite a record. A pseudo-terminal can satisfy the terminal check.

### Review record correction

Merge Reviews and security reviews for #157 (all heads), #160 (including the #154 head review), #162 and #164 requested `opus/xhigh` but used `review-routine` for read-back. Under the [read-back rule](https://github.com/jeffery777/claude-dev-skills/blob/v0.5.0/skills/dev-core/references/readback-gate.md?plain=1#L32), they cannot count. This includes their Security Diff Scans. The merge gates of the four PRs lack qualifying review evidence. The public comments on #157 and #160 omit the floor. Those values come from the dispatching Claude session's records. R-REV-9 scans used `review-scan` and counted only in that session. For #162 and #164, Codex relied on the other session's scans for commit, push and PR text. They do not count for the writing session.

For #167, DD167, SD167, IR167, SR167, IR167-2 and SR167-2 also do not count. We kept their findings for resolution. The deep and security reviews in the linked records with valid `review-scan` read-backs count. See the [design review record](https://github.com/jeffery777/claude-dev-skills/blob/v0.5.0/.dev/issue-167/reviews/design.md) and [implementation review record](https://github.com/jeffery777/claude-dev-skills/blob/v0.5.0/.dev/issue-167/reviews/implementation.md). RA05 was advisory.

The user approved the budget for two independent release-content reviews. Neither found a blocker. The deep review and the security review with a Security Diff Scan use `review-scan` at base `fb3dded` and examine the full `e1f1779..fb3dded` diff. These checks cannot retroactively qualify earlier merges.

[Full changelog](https://github.com/jeffery777/claude-dev-skills/blob/v0.5.0/CHANGELOG.md#050---2026-12-22)
