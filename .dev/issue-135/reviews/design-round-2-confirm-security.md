> Note (main agent, 2026-12-11): written by the main agent from the hand-back report in its own context (no transcript read). The report text is kept; the section "新文字逐項核對", the requirement trace and the command list are shortened, and the shortening is marked [shortened].

# Review design-round-2-confirm（security）：issue-134 與 issue-135 計畫第 2 版的窄範圍獨立確認

- Target：working tree，HEAD = base `7e94bdbc251830db3481fe539c655a8f73a53ced`，目標檔都是 untracked。
- Diff identity（SHA-256 前 16 碼，審查前後相同）：`.dev/issue-134/plan.md` `768383f0c55ebb71`；`.dev/issue-135/plan.md` `137370b44aa042b3`；`.dev/issue-134/graph.json` `bffd5e30f85fb0ad`；`.dev/issue-135/graph.json` `af603eb8a0f3699d`（新增節點 V）。
- Mode：security，R-REV-4 窄範圍獨立確認。Role `review-security`。
- Reviewer：`dev-security-reviewer`（requested opus/xhigh；recorded：見下方 Read-back；effective：unknown）。
- Read-back（R-DEL-2，主 agent 填寫）：在 task notification 之後執行，`PASS model=opus tier=3 effort=xhigh expected=opus/xhigh expected_tier=3 floor=review-scan`，exit 0。這份確認算數。
- Scope：上列 4 個目標檔；第 1 輪的 DR-S-01..12，以及和安全有關的 DR-D-01、02、03（順帶 DR-D-05）；新文字只看 brief 列出的項目。Requirements：REQ-007、REQ-009、REQ-011、REQ-012、REQ-017；卡片 I134-C1..C5、I135-C1..C5。
- Completeness checks：none（brief 沒有給）。
- Writing：written per ASD-STE100 principles; full conformance not verified。

**結論：** 第 1 輪所有 DR-S 和 DR-D-01..03 都已解決或由卡片決定，只有 DR-D-02 少了一個修正項目。新 finding 4 個：1 個 MUST-FIX（#135 計畫把 transcript 內容寫進會 commit 的紀錄），3 個 SHOULD-FIX（都在 #134 的 D1/D2）。沒有找到 DL-010、DL-042、DL-052 被暗中放寬的地方。

## 第 1 輪 finding 的確認

