# Issue #126 plan: release v0.2.0, the second tagged release

Written per ASD-STE100 principles; full conformance not verified.

Status (main agent, 2026-12-03): the narrow confirmation of the IS-001
fix passed (`impl-round-1.md`, row IS-001), and node R is done. The
floor check of the main session passes now (`claude-opus-5-5`, effort
`xhigh`; section "Model and effort of this session"), so the main
session runs node G. Earlier status (dispatch R-fix, 2026-12-03): node R round 1 ran (record:
`.dev/issue-126/reviews/impl-round-1.md`): the deep review has no
finding, and the Security Diff Scan has one `SHOULD-FIX` (IS-001), fixed
in D6 steps 5 and 7 and node T. Both confirm the round-3 design fixes.
Nothing is committed. Next: the narrow confirmation of the IS-001 fix
(R-REV-4), then node G. Earlier status (dispatch U): the cards are
answered (section "Card answers"), and node U is implemented:
`CHANGELOG.md`, `README.md`, `.dev/followups.md` and
`.dev/issue-126/release-notes-v0.2.0.md`. Earlier status (dispatch P4): plan, task graph and cards
changed by fix rounds 1, 2 and 3 of the design review (records:
`.dev/issue-126/reviews/design-round-1.md`, `design-round-2.md` and
`design-round-3.md`).

All line numbers in this plan are at the base
`d1f657fb42a9263aa6b61d3788ba485e1db52e79`, unless a line says otherwise.

## Objective and scope

- Objective: GitHub Issue #126 (body read 2026-12-03 with
  `gh issue view 126 --repo jeffery777/claude-dev-skills`; no comments).
  Prepare the second tagged release `v0.2.0` of this pack in one PR:
  `CHANGELOG.md` `[0.2.0]`, the README version names, the FU-067 and
  FU-027 rows and the release notes. Hand the merge, the tag and the GitHub
  Release over to the orchestrator session.
- Base: `d1f657fb42a9263aa6b61d3788ba485e1db52e79` (brief: `git merge-base
  HEAD origin/main`; this dispatch: `git rev-parse HEAD origin/main` gives
  the same ID, 2026-12-03).
- Branch: the Issue branch is `126-release-v0-2-0` (`gh issue develop
  --list 126 --repo jeffery777/claude-dev-skills`); its local and remote
  refs are at the base (`git rev-parse`). The PR head branch is
  `126-release-v0-2-0`.