| ID | 第 1 輪嚴重度 | 第 2 版狀態 | 證據（file:line，第 2 版） | 說明 |
| --- | --- | --- | --- | --- |
| DR-S-01 | MUST-FIX | 已解決 | `.dev/issue-134/plan.md:82-86`、`:90-95`、`:100-104` | 「base」用語見殘餘風險 R-3 |
| DR-S-02 | MUST-FIX | 已解決 | `:118-123` | 數字和 I134-C2 (a) 一致 |
| DR-S-03 | MUST-FIX | 已解決，有一個缺口 | `:97-98`、`:105-107`、`:110-114`、`:233-234` | 缺口見 NC-S-02 |
| DR-S-04 | SHOULD-FIX | 已解決 | `:156-159` | ranges 的傳法見 R-5 |
| DR-S-05 | SHOULD-FIX | 已解決；chaining 由卡片決定 | `:83-85`、`:145-146`、`:177-179`、`:182-186` | chaining 缺口見 NC-S-04 |
| DR-S-06 | SHOULD-FIX | 已解決 | `:169-170` | — |
| DR-S-07 | SHOULD-FIX | 由 I134-C1 (a) 決定並已修正 | `:108-109`、`:165-168` | objective 未綁定，見 NC-S-03 |
| DR-S-08 | SHOULD-FIX | 已解決；(d) 由 I134-C5 (a') 決定 | `:128-141`、`:35-36`、`:209-210` | 已驗證 `python3 -I -` 從 stdin 執行時 `__file__` 是 `<stdin>`（Python 3.13.2）；複本選擇見 R-2 |
| DR-S-09 | NIT | 已解決 | 134 `:18-20`；135 `:17-21` | — |
| DR-S-10 | MUST-FIX | 由 I135-C4 (b) 決定 | 135 `:234-247`；`graph.json` 節點 V 與 G | — |
| DR-S-11 | NIT | 已解決 | 135 `:194-197`、`:255-256` | — |
| DR-S-12 | SCOPE-CREEP | 已解決 | 135 `:113-116`、`:123-125`、`:147-148` | — |
| DR-D-01 | MUST-FIX | 已解決 | 同 DR-S-01、DR-S-05；`:152`、`:177-179` | — |
| DR-D-02 | MUST-FIX | 部分解決 | `:97-98`、`:105-114`、`:125-129`、`:233-234` | 「每個列出的路徑至少有一段 hunk」沒有寫進去，見 NC-S-02 |
| DR-D-03 | SHOULD-FIX | 已解決 | `:118-123` | 缺兩個測試（插入在第 0 行、檔尾沒有換行），併入 NC-S-02 |
| DR-D-05（DL-010） | NIT | 已解決 | 134 `:28-35`、`:188-191`、`:199-201` | — |

## 新 finding

| ID | Relation | Severity | Location | Finding | Class | Disposition |
| --- | --- | --- | --- | --- | --- | --- |
| NC-S-01 | in-scope | MUST-FIX | `.dev/issue-135/plan.md:74-79`（也見 `:239-240`） | 會 commit 的紀錄抄進了 transcript 內容 | necessary fix | open |
| NC-S-02 | in-scope | SHOULD-FIX | `.dev/issue-134/plan.md:110-114`、`:233-234` | hunk 的路徑集合沒有綁定到 check 4；DR-D-02 的一個修正項目被漏掉 | necessary fix | open |
| NC-S-03 | in-scope | SHOULD-FIX | `.dev/issue-134/plan.md:93`、`:108-109`、`:156-159` | `--objective` 沒有綁定到「這個 PR」 | necessary fix | open |
| NC-S-04 | in-scope | SHOULD-FIX | `.dev/issue-134/plan.md:171-174`、`:182-186` | chaining 只帶 `F` 的未結 finding | necessary fix | open |

### NC-S-01（MUST-FIX）：transcript 內容進入會 commit 的紀錄

- 證據：Facts 段落從本 session 的 transcript 抄了一個紀錄的時間（含毫秒的 UTC 時間）和一組 JSON 欄位名稱與值，並寫明來源是讀 transcript。R-DEL-2（`skills/dev-core/SKILL.md:184`）："From a transcript, read only the model and effort fields that the runtime writes, never the message text, and copy only these two values"。R-AUTH-7（`:100`）與 Core `authorization-and-stops.md:52` 不收真實的 log、transcript、session 或 runtime state。計畫自己對紀錄行也規定「No ID or time of day」。T1 要記錄「and when」，可能再抄進一個時間點。
- 影響：公開紀錄帶有 transcript 片段；計畫的調查方式會成為先例，而 `readback-gate.md:18` 只承認 harness line，`:184` 也禁止這樣讀。值本身敏感度低，但這類資料明文禁止，刪除即可修正。
- 修正（優先刪除）：刪掉時間和欄位值，只用文字保留觀察，標為其他讀者無法驗證；T1 記錄「wait line 之後經過多久」；M1 加一句：只靠讀 transcript 檔才找到的 notification 不算 finish；M2 加上 "only with the host's session tool, never by reading a transcript file"。

### NC-S-02（SHOULD-FIX）：hunk 和 check 4 的綁定

- 證據：check 6 逐檔比對 parse 出的行數和 `--numstat`，兩份輸出都來自 porcelain 指令，比對也可能只走過 parse 出來的檔案；check 4 列出、parser 卻漏掉的檔案就不經過 check 7-8。DR-D-02 要求 "Each listed path must have at least one hunk"，第 2 版沒有寫。另外：`GIT_DIFF_OPTS` 會蓋過 `-U0`（本機 `git help -m git`："takes precedence over any -U or --unified option value"）；`diff.interHunkContext` 會合併相近 hunk；check 6 沒有 `--inter-hunk-context=0`，也沒有 `--no-renames`。例：range [10,14]，第 16 行被刪、帶 3 行 context，header 是 `-13,4`；parser 若從 header 取 `a`、只數 `-` 行，得 [13,13]，PASS。
- 影響：parser bug 屬威脅模型（R-REV-4），可能讓超過 I134-C2 上限或在 ranges 外的變更 PASS；審查者在 D2 step 1 重跑同一支 script，兩層防線有同一缺陷。
- 修正：(1) check 4 的路徑集合、check 6 中至少有一段 hunk 的路徑集合、numstat 的路徑集合三者相同；(2) hunk 內容只能有 `-`、`+`、`\` 行，每段 `b`、`d` 等於實際行數，出現 context 行就 FAIL；(3) check 6 加 `--inter-hunk-context=0 --no-renames`；(4) 測試 `GIT_DIFF_OPTS=-u3`、`diff.interHunkContext`、內容以 `-- ` 開頭的刪除行、插入在第 0 行、檔尾沒有換行。

### NC-S-03（SHOULD-FIX）：objective 沒有綁定到這個 PR

- 證據：`<id>` 來自主 agent 的紀錄；D1 不檢查它是否是單一路徑段，也不檢查 `.dev/<id>/` 屬於這個 PR；D2 step 1 只核對 commit ID。這個 worktree 同時有 `.dev/issue-134/` 和 `.dev/issue-135/`，填錯 objective 是可能的 agent 錯誤。
- 影響：別的 objective 的 plan 改 5 行可以拿到 `fix-delta`，違反卡片的「of this PR」；變更行仍會深審，影響限於允許清單本身的保證。
- 修正：`<id>` 符合 `[A-Za-z0-9][A-Za-z0-9._-]*`；`git --no-replace-objects diff-tree -r --name-only M0 F -- .dev/<id>/` 至少列出一個路徑；審查者在 step 1 核對 objective 和 PR 相符。可另外：`reviews` 與 `cards-*.md` 不分大小寫比對；路徑限 `[A-Za-z0-9._/-]`。

### NC-S-04（SHOULD-FIX）：chaining 時中間輪的未結 finding

- 證據：step 6 只帶「the open findings of the report of F」，沿用範圍綁在 `F` 的 tree。若 `H1` 的 `fix-delta` 審查（算數）在未變更部分 X 發現問題（閱讀時發現，不是 step 4 搜到），`H2` 的審查會沿用 `F` 對 X 的證據，也不帶這個 finding。
- 影響：沿用已被後來審查推翻的證據（R-EVD-1、R-CAP-3 新鮮度）；gate 收集報告時再出錯，finding 就遺失。dev-gate step 4 若收齊報告仍會擋下。
- 修正：step 6 帶上自 `F` 以來每一次算數審查的未結 finding；被點名的部分不沿用證據，改為深審。

## 新文字逐項核對 [shortened]

#134 D1 各項（只用自己的紀錄、B==B0、merge-base、無 merge commit、diff-tree raw mode、允許清單排除、固定選項、插入規則、上限、輸出規則、`M0` 複本執行、`BY_PATH`、空輸出 = FAIL、對 `F` 的累計、ranges 檔在 worktree 外）通過，缺口為 NC-S-02、NC-S-03、NC-S-04 與 R-2、R-4。D2 step 1 通過。#135 M1（一次性 check-in、固定 prompt、不算 finish 或授權、wait line 不含 agent ID、不進入紀錄或 headless 輸出）、M2（只讀 state 和最後一行，只抄 `<dispatch>`）、「finish seen after」行、branch push 形式都通過。DL-010、DL-042、DL-052 沒有放寬；DL-013 是收緊（見 R-1）。私人資料：R-REV-9 的 `awk` 對 4 個檔都沒有印出行號（exit 0），人工閱讀只發現 NC-S-01。

## Security scan

Applicable：yes（`fix_delta.py` 從 blob 執行；diff 與 ranges 檔解析；Merge Review gate、read-back gate、排程 prompt、session 間訊息；transcript 內容、session link、ranges 檔路徑；`.dev` 紀錄）。Status：FINDINGS（設計階段）。#134：失敗時改走 `full`，fail closed，例外是 NC-S-02 與 R-2。#135：排程 prompt 與其他 session 訊息都只是資料（R-AUTH-1），唯一資料問題是 NC-S-01。

## Lesson candidates

1. 同一類 finding 兩輪都出現（D1 的 diff 解析：DR-S-03／DR-D-02，本輪 NC-S-02）。Level L2。Observation（fact）：第 1 輪要求的一個修正項目沒有出現在第 2 版。Lesson（inference）：照修正清單改版時，把每一項對應到改版後的行號。Events：1。Covered by：R-REV-4 窄範圍確認。Judgment：keep as is。

## Residual risk and limits

- R-1：D3 沒有點名 `skills/dev-gate/SKILL.md:56-57`（"other partial reuse follows R-CAP-3 above"）和 `:61-64`；規則文字測試也只查 R-EXH-3；搜尋 `partial reuse` 也會找到 `deltas.md:36`、`REQ-012:77`。建議在 D3 點名並加測試。
- R-2：`M0` 字面值是同一份紀錄裡兩個值互比；`M0` 若錯成本變更的 commit，就會執行那個 commit 的 script。建議執行前自算 `git merge-base B H1` 並在文字上確認等於 `M0`（同 `readback-gate.md:28`）。
- R-3：`readback-gate.md:24` 把 merge-base 叫做 bound base；公開文字應寫明 `B` 是 dev-gate step 1 綁定的目標分支 commit。
- R-4：stderr 的 traceback 可能帶出 ranges 檔路徑或文字；紀錄只保留 stdout 一行，script 自己捕捉例外。
- R-5：唯讀審查者不能寫檔，計畫沒說它怎麼傳 `--ranges`（例如 process substitution）；fail closed。
- R-6：plugin 從 cache 載入時，連本 pack 的 repository 也只能走 `full`；卡片文字應說明。
- R-7：未驗證 `CronCreate` 有沒有會寫入專案檔案的形式；規則只寫 session-only 形式。
- R-8：M1 的 re-arm 沒有上限；同時有兩個背景派工時 check-in 只寫一個 `<dispatch>`。
- R-9：M2 讀 session 工具的用途比 `SKILL.md:176` 寫的更廣；實作時寫明是另外允許的用途。
- R-10：「orchestrator message／user message」標籤可能分錯，沒有授權效果。
- R-11：`--no-replace-objects` 不關掉 grafts；shallow clone 會讓檢查失敗（fail closed）。
- 限制：brief 沒有列出另外的 Core 審查準則檔；目標檔當資料閱讀（CB-6）；審查前後 HEAD 與 status 相同，第一次 `git status` 沒加 `--no-optional-locks`，可能更新了 index stat 資料，沒有檔案內容改變。

## Commands run [shortened]

`git rev-parse HEAD`、`git status --porcelain=v1 --untracked-files=all`、`shasum -a 256`（前後各一次）、`wc -l`、`cat -n` 兩個 graph、R-REV-9 的 `awk` 掃描（4 檔，無輸出，exit 0）、`grep` `deltas.md` 的 DL-010/013/042/046/052、`sed -n '80,144p' skills/dev-review/SKILL.md`、Core `authorization-and-stops.md` 與 `workflow.md:86-96`、`printf 'print(__file__)\n' | python3 -I -`、`git help -m git`／`git-config`、`grep -rn -i 'partial reuse' skills/ docs/requirements/`、`grep` 目標檔的欄位名與時間格式；Read 工具讀取所列檔案。