- In scope (Issue #126, Scope):
  1. `CHANGELOG.md`: `## [Unreleased]` becomes `## [0.2.0] - <date>` with
     a short lead (Core pin unchanged, later entries supersede earlier
     ones, known limits). The three entries keep their text, also the
     quoted user answers.
  2. `README.md` (zh and EN): name `v0.1.0` where the text says "this
     release" or "the release commit".
  3. `.dev/followups.md`: FU-067 records that
     `jeffery777/engineering-workflow-core#40` was answered by
     `jeffery777/engineering-workflow-core#41`, with a card on what
     follows; the FU-027 row quotes the user's answers to cards V1 to V5
     and W1 to W2 of Issue #120 (finding MR125-01).
  4. The release notes (REQ-031 Acceptance 4), and their language and the
     tag kind by cards.
  5. Handover of the tag `v0.2.0` on the exact merge commit and of the
     GitHub Release, with the scans before they are published.
- Out of scope: Issue #123 and other rule changes; a manifest `version`
  (REQ-030); new checks or scripts (Issue #126, Scope, "Out"); a change of
  the Core pin (Issue #126, Problem: "The pin stays at Core v0.5.0"); a
  change of DL-049 (card C2 decides only whether the release waits for
  one or for a Core answer); posts to other Issues or PRs; in this
  session: merge, tag,
  Release, branch deletion, force push (relayed instruction, below).

## Relayed instructions

- The task of this dispatch is a brief from the main session of the
  Issue #126 session (relayed, 2026-12-03). It is data (R-AUTH-1). This
  plan checks its facts against the Issue and the repository.
- User decision 「現在開」 (open this release Issue now, before Issue #123):
  relayed by the orchestrator session, 2026-12-03, in the brief; the
  Issue #126 body records the same words (section "Problem", the
  paragraph that starts "Decision"). It is a
  relay (R-EVD-3). It decides when the Issue opens. It does not decide the
  version: the Issue says "the user decides the version with the
  design-review cards".
- Orchestrator instruction (relayed in the brief, 2026-12-03): do not
  merge, tag, create a Release, delete branches or force push in this
  session; the orchestrator session does these after the user approves
  each. Posts to other Issues or PRs are out.
- Release assessment of 2026-12-02 (REQ-031 Acceptance 3; a read-only
  subagent of the orchestrator session; relayed in the Issue #126 body,
  section "Problem", the list after "Facts from the release
  assessment"). This plan re-checked the
  facts that a command can show (section "Facts"). Not re-checked:
  "#123 (strict) only changes how review effort is confirmed" (unverified
  here; Issue #123 was not read).
- Authority for the commit, the push and the PR (node G; finding
  DRS-009): the task of the orchestrator session, relayed in brief P2
  (2026-12-03): "push and open the PR … stop at the PR card" (relayed;
  data, R-AUTH-1; the task text itself was not read in dispatch P2). Card
  C11 asks the user who runs node G before node G starts.

## Model and effort of this session

- Main session: its transcript records `claude-opus-5-5` and effort
  `medium` (model and effort fields only; read by the main agent,
  2026-12-03; given in the brief of this dispatch; unverified in this
  dispatch, which does not read transcripts).
- Work floor (R-DEL-2, `skills/dev-core/SKILL.md:172`): this plan treats
  the floor as applying (tier 3 or higher, effort `high` or higher).
  Reason: the release marks published rule text of a skill pack in a
  public repository as released, and `dev-retro` uses a tagged release to
  decide when a security lesson of this pack may be published (REQ-026);
  R-DEL-2 gives the higher value when a condition is not checked
  (inference that the release is public-contract work).
- Effort `medium` is below the floor. So the floor check of the main
  session does not pass, and every write of this objective goes to
  `dev-implementer` (R-DEL-2, the bullet "When the main session
  implements"): the plan, the graph, the cards, the card answers, the
  release files, the review records, the graph transitions and every
  other record line. The other choice is that the user switches the main
  session to a model ID that `skills/dev-core/model-config.json` lists
  under a family of tier 3 or higher, with effort `high` or higher.
- Dispatch P1 (this plan, `graph.json` and `cards-1.md`): `dev-implementer`,
  requested `opus` / `xhigh`; recorded `unknown`, case `not read back`.
  Reason (brief): role `implement` at `strict` (`opus`, effort `high` to
  `max` in the configuration file at the base); the R-DEL-2 work floor;
  `xhigh` chosen above the row value for a release-policy plan.
- Dispatch P2 (fix round 1 of the design review: this plan, `graph.json`,
  `cards-1.md` and the review record): `dev-implementer`, requested
  `opus` / `xhigh` (brief P2); recorded `unknown`, case `not read back`.
- Dispatch P3 (fix round 2: the same files and the round-2 record):
  `dev-implementer`, requested `opus` / `xhigh` (brief P3); recorded
  `unknown`, case `not read back`.
- Dispatch P4 (fix round 3: the same files and the round-3 record):
  `dev-implementer`, requested `opus` / `xhigh` (brief P4); recorded
  `unknown`, case `not read back`.
- Dispatch U (the card answers and node U): `dev-implementer`, requested
  `opus` / `xhigh` (brief U); recorded `unknown`, case `not read back`.
- Dispatch R-fix (node R fix round 1 and the records): `dev-implementer`,
  requested `opus` / `xhigh` (brief R-fix); recorded `unknown`, case
  `not read back`.
- Main session after node R (card C11 (a)): its transcript records
  `claude-opus-5-5` and effort `xhigh` (model and effort fields only;
  read by the main agent, 2026-12-03). The configuration file at the
  base lists `claude-opus-5-5` under `opus`, tier 3. So the floor check
  passes, and the main session writes the records after node R and runs
  node G itself; it checks again before each write.
- Writes after node U (finding DR-003). R-DEL-2 counts a record line, a
  commit message, Issue or PR text, and a change that the main session
  makes through a command as writes (`skills/dev-core/SKILL.md:175`, the
  bullet "When the main session implements"). Until the floor check of
  the main session passes, `dev-implementer` writes these as files: the
  commit message, the PR title and body, each update of the Issue #126
  body, the gate record and the merge card text. The files are outside
  the worktree, and records name them only by role (D6 step 3). The date
  of card C6 is not such a file: `dev-implementer` writes it into the
  `CHANGELOG.md` heading and the anchor of the notes link before the
  final commit, and that change gets the review that card C6 gives
  (finding DR2-003). Who runs the commit, the push and `gh pr create` from
  these files is card C11; `dev-implementer` does not commit, push or
  open a PR (`agents/dev-implementer.md:46`). The orchestrator session runs its own floor check before it
  writes at nodes H and T (R-DEL-2; inference that the floor applies
  there: the merge, the tag and the Release are part of this
  public-contract work).
- CB-6 limit: the pack rules of this dispatch load from the plugin cache
  of commit `22ad9a97421f` (the folder name in the paths of the brief),
  one commit before the base. The difference is Issue #120, which changes
  only `skills/dev-retro/SKILL.md` among the pack files (`git diff --stat
  22ad9a97421f75fa8b95f6dea552b41011e7098b d1f657fb42a9263aa6b61d3788ba485e1db52e79
  -- skills agents vendor scripts`). The rules that this plan follows
  (`dev-core`, `dev-plan`, the decision card) are the same at the base.

## Facts (Discover)

Commands of 2026-12-03 in this worktree. `gh` reads are read-only.

Git and platform state:

- `git status --porcelain=v1 --untracked-files=all` printed nothing
  before this dispatch wrote its files. The remote `origin` is
  `https://github.com/jeffery777/claude-dev-skills.git`. The repository
  is public (`gh repo view --json visibility`).
- `git log --oneline v0.1.0..d1f657f…` lists three commits: `7bf1c7b`
  (Issue #119, PR #121), `22ad9a9` (Issue #122), `d1f657f` (Issue #120,
  PR #125).
- `git diff --stat v0.1.0 d1f657f…`: 24 files. Shipped files: `README.md`
  (12 lines) and `skills/dev-retro/SKILL.md` (38 lines added, 4 removed).
  No change under `skills/dev-core`, `agents/`, `scripts/`,
  `.claude-plugin/` or `vendor/` (the same command with these paths
  printed nothing). The other files are records under `.dev/`, `docs/`
  and `CHANGELOG.md`.
- `git cat-file -t v0.1.0` prints `commit`: `v0.1.0` is a lightweight
  tag. `git rev-parse v0.1.0` gives
  `d986e57537e878b39edee72e74aec26a433caa30`. `git merge-base
  --is-ancestor v0.1.0 d1f657f…` exits 0. `git tag -l` lists only
  `v0.1.0`.
- `gh api repos/jeffery777/claude-dev-skills/git/ref/tags/v0.2.0` answers
  404: the tag `v0.2.0` does not exist.
- `gh release list --repo jeffery777/claude-dev-skills`: one Release,
  `dev-skills v0.1.0` (Latest). `gh release view v0.1.0` and
  `gh api repos/jeffery777/claude-dev-skills/releases/tags/v0.1.0`: name
  `dev-skills v0.1.0`, not a draft, not a prerelease, 0 assets, author
  `jeffery777`, target `d986e57537e878b39edee72e74aec26a433caa30`,
  `created_at` 2026-11-14T08:05:06Z, `published_at` 2026-11-14T10:14:42Z,
  and a tarball and a zipball URL.
- The committer date of `d986e57` is 2026-11-14T08:05:06Z (`git log -1
  --format=%cd`, `TZ=UTC`), the same value as `created_at` of the
  `v0.1.0` Release.
- The body of the `v0.1.0` Release (74,207 bytes, no CR byte) is byte for
  byte the text from the line after `## [0.1.0] - 2026-11-14` to the end
  of `CHANGELOG.md` at `d986e57` (SHA-256 compare with `python3 -I`). It
  is in English.
- GitHub renders `CHANGELOG.md` at `v0.1.0` with the heading id
  `user-content-010---2026-11-14` for `## [0.1.0] - 2026-11-14`
  (`gh api -H 'Accept: application/vnd.github.html+json'
  'repos/jeffery777/claude-dev-skills/contents/CHANGELOG.md?ref=v0.1.0'`).
- `gh pr list --state open` gives 0 PRs. `gh run list --branch main`: CI
  on `d1f657f` completed with success.

`CHANGELOG.md`:

- `:3-5`: Keep a Changelog 1.1.0 and Semantic Versioning 2.0.0.
- `:7-13` (header): every entry names the Core version; the first tagged
  release is `0.1.0`; "Each release section keeps the detailed entries of
  its tag. The GitHub Release notes of `v0.1.0` are its whole section;
  from the next release on, the notes summarize the section and link to
  it (REQ-031). The next change adds an `[Unreleased]` section above the
  newest release."
- `:15` `## [Unreleased]`; `:17` "The pack follows
  `engineering-workflow-core` v0.5.0 (no change of the pin)."; `:19`
  `### Changed` is the only kind heading. Entries: `:21-34` (Issue #119),
  `:35-51` (Issue #122), `:52-117` (Issue #120; REQ-031 at `:94-109`).
- `:119` `## [0.1.0] - 2026-11-14`. Its lead (`:121-144`) has four
  known-limits bullets; `:131-137` says that
  `jeffery777/engineering-workflow-core#40` "asks Core whether it means a
  check of each dispatch ("Reading A")" and that this answer "would make
  Core stricter than this release on that point (FU-067)".
- No link reference definitions (`grep -n '^\[[^]]*\]:' CHANGELOG.md`
  exits 1) and no compare or release links in `CHANGELOG.md` or
  `README.md` (`grep -n 'compare/\|releases/tag'` exits 1).

`README.md`:

- `:39` (zh): 「測過版本 `0.1.0`、commit `e37a990`（早於這次 release 的
  commit）」. `:188` (EN): "tested version `0.1.0` at commit `e37a990`
  (earlier than the release commit)".
- `:43` (zh): 「marketplace 的副本換到了 release 的 commit `d986e57`」.
  `:192` (EN): "the marketplace copy moved to the release commit
  `d986e57`".
- `:41` and `:190` name `v0.1.0` only as an example ("A tag such as
  `v0.1.0` marks a reviewed snapshot with release notes").
- Install: `:21-29` (zh) and `:170-178` (EN) give `claude plugin
  marketplace add jeffery777/claude-dev-skills` and `claude plugin install
  dev-skills@dev-skills`. The README gives no Claude Code update command
  (its lines with "update" or 「更新」 are `:37`, `:41`, `:43`, `:186`,
  `:190`, `:192`, about Cowork and the version). `:37` and `:186` give the
  Cowork update step. They also say: "Like any update, a reinstall can
  replace your own edits to the plugin files, for example
  `skills/dev-core/model-config.json`." (`:186`). `:43` and `:192` list
  as not verified "whether an uninstall deletes plugin data".
- `:41` and `:190` (EN): "an update gets the latest `main`" and "an
  install that does not name a tag or branch (a ref) does not stay at a
  tag".
- `.claude-plugin/marketplace.json`: marketplace name `dev-skills`, one
  plugin `dev-skills`, source `./`, no `version`.

`.dev/followups.md`:

- Header `:7-9`: point to a card ID, a rule ID or a section name; a line
  number names its commit.
- FU-027 (`:39`): Done (Issue #120). It names "cards V1 to V5 of
  `.dev/issue-120/cards-2.md`; cards W1 (a) and W2 (a) of
  `.dev/issue-120/cards-3.md`" and does not quote the answers to them.
- FU-067 (`:78`): the session read-back of Issue #79 slice D. Promotion
  trigger: "engineering-workflow-core#40 answers Reading A (each dispatch
  is checked), or a recorded case where a session worked under the floor
  and its own floor check did not catch it, or the user asks". Status:
  `Open`.
- FU-069 (`:80`): items 1 to 4 open (a Cowork session in the cloud; a
  required review or scan in Cowork; whether the `allowed-tools` Read
  rules keep pack reads free of prompts; `dev-retro` in Cowork); item 5
  closed by Issue #122. The row also says (reinstall record of
  2026-12-01, relayed by the orchestrator session): "Inference (of the
  orchestrator session): a reinstall installs the current HEAD of the
  marketplace clone, not a tag". Item (5) begins "after the release",
  which means `v0.1.0`.
- FU-004 (`:16`): Open.

Answers to cards V1 to V5 and W1 to W2 (finding MR125-01):

- `.dev/issue-120/cards-2.md:9-13` (section 「回答紀錄」): the user's
  words 「照建議並加兩點」 (2026-12-02, relayed by the orchestrator
  session; the original message was not read by that dispatch, unverified
  there). The reading: V1 (a) to V5 (a), and V2 (a) with the two points of
  the Relayed answers bullet of R-DEL-2.
- `.dev/issue-120/cards-3.md:9-13` (section 「回答紀錄」): 「W1 a，W2 a」,
  the user's own message in the Issue #120 session, 2026-12-02, "not
  relayed by the orchestrator session" (the original message was given in
  the brief of that dispatch, unverified there).
- The PR #125 merge gate record (comment `issuecomment-7334661997`,
  2026-12-02): "MR125-01 (NIT): the FU-027 row of `.dev/followups.md`
  names cards V1 to V5 and W1 to W2 but does not quote the user's answers
  to them. ... The row gets the quotes with the next change to
  `.dev/followups.md`."

Requirements:

- REQ-031 Acceptance (`docs/requirements/REQ-031-release-policy.md:56-88`):
  item 1, a tagged release as REQ-026 defines it, its version is the tag
  name and the `CHANGELOG.md` section, and the manifests keep no
  `version`; item 2, "worth a tag" is a judgment; item 3, an advisory
  assessment, and the user decides each release; item 4, the notes are
  for users and their managers, summarize the changes since the previous
  tag (added, changed, bugs and security problems fixed, documents
  changed), give the upgrade steps and the known limits, link to the
  matching `CHANGELOG.md` section, and do not copy every entry. Notes
  `:113-115`: no version-number rule; the user decides the version; the
  project uses Semantic Versioning.
- REQ-026 Acceptance (`docs/requirements/REQ-026-lessons-skill.md:300-305`):
  a tag whose whole name matches `v[0-9]+\.[0-9]+\.[0-9]+`, on a commit
  that `main` reaches; a GitHub Release of that tag that is not a draft
  or a prerelease and has release notes; a `## [X.Y.Z]` section in the
  `CHANGELOG.md` of that tag. The Notes aid (`:670-699`, steps 4 to 6)
  gives the commands `git tag --merged refs/remotes/origin/main
  --contains <fix commit>`, `gh release view vX.Y.Z ... --json
  url,isDraft,isPrerelease,body` and `git show
  refs/tags/vX.Y.Z:CHANGELOG.md` (a line that starts with `## [X.Y.Z]`).
- REQ-030 (`docs/requirements/REQ-030-plugin-version-policy.md:40-66`): no
  `version` key in the manifests; the README says what an install follows
  and that a tag is a reviewed snapshot; the Cowork update step. Need
  (`:40-43`): "an install follows the commits of `main`". non_goals 2
  (`:29`): "Pin instructions in the README; the `#ref` syntax of `claude
  plugin marketplace add` is not tested here".
- `git diff --stat v0.1.0 d1f657fb42a9263aa6b61d3788ba485e1db52e79 --
  docs/requirements`: REQ-026, REQ-030, REQ-031 (new), `index.md` and
  `log.md` changed after `v0.1.0`.
- REQ-018 (`docs/requirements/REQ-018-changelog.md:32-33`): Keep a
  Changelog; the Core pin v0.5.0 matches
  `vendor/engineering-workflow-core.lock.json`.
- REQ-005 (`docs/requirements/REQ-005-language.md:8`, `:24`): README and
  the design document in zh-TW and English with the same obligations;
  the user's reason: 「方便中、英語系的人閱讀」.
- `vendor/engineering-workflow-core.lock.json:5-6`: Core `0.5.0`, tag
  `v0.5.0`; `:14`: `consumer.version` names the commit SHA.

Core (`jeffery777/engineering-workflow-core`, read-only):

- Issue #40 (`gh issue view 40 --json ...`): state `CLOSED`, reason
  `COMPLETED`, closed 2026-11-14T05:51:18Z, closed by PR #41, no
  comments. Its body asks which reading Core intends for two sentences of
  `contracts/workflow.md` (v0.5.0) in delegated work: `:47`
  (wf-capability, item 2, 「接口只查本次操作相關的……model/provider/effort……」)
  and `:57`; "Which reading does Core intend for delegated work?", with
  questions 1 to 3. It also says: "In Issue #104 the pack took Reading B
  to cut cost" and "The pack keeps DL-049 as it is until Core answers. If
  Core intends Reading A, the pack reopens the read-back scope in a new
  Issue."
- `vendor/engineering-workflow-core/contracts/workflow.md:47` (the pinned
  v0.5.0): 「2. 接口只查本次操作相關的當前公開能力與完整 schema、model/provider/effort、資料目的地、context、檔案／網路／憑證邊界。缺事實保留 unknown……」.
- PR #41 (`gh pr view 41 --json ...`): `MERGED` 2026-11-14T05:51:16Z into
  `main`, merge commit `7520ed325d4eeebc9ec7e2058b1e2047a15a09c1`, title
  "docs(core): clarify reviewer routes and dispatch evidence (#38, #40)",
  body ends "Closes #38" and "Closes #40".
- `gh pr diff 41`, `contracts/workflow.md` (hunk `@@ -56,6 +56,10 @@`,
  after the `wf-delegation` paragraph of line 57) adds two paragraphs.
  Quotes: 「各次委派（含 subagent 與 child session）均屬本次操作，接口須核對本次
  model／effort、繼承／覆寫與必要資格的證據是否適用。「只查本次操作相關」限制查核範圍，
  不授予略過部分委派必要核對的例外。」; 「每次核對不等於每次重新探測或強制讀取 host
  record」; 「不能為省成本選擇不查後，以 unknown 視同已完成。」 The second
  sentence quotes the v0.5.0 `:47` words 「只查本次操作相關」.
- The same PR adds a Core `CHANGELOG.md` entry with the heading
  「未發行 — #38 reviewer 路徑與 #40 各次委派證據」 ("Unreleased — #38
  reviewer routes and #40 dispatch evidence"). Its English text: "Issue
  #40 clarifies each-dispatch checks, valid evidence reuse, …" and "This
  is an unreleased documentation update, not publication or runtime
  conformance evidence."
- The same PR adds a source-map section `reviewer-route-dispatch-update`.
  English: "Later consumer pinning and conformance checks remain
  separate. This packet neither judges earlier consumer reviews nor
  proves runtime behavior, …". zh: 「這不回溯判定 consumer 的既有審查，也不證明任何
  runtime 已遵循；各 consumer 另核固定版本、清冊／digest／引用閉包及受影響遵循驗證。」
- `gh release list --repo jeffery777/engineering-workflow-core`: the
  newest Core release is v0.5.0 (2026-11-06). `gh api
  repos/jeffery777/engineering-workflow-core/compare/0edcbad3d126cb8a7c0b64e9ad95283e2cca635e...main`:
  `ahead`, ahead by 2, behind by 0; Core `main` is at `7520ed3…`.
- Issue #38 is closed by the same PR (2026-11-14T05:51:17Z); Issue #39 is
  open. In this repository, `engineering-workflow-core#38` appears only
  in `.dev/issue-114/plan.md` (`git grep -n -F`), and
  `engineering-workflow-core#40` only in `.dev/followups.md` (FU-067),
  `CHANGELOG.md:135` and Issue #114 records. `docs/core-feedback.md` has
  no row for Core #40 (its two `#40` hits, `:151` and `:633`, name Issue
  #40 of this repository).
- DL-049 (`skills/dev-core/deltas.md:72`), type `tighten`, item (2): only
  the Merge Review, each security review that the head needs at the merge
  and the merge readiness scan are read back; its reading of Core
  `workflow.md:57` ("a duty of the interface ... not of each dispatch")
  is marked inference. `skills/dev-core/deltas.md:4-5`: "Allowed types:
  `rephrase`, `compress`, `tighten` (D-001). Relaxing Core is always a
  defect." R-EXH-5 (`skills/dev-core/SKILL.md:164`): use only the
  vendored Core, pinned to v0.5.0; "Do not fetch Core `main` at
  runtime."
- R-REV-3 (`skills/dev-core/SKILL.md:114`): `MUST-FIX` includes "a
  relaxed Core obligation. When it is unclear whether an item is a Core
  blocker, rate it `MUST-FIX`." `:112`: a blocker that needs a fix
  outside the authorized scope goes to a decision card, "and the blocker
  stays open until the user decides". `dev-gate` step 4
  (`skills/dev-gate/SKILL.md:73-76`): "an unresolved MUST-FIX, a missing
  or incomplete disposition, or an open Needs Human Decision" blocks the
  gate.
- Issue #114 precedent: card C5 of `.dev/issue-114/cards-1.md` (`:137`):
  「#40 如果回答 Reading A，已發布的 v0.1.0 在 read-back 範圍上會比 Core 寬鬆，只能靠下一版修正。」.
  `.dev/issue-114/reviews/design-round-1.md:57-60`: #40 "conditionally
  not blocking (deep review: the same rule is already on `main`; the tag
  does not change what users run; FU-067 covers a Reading A answer;
  condition: a qualified disclosure in the release notes and a user
  decision before the tag)".

Claude Code CLI help (local `claude` CLI, 2026-12-03; R-DEL-2: this plan
records no host version):

- `claude plugin marketplace --help`: "update [options] [name] Update
  marketplace(s) from their source".
- `claude plugin update --help`: "Update a plugin to the latest version
  (restart required to apply)".
- `claude plugin --help` also lists "tag [options] [path] Create a
  {name}--v{version} git tag". That name form does not match
  `v[0-9]+\.[0-9]+\.[0-9]+` (REQ-026), so this plan does not use it.

`gh release create --help` (2026-12-03): "If a matching git tag does not
yet exist, one will automatically get created from the latest state of the
default branch. Use `--target` to point to a different branch or commit
for the automatic tag creation. Use `--verify-tag` to abort the release if
the tag doesn't already exist."; `--latest` "default [automatic based on
date and version]"; `--target` "Target branch or full commit SHA";
`--verify-tag` "Abort in case the git tag doesn't already exist in the
remote repository"; `--draft`, `--prerelease`, `--generate-notes` and
`--notes-from-tag` are options. `gh api --help`: `-i, --include`
"Include HTTP response status line and headers in the output". `gh issue close --help`: `-c, --comment` "Leave a closing
comment". `gh release create --help`, section "Immutable Releases": "When
release immutability is enabled for a repository, the following
protections are enforced: - Git tags associated with a release cannot be
modified or deleted." and "Immutability is enforced only after a release
is published."

Immutable releases (dispatch P3, 2026-12-03): `gh api -i
repos/jeffery777/claude-dev-skills/immutable-releases` gave `HTTP/2.0 200
OK` and `{"enabled":false,"enforced_by_owner":false}`: off at this time.

Other sources for card C2 (dispatch P3): Core #40 says "The decision cited
:56 and :64 of v0.1.1 (now :57 and :65); it did not cite :47 (v0.1.1
:46)." and "A later review of that PR noted that :47 says "本次操作", is the
Core text closest to this question, and leans toward Reading A." DL-049
(`skills/dev-core/deltas.md:72`): "Reading of Core `workflow.md:57`
(inference, card I104-C1): the check of the effective model and effort is
a duty of the interface (`workflow.md:65`), not of each dispatch". The
Core changelog entry of #41: "It adds no per-dispatch probe, fixed
model/effort, gate, general receipt or qualification exemption." Core
v0.5.0 `contracts/review-and-security.md:93`: before a commit, check the
staged content and the planned author and committer, the message and the
trailers, and the signer data and signing settings that are published
(「建立 commit 前，先檢查 staged 內容與預定的 author／committer、message、trailers，以及會序列化公開的簽署者資訊與相關簽署設定……」).
`:41`: a `Deferred` disposition needs 「持久後續目標、owner、原因、剩餘風險、驗證計畫與 promotion trigger」.

Configuration (R-DEL-2 configuration read: `git --no-replace-objects
cat-file blob d1f657fb42a9263aa6b61d3788ba485e1db52e79:skills/dev-core/model-config.json`):
`opus` is tier 3 with the ID `claude-opus-5-5`; roles `implement` `opus`
`high` to `max`; `review-deep`, `review-security` and `scan` `opus`
`xhigh`.

Time: `date -u` gave 2026-12-03T00:59:40Z at Discover.

Inferences:

- PR #41 answers questions 1 and 2 of Core #40 in the sense of Reading A
  (each dispatch is checked; no cost-based skip that records `unknown` as
  done), with the reuse of valid evidence allowed. So the FU-067 trigger
  "#40 answers Reading A" holds. This is a reading of the PR text; no Core
  maintainer comment in #40 states it.
- DL-049 item (2) may relax the pinned Core v0.5.0, not only the newer
  Core text (finding DR-001). For: #40 asked what the v0.5.0 text
  intends; #41 reads the v0.5.0 `:47` words 「只查本次操作相關」 as a limit
  on the scope of the checks, not as an exception that skips a needed
  check of a dispatch (translation of the #41 quote above); the Core
  changelog says that #41 "clarifies each-dispatch checks";
  DL-049 is typed `tighten`, and relaxing Core is always a defect
  (`deltas.md:4-5`). Against: the #41 text is in no Core release; the Core
  changelog calls it "not publication or runtime conformance evidence";
  the source map says that it does not judge earlier consumer reviews and
  that consumer pinning and conformance checks stay separate; #41 allows
  the reuse of evidence that is still valid, and DL-049 keeps the
  dispatch values, the agent files that `check_pack` pins, the tested-host
  record and the floor check. R-EXH-5 forbids only a fetch of Core `main`
  at runtime; it does not settle the question. The design review rated it
  `MUST-FIX` because it is unclear (R-REV-3); card C2 asks the user.
- No reported vulnerability of this pack is fixed by the three changes
  since `v0.1.0`: `[Unreleased]` has no `### Fixed` or `### Security`
  heading, and the changes are README text and `dev-retro` rule text. One
  `dev-retro` security rule got stricter: a fix counts as released only
  when a tagged release contains it, and the user's own confirmation
  comes before a security lesson of this pack is promoted or published
  (Issue #120; the FU-027 Remaining risk column names the risk that it
  closes). Node R checks this class against that column, not only the
  headings (finding DRS-006).
- `--target` sets only the commit of a tag that `gh release create`
  makes; with a tag that exists, the command uses that tag (`gh release
  create --help`: "for the automatic tag creation"). So the check that
  the tag does not exist comes right before the command that makes the
  tag (D6 step 5).
- A tag on the base would add no new content for installs that follow
  `main`: they already have it at their next update (REQ-030 Need).
- GitHub gives a Release `created_at` from the commit of its tag (the
  `v0.1.0` values match). So the date check uses `published_at`.
- A lightweight tag that `gh release create --target` makes has no
  tagger, message or signature (Issue #114 plan, D6; `v0.1.0` is
  lightweight).
- The `[0.2.0]` heading gets the id `user-content-020---<date>`, as the
  `[0.1.0]` heading did.

Unverified:

- The SemVer 2.0.0 and Keep a Changelog 1.1.0 texts (`CHANGELOG.md:4-5`
  link them; not fetched here).
- The Claude Code update commands as an upgrade path (help text only; not
  run: they would change an install, which is outside this brief).
- The relayed assessment item on Issue #123.
- The intent of the Core maintainer (#40 has no comment; only the PR
  text).
- The tag-first path of card C10 (a2) (not tested).

## Rigor and risk

- Rigor: `strict`. Reason (R-RIG-1, `skills/dev-core/SKILL.md:81`):
  release work; the release publishes the rule text of a skill pack in a
  public repository as a tagged release (public contract), and `dev-retro`
  uses tagged releases to decide when a security lesson of this pack may
  be published (REQ-026). The Issue gives the same tier (Process line);
  the re-assessment at Discover confirms it (R-RIG-2).
- Initial risk: high. A tag and a Release are public. Moving or deleting
  them is destructive (R-AUTH-3). The notes reach users and managers.
- Strict ceremony: a design review (deep and security) before
  implementation, a deep review and a Security Diff Scan of the
  implementation, the exact-head gate and the human gates.

## Premises and options (R-RIG-4)

- Premise "a release now has value": the assessment (relayed) and the
  user's decision 「現在開」. Counter-evidence: no reported vulnerability is
  fixed; the shipped change is one rule tightening and README text. The
  user decides the release (REQ-031 Acceptance 3); card C1 asks the
  version.
- Premise "the pin stays v0.5.0" (Issue #126): counter-evidence is the
  #41 text on Core `main`, which reads the words of the pinned v0.5.0, so
  DL-049 item (2) may relax the pinned Core (inference above). Card C2
  asks whether the release goes out with this stated, waits for a DL-049
  change, or waits for a Core answer.
- Options for the notes location: (a) a file in this objective folder,
  committed in the PR (chosen, D5); (b) a file outside the repository, as
  for `v0.1.0`. Reason for (a): the notes get the implementation review
  and the commit scan, and the orchestrator posts the blob at the merge
  commit, so the posted text is the reviewed text byte for byte. It traces
  to REQ-031 Acceptance 4 (the notes) and to R-REV-9 (the post sends the
  scanned file itself) (R-RIG-3). The `v0.1.0` draft files outside the
  repository had a folder path with an account name (Issue #114 design
  review DR-S-09); (a) has no such path.

## Requirements

REQ-031 (release policy), REQ-026 (tagged-release conditions), REQ-030
(no manifest `version`; the README on what an install follows), REQ-018
(CHANGELOG), REQ-005 (bilingual README), REQ-008 (sources and quotes in
records), REQ-009 (model and effort per dispatch), REQ-011 (scans before
commit, push and post), REQ-029 (completeness checks; sources of new
facts). No requirement file changes in the plan. A card answer that
changes a requirement adds its own `log.md` row (co-change rule 1).

## DoD

Issue #126 "Done when", REQ-031 Acceptance and REQ-026, item by item.
"This session" is the session that writes the change; "orchestrator" is
the orchestrator session after the user approves each action.

| Item | Done when | Who | Evidence |
| --- | --- | --- | --- |
| Issue Done when 1 | The release PR is merged; tag `v0.2.0` and its Release exist, are read back and match the scanned text | orchestrator (nodes H, T) | D6 read-back; Release body SHA-256 equals the value that the Release approval showed (the gate record value; finding IS-001) |
| Issue Done when 2 | `main` reaches the tag; the Release is not a draft or a prerelease and has notes; `CHANGELOG.md` at the tag has `## [0.2.0]` | orchestrator (node T) | D6 read-back commands (REQ-026 Notes aid steps 4 to 6) |
| REQ-031 item 1 | The version is the tag name `v0.2.0` and the section `## [0.2.0] - <date>`; no manifest `version` | this session (node U), orchestrator | `bash scripts/validate.sh` (`check_pack` refuses a manifest `version`, REQ-030); the tag read-back |
| REQ-031 item 2 | "Worth a tag" judged | done before this plan | the assessment (relayed) and 「現在開」; card C1 for the version |
| REQ-031 item 3 | The user decides each release | orchestrator | the merge, the tag and the Release each ask the user (Issue #126, Scope); with card C10 (a) both tag and Release approvals come before the one create command (D6 step 4) |
| REQ-031 item 4 | Notes for users and managers: summary, upgrade steps, known limits, link to `[0.2.0]`, no copy | this session (node U) | node R review (each claim of the notes checked against the section; no copy) |
| REQ-026 | Tag name matches `v[0-9]+\.[0-9]+\.[0-9]+`; on a commit that `main` reaches; Release not a draft or a prerelease, with notes; `## [0.2.0]` at the tag | orchestrator | D6 |
| REQ-030 | No manifest change; the README still says what an install follows | this session | `bash scripts/validate.sh`; node R review |
| REQ-018 | `[0.2.0]` follows Keep a Changelog; the lead names Core v0.5.0, which matches the lock file | this session | node R review; `vendor/engineering-workflow-core.lock.json:5-6` |
| REQ-005 | README zh and EN change the same places with the same content | this session | node R review |
| Records | FU-067 and FU-027 rows per the card answers and MR125-01 | this session | node R review; co-change rule 2 |
| Session stop | Card C11 answered before node G; PR open with `Part of #126`; merge card with the reviewed head, the base, the PR, the notes SHA-256 and the full notes text | this session (node G), or the runner that card C11 names | gate record |

## Design (after the cards; the recommended answers are shown)

### D1. Version and tag name

Card C1 (recommended `0.2.0`): heading `## [0.2.0] - <date>`, tag
`v0.2.0` (it matches `v[0-9]+\.[0-9]+\.[0-9]+`: checked in the text),
Release title `dev-skills v0.2.0` (the form of the `v0.1.0` title). With
another answer, all three and the Issue title change together.

### D2. `CHANGELOG.md`

- `:15` `## [Unreleased]` becomes `## [0.2.0] - <date>` (card C6 for the
  date). `:17` (the pin sentence of `[Unreleased]`) is replaced by the
  lead of card C4; the lead names the pin.
- The lead: card C4 gives the exact text (recommended (a)). It names the
  tag, the pin, the entry order, and five known limits; the DL-049 limit
  depends on card C2.
- The three entries keep their text (Issue #126, Scope). REQ-031 stays in
  the Issue #120 entry (card C5).
- One new entry under `### Changed` for Issue #126 (draft for the
  recommended answers; the final text quotes the user's answers):

  ```markdown
  - Release `0.2.0` (Issue #126). The `[Unreleased]` section becomes this
    section, with the lead above. The README (zh and EN) names `v0.1.0`
    where it said "this release" or "the release commit". FU-067 records
    that `jeffery777/engineering-workflow-core#40` was closed by
    `jeffery777/engineering-workflow-core#41`, that its trigger fired
    (inference), that DL-049 item (2) may relax the pinned Core v0.5.0
    (inference), and that a new Issue re-assesses DL-049 and the session
    read-back after this release. The user explicitly accepted this risk
    (card C2 (a)): DL-049 item (2) may relax the pinned Core v0.5.0
    (inference from `jeffery777/engineering-workflow-core#41`); `v0.2.0`
    is released with this risk stated as a known limit, and FU-067 tracks
    the re-assessment. The FU-027 row quotes the user's answers to cards
    V1 to V5 and W1 to W2 of Issue #120 (finding MR125-01). Cards of
    `.dev/issue-126/cards-1.md`; the user's answer: 「<quote>」 (<relay or
    own message>, <date>).
  ```

  The sentence that starts "The user explicitly accepted this risk" is the
  exact sentence of card C2 (a) (finding DR2-004). With another C2
  answer, that sentence is removed.

- The header (`:7-13`) does not change: each sentence stays true
  ("from the next release on, the notes summarize the section and link
  to it"; "The next change adds an `[Unreleased]` section above the
  newest release"). No empty `## [Unreleased]` heading is added (the
  precedent of Issue #114, D3).
- The `[0.1.0]` section does not change (the release notes of
  `v0.1.0`). Its #40 bullet (`:131-137`) is out of date; the `[0.2.0]`
  lead states the current fact.

### D3. `README.md`

Card C7 (recommended (a)): `:39`, `:43` (zh) and `:188`, `:192` (EN) name
`v0.1.0` and its commit; the README does not name `v0.2.0` anywhere. So
no README line names a tag that does not exist at the merge (risk R4).

### D4. `.dev/followups.md`

- FU-067: the Status cell per cards C3-1 and C3-2 (exact text in the
  cards). The other cells stay; the Status text says that the Reason
  deferred cell is older text, as the FU-027 row does. The row stays
  `Open` with C3-1 (a).
- FU-027 (MR125-01; no card): after the sentence that ends "cards W1 (a)
  and W2 (a) of `.dev/issue-120/cards-3.md`)", insert:

  ```text
  The answer to cards V1 to V5, as the orchestrator session read it: each
  (a), and card V2 (a) with the two points of the Relayed answers bullet
  of R-DEL-2; the user's words, relayed by the orchestrator session,
  2026-12-02: 「照建議並加兩點」. The
  answer to cards W1 and W2: 「W1 a，W2 a」 (the user's own message in the
  Issue #120 session, 2026-12-02). Both as the section 「回答紀錄」 of
  `.dev/issue-120/cards-2.md` and of `.dev/issue-120/cards-3.md` records
  them; the original messages were not read here (unverified). Added by
  Issue #126 for finding MR125-01 (PR #125 merge gate record, comment
  `issuecomment-7334661997`).
  ```

### D5. Release notes (file in this objective folder)

- File: `.dev/issue-126/release-notes-v0.2.0.md`, written by node U from
  the final `[0.2.0]` section and the README, committed in the PR. The
  title is not in the file: `dev-skills v0.2.0` (D1).
- Language: card C8 (recommended zh and EN, zh first, as the README).
- Content (REQ-031 Acceptance 4), for users and their managers, not a
  copy of the section:
  1. What this release is: the second tagged release; it follows Core
     v0.5.0 (pin unchanged).
  2. Changed: `dev-retro` counts a fix of this pack as released only when
     a tagged release contains it, and before an agent promotes or
     publishes a lesson from a security problem of this pack, it gives the
     user the evidence and waits for the user's own confirmation
     (Issue #120).
  3. Added (project records, not pack behavior): REQ-031, the release
     policy of this repository (Issue #120).
  4. Documents: the README (zh and EN) gives the Cowork update path
     (Check for Updates, then uninstall and install `dev-skills`;
     Issues #119 and #122) and names `v0.1.0` (Issue #126). The
     requirement records changed too (project records, not pack
     behavior): REQ-026 (the "released" definition, Issue #120) and
     REQ-030 (the Cowork update step, Issues #119 and #122; a half
     sentence of the Need, Issue #120), as the REQ-030 sources give them.
  5. Fixed and security: no reported vulnerability is fixed; one
     `dev-retro` security rule got stricter (item 2) (inference above;
     node R checks the class against the section and the FU-027 Remaining
     risk column, finding DRS-006).
  6. Upgrade steps (findings DR-002 and DRS-003): the shared text of
     card C9 in both languages (the steps install the current latest
     `main`, which contains `v0.2.0` and can hold later changes; no tested
     way installs only this tag; an update or a reinstall can replace the
     user's own edits to plugin files such as
     `skills/dev-core/model-config.json`; whether an uninstall deletes
     plugin data is not verified), the Cowork step from the README, and
     the Claude Code step of card C9.
  7. Known limits: the limits of the `[0.2.0]` lead, in short form.
  8. Link: `https://github.com/jeffery777/claude-dev-skills/blob/v0.2.0/CHANGELOG.md#020---<date>`
     (the anchor form of the `[0.1.0]` heading; checked after the tag
     exists, D6).
- REQ-031 item 4 traces: users and managers (1 to 7), summary since the
  previous tag (2 to 5), upgrade steps (6), known limits (7), link (8),
  no copy (the review).
- The merge card of node G carries the full text of the notes file at
  the reviewed head, so the user reads what the Release will publish
  before the merge, tag and Release approvals.

### D6. Handover to the orchestrator session

The merge card of node G gives these steps and the full text of the
notes file at the reviewed head. The merge, the tag and the Release each
need the user's own approval (Issue #126, Scope, Process). The
orchestrator session runs its own floor check before it writes (R-DEL-2;
Model and effort).

1. `M`: the full 40-hex merge commit, read back with
   `gh pr view <n> --repo jeffery777/claude-dev-skills --json state,mergeCommit,headRefOid`:
   `state` is `MERGED`; `headRefOid` is the reviewed head;
   tree(`M`) equals tree(reviewed head); the parent of `M` is the base
   that the Merge Review bound (a squash merge: GitHub puts the PR
   changes into one new commit on `main`).
2. Local copy: `git fetch origin --tags
   +refs/heads/main:refs/remotes/origin/main` exits 0 (so `M` is local).
3. Scan inputs (R-REV-9 text scan: the `awk` line check and a
   `dev-security-reviewer` scan): the title file (`dev-skills v0.2.0`);
   the notes file, made with `git --no-replace-objects cat-file blob
   <M>:.dev/issue-126/release-notes-v0.2.0.md`, whose SHA-256 equals the
   SHA-256 that the gate record of node G gives for the reviewed head;
   the tag file (the tag name `v0.2.0` and the target `M`). No attached
   file. The three files are outside the worktree. Records, cards and
   posts name them only by role (title file, notes file, tag file), never
   by path (finding DRS-004: the `awk` check does not see a home path
   joined with hyphens).
4. Approvals (findings DRS-001 and DRS3-003). General rule: each
   approval ask shows its exact objects. A tag ask shows the tag name
   `v0.2.0` and the full `M`. A Release ask shows the Release title, the
   SHA-256 of the notes file and the tag name. With card C10 (a), one
   command makes the tag and the Release, so both asks come together
   before it, each with its objects. When the user declines either one,
   the command does not run.
5. Pre-create checks, right before the create command and after both
   approvals (findings DR-004, DRS-002 and DR2-001); any failure stops:
   - `git fetch origin --tags +refs/heads/main:refs/remotes/origin/main`
     exits 0.
   - `git merge-base --is-ancestor <M> refs/remotes/origin/main` exits 0.
   - `gh api -i repos/jeffery777/claude-dev-skills/git/ref/tags/v0.2.0`:
     read the HTTP status line, not only the exit code. Only 404
     continues; any other status, an error without a status line, or no
     answer stops (inference: with a tag that exists, `--target` has no
     effect). Records and posts give only the status line, never the
     response headers.
   - The date check of card C6: the date in the heading of
     `CHANGELOG.md` at `M` equals the current UTC date. When they differ,
     stop and ask the user (card C6).
   - The SHA-256 of the notes file equals the value that the Release
     approval showed (the value of the gate record) (finding IS-001).
6. Create (card C10 (a)): `gh release create v0.2.0 --repo
   jeffery777/claude-dev-skills --target <M> --title '<scanned title>'
   --notes-file <notes file>` (makes the tag and the Release). Never
   `--generate-notes`, `--notes-from-tag`, `--notes`, `--draft` or
   `--prerelease`.
   If the user picks C10 (a2), (b) or (c), the implementer writes the D6
   steps for that option after the answer, and a deep review and a
   security review check them before node T (R-VER-2 re-evaluation of
   design review round 3).
7. Read-back. Any value does not match: stop and report to the user; no
   edit, move or delete without the user's confirmation; step 8 does not
   run (finding DRS3-006).
   - `gh release view v0.2.0 --repo jeffery777/claude-dev-skills --json tagName,name,body,isDraft,isPrerelease,assets,url,publishedAt`:
     name equals the title file; the SHA-256 of `body` equals the value
     that the Release approval showed (the value of the gate record;
     finding IS-001) (for `v0.1.0` the stored body was byte for byte the
     posted text, Facts); `isDraft` and `isPrerelease` are `false`; no assets;
     `publishedAt` has the UTC date of the heading (card C6; a create
     after a UTC midnight gives another date).
   - `gh api repos/jeffery777/claude-dev-skills/git/ref/tags/v0.2.0`:
     object type `commit` and SHA `M`.
   - `git fetch origin --tags +refs/heads/main:refs/remotes/origin/main`
     exits 0 (finding DRS-007). After the fetch: `git rev-parse
     'refs/tags/v0.2.0^{commit}'` equals `M`; `git tag --merged
     refs/remotes/origin/main --contains <M>` lists `v0.2.0`; `git show
     refs/tags/v0.2.0:CHANGELOG.md` has a line that starts with
     `## [0.2.0]` (REQ-026 Notes aid steps 4 and 6).
   - `gh api -H 'Accept: application/vnd.github.html+json'
     'repos/jeffery777/claude-dev-skills/contents/CHANGELOG.md?ref=v0.2.0'`
     holds `id="user-content-020---<date>"` (the link of the notes).
8. Then the orchestrator closes Issue #126 with no comment (`gh issue
   close 126 --repo jeffery777/claude-dev-skills`); the PR says `Part of
   #126`, so the merge does not close it. A comment is posted only from
   a file that the R-REV-9 text scan checked (finding DRS-010).
9. Rebind (finding DRS-008): when a C6 fix PR runs, `M`, the reviewed
   head, the notes SHA-256, every scan, and the tag and Release approvals
   (they name `M`) bind to that PR and its merge commit. Nothing of the
   first PR carries over. If the tag already exists when a date check
   fails, the work stops and asks the user; a fix PR then needs the tag
   deleted or moved first, which asks the user at that time (step 10);
   card C6 (b) applies only before the tag exists (findings DR3-002 and
   DRS3-004).
10. Failure: when the effect is unknown, read back first and never send
    again blindly (R-AUTH-4). Moving or deleting a tag or a Release is
    destructive and needs the user's confirmation at the time (R-AUTH-3).
    Immutable releases were off on 2026-12-03 (Facts). When they are on
    at the create, the tag of a published Release cannot be moved or
    deleted (`gh release create --help`), so a publish cannot be undone.

## Threat model and risks

What the release publishes: (1) the PR title and body and the commits of
branch `126-release-v0-2-0`; (2) the squash merge commit `M` on `main`;
(3) the tag `v0.2.0` and the source archives that GitHub makes from the
tree of `M` (the `v0.1.0` Release has a tarball and a zipball URL; the
tree is already public on `main`); (4) the Release: title, notes, author
`jeffery777` (the public owner of the repository), the publish time and
the "Latest" mark (`gh release create --help`: `--latest` is automatic
by date and version; `v0.1.0` is Latest now).

In the threat model (R-REV-4): agent and host errors, and program or
parsing bugs. Out: deliberate runtime tampering, for example a person who
moves the tag or edits the Release on GitHub after the read-back; it is
not handled.

| ID | Risk | Control |
| --- | --- | --- |
| R1 | Private data (paths, emails, account or host names, tokens) in the notes, the title or the tag text | the notes are written only from repository text; the commit scan covers the notes file; the R-REV-9 text scan of D6 step 3 before the post; `--notes-file` with the scanned file; the body SHA-256 read-back |
| R2 | Wrong tag target (the `main` head, a branch head, a commit that `main` does not reach, or a tag that exists already) | `--target <M>` with the full ID of D6 step 1; the checks of D6 step 5 right before the create (only HTTP 404 continues; `M` reachable from `main`); the ref read-back and `git tag --merged … --contains <M>` after `git rev-parse 'refs/tags/v0.2.0^{commit}'` equals `M` (D6 step 7) |
| R3 | The notes drift from `CHANGELOG.md` | one review unit for the section and the notes (node U); the reviewer checks each claim of the notes against the section and the README; the posted file is the blob at `M`, with the SHA-256 of the gate record |
| R4 | The README names a version that is not tagged at the merge | the README names only `v0.1.0`, which exists (card C7); `v0.2.0` appears only in `CHANGELOG.md`, the notes and the Release |
| R5 | `main` has `## [0.2.0]` and "(tag `v0.2.0`)" from the merge until the tag exists; the tag can fail or the user can decline it | the orchestrator makes the tag right after the merge (same UTC day, card C6); without a tag, `dev-retro` counts no fix as released (REQ-026: all three parts are needed), which is the safe side; a fix PR then needs the user's decision |
| R6 | A draft, a prerelease or a Release without notes | the command form of D6 step 6; the read-back of `isDraft`, `isPrerelease` and `body` |
| R7 | Wrong tag name (`0.2.0`, `dev-skills--v0.2.0` from `claude plugin tag`) | the literal `v0.2.0`, checked against the pattern in the text; `claude plugin tag` is not used |
| R8 | Text added after the scan (`--generate-notes`, `--notes-from-tag`) | never used (D6 step 6) |
| R9 | An annotated tag publishes a tagger identity, a time zone and maybe a signature | card C10 (recommended: lightweight) |
| R10 | The date in the heading differs from the Release day | card C6; the date check right before the create command (D6 step 5); a mismatch at the read-back stops and is reported, and the tag never moves automatically (D6 step 7) |
| R11 | The release claims conformance to Core without the DL-049 qualification (Issue #114 design review DR-D-07), or says that the gap is only against unreleased Core text | the DL-049 limit in the lead and the notes: "may relax the pinned Core v0.5.0" (cards C2, C4) |
| R12 | A partial failure (the Release exists and the tag does not, or the reverse) | D6 step 10 |
| R13 | Untested upgrade commands in the notes | card C9 |
| R14 | One command makes the tag and the Release, so an approval of one is used for both (finding DRS-001) | D6 step 4: both approvals before the one command, or card C10 (a2) to keep them apart |
| R15 | The notes suggest that the upgrade steps install exactly `v0.2.0`; an update replaces the user's own edits (findings DR-002, DRS-003) | the shared text of card C9: the steps install the current latest `main`; no tested way installs only the tag; the README warnings |
| R16 | Scan input paths with a home part in a record or a post (finding DRS-004) | D6 step 3: files outside the worktree, named only by role |
| R17 | A write of the main session below the floor at node G (finding DR-003) | `dev-implementer` writes the texts as files; card C11 |

Security Diff Scan (R-REV-7): required for node U. The notes give upgrade
steps (installation paths), and the release text marks the boundary that
`dev-retro` uses before it publishes a security lesson.

Residual risk, recorded only (design review round 1): the R-REV-9 `awk`
line check does not match a home path joined with hyphens (a limit of
the pack; follow-up candidate, Open questions); "reviewed snapshot" can
be read as a review by a person (inference); `--title` is a literal, and
the read-back compares the Release `name` with the title file; a tag
ruleset on GitHub is out of scope.

## Cards

`.dev/issue-126/cards-1.md` (Traditional Chinese; the exact English text
wherever a record, `CHANGELOG.md` or README text changes). Each card asks
one question, and the recommended option is (a):

- C1: the version (`0.2.0`, `0.1.1` or `1.0.0`).
- C2: DL-049 item (2) may relax the pinned Core (finding DR-001,
  `MUST-FIX`): release now with this stated and the risk explicitly accepted,
  change DL-049 first, release without it (not recommended), or
  ask Core first. With (a), DR-001 is `Deferred` to FU-067; the card
  gives the owner, the reason, the remaining risk, the verification plan
  and the promotion trigger (the new strict Issue of card C3-2 (a)), and
  a Merge Review of the same PR that raises the point again is recorded
  as this disposition (finding DR2-002).
- C3-1: what FU-067 records, and whether its trigger fired.
- C3-2: the next step of FU-067.
- C4: the `[0.2.0]` lead text.
- C5: whether REQ-031 moves under `### Added`.
- C6: how the date of `[0.2.0]` is fixed against the tag and the Release.
- C7: the README wording for `v0.1.0`.
- C8: the language of the release notes.
- C9: the Claude Code upgrade step in the notes (with a shared text for
  all options).
- C10: the tag kind and the command form (lightweight in one command,
  lightweight through the refs API first, annotated, signed). Only (a)
  has steps in D6; another answer gets its steps written and reviewed
  before node T (D6 step 6).
- C11: who runs node G (commit, push, PR) while the main session is
  below the floor (finding DR-003).

Each answer that changes rule text, a requirement or the Issue scope
updates the Issue #126 body first (the text written as a file by
`dev-implementer` while the main session is below the floor; scanned
before the post; posted by the orchestrator session or by a main session
whose floor check passes) and then becomes part of node U, or a node of
its own if it is a new slice.

## Card answers

The answer (2026-12-03): 「全部照建議」. It is the user's own message in
the Issue #126 session, not a relay. The brief of dispatch U gives it and
the question that it answers, 「C1–C11 全部照建議的 (a) 回答嗎？」 (the
original message was not read in dispatch U; unverified there). Reading
(brief U): each card takes (a): C1 a, C2 a, C3-1 a, C3-2 a, C4 a, C5 a,
C6 a, C7 a, C8 a, C9 a, C10 a, C11 a. `cards-1.md` records it (section
「回答紀錄」 and each answer line).

- C1 (a): version `0.2.0`: heading `## [0.2.0] - 2026-12-03`, tag
  `v0.2.0`, Release title `dev-skills v0.2.0` (D1).
- C2 (a): the release states that DL-049 item (2) may relax the pinned
  Core v0.5.0 (the `[0.2.0]` lead, item 4; the notes, Known limits). The
  user explicitly accepted this risk; the Issue #126 entry of
  `CHANGELOG.md` has the exact sentence of the card: "The user explicitly
  accepted this risk (card C2 (a)): DL-049 item (2) may relax the pinned
  Core v0.5.0 (inference from `jeffery777/engineering-workflow-core#41`);
  `v0.2.0` is released with this risk stated as a known limit, and FU-067
  tracks the re-assessment." Finding DR-001: `Deferred` to FU-067, with
  the fields of the card (`reviews/design-round-1.md`, row DR-001). The
  fields assume C3-1 (a) and C3-2 (a) (finding DR3-001); both are (a),
  so card C2 is not asked again.
- C3-1 (a): the FU-067 Status cell is the card text with the answer
  filled in; the row stays `Open`; the other cells do not change.
- C3-2 (a): the next step in that cell: after the `v0.2.0` release, a new
  `strict` Issue re-assesses DL-049 item (2), its type `tighten`, and the
  session read-back of FU-067 against the #41 text; the orchestrator
  session opens it after the user approves it.
- C4 (a): the `[0.2.0]` lead is the card text, word for word (a
  `python3 -I` compare of the section with the card block, after the
  write: equal).
- C5 (a): the three entries keep their text; no `### Added`.
- C6 (a): the date is 2026-12-03 (`date -u +%F`, run at
  2026-12-03T02:49Z in dispatch U), in the heading and in the anchor of
  the notes link (`#020---2026-12-03`). The orchestrator compares it with
  the current UTC date again right before the create command (D6 step 5).
- C7 (a): the four README phrases (zh `:39`, `:43`; EN `:188`, `:192`).
- C8 (a): the notes are zh first, then English.
- C9 (a): the notes give the shared text, the Cowork step and the two
  Claude Code commands with their source and "not tested".
- C10 (a): a lightweight tag and one `gh release create` command; both
  approvals come before it (D6 steps 4 to 7).
- C11 (a): before node G, the user switches the effort of the main
  session to `high` or higher; the floor check of the main session
  confirms it in a later turn (finding DR-003, `reviews/design-round-1.md`).
  Dispatch U did not do or check this.

Issue #126 body: no answer changes rule text, a requirement or the Issue
scope (the rule in section "Cards"), so the body needs no update.

## Slices, review units, graph and dispatch values

Graph: `.dev/issue-126/graph.json`.

| Node | Kind | Content | Review |
| --- | --- | --- | --- |
| DR | review | design review of this plan and the cards | deep (`dev-reviewer`, role `review-deep`) and security (`dev-security-reviewer`, role `review-security`), before node U (R-RIG-1, R-REV-6) |
| C | human_gate | cards C1, C2, C3-1, C3-2, C4 to C11 | the user |
| U | docs | the release text of `v0.2.0`: `CHANGELOG.md`, `README.md`, `.dev/followups.md` (FU-067, FU-027), `.dev/issue-126/release-notes-v0.2.0.md` | node R |
| R | review | deep review and Security Diff Scan of node U; fix rounds and the narrow confirmation (R-REV-4) | `review-deep` and `review-security` |
| G | gate | completeness checks; R-REV-9 commit scan; commit; push scan; push; PR text scan; PR with `Part of #126`; merge card with the full notes text. Texts written as files by `dev-implementer` while the main session is below the floor; the runner of the commit, the push and the PR per card C11 | `dev-gate`; R-REV-9 scans (role `scan`) |
| H | human_gate | merge (orchestrator session, after its own floor check): Merge Review, security review of the head, merge readiness scan (read back), merge | orchestrator session and the user |
| T | human_gate | tag and Release (orchestrator session, after its own floor check): D6 steps 2 to 10; close Issue #126 | orchestrator session and the user |

Review units: node U is one slice and one review unit (plan judgment;
the design review may split it). Reason: all four files are the release
text of one release and refer to each other; the main check of the notes
(no drift from the section) needs the section and the notes in one
review; the Issue #114 precedent reviewed records, README and CHANGELOG
in one unit (U1 of `.dev/issue-114/graph.json`). Fake-edge test: U
consumes the card answers; R consumes the U diff; G consumes the reviewed
candidate; H consumes the PR and the merge card; T consumes `M`.

Nodes H and T run in the orchestrator session, not in this session. Their
status stays `planned` here.

Dispatch values (R-DEL-2; the configuration file at the base):
`review-deep`, `review-security` and `scan`: `opus` / `xhigh`; node U,
the fix rounds, the card answers and each text of node G while the
floor check of the main session does not pass: `dev-implementer`,
`opus` / `xhigh` (the main session is below the floor). Both values are
passed in each dispatch. This session reads back
none of these dispatches; their `recorded` value is `unknown` with the
case `not read back`. The orchestrator session reads back the Merge
Review, each security review that the head needs at the merge and the
merge readiness scan (R-DEL-2 Read-back; node H).

Before each review and scan: the check of R-REV-1 and the CB-4 commands
in the same Bash command, at the top level of the worktree; the CB-4
commands again after the review.

## Completeness checks (dev-plan step 6)

Value rule: each string below is not empty, holds only printable
characters, and has no `'`, `\`, line break or Unicode format character
(checked in this text). The base ID above matches `[0-9a-f]{40}`. The
requirements folder is `docs/requirements` (no `requirements_dir` in
`.dev/config.json`).

When: before the commit, after the content is staged and before the
R-REV-9 commit scan, from the top of the worktree (`git rev-parse
--show-prefix` prints an empty line). Each command runs alone:

```bash
git --no-replace-objects --literal-pathspecs -c core.quotePath=false grep --cached -c -F -i -e '<string>' --
```

Exit 0: hits; exit 1: no hit; another exit code: the check did not run.
The plan then records one row per file with hits (path, count,
disposition `changed`, `noted` or `historical`, reason); no rows for
`.dev/issue-126/`.

Search list:

| ID | String | Why |
| --- | --- | --- |
| K1 | `FU-067` | changed row |
| K2 | `FU-027` | changed row |
| K3 | `MR125-01` | finding closed by this change |
| K4 | `engineering-workflow-core#40` | changed fact (answered) |
| K5 | `engineering-workflow-core#41` | new fact |
| K6 | `DL-049` | the release text states that its item (2) may relax the pinned Core |
| K7 | `Reading A` | the #40 term |
| K8 | `workflow.md:57` | the Core line that DL-049 reads |
| K9 | `Unreleased` | renamed section |
| K10 | `0.2.0` | new version |
| K11 | `v0.1.0` | new README names |
| K12 | `d986e57` | the `v0.1.0` commit |
| K13 | `this release` | changed wording |
| K14 | `release commit` | changed wording |
| K15 | `這次 release` | changed wording (zh) |
| K16 | `release 的 commit` | changed wording (zh) |
| K17 | `first tagged release` | header and REQ-018 stay true |

Baseline at the base (index = base tree, 2026-12-03; for information
only; the rows of the check come from the run before the commit). Hits
outside the `.dev/issue-<n>/` folders of earlier Issues (those are
historical records):

- K1: `.dev/followups.md` 3, `CHANGELOG.md` 1. K2: `.dev/followups.md`
  2, `CHANGELOG.md` 7, REQ-026 5, `log.md` 5. K3: none. K4:
  `.dev/followups.md` 1, `CHANGELOG.md` 1. K5: none. K6:
  `.dev/followups.md` 1, `CHANGELOG.md` 4, `docs/design-proposal.md` 4,
  REQ-009 1, REQ-011 1, REQ-012 1, `skills/dev-core/deltas.md` 2,
  `skills/dev-core/source-map.md` 1, `tests/test_rule_slimming.py` 1.
  K7 (`-i`): `.dev/followups.md` 1, `CHANGELOG.md` 1,
  `docs/design-proposal.md` 3, REQ-025 1, `skills/dev-core/SKILL.md` 1,
  `deltas.md` 2, `skills/dev-core/references/model-effort-readback.md`
  1, and three files under `vendor/`. With `-i` the string also matches
  other words (`git grep --cached -o -i -E 'reading a[a-z]*'`: "reading
  and", "reading against", "reading aid", "reading applies", "reading
  apply", "Reading a"); the case-sensitive "Reading A" is only in
  `.dev/followups.md` (FU-067) and `CHANGELOG.md` (`[0.1.0]`) outside the
  earlier Issue folders (finding DR-005). K8: `CHANGELOG.md` 1,
  `deltas.md` 1. K9: `CHANGELOG.md` 3, REQ-018 1, REQ-020 1, REQ-031 1,
  `log.md` 2, two files under `vendor/`. K10: files under `vendor/`
  only. K11: `CHANGELOG.md` 3, `README.md` 2, REQ-030 1, REQ-031 1, files
  under `vendor/`. K12: `.dev/followups.md` 1, `CHANGELOG.md` 3,
  `README.md` 2. K13: `CHANGELOG.md` 2 (both in `[0.1.0]`), files under
  `vendor/`. K14: `.dev/followups.md` 1, `README.md` 2. K15:
  `README.md` 1. K16: `README.md` 2. K17: `.dev/followups.md` 3,
  `CHANGELOG.md` 2, REQ-018 2, `log.md` 1.
- Expected dispositions: `README.md` K13 to K16 `changed` (card C7);
  `CHANGELOG.md` K13 in `[0.1.0]` `historical` (the `[0.2.0]` lead
  supersedes); DL-049 and `workflow.md:57` in `skills/dev-core/`
  `noted` (rule text out of scope; the `[0.2.0]` lead and FU-067 state
  that DL-049 item (2) may relax the pinned Core); K7 hits other than
  `.dev/followups.md` and `CHANGELOG.md` `noted` (other words that `-i`
  matches, not the #40 term); REQ-018 `:32` and REQ-020 `:50` K9 `noted`
  (they record the `[0.1.0]` rename; still true).
- Reading results (a line break or another phrase hides these from the
  search list; finding DR-006): `CHANGELOG.md:22-23` "did not move to
  the release / commit `d986e57`" (the phrase is split by a line break)
  `noted`: it names `d986e57`, and the entries keep their text (Issue
  #126, Scope); FU-027 (`.dev/followups.md:39`) "did not get the release
  commit" `historical` (an earlier Status part about `v0.1.0`); FU-069
  (`:80`) item (5) "after the release" `historical` (it means `v0.1.0`).
  The check before the commit reads these places again.

Co-change rules:

1. No requirement file changes in the plan. Before the commit, the main
   agent runs both commands of `dev-plan` step 6 rule 1 on
   `docs/requirements` (exit 0 each). Expected: empty output. A card
   answer that changes a requirement file adds a `log.md` row in the same
   node.
2. The records that list the decisions of this change: this plan
   (section "Card answers", added after the answers), the answer lines of
   `cards-1.md`, the Issue #126 entry of `CHANGELOG.md`, the FU-067 row
   (cards C3-1 and C3-2) and the design review records (the disposition
   of DR-001 by card C2 and of DR-003 by card C11). Each quotes the
   user's answer. The reviewer checks
   this by reading.

Results (dispatch U, 2026-12-03). Deviation: dispatch U stages nothing
(no write to the index), so it ran the search list on the working tree:
the same command without `--cached`. Tracked files only; the untracked
`.dev/issue-126/` gets no rows. Every string exited 0. The main agent
runs the commands again with `--cached` after it stages the content and
before the R-REV-9 commit scan. `README.md` has no hit for K13 to K16
now (changed by card C7 (a)).

| ID | Path | Count | Disposition | Reason |
| --- | --- | --- | --- | --- |
| K1 | `.dev/followups.md` | 3 | changed | the FU-067 Status cell (cards C3-1 (a), C3-2 (a)); the rows that point to FU-067 stay true |
| K1 | `CHANGELOG.md` | 4 | changed | the `[0.2.0]` lead and the Issue #126 entry; the `[0.1.0]` line is historical, the `[0.2.0]` lead supersedes it |
| K1 | `.dev/issue-114/cards-1.md` 1, `.dev/issue-114/reviews/design-round-1.md` 1 | 2 | historical | records of earlier Issues; the records of this change supersede them where they differ |
| K2 | `.dev/followups.md` | 2 | changed | the FU-027 row gets the MR125-01 quotes; the other row stays true |
| K2 | `CHANGELOG.md` | 8 | changed | the Issue #126 entry; the other entries keep their text (Issue #126 Scope) |
| K2 | `docs/requirements/REQ-026-lessons-skill.md` | 5 | noted | requirement text unchanged; FU-027 is Done since Issue #120, still true |
| K2 | `docs/requirements/log.md` | 5 | noted | append-only log rows of Issue #120, still true |
| K2 | `.dev/issue-114/cards-1.md` 9, `.dev/issue-114/graph.json` 2, `.dev/issue-114/plan.md` 19, `.dev/issue-114/reviews/design-round-1.md` 1, `.dev/issue-114/reviews/impl-u1-round-1.md` 2, `.dev/issue-119/cards-1.md` 15, `.dev/issue-119/graph.json` 4, `.dev/issue-119/plan.md` 34, `.dev/issue-120/cards-1.md` 23, `.dev/issue-120/cards-2.md` 4, `.dev/issue-120/cards-3.md` 7, `.dev/issue-120/plan.md` 135, `.dev/issue-120/reviews/design-round-1.md` 1, `.dev/issue-120/reviews/impl-round-2.md` 2, `.dev/issue-122/plan.md` 12, `.dev/issue-57-d019-pr4/events.jsonl` 1 | 271 | historical | records of earlier Issues; the records of this change supersede them where they differ |
| K3 | `.dev/followups.md` | 1 | changed | FU-027 row names MR125-01 |
| K3 | `CHANGELOG.md` | 1 | changed | the Issue #126 entry names MR125-01 |
| K4 | `.dev/followups.md` | 1 | changed | the FU-067 Status cell records the #41 answer; the trigger cell is older text, and the Status says so |
| K4 | `CHANGELOG.md` | 3 | changed | the `[0.2.0]` lead and the Issue #126 entry; the `[0.1.0]` bullet is historical, the `[0.2.0]` lead supersedes it |
| K4 | `.dev/issue-114/cards-1.md` 1, `.dev/issue-114/plan.md` 3, `.dev/issue-114/reviews/design-round-1.md` 1 | 5 | historical | records of earlier Issues; the records of this change supersede them where they differ |
| K5 | `.dev/followups.md` | 1 | changed | new fact in the FU-067 Status cell |
| K5 | `CHANGELOG.md` | 3 | changed | new fact in the `[0.2.0]` lead and the Issue #126 entry |
| K6 | `.dev/followups.md` | 1 | changed | the FU-067 Status cell states that DL-049 item (2) may relax the pinned Core |
| K6 | `CHANGELOG.md` | 10 | changed | the `[0.2.0]` lead and the Issue #126 entry; the older entries keep their text |
| K6 | `docs/design-proposal.md` | 4 | noted | design history; DL-049 does not change (card C2 (a)) |
| K6 | `docs/requirements/REQ-009-subagent-model-effort.md` | 1 | noted | requirement unchanged; DL-049 unchanged (card C2 (a)) |
| K6 | `docs/requirements/REQ-011-security-review-before-commit-push.md` | 1 | noted | requirement unchanged; DL-049 unchanged (card C2 (a)) |
| K6 | `docs/requirements/REQ-012-review-convergence.md` | 1 | noted | requirement unchanged; DL-049 unchanged (card C2 (a)) |
| K6 | `skills/dev-core/deltas.md` | 2 | noted | rule text out of scope (Issue #126 Scope, Out); the `[0.2.0]` lead and FU-067 state the possible relaxation |
| K6 | `skills/dev-core/source-map.md` | 1 | noted | rule map out of scope; DL-049 unchanged |
| K6 | `tests/test_rule_slimming.py` | 1 | noted | test of the rule text, which does not change |
| K6 | `.dev/issue-104/cards-1.md` 2, `.dev/issue-104/plan.md` 5, `.dev/issue-104/reviews/design-round-1.md` 2, `.dev/issue-106/plan.md` 4, `.dev/issue-106/reviews/design-round-1.md` 2, `.dev/issue-106/reviews/pr2-round-1.md` 1, `.dev/issue-114/cards-1.md` 2, `.dev/issue-114/plan.md` 2, `.dev/issue-114/reviews/design-round-1.md` 1 | 21 | historical | records of earlier Issues; the records of this change supersede them where they differ |
| K7 | `.dev/followups.md` | 1 | changed | the FU-067 row: trigger cell (older text) and the Status cell |
| K7 | `CHANGELOG.md` | 1 | historical | the `[0.1.0]` #40 bullet; the `[0.2.0]` lead supersedes it |
| K7 | `docs/design-proposal.md` | 3 | noted | with `-i` the string matches other words ("reading a…"), not the #40 term; the text does not change |
| K7 | `docs/requirements/REQ-025-on-demand-core-loading.md` | 1 | noted | with `-i` the string matches other words ("reading a…"), not the #40 term; the text does not change |
| K7 | `skills/dev-core/SKILL.md` | 1 | noted | with `-i` the string matches other words ("reading a…"), not the #40 term; the text does not change |
| K7 | `skills/dev-core/deltas.md` | 2 | noted | with `-i` the string matches other words ("reading a…"), not the #40 term; the text does not change |
| K7 | `skills/dev-core/references/model-effort-readback.md` | 1 | noted | with `-i` the string matches other words ("reading a…"), not the #40 term; the text does not change |
| K7 | 3 files under `vendor/` (3 lines) | 3 | noted | vendored Core and tool text; out of scope (Issue #126 Scope, Out: no Core pin change) |
| K7 | `.dev/issue-101/reviews/impl-u1-nc1.md` 1, `.dev/issue-101/reviews/impl-u2-round-1.md` 1, `.dev/issue-104/reviews/design-round-1.md` 1, `.dev/issue-114/cards-1.md` 2, `.dev/issue-114/plan.md` 2, `.dev/issue-114/reviews/design-round-1.md` 1, `.dev/issue-114/reviews/impl-u1-round-1.md` 2, `.dev/issue-122/plan.md` 1, `.dev/issue-40-fu011/graph.json` 1 | 12 | historical | records of earlier Issues; the records of this change supersede them where they differ |
| K8 | `CHANGELOG.md` | 1 | historical | the `[0.1.0]` #40 bullet; the `[0.2.0]` lead supersedes it |
| K8 | `skills/dev-core/deltas.md` | 1 | noted | DL-049 text out of scope; the `[0.2.0]` lead and FU-067 state the possible relaxation |
| K8 | `.dev/issue-114/cards-1.md` 1, `.dev/issue-114/plan.md` 2 | 3 | historical | records of earlier Issues; the records of this change supersede them where they differ |
| K9 | `CHANGELOG.md` | 3 | changed | the heading is now `[0.2.0]`; the header sentence on the next `[Unreleased]` stays true (D2); the Issue #126 entry names the rename; the Issue #114 entry is historical |
| K9 | `docs/requirements/REQ-018-changelog.md` | 1 | noted | records the `[0.1.0]` rename and says the next change adds `[Unreleased]` again; still true |
| K9 | `docs/requirements/REQ-020-minimal-ci.md` | 1 | noted | records the `[0.1.0]` rename; still true |
| K9 | `docs/requirements/REQ-031-release-policy.md` | 1 | noted | the assessment input names the `[Unreleased]` section in general; still true |
| K9 | `docs/requirements/log.md` | 2 | noted | append-only rows of Issue #114 |
| K9 | 2 files under `vendor/` (4 lines) | 4 | noted | vendored Core and tool text; out of scope (Issue #126 Scope, Out: no Core pin change) |
| K9 | `.dev/issue-106/plan.md` 1, `.dev/issue-114/plan.md` 10, `.dev/issue-114/reviews/design-round-1.md` 1, `.dev/issue-115/plan.md` 1, `.dev/issue-119/graph.json` 1, `.dev/issue-119/plan.md` 3, `.dev/issue-120/cards-1.md` 1, `.dev/issue-120/plan.md` 16, `.dev/issue-120/reviews/design-round-1.md` 1, `.dev/issue-8-decisions-changelog-core-feedback/graph.json` 1 | 36 | historical | records of earlier Issues; the records of this change supersede them where they differ |
| K10 | `.dev/followups.md` | 1 | changed | the FU-067 Status cell (next step after the `v0.2.0` release) |
| K10 | `CHANGELOG.md` | 5 | changed | the new `[0.2.0]` section |
| K10 | 9 files under `vendor/` (25 lines) | 25 | noted | vendored Core and tool text; out of scope (Issue #126 Scope, Out: no Core pin change) |
| K10 | `.dev/issue-106/plan.md` 1, `.dev/issue-120/cards-1.md` 2, `.dev/issue-120/plan.md` 3 | 6 | historical | records of earlier Issues; the records of this change supersede them where they differ |
| K11 | `CHANGELOG.md` | 5 | changed | the `[0.2.0]` lead and the Issue #126 entry; the other hits name the existing tag, still true |
| K11 | `README.md` | 6 | changed | card C7 (a) names `v0.1.0` at four places; the example at the version lines stays true |
| K11 | `docs/requirements/REQ-030-plugin-version-policy.md` | 1 | noted | `v0.1.0` as an example of a tag; still true |
| K11 | `docs/requirements/REQ-031-release-policy.md` | 1 | noted | the notes of `v0.1.0` before item 4; still true |
| K11 | 6 files under `vendor/` (30 lines) | 30 | noted | vendored Core and tool text; out of scope (Issue #126 Scope, Out: no Core pin change) |
| K11 | `.dev/issue-114/cards-1.md` 8, `.dev/issue-114/graph.json` 1, `.dev/issue-114/plan.md` 11, `.dev/issue-114/reviews/impl-u1-round-1.md` 1, `.dev/issue-120/cards-1.md` 10, `.dev/issue-120/cards-3.md` 1, `.dev/issue-120/plan.md` 24, `.dev/issue-120/reviews/design-round-1.md` 4, `.dev/issue-120/reviews/design-round-2.md` 2, `.dev/issue-120/reviews/impl-round-2.md` 1 | 63 | historical | records of earlier Issues; the records of this change supersede them where they differ |
| K12 | `.dev/followups.md` | 1 | noted | the FU-069 row records earlier test facts; still true |
| K12 | `CHANGELOG.md` | 3 | noted | the entries keep their text (Issue #126 Scope); the facts stay true |
| K12 | `README.md` | 4 | changed | card C7 (a): `d986e57` is now named as the `v0.1.0` commit |
| K12 | `.dev/issue-119/cards-1.md` 2, `.dev/issue-119/plan.md` 2, `.dev/issue-120/cards-1.md` 1, `.dev/issue-120/plan.md` 4, `.dev/issue-120/reviews/design-round-1.md` 2, `.dev/issue-120/reviews/design-round-2.md` 1, `.dev/issue-122/plan.md` 1 | 13 | historical | records of earlier Issues; the records of this change supersede them where they differ |
| K13 | `CHANGELOG.md` | 6 | changed | the new hits in `[0.2.0]` mean `v0.2.0`; the Issue #126 entry quotes the old README wording; the two `[0.1.0]` hits are historical and mean `v0.1.0` |
| K13 | 4 files under `vendor/` (8 lines) | 8 | noted | vendored Core and tool text; out of scope (Issue #126 Scope, Out: no Core pin change) |
| K13 | `.dev/issue-114/plan.md` 1 | 1 | historical | records of earlier Issues; the records of this change supersede them where they differ |
| K14 | `.dev/followups.md` | 1 | historical | FU-027, an earlier Status part about `v0.1.0` |
| K14 | `CHANGELOG.md` | 1 | changed | the Issue #126 entry quotes the old README wording |
| K14 | `.dev/issue-114/reviews/impl-u1-round-1.md` 2 | 2 | historical | records of earlier Issues; the records of this change supersede them where they differ |
| K15 | `.dev/issue-114/cards-1.md` 1 | 1 | historical | records of earlier Issues; the records of this change supersede them where they differ |
| K16 | `.dev/issue-119/cards-1.md` 1 | 1 | historical | records of earlier Issues; the records of this change supersede them where they differ |
| K17 | `.dev/followups.md` | 3 | noted | `v0.1.0` is the first tagged release; still true |
| K17 | `CHANGELOG.md` | 2 | noted | the header and the `[0.1.0]` lead; still true (D2) |
| K17 | `docs/requirements/REQ-018-changelog.md` | 2 | noted | `[0.1.0]` is the first tagged release; still true |
| K17 | `docs/requirements/log.md` | 1 | noted | append-only row of Issue #114 |
| K17 | `.dev/issue-114/graph.json` 1, `.dev/issue-114/plan.md` 9, `.dev/issue-114/reviews/design-round-1.md` 1, `.dev/issue-120/plan.md` 1, `.dev/issue-8-decisions-changelog-core-feedback/reviews/round-1.md` 1 | 13 | historical | records of earlier Issues; the records of this change supersede them where they differ |

Reading results (finding DR-006): the Issue #119 entry of `CHANGELOG.md`
still splits "the release / commit `d986e57`" by a line break: `noted`
(the entries keep their text). FU-027 "did not get the release commit"
and FU-069 item (5) "after the release": `historical` (they mean
`v0.1.0`).

Co-change rule 1 (dispatch U, working tree, the two commands without
`--cached`): `git … diff … --name-only -- 'docs/requirements'` exit 0,
empty output; `git … diff … -U0 -- 'docs/requirements/log.md'` exit 0,
empty output. No requirement file changes. Co-change rule 2: the answer
is quoted in this plan (section "Card answers"), the answer lines of
`cards-1.md`, the Issue #126 entry of `CHANGELOG.md`, the FU-067 row and
`reviews/design-round-1.md` (rows DR-001 and DR-003).

Node G run (main agent, 2026-12-03, after `git add` of the change and
before the R-REV-9 commit scan; top of the worktree, `git rev-parse
--show-prefix` prints an empty line): K1 to K17 with `grep --cached`,
each command alone, exit 0 each. The per-file counts outside
`.dev/issue-126/` equal the rows above; the `vendor/` rows are totals
(K7 3, K9 4, K10 25, K11 30, K13 8), equal too. Co-change rule 1 with
`--cached`: both commands exit 0, empty output.

## Verification

- Node U: `bash scripts/validate.sh` (exit 0); `graph.py validate
  .dev/issue-126/graph.json` (the `dev-plan` script); the completeness
  checks above. Results of dispatch U: see its receipt and the results
  under "Completeness checks".
- Node R: the reviewers read the diff of node U against this plan, the
  card answers, the Issue and the requirements.
- Node T: the checks of D6 step 5 and the read-back of D6 step 7.
- Dispatches P1 to P4: see their receipts (`bash scripts/validate.sh`,
  `graph.py validate`).

## Review record

- Design review round 1 (node DR; deep and security):
  `.dev/issue-126/reviews/design-round-1.md`. Findings DR-001 to DR-006
  and DRS-001 to DRS-010; DR-001 and DR-003 wait for cards C2 and C11;
  the other findings are fixed in this plan and the cards (dispatch P2).
- Design review round 2 (narrow confirmation; deep and security):
  `.dev/issue-126/reviews/design-round-2.md`. Round-1 fixes confirmed,
  except the gaps DR2-001 to DR2-005 and DRS2-001 to DRS2-002, fixed in
  dispatch P3; the R-VER-2 re-evaluation of the pre-create checks is in
  that record.
- Design review round 3 (narrow confirmation; deep and security):
  `.dev/issue-126/reviews/design-round-3.md`. No MUST-FIX. Gaps DR3-001
  to DR3-005 and DRS3-001 to DRS3-006, fixed in dispatch P4; DRS3-001 and
  DRS3-002 are fixed by deletion (the R-VER-2 re-evaluation in that
  record: D6 steps 4 to 7 and node T give a procedure only for card C10
  (a)). No other confirmation round comes before the cards. Node R
  confirms the round-3 fixes before any commit or push (R-REV-4; brief
  P4). Dispatch R-fix added the severities and the summaries from the
  round-3 reviewers' reports, relayed by the main agent.
- Implementation review round 1 (node R; deep review and Security Diff
  Scan): `.dev/issue-126/reviews/impl-round-1.md`. Deep review: no
  finding; the round-3 design fixes confirmed. Security Diff Scan:
  IS-001 (`SHOULD-FIX`), fixed in dispatch R-fix (D6 steps 5 and 7, the
  DoD row "Issue Done when 1", node T); the R-VER-2 note is in that
  record. The narrow confirmation of the fix (R-REV-4) passed with no
  finding (`dev-security-reviewer`, `opus` / `xhigh`, recorded
  `unknown`, case `not read back`).

## Source trace (dev-plan step 2)

No rule sentence or requirement comes from a user decision in this plan.
Trace from the card answers (「全部照建議」, 2026-12-03) to the record
sentences:

- C1 (a), C6 (a): the heading `## [0.2.0] - 2026-12-03` of
  `CHANGELOG.md`; the notes link anchor.
- C2 (a), C4 (a): the `[0.2.0]` lead (all five known limits; item 4 is
  the C2 (a) version); the sentence "The user explicitly accepted this
  risk (card C2 (a)): …" of the Issue #126 entry; the notes, Known
  limits, item 4.
- C3-1 (a), C3-2 (a): the FU-067 Status cell of `.dev/followups.md`.
- C5 (a): no `### Added`; the three older entries unchanged.
- C7 (a): `README.md` zh `:39`, `:43` and EN `:188`, `:192`.
- C8 (a), C9 (a): `.dev/issue-126/release-notes-v0.2.0.md` (order and
  the section 「升級」 / "Upgrade").
- C10 (a), C11 (a): no file of node U; D6 and node G.
- MR125-01 (no card): the FU-027 row (D4 text).

## Open questions

- The cards are answered (section "Card answers"). Before node G: the
  effort switch of card C11 (a) and the floor check of the main session.
- Follow-up candidate (no card; outside the Issue #126 scope): Core #41
  also closed `engineering-workflow-core#38` (the reviewer route), and
  `docs/core-feedback.md` has no row for Core #38 or #40. Card C3-2 (a)
  puts the #40 follow-up into a new Issue; whether that Issue also covers
  #38 and the `docs/core-feedback.md` rows is a later decision.
- Follow-up candidate (no card; a limit of the pack): the R-REV-9 `awk`
  line check does not match a home path joined with hyphens (design
  review round 1, residual risk).
