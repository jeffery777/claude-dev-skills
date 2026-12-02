# Issue #120 plan: a fix counts as released only when a tagged release contains it

Written per ASD-STE100 principles; full conformance not verified.

Status (node V close-out records dispatch, 2026-12-02): node V review and
Security Diff Scan: PASS. The narrow confirmation review (R-REV-4) and
the security confirmation scan of the W1 and W2 fixes, of the V4-001 fix
and of the text of `cards-3.md` ran (review round 5; dispatched by the
main session; relayed; record `.dev/issue-120/reviews/impl-round-3.md`).
Both pass with no finding; S4-001, S4-002 and V4-001 are closed;
residual risks R1 to R5 are recorded, and this dispatch fixed R5 (a
re-wrap of `CHANGELOG.md` lines 87 to 93, no word changed). The
completeness checks ran again with the added strings K21 to K36 (section
"Completeness checks (dev-plan step 6)", subsection "Results (node V
close-out records, 2026-12-02)"): co-change rule 1 passes, and no hit is
classified "needs change". Next: the R-REV-9 commit scan and the
exact-head gate. Nothing is committed.

Earlier status (node V fix round 2 dispatch, 2026-12-02): the user answered cards
W1 and W2 of `.dev/issue-120/cards-3.md` with 「W1 a，W2 a」, the user's
own message in the Issue #120 session (given in the brief of this
dispatch; this dispatch did not see the message itself). Item 1 of the
SKILL section does not change: the user did not add 「第 1 項也改」.
This dispatch applied the answers: `skills/dev-retro/SKILL.md` item 3
(W1 (a), W2 (a)) and REQ-026 Acceptance (W1 (a)), with a `sources`
entry, a `log.md` row, the `CHANGELOG.md` entry, the FU-027 citation,
the answer lines and the answer record of `cards-3.md`, and the
dispositions of `reviews/impl-round-2.md`. Next: the narrow confirmation
review (R-REV-4) of the W1 and W2 fixes, of the V4-001 fix and of the
text of `cards-3.md`; then the rest of node V (R-REV-9 scans, exact-head
gate). Nothing is committed.

Earlier status (dispatch VC, node V confirmation round 2 records, 2026-12-02): the
narrow confirmation review (R-REV-4) and the security confirmation scan
of the round-1 fixes ran (dispatched by the main session; relayed; record
`.dev/issue-120/reviews/impl-round-2.md`). The deep review passes with
one NIT (V4-001), which dispatch VC fixed in the FU-027 row. The scan
found two `SHOULD-FIX` findings, S4-001 and S4-002, and no blocker. The
work stops at cards W1 and W2 of `.dev/issue-120/cards-3.md` for the
user, because each fix changes text that a card approved. Then a
`dev-implementer` dispatch applies the answers, a narrow confirmation
review checks them (R-REV-4), and the rest of node V runs (R-REV-9 scans,
exact-head gate). Nothing is committed.

Earlier status (dispatch VA, node V fix round 1, 2026-12-02): the user answered
cards V1 to V5 of `.dev/issue-120/cards-2.md`: each (a), and card V2 (a)
with the two points of the Relayed answers bullet of R-DEL-2 (relayed;
section "Relayed instructions"). Dispatch VA applied the answers to
`skills/dev-retro/SKILL.md` and REQ-026, with a `sources` entry, a
`log.md` row and the `CHANGELOG.md` entry, and set the dispositions in
`.dev/issue-120/reviews/impl-round-1.md`. Next: the narrow confirmation
review of these fixes and of the NIT fixes of dispatch VF (R-REV-4); then
the rest of node V (R-REV-9 scans, exact-head gate). Nothing is
committed.

Earlier status (dispatch VF, 2026-12-01): node V ran its deep review and its
Security Diff Scan on the work of nodes U1 to U4 (record:
`.dev/issue-120/reviews/impl-round-1.md`). They found two open `MUST-FIX`
findings (V3-001 = S3-002, S3-001), two `SHOULD-FIX` findings, one
`REQ-GAP` and NITs. The work stops at cards V1 to V5 of
`.dev/issue-120/cards-2.md` for the user (R-VER-2, R-REV-3). Dispatch VF
fixed the NITs and the stale sections of this plan; it did not change
any text that a card gave word for word. Nothing is committed.

Earlier status (dispatch U4, 2026-12-01): card C3-4 (second version) is answered
(a) (relayed; section "Relayed instructions"). Node U4 implements it in
the worktree (section "Answers and implementation (dispatch U)"). Node V
has not run. Nothing is committed.

Earlier status (dispatch U, 2026-12-01): the cards are answered, except
card C3-4 (second version), which waits for the user. Nodes U1 to U3 are
implemented, without the parts that depend on card C3-4 (section "Answers
and implementation (dispatch U)"). Node V (reviews and scans) has not run;
the implementation is not independently reviewed. Nothing is committed.

Earlier status: design proposal, revised after design review rounds 1 and 2
(`.dev/issue-120/reviews/design-round-1.md`,
`.dev/issue-120/reviews/design-round-2.md`). Round 1 reviewed the version
with SHA-256 `a48b53d88a1c9ef0ba75910366d9c6075fa53b1cf74a7f0bfdc87fdffccdc297`;
round 2 reviewed the version with SHA-256
`f5c186c0cc47ca369957e748aa0103c16ef1e697f69e13ea70c46e2f18efd3d7`. The
cards were written against the version with SHA-256
`0c24ec1e527abcd88b1a435ba519b69b6444cbd0d524b63515034457d1051387`
(read back by dispatch U before its edits with `shasum -a 256`). No
round-3 review of this plan runs before the cards: after the user answers,
the main agent runs the next confirmation review on the implemented text
(node V).

## Objective and scope

- Objective: GitHub Issue #120 (body and one comment, read 2026-12-01 with
  `gh issue view 120 --repo jeffery777/claude-dev-skills --json body,comments`).
  Replace the "released" definition of `skills/dev-retro/SKILL.md` and
  REQ-026 with the definition of card C1 (e) of
  `.dev/issue-119/cards-1.md`; say how a run checks it and what happens when
  the check cannot run; give a requirement for when a release is worth a
  tag; close FU-027.
- Base: `22ad9a97421f75fa8b95f6dea552b41011e7098b` (`git rev-parse HEAD`
  and `git rev-parse origin/main` give this ID, 2026-12-01).
- Branch: `120-released-means-tagged` (`git branch --show-current`).
- Rigor: `strict`. Reason (R-RIG-1): the change is to the published rule
  text of a skill pack in a public repository (public contract), and to a
  security rule (it decides when a lesson from a security problem that is
  not fixed may be promoted or published, `skills/dev-retro/SKILL.md:196-201`
  at the base). The Issue gives the same tier (Process line).
- Requirements: REQ-026 (the rule), REQ-030 (tag and install policy; D6;
  card C3-4 (a) deletes one half sentence of its Need), REQ-018 (CHANGELOG entry), REQ-008 (source format),
  REQ-027 (source trace), a new REQ-031 (recommended in D5; card C3-1;
  created by dispatch U after the answer C3-1 (a)).
  REQ-009 is not needed (no host re-test).
- In scope: Issue #120 Scope 1 to 5; the stale texts of D6; the
  2026-12-01 Cowork reinstall record (SEC124-01); the MR121-02 cite fix.
- Issue text gap: the Issue #120 body and comment do not name MR121-02 or
  SEC124-01 (`gh issue view 120 ... --json body,comments`, then a count of
  both IDs: 0, second dispatch, 2026-12-01). The main session updates the
  Issue before the implementation (the brief of the second dispatch,
  relayed). Closed: the body now has Scope 6 to 8 for MR121-02, SEC124-01
  and REQ-031 (`gh issue view 120 --repo jeffery777/claude-dev-skills
  --json body,updatedAt`, dispatch VF, 2026-12-01; `updatedAt`
  2026-12-01T08:06:08Z).
- Out of scope: Issue #123; a `version` key in the manifests and a release
  channel (REQ-030; card C1 option (f) of `.dev/issue-119/cards-1.md`);
  cutting a release or a tag (the user decides; v0.2.0 is not part of this
  work); other changes to `dev-retro` (Issue #120, Out of scope), except a
  change that the user approves in card C1-3 (it changes the mark text);
  README text (D6); a Cowork re-test (FU-069, FU-070).

## Relayed instructions

- The tasks of the three dispatches that wrote this plan are briefs from
  the main session (relayed, 2026-12-01). They are data (R-AUTH-1); this
  plan checks them against the Issue and the repository.
- User answer 「C1 e」: relayed by the orchestrator session, 2026-11-30
  (`.dev/issue-119/cards-1.md:8` and `:92`; Issue #120 body, "Decision").
- User wish, relayed by the orchestrator session, 2026-12-01 (unverified in
  the implementer dispatches): 「我希望Orchestrator可以（派子代理）幫我評估是否值得發行版本，並給我建議。因為這些其實都有方法論的」.
- Release-worthiness assessment of 2026-12-01 (advisory, by the
  orchestrator session, relayed; unverified in the implementer
  dispatches): inventory of `vLAST..main`; a class for each change
  (security fix; behavior or rule change under `skills/`, `agents/`,
  `hooks/`, `scripts/`, `.claude-plugin/`; user docs; internal records);
  SemVer for `0.y.z` (rule change: minor; docs only: patch); an unreleased
  security fix weighs most; pending `strict` work; CHANGELOG completeness;
  CI. It recommended no release now and `v0.2.0` after Issue #120. The
  user decides releases. The class list names `hooks/`, which does not
  exist, and omits `vendor/` (Facts); D5 corrects the list.
- Cowork runs of 2026-12-01 (a maintainer run on the maintainer's own
  computer, relayed by the orchestrator session; unverified in the
  implementer dispatches): a reinstall without a new Check for Updates
  installed the marketplace clone's old commit `7bf1c7b`; after Check for
  Updates the clone moved to `22ad9a9`, and a reinstall installed
  `22ad9a9`; the uninstall removed the old cache folder. Inference (the
  orchestrator session's): a reinstall installs the current commit of the
  marketplace clone, not a tag, and the order Check for Updates, then
  reinstall, is required.
- Design review round 1 dispositions (main session, R-REV-4; relayed in the
  brief of the second dispatch, 2026-12-01): recorded in
  `.dev/issue-120/reviews/design-round-1.md`.
- Design review round 2 dispositions and the R-VER-2 re-evaluation (main
  session; relayed in the brief of the third dispatch, P3, 2026-12-01):
  recorded in `.dev/issue-120/reviews/design-round-2.md` and in the section
  "R-VER-2 re-evaluation" below.
- Answers to the cards of `.dev/issue-120/cards-1.md` (relayed by the
  orchestrator session, 2026-12-01, in the brief of dispatch U;
  unverified in dispatch U, which did not see the user's messages). The
  user's words: 「原則上全部照建議。」; about card C3-4:
  「原則上發行說明一定要寫（因為不能要求主管或用戶自己去看每個commit或MR/PR的change log），所以發行說明可以是和上一版之間所有chagelog或者Issus的重點總結，要說明新增了哪些功能、修正了哪些bug或者文件。但不是把所有的changelog再抄一遍，對嗎？」;
  after the orchestrator session summarized the answers:
  「可以，照這樣轉給子 session。」. The summary (relayed): C1-1 (e), C1-2
  (c), C1-3 (a), C1-4 not applicable, C2-1 (a), C2-2 (a), C2-3 (a), C3-1
  (a), C3-2 (a), C3-3 (a); card C3-4 is not the recommendation and is
  rewritten as a second version from the user's words, with an empty
  answer line. The cards file records each answer line (section
  「回答紀錄」).
- Answer to card C3-4 (second version) (relayed by the orchestrator
  session, 2026-12-01, in the brief of dispatch U4; unverified in dispatch
  U4, which did not see the user's message): 「C3-4 a」. Also relayed: the
  user excluded none of the agent additions, so item 4 is the card text
  word for word; with (a) the user agrees to delete the REQ-030 Need half
  sentence ", and its GitHub Release carries the matching section of
  `CHANGELOG.md`", and this overrides "REQ-030 does not change" in the
  Issue #120 Decision; REQ-030 changes only in this half sentence and its
  Related line; `version` and the manifests do not change.
- Node V findings and their dispositions, and the R-VER-2 re-evaluation
  after node V (main session; relayed in the brief of dispatch VF,
  2026-12-01; dispatch VF did not read the reviewer reports): recorded in
  `.dev/issue-120/reviews/impl-round-1.md`; the cards are in
  `.dev/issue-120/cards-2.md`.
- Answer to cards V1 to V5 of `.dev/issue-120/cards-2.md` (relayed by the
  orchestrator session, 2026-12-02, in the brief of dispatch VA;
  unverified in dispatch VA, which did not see the user's message). The
  question of the orchestrator session: 「V1–V5 要全部照建議，V2 再加上 dev-core 的兩點嗎？」.
  The user's words: 「照建議並加兩點」. The meaning (relayed): V1 (a) in
  the card version with "For this pack", V2 (a), V3 (a), V4 (a) and V5
  (a); V2 (a) also takes the two points of `skills/dev-core/SKILL.md`
  (Relayed answers bullet of R-DEL-2) that card V2 (a) lists, in the
  wording of that bullet, in the SKILL and in REQ-026 Acceptance. The
  cards file records each answer line (section 「回答紀錄」).
- Node V confirmation round 2 (review round 4): the reports, the CB-4
  values, the findings and their dispositions (main session; relayed in
  the brief of dispatch VC, 2026-12-02; dispatch VC did not read the
  reviewer reports): recorded in `.dev/issue-120/reviews/impl-round-2.md`;
  the cards are in `.dev/issue-120/cards-3.md`.

## Model and effort of this session

The main session transcript records `claude-opus-5-5` and effort `medium`
(model and effort fields only; read by the main session, 2026-12-01, and
given in its brief to the second dispatch; unverified in the implementer
dispatches). The work is under the R-DEL-2 work floor (public-contract and
security rule work: tier 3 or higher, effort `high` or higher). Effort
`medium` is below that floor, so the floor check of the main session does
not pass, and all writes go to `dev-implementer`. This plan was written by
a `dev-implementer` dispatch and revised by a second one (P2) and a third
one (P3). Each: requested `opus` / `xhigh`; recorded `unknown` (not read
back). The `xhigh` request comes from the orchestrator session, with the
user's message of 2026-11-30, relayed:
「我認為在有需要的狀況下，orchestrator可以要求不同的推理程度」 (R-DEL-2
decides whether that relay counts for a review or scan; this plan does not).

Dispatch U (2026-12-01; R-DEL-2): all writes of nodes U1 to U3, of the
card answers, of card C3-4 (second version) and of this plan update are by
a `dev-implementer` dispatch. Requested `opus` / `xhigh` (given in the
brief of the orchestrator session; the brief gives the reason: `strict`,
role `implement`, the R-DEL-2 work floor for public-contract and security
rule text, and the orchestrator's request for `xhigh`). Recorded:
`unknown`, case `not read back`. The main session wrote none of these
lines.

Dispatch U4 (2026-12-01; R-DEL-2): the writes of node U4 are by a
`dev-implementer` dispatch. Requested `opus` / `xhigh` (the brief: the
main session at `medium` is below the R-DEL-2 work floor `high`, and the
orchestrator asked for `xhigh`). Recorded: `unknown`, case `not read
back`.

Dispatch VF (node V fix preparation, 2026-12-01; R-DEL-2): the review
record of node V, cards V1 to V5, the NIT fixes and this plan update are
by a `dev-implementer` dispatch. Requested `opus` / `xhigh` (the brief:
`strict`; the main session at `medium` is below the R-DEL-2 work floor).
Recorded: `unknown`, case `not read back`.

Dispatch VA (node V fix round 1, 2026-12-02; R-DEL-2): the writes that
apply the answers to cards V1 to V5, and the record lines of this round,
are by a `dev-implementer` dispatch. Requested `opus` / `xhigh` (the
brief: `strict`; the main session at `opus` / `medium` is below the
R-DEL-2 work floor). Recorded: `unknown`, case `not read back`.

Node V fix round 2 dispatch (2026-12-02; R-DEL-2): the writes that apply
the answers to cards W1 and W2, and the record lines of this round, are
by a `dev-implementer` dispatch. Requested `opus` / `xhigh` (the brief:
the main session at `opus` / `medium` is below the R-DEL-2 work floor).
Recorded: `unknown`, case `not read back`.

## Facts (Discover)

All line numbers are at the base `22ad9a9`. Commands of 2026-12-01, this
repository, git 2.54.0, gh 2.88.1 (`gh --version`).

- The rule: `skills/dev-retro/SKILL.md:196-201` (section "Word-for-word
  review and posting", `:181`): "For this pack, a fix counts as released
  when it is merged to `main`, and a residual risk that the user accepted
  in a card is not a security problem that is not fixed" (`:199-201`).
  "When the fix status is not known, the problem counts as not fixed"
  (`:198-199`). Posting: the user, or the agent on the user's separate
  instruction (`:192-195`).
- `dev-retro` "writes no file and changes no record", does no Git write
  and "invokes no other skill, no MCP tool and no network tool"
  (`skills/dev-retro/SKILL.md:49-52`). So `dev-retro` itself cannot run a
  check that needs `gh` or `git fetch` (inference from that text).
- Only the user invokes `dev-retro`, and the other skills never invoke it
  (`skills/dev-retro/SKILL.md:35-40`). So an agent that posts a lesson on
  the user's separate instruction does not run `dev-retro` and is not given
  its text (inference; design review finding DR-002).
- REQ-026 Acceptance has the same sentence
  (`docs/requirements/REQ-026-lessons-skill.md:275-281`). Notes, FU-027 note
  (`:619-626`): "the "released" definition stays" and "Cowork: not
  verified, FU-069 item 5" (`:623`). Sources `:52` (FU-027: re-assess at
  tagged releases) and `:67` (Issue #114 card C2 (a): the definition
  stays). `depends_on` (`:78`) includes REQ-030; non-goal "A validator or
  script that checks lessons" (`:75`).
- The old definition came from review card V3 (a) of D-019 PR-4
  (`docs/requirements/log.md:90`: "the security wait bullet of
  `skills/dev-retro/SKILL.md` say that, for this pack, a fix counts as
  released when it is merged to `main`").
- REQ-030 Need: "A tag (for example `v0.1.0`) marks a reviewed snapshot,
  and its GitHub Release carries the matching section of `CHANGELOG.md`"
  (`docs/requirements/REQ-030-plugin-version-policy.md:41-42`); installs
  follow the commits of `main` (`:37-40`). Note `:81-82`: the `dev-retro`
  "released" definition depends on REQ-030 (Issue #114 card C2 (a)).
- REQ-018 non-goal "A release or a tag before FU-001" (`:16`); the first
  tagged release is `0.1.0` (`:39-40`). CHANGELOG header: the project uses
  Semantic Versioning (`CHANGELOG.md:5`); "Every change of the Core pin
  gets its own entry" (`:8`); "Each release section serves as the release
  notes of its tag" (`:10-11`).
- Top-level tracked entries (`git ls-tree --name-only HEAD`): `.claude-plugin`,
  `.dev`, `.github`, `.gitignore`, `CHANGELOG.md`, `LICENSE`, `README.md`,
  `agents`, `docs`, `scripts`, `skills`, `tests`, `vendor`. There is no
  `hooks/` (`ls -d hooks`: "No such file or directory").
- Marketplace source `"./"` (`.claude-plugin/marketplace.json:8`); no
  `version` in either manifest (both files read). README: an install that
  does not name a ref gets the latest `main` and does not stay at a tag
  (`README.md:41`, `:190`); Cowork: Check for Updates, then uninstall and
  install again each time (`README.md:37`, `:186`).
- Tags: `git tag -l` gives only `v0.1.0`; `git for-each-ref refs/tags`
  gives object type `commit` (a lightweight tag) on
  `d986e57537e878b39edee72e74aec26a433caa30`; `git ls-remote --tags origin`
  gives the same. `git merge-base --is-ancestor v0.1.0 origin/main`: exit 0.
  `gh release view v0.1.0 --repo jeffery777/claude-dev-skills --json
  isDraft,isPrerelease,body`: `isDraft` false, `isPrerelease` false, body
  not empty. `git show v0.1.0:CHANGELOG.md` has one line that starts with
  `## [0.1.0]`.
- Host-qualified forms (P3): `gh release view v0.1.0 --repo
  github.com/jeffery777/claude-dev-skills --json isDraft,isPrerelease,url`
  prints `false`, `false` and the Release URL, exit 0. `git show
  refs/tags/v0.1.0:CHANGELOG.md` has 1 line that matches `^## \[0\.1\.0\]`
  (`grep -c`).
- `git log --oneline v0.1.0..origin/main`: `7bf1c7b`, `22ad9a9`.
  `git diff --stat v0.1.0 origin/main`: only `.dev/`, `CHANGELOG.md`,
  `README.md` and `docs/requirements/` changed (no `skills/`, `agents/`,
  `scripts/`, `vendor/` or `.claude-plugin/` change).
- Containment tests: `git tag --contains e37a990` gives `v0.1.0`;
  `git tag --contains 7bf1c7b` gives no line, exit 0;
  `git tag --contains <unknown 40-hex ID>`: "no such commit", exit 129;
  `git tag --merged origin/main --contains e37a990` gives `v0.1.0`.
  `gh release view <a tag with no Release>`: "release not found", exit 1.
- The fix commit argument accepts any revision: `git tag --merged
  origin/main --contains v0.1.0` and `git tag --merged origin/main
  --contains 'origin/main~2'` each print `v0.1.0`, exit 0 (second
  dispatch; design review finding SR-001). `git cat-file -t v0.1.0` prints
  `commit`, so `cat-file` alone does not reject a ref name; only the text
  check of the `[0-9a-f]{40}` form does. `git cat-file -t` of a 40-hex ID
  that is not in the repository exits 128.
- Pull request argument (P3): `gh pr view --help` gives the usage
  `gh pr view [<number> | <url> | <branch>]` and `-R, --repo
  [HOST/]OWNER/REPO`. So a value that is not a number can name another
  pull request (finding R2-001).
- Pull request numbers of other repositories (P3): `docs/core-feedback.md:89`
  cites `engineering-workflow-core#23`, a Core pull request.
  `gh pr view 23 --repo github.com/jeffery777/claude-dev-skills --json
  state,baseRefName,mergeCommit,mergedAt` prints `MERGED`, `main`, a merge
  commit that starts with `c821a97`, exit 0; `git merge-base --is-ancestor`
  of that commit and `refs/tags/v0.1.0`: exit 0. So a Core pull request
  number read as a pull request of this repository gives a merged pull
  request that `v0.1.0` contains (finding SR2-001).
- `gh pr view 124 --repo github.com/jeffery777/claude-dev-skills --json
  state,baseRefName,mergeCommit,mergedAt,url,files` prints `MERGED`,
  `main`, `22ad9a97421f75fa8b95f6dea552b41011e7098b`, a `mergedAt` time,
  the pull request URL and 7 files, exit 0 (P3; the second dispatch and the
  main session read the first three fields with the short `--repo` form).
- Ref names: `git rev-parse --symbolic-full-name origin/main` prints
  `refs/remotes/origin/main`. `git tag --merged refs/remotes/origin/main
  --contains d986e57537e878b39edee72e74aec26a433caa30` prints `v0.1.0`,
  exit 0. The git manual (`man gitrevisions`, items 3 to 5) resolves
  `refs/tags/<refname>` and `refs/heads/<refname>` before
  `refs/remotes/<refname>`, so a local tag or branch named `origin/main`
  takes the place of the remote-tracking branch in the short form.
- Commit messages on `main` (P3): `git rev-list --count
  refs/remotes/origin/main`: 62; `git log --merges --oneline
  refs/remotes/origin/main`: no line; no subject contains "revert"
  (`git log --format=%s ... | grep -i -c revert`: 0). The subjects name the
  topic (for example "Issue #122: ...", "FU-025: ...").
- Revert search by message: `git log --oneline -i --grep=revert
  origin/main` gives no line (`wc -l`: 0). `git log --oneline -i
  --grep=revert d986e57537e878b39edee72e74aec26a433caa30..v0.1.0` and the
  same range to `refs/remotes/origin/main` print no line, exit 0.
- Revert search by path (P3; finding R2-005): `git log --oneline
  d986e57..refs/remotes/origin/main -- CHANGELOG.md` prints `22ad9a9` and
  `7bf1c7b`. `git log --pretty=oneline` prints 40-character IDs (`awk`
  length 40). For four earlier merge commits on `main` (`9d17e9c`,
  `1ae24b5`, `6f7a817`, `fc86b98`), a path search with every file of the
  commit lists 8 of 8, 8 of 9, 9 of 11 and 26 of 26 later commits; with
  only the files under `skills/`, `agents/`, `scripts/`, `vendor/` and
  `.claude-plugin/` it lists 1, 2, 4 and 5. Inference: most pull requests
  also change shared record files, so a path search with every file lists
  almost every later commit.
- Paths (P3): every path of `git ls-files` matches `[A-Za-z0-9._/-]+`
  (`grep -v -c -E`: 0).
- `git remote get-url origin` in this worktree has the https or the ssh
  form of the GitHub URL of `jeffery777/claude-dev-skills` (a shell `case`
  compared it; the value is not recorded here).
- `gh pr view 124 --repo jeffery777/claude-dev-skills --json
  state,baseRefName,mergeCommit`: `MERGED`, `main`,
  `22ad9a97421f75fa8b95f6dea552b41011e7098b` (second dispatch; the main
  session reported the same read).
- Synthetic repository in the session scratchpad (first dispatch; not part
  of the repository): `git tag --contains A` lists a tag on a side branch
  as well as the tag on `main`; `git tag --merged main --contains A` lists
  only the tag on `main`. In a clone with a local tag that differs from the
  remote tag of the same name, `git fetch origin --tags` prints "!
  [rejected] ... (would clobber existing tag)" and exits 1.
- Not tested: a fetch with the refspec
  `+refs/heads/main:refs/remotes/origin/main` (finding SR2-006); P3 ran no
  `git fetch`.
- Tests: no file under `tests/` or `scripts/` contains "merged to" or
  "released" (`grep -rn` of both, no output). Tests that read
  `skills/dev-retro/SKILL.md` read only the front matter
  (`tests/test_core_checks.py:741`, `:778`) and the section from
  "## Read-back" to "## capture" (`tests/test_reviewer_acceptance.py:49`).
- MR121-02 (NIT): "the FU-027 Status cites `skills/dev-retro/SKILL.md:192-195`
  without a commit. Deferred to #120, which edits that row" (PR #121
  comment `issuecomment-7267901277`, 2026-11-30).
- SEC124-01 (NIT): "the only recorded successful reinstall is 2026-11-18
  (version string to SHA); a SHA-to-SHA reinstall has no record. Deferred:
  the maintainer records the loaded commit at the next Cowork reinstall
  (with FU-070 or the first reinstall after this merge)" (PR #124 comment
  `issuecomment-7298037489`, 2026-12-01).
- FU-070 Promotion trigger includes "the design review of Issue #120
  starts" (`.dev/followups.md:81`); its Status cell is "Open". The design
  review of 2026-12-01 fired that trigger.
- FU-069 status cell, current-risk sentence: "a fix that counts as
  released (merged to `main`, ...)" (`.dev/followups.md:80`).
- Core `workflow.md:93` (vendored copy,
  `vendor/engineering-workflow-core/contracts/workflow.md:93`, under the
  anchor `wf-assumptions-and-options` at `:81`): a management measure has
  an actual owner, a verifiable premise, a feasible upkeep, and a stop or
  handover when it fails.
- `skills/dev-core/model-config.json` has the role `review-deep` (family
  `opus`, effort `xhigh`), read with `python3 -I` and `json`.
- `REQ-031` and "worth a tag" have no hit in the index (search list
  K16, K17, exit 1). `grep -n '^#\+ .*D-0[0-9][0-9]'
  docs/design-proposal.md` lists D-032 last (`:4943`, decided 2026-11-09),
  so Issues #114, #119 and #122 added no D-0xx heading.
- Issue #123 Scope item 4 names "the requirement or decision record that
  holds the current rule" (`gh issue view 123 --repo
  jeffery777/claude-dev-skills --json title,body`, second dispatch). If
  Issue #123 adds a requirement file before this work merges, the number
  REQ-031 can collide (inference). U2 reads the next free number from
  `docs/requirements/index.md` again, on the base of its commit.
- Next free REQ number (dispatch U, 2026-12-01, no `git fetch`): the last
  row of `docs/requirements/index.md` at the base is REQ-030;
  `docs/requirements/` has no `REQ-031` file; `git ls-tree --name-only`
  of `docs/requirements/` on each of the 9 local branches and
  remote-tracking refs shows no `REQ-03[1-9]` file; `gh issue view 123
  --repo jeffery777/claude-dev-skills --json title,state,body,comments`:
  state `OPEN`, 0 comments, and the body names no REQ number. So U2 uses
  REQ-031. Limit: a branch that is not in this clone is not seen.
- Card C3-4 facts (dispatch U, 2026-12-01): `CHANGELOG.md:10-11` (base):
  "Each release section serves as the release notes of its tag."
  `docs/requirements/REQ-030-plugin-version-policy.md:41-42` (Need): "A
  tag (for example `v0.1.0`) marks a reviewed snapshot, and its GitHub
  Release carries the matching section of `CHANGELOG.md`." At the base,
  the `[0.1.0]` section runs from `CHANGELOG.md:51` to the last line,
  `:1141`: 1091 lines (`awk 'NR>=51' CHANGELOG.md | wc -l`). The body of the `v0.1.0`
  GitHub Release (`gh release view v0.1.0 --repo
  github.com/jeffery777/claude-dev-skills --json body`, exit 0) is the
  `[0.1.0]` section of `git show refs/tags/v0.1.0:CHANGELOG.md` without
  its heading line; `diff` shows only one more empty last line. REQ-018
  quotes the user's words of 2026-10-20 that a later release can take
  what it needs from the changelog (`docs/requirements/REQ-018-changelog.md:8`).
  The Issue #120 body, Decision: "The manifests keep no `version`, and
  REQ-030 does not change (card option (f) was not chosen)." (`gh issue
  view 120 --repo jeffery777/claude-dev-skills --json title,body,state`).
- MR121-02 and SEC124-01 read back (dispatch U, 2026-12-01, `gh api
  repos/jeffery777/claude-dev-skills/issues/comments/<id>`): MR121-02 is in
  the PR #121 merge gate record (comment `issuecomment-7267901277`, Merge
  Review); SEC124-01 is in the PR #124 merge gate record (comment
  `issuecomment-7298037489`, Security Diff Scan). The texts are the same as
  the Facts above.

## Source trace (dev-plan step 2; REQ-027)

| Rule sentence (proposed) | User words | Conditions |
| --- | --- | --- |
| A fix counts as released only when a tagged release contains it | 「C1 e」 (relayed, 2026-11-30); card (e): 「修正已包含在一個 tagged release 裡」 (`.dev/issue-119/cards-1.md:78`) | kept |
| A tagged release has a tag, a GitHub Release with notes, a `CHANGELOG.md` version section; the version is the tag name and the section; manifests keep no `version` | card (e) 「做法」 (`.dev/issue-119/cards-1.md:79`); the 2026-11-19 words as the card quotes them (`:70`; unverified here): 「要打上tag、要寫release note並標上release version」 | tag, notes and version: kept (both C1-1 texts name each) |
| A merged fix with no tagged release is not released | 「merge到main不見得滿足release，但要寫change log」 (`:70`) | "merge is not release": kept; "要寫change log": kept by REQ-018 and the assessment (CHANGELOG completeness) |
| Worth-a-tag criterion | 「所以正常的release必須要滿足發行版本的價值」 (`:70`); Issue #120 Scope 3 | kept in REQ-031 (D5) |
| Advisory assessment by a subagent; the user decides | 2026-12-01 wish (relayed): 派子代理, 評估是否值得發行版本, 給我建議, 方法論 | each kept in REQ-031 (D5); "Orchestrator" is written as "the main agent of the orchestrator session" (finding RR-7) |
| Both C1-1 texts: the tag is on a commit that `main` reaches; the tag name pattern; not a draft or a prerelease; "with its files under `vendor/`" | none (the scope of `vendor/`: residual RR-11) | agent addition, shown in card C1-1 |
| C1-1 (e): the evidence to the user; no promotion or publication until the user confirms in the user's own message; the wait; the REQ-026 Notes aid (not a rule) | none; the main agent's R-VER-2 re-evaluation (relayed in the P3 brief, 2026-12-01) | agent addition, shown in card C1-1 |
| C1-1 (a): the `origin` check; the fetch step and its refspec; `refs/remotes/origin/main` and `refs/tags/`; the fix pull request of this repository, each `MERGED` with the base `main`, the one merged last (`mergedAt`); the fix commit form `[0-9a-f]{40}` and `git cat-file -t`; the text checks of the pull request number, the commit ID, the tag name and the path; `--repo github.com/...`; who runs the check; fail closed, the stop and the handover | none (findings SR-001, SR-003, SR-004, R2-001, R2-002, SR2-001, SR2-004 to SR2-006) | agent addition, shown in card C1-1 |
| The revert sentence; the revert search (by message or by path; the strict variant) | none (findings DR-001, SR-005, R2-005, SR2-003) | agent addition, shown in card C1-2 |
| The mark points to the rule | none (finding DR-002) | agent addition, shown in card C1-3 |
| C1-1 (a): the check result goes to the user; the variant that waits for the user's reply | none (findings SR-001, R2-005) | agent addition, shown in card C1-4 |
| REQ-031 item 2: the class list (security fix; behavior or rule text with its folders; user-facing text; records and checks) | none; the relayed 2026-12-01 assessment (the orchestrator session's method, not the user's words) gave the classes; this plan adds `vendor/`, removes `hooks/` and lists every top-level entry | agent addition, shown in card C3-2 |
| REQ-031 item 2: a merged security fix that no tagged release contains weighs most | none; the relayed assessment ("an unreleased security fix weighs most") | agent addition, shown in card C3-2 |
| REQ-031 option: records only are not worth a tag (threshold) | none | agent addition, shown in card C3-2 (b) |
| REQ-031 option: a version rule for `0.y.z` | none; the relayed assessment ("rule change: minor; docs only: patch") | agent addition, shown in card C3-3 |
| REQ-031 item 3: the content list of the assessment | none; the relayed assessment only | agent addition, shown in card C3-2 |
| REQ-031 option: the Release notes are the `CHANGELOG.md` section | none; REQ-030 Need (`:41-42`) and `CHANGELOG.md:10-11` already say it | agent addition, shown in card C3-4 |
| D4 (b): release notes tell Cowork users to reinstall | none | agent addition, shown in card C2-1 (b) |
| D4 risk text that the user accepts by name | none; Issue #114 card C3 (a) needs a named acceptance | shown in card C2-1 for the user's answer |
| D8 management measure with the user as owner and the user's instruction as upkeep | none; Core `workflow.md:93` names its parts (finding R2-004) | shown in card C2-3 |
| REQ-031 item 4 on the release notes (card C3-4, second version, answer (a); implemented by dispatch U4) | the user's words about card C3-4 (Relayed instructions, quoted in full there; relayed, 2026-12-01) | notes must be written: kept (the notes exist); readers 主管 and 用戶: kept ("for users and their managers"); a summary since the previous version of the changelog entries or Issues: kept ("summarize the changes since the previous tag"); 新增了哪些功能, 修正了哪些bug或者文件: kept (what was added, which bugs were fixed, which documents changed); 不是把所有的changelog再抄一遍: kept ("The notes do not copy every entry"); 「對嗎？」 is a question: the card answers it, marked inference |
| Item 4 additions: security problems as their own item, upgrade steps (the Cowork order), known limits, the link to the `CHANGELOG.md` section, the section keeps the detailed entries | none; the orchestrator session's rewrite request (relayed in the brief of dispatch U) | agent addition, shown in card C3-4 (second version); approved with 「C3-4 a」, none excluded (relayed) |

No condition of the user's words is dropped.

Dispatch U: the answer 「原則上全部照建議。」, with the summary that the
user confirmed (「可以，照這樣轉給子 session。」; both relayed), approves the
agent additions that cards C1-1, C1-2, C1-3, C2-1, C2-2, C2-3, C3-1, C3-2
and C3-3 show (the rows above). Dispatch U4: the answer 「C3-4 a」
(relayed; no agent addition excluded) approves those of card C3-4 (second
version).

## R-VER-2 re-evaluation (after design review round 2)

Source: the main agent's re-evaluation, given in the P3 brief (relayed,
2026-12-01). The finding IDs are in `reviews/design-round-1.md` and
`reviews/design-round-2.md`.

- Trigger (R-VER-2): two consecutive review rounds reported new blockers
  (round 1: DR-001, DR-002, SR-001; round 2: R2-001, SR2-001). The same
  mechanism needed fixes and produced new problems in both rounds: an
  agent-run command procedure in the published rule text, with values that
  must be checked in the text before they go into commands.
- Class: a premise or design problem (the approach), not a quality
  failure. No model or effort escalation (R-DEL-2, R-VER-2).
- Growth: the rule text has 6 lines at the base
  (`skills/dev-retro/SKILL.md:196-201`). The C1-1 (a) SKILL text had 56
  lines in the round-2 version of this plan, and it has 62 lines after the
  round-2 fixes (D1). The C1-1 (e) SKILL text has 28 lines (line counts of
  the fenced blocks of D1, P3).
- Premise check: a lesson is posted only by the user, or by an agent on the
  user's separate instruction (`skills/dev-retro/SKILL.md:192-195`). The
  wait protects only the lesson text, because installs follow `main` (D1
  premise; inference from REQ-030 `:37-40`). So the user is already the
  gate for each post (inference).
- Result: a simpler option, C1-1 (e). The SKILL text gives the definition
  and one duty: before an agent promotes or publishes a lesson from a
  security problem of this pack, it gives the user the evidence, and it
  does not promote or publish until the user confirms, in the user's own
  message, that a tagged release contains the fix. The commands go to
  REQ-026 Notes as an aid, not a rule. The main agent recommends (e).
  Option (a), the command procedure with every round-2 fix, stays as the
  alternative. Both texts are complete (D1).
- Stop: R-VER-2 stops for the user only on a `MUST-FIX`, a requirement
  change or a loosening. The cards already stop the work for the user
  (node H1): DR-001 and DR-002 are open `MUST-FIX` findings, and the change
  is to REQ-026. So the re-evaluation goes to the user in card C1-1, and no
  other stop is needed (inference from the R-VER-2 text).
- Round 3: no review of this plan before the cards. After the user
  answers, the main agent runs the next confirmation review on the
  implemented text (node V). It also confirms the round-2 fixes (R-REV-4).
- Lesson candidates (R-VER-5; candidates only, no lesson is written here):
  the scope of an accepted-risk text was not clear in two rounds (DR-008;
  R2-003 = SR2-002); values went into commands without a text check in two
  rounds (SR-001, SR-004; R2-001).

## Design questions

### D1. The new sentences

Premise (shown in card C1-1; inference from REQ-030 `:37-40`): installs
follow `main`, so a merged fix reaches an install at its next update with
or without a tag. The fix pull request, the commit and the CHANGELOG entry
describe the fix in public at the merge. The wait for a tagged release
therefore delays only the lesson text, not the fix.

Recommended (the main agent, after the R-VER-2 re-evaluation): C1-1 (e),
with C1-2 (c) and C1-3 (a); C1-4 has no effect with C1-1 (e). The
alternative C1-1 (a) follows, with C1-2 (c), C1-3 (a) and C1-4 (a). Both
texts have every fix of round 2. The variants for the other answers follow
the texts.

#### C1-1 (e): the definition and the evidence duty (recommended)

Proposed `skills/dev-retro/SKILL.md` text (replaces `:196-201`):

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

Proposed REQ-026 Acceptance text (replaces the text from "A lesson from a
security" at `:275` to the end of `:281`; the rest of the item stays):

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

Proposed REQ-026 Notes item (new, before the FU-027 note; with C1-1 (e)):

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

#### C1-1 (a): the fixed command procedure (alternative)

Proposed `skills/dev-retro/SKILL.md` text (replaces `:196-201`):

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

Proposed REQ-026 Acceptance text (the same place as for (e)):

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

With C1-1 (a), REQ-026 Notes get no aid item: the steps are in the SKILL
text.

#### Variants for the other answers to card C1

- C1-1 (b): the (a) SKILL text keeps the definition list, the not-released
  sentences, the fix pull request bullet and the fail-closed paragraph; the
  text-check sentence and steps 1 to 7 move to REQ-026 Notes. C1-1 (c):
  steps 1 to 7 become GitHub API calls (D2); a new design review of those
  calls first. C1-1 (d): the (e) texts without "or a prerelease"; the tag
  name pattern allows a suffix (`-<label>`); the Notes aid drops
  `isPrerelease`.
- C1-2 with C1-1 (e): (a) the last evidence item becomes "each later
  commit on `main` whose message contains "revert", with the reason why it
  does not revert the fix", and Notes step 7 becomes `git log
  --pretty=oneline -i --grep=revert <fix commit>..refs/remotes/origin/main`
  (the path check and `files` go); (b) the same as (a), because with (e)
  the user judges each commit; (c) the recommended text; (d) the last
  evidence item and Notes step 7 go, and the revert sentence stays; (e)
  the revert sentence, the last evidence item and Notes step 7 go, and the
  REQ-026 FU-027 note records the limit that the user accepts by name
  ("the evidence does not show a revert of the fix").
- C1-2 with C1-1 (a): (a) step 7 becomes "`git log --pretty=oneline -i
  --grep=revert <fix commit>..refs/remotes/origin/main`: for each commit in
  the output, `git show` shows that it does not revert the fix" (the path
  check and `files` go); (b) step 7 uses the same command, and "for each
  commit ..." becomes "when the output has a commit, the fix counts as not
  released, and the agent tells the user" (the strict variant; the user
  decides); (c) the recommended (a) text; (d) step 7 and its part of the
  check result go, and the revert sentence stays; (e) also the revert
  sentence goes, and the limit is recorded as for (e) above.
- C1-3: (b) the mark stays "publish only after the fix is released"; the
  capture card of a marked draft names the evidence duty (with C1-1 (e))
  or the check (with C1-1 (a)) and who does it (a capture text change in
  `skills/dev-retro/SKILL.md`, shown to the user again). (c) the mark
  stays; REQ-026 Notes record the management measure of card C1-3. It is
  the same kind of measure as the C2-3 measure (D8); with both answers,
  one Notes item records one measure for both. (d) the mark stays; REQ-026
  Notes record the risk that the user accepts by name. With (b), (c) or
  (d), the REQ-026 text has no mark clause, as at the base ("published
  only after the fix is released. There is no exemption."). Every option
  keeps the stop sentence of the C1-1 text ("Without that confirmation,
  the lesson waits." with (e); "Then the lesson is not promoted or
  published, and the agent tells the user." with (a)) (finding R2-007).
- C1-4 with C1-1 (e): no effect, because the (e) text already gives the
  evidence to the user and waits for the user's confirmation. With C1-1
  (a): (b) the two sentences from "Before the agent promotes" go (SKILL),
  and the last sentence goes (REQ-026); (c) "it shows the user the check
  result" becomes "it shows the user the check result, and it does not
  promote or publish the lesson until the user confirms the result in the
  user's own message" (SKILL), and REQ-026 gets the same words.

Alternatives that the review considered and that card C1-1 does not offer:
one sentence only, with no check text and no evidence duty ("a fix counts
as released only when a tagged release (tag, GitHub Release notes,
CHANGELOG version section) contains it"). It does not meet the Issue
Acceptance item "The rule says how a run checks this".

### D2. How a run checks containment

Recommended: C1-1 (e). The agent that promotes or publishes the lesson
collects the evidence, and the user confirms. `dev-retro` collects none
(`skills/dev-retro/SKILL.md:49-52`: no network tool, no Git write).

Each part of (e) and the protection that it alone gives (R-RIG-3):

| Part | Protection |
| --- | --- |
| The definition list | The tag, the Release notes and the version section of card C1 (e) of `.dev/issue-119/cards-1.md` are in the rule text; the agent additions (main reach, name pattern, not a draft or a prerelease) are those of the (a) table |
| Evidence: each fix pull request with its link, title, state, base and merge commit | The user sees which pull request the agent used. A pull request of another repository read as a pull request of this repository, or a pull request that is not merged, is visible (findings SR2-001, R2-001) |
| Evidence: the tag, the Release link, the `CHANGELOG.md` line | The user sees each part of the definition |
| Evidence: each later commit that changes a file of the fix, with its reason (C1-2 (c)) | A revert is listed whatever its message says (findings DR-001, SR-005, R2-005) |
| The user's confirmation in the user's own message, and the wait | No agent judgment decides "released"; without the confirmation, the lesson waits (fail closed) |
| The REQ-026 Notes aid (not a rule) | It gives the commands (for example `--merged refs/remotes/origin/main` and the text checks), so that an agent need not use `git tag --contains` alone; it adds no rule text |

Each part of the alternative (a) and its protection:

| Part | Protection |
| --- | --- |
| Step 1, `git remote get-url origin`; compare it and do not record a value that does not match | A clone whose `origin` is another repository (for example a fork with its own tags) cannot give a "released" result (finding SR-003); a private URL does not go into a record (R-REV-8; finding SR2-005) |
| Step 2, `git fetch origin --tags +refs/heads/main:refs/remotes/origin/main` | Reads the remote tags and `refs/remotes/origin/main`, also in a clone whose fetch refspec does not include `main` (finding SR2-006; not tested here); a local tag that differs from the remote tag makes the fetch fail (scratchpad test, Facts), so the check stops |
| `refs/remotes/origin/main` | A local tag or branch named `origin/main` cannot take the place of the remote-tracking branch (`man gitrevisions`, Facts) |
| `refs/tags/vX.Y.Z` in step 6 | A ref of another kind with the same name cannot take the place of the tag (`man gitrevisions`; finding SR2-004 (c)) |
| `--merged refs/remotes/origin/main` | `git tag --contains` alone also lists a tag on a commit outside `main` (scratchpad test). A tag that `main` does not reach is not a reviewed snapshot (REQ-030 Need; inference) |
| `--contains <fix commit>` | The containment itself (Issue #120, first design question) |
| Fix pull request: of `jeffery777/claude-dev-skills`, named by the record; each `MERGED` with the base `main`; the one with the latest `mergedAt` | A Core pull request number cannot give a pull request of this repository; a fix with a pull request that is not merged has no fix commit; the last merged pull request gives the fix commit (finding SR2-001) |
| `--repo github.com/jeffery777/claude-dev-skills` | The host is fixed, also when the environment selects another host (finding SR2-004 (d); `gh pr view --help`: `[HOST/]OWNER/REPO`) |
| Text checks: pull request number `[0-9]+`; commit ID `[0-9a-f]{40}`; tag `v[0-9]+\.[0-9]+\.[0-9]+`; path `[A-Za-z0-9._/-]+` | A URL, a branch name, a ref name or an expression cannot go into a command in place of the value (findings SR-001, SR-004, R2-001, SR2-004 (a) and (b); Facts: `gh pr view` accepts a number, a URL or a branch) |
| `git cat-file -t <fix commit>` prints `commit` | The fix commit is in the clone after the fetch |
| Step 5, `gh release view ... isDraft,isPrerelease,body` | A tag alone, a draft Release, a prerelease or a Release with no notes is not a tagged release (card C1 (e): "GitHub Release with release notes") |
| Step 6, `git show refs/tags/vX.Y.Z:CHANGELOG.md` | The version section that card C1 (e) requires |
| Step 7, revert search by path (C1-2 (c)) | A later commit that changes a file of the fix is read, whatever its message says (findings DR-001, SR-005, R2-005) |
| Fail closed, stop and handover | A failed or unclear step never counts as released, and the user learns of it (Issue #120 Acceptance draft; card D19-PR2-C1 (3a); Core `workflow.md:93`; finding R2-002) |
| The check result to the user (C1-4 (a)) | The user can see which pull requests, record, fix commit, tag and step 7 commits the agent used; no command can show that the agent picked the right record (findings SR-001, SR2-003) |

Prerelease: recommended "does not count". A prerelease (for example
`-rc.1`) is not a published version in the sense of the user's words
「release可以算是發行版本了」 (inference). The pack has no prerelease
(`gh release list`: one release, `v0.1.0`, "Latest").

Other options of card C1-1:

- (b) The SKILL text gives the conditions only; the commands go into
  REQ-026 Notes. Shorter rule text, but the agent still decides
  "released", and an agent can then use `git tag --contains` alone, which
  also lists tags outside `main` (agent error, in the threat model of
  R-REV-4).
- (c) GitHub API only, no clone: `gh release list --exclude-drafts
  --exclude-pre-releases`, then `gh api
  repos/jeffery777/claude-dev-skills/compare/<fix>...<tag> --jq .status`
  (`ahead` or `identical`) and `compare/<tag>...main`. No local state, no
  fetch. More commands; not tested here.
- (d) Count prereleases.

### D3. Unknown fix commit; merged but not tagged; reverted

Recommended: keep "When the fix status is not known, the problem counts
as not fixed" unchanged. With C1-1 (a), a fix commit that no record names
is not known, so the fix is "not released". With C1-1 (e), the user does
not confirm without the evidence, so the lesson waits. A fix that is
merged but that no tagged release contains is "not released" (D1).

A revert of the fix does not change ancestry: the check still finds a tag
that contains the fix commit (inference; findings DR-001, SR-005). So both
C1-1 texts have the sentence "A fix that a later commit reverts is not
released" and a revert search. Card C1-2 asks the user how to search:

- By message (`git log -i --grep=revert`): it finds a commit whose message
  contains "revert". No commit subject on `main` contains "revert", and the
  subjects name the topic (Facts), so a change that undoes a fix inside a
  topic commit is not found (inference). After Issue #120 merges, its own
  squash message will likely contain "revert" (it describes the revert
  sentence), so the search will list it for every earlier fix (inference;
  residual RR-1).
- By path (`git log <fix commit>..refs/remotes/origin/main -- <paths>`):
  it lists every later commit that changes a file of the fix, whatever its
  message says. For four earlier merge commits it listed 8 to 26 commits,
  almost every later commit (Facts). A revert that restores the old
  behavior through another file is not found (inference).
- Judgment: with C1-1 (a), the agent reads each listed commit with
  `git show` and judges. A partial revert can be judged "not a revert",
  and the result is then a false "released" (finding SR2-003). The strict
  variant (C1-2 (b)) stops at any listed commit, and the user decides.
  With C1-1 (e), the user judges each listed commit from the evidence.

### D4. The Cowork gap and installs that are not updated

Facts: Check for Updates moves the marketplace clone, but the install
record keeps the old commit (Issue #120 comment `issuecomment-7297848659`,
two maintainer runs, relayed; unverified in the agent sessions). Inference
from the two runs (the same comment): in Cowork an uninstall and an install
is the only known update path (FU-069 item 5, closed by Issue #122;
REQ-030 Need `:37-40`). The 2026-12-01 run (relayed, unverified) adds,
as an inference of the orchestrator session: a reinstall installs the
current commit of the marketplace clone, so Check for Updates must come
first. A tagged release does not change this (Issue #120 comment; inference).

An install pinned to an older tag or a branch does not get later commits
(REQ-026 Notes `:622-623`, from the official docs). After this work merges,
an install that is not updated keeps the old rule text "a fix counts as
released when it is merged to `main`" (inference from REQ-030 Need; finding
SR-007). Card C2-3 (D8) handles that case; the accepted risk text of C2-1
does not (findings R2-003, SR2-002).

Options (card C2-1):

- (a) Recommended. The rule text says nothing about Cowork. The user
  accepts this risk by name in card C2-1:

  ```text
  A fix that a tagged release contains reaches an install only after
  that install's next update. A lesson of that fix can be published before
  the fix reaches these installs: a Claude Code install that is not
  updated; an install pinned to an older tag or a branch; and a Cowork
  install that is not uninstalled and installed again after Check for
  Updates. This acceptance does not cover a fix that no tagged release
  contains.
  ```

  REQ-026 Notes (FU-027 note) and the FU-027 row record the answer, and
  FU-027 closes.
- (b) (a), and also: the notes of a release that contains a security fix
  tell Cowork users to do Check for Updates and then reinstall. The
  protection it alone gives: a user who reads the release notes but not
  the README learns the step. It adds a duty for release notes that no
  requirement has now. It goes into REQ-031 and so depends on C3-1 (a);
  with another C3-1 answer, it goes into the place of that answer, not into
  the "released" definition (residual RR-8).
- (c) No named acceptance: the definition changes, but FU-027 stays open
  for the gap until FU-070 has a result or the user accepts. The Issue
  Acceptance item "FU-027 is closed by this work" is then not met.
- (d) FU-027 closes because the definition changed; the Cowork-reach risk
  goes into the Remaining risk of FU-070 (finding DR-008). There is no
  named acceptance, and a Deferred row is not a risk that the user accepted
  (Issue #114 card C3 (a)), so the Issue question "the rule covers the gap,
  or the user accepts it by name in a card" is not met (inference).

Can FU-027 close while the gap stays? With (a) or (b): only a risk that
the user accepts by name in a card counts (Issue #114 card C3 (a),
`.dev/issue-114/cards-1.md:101-108`; FU-027 row). The answer 「C1 e」 did
not name this risk; card (e) listed it as a risk only
(`.dev/issue-119/cards-1.md:81`). No option makes a user install a fix
(card C1 (d), reason 1, `.dev/issue-119/cards-1.md:42`; inference).

FU-070 (card C2-2): its trigger "the design review of Issue #120
starts" fired (Facts). Recommended: FU-070 stays Open; the spent trigger
goes; the remaining triggers are "a decision to set `version` in the
manifests again" and "the user asks"; owner and reason stay. The
"released" definition does not depend on the FU-070 result.

### D5. Where the "worth a tag" criterion lives

Options (card C3-1):

- (a) Recommended. A new REQ-031, a requirement of this repository only,
  not a pack rule. Reason: the criterion and the assessment apply to the
  releases of this pack, not to the projects that use the pack; a skill
  rule would bind every user project (R-RIG-3; scope growth). REQ-031 has
  `status: proposed` until the user answers card C3-1 (dev-plan step 2).
- (b) REQ-018 (CHANGELOG): its source mentions later releases
  (`docs/requirements/REQ-018-changelog.md:8`), but its topic is the
  CHANGELOG.
- (c) REQ-030: the Issue #120 Decision says "REQ-030 does not change", and
  Scope 3 lists REQ-030 as a possible place. The two texts pull apart; (c)
  needs the user's word.
- (d) A pack rule (`dev-core` or `dev-deliver` text). Not recommended
  (public contract cost, binds all projects, no requirement asks for it).

Proposed REQ-031 content (the recommended answers C3-1 (a), C3-2 (a),
C3-3 (a), C3-4 (a)):

- Title: "Releases of this pack - when a release is worth a tag, and an
  advisory release assessment (Issue #120)".
- Sources: the 2026-11-19 words (as quoted in
  `.dev/issue-119/cards-1.md:70`); 「C1 e」 (relayed, 2026-11-30); the
  2026-12-01 wish (relayed); the answers to cards C3-1 to C3-4.
- Non-goals: a `version` in the manifests and a release channel (REQ-030);
  automatic or scheduled releases; a pack rule for the projects that use
  the pack; a release script or validator; a version-number rule.
- `depends_on: [REQ-018, REQ-026, REQ-030]`; REQ-026 adds REQ-031 to its
  Related. The first draft put REQ-031 into the `depends_on` of REQ-026;
  item 1 now cites the REQ-026 definition (finding DR-004), so REQ-031
  depends on REQ-026, and REQ-026 does not depend on REQ-031 (no cycle).
- Acceptance:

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

Variants for the other answers to card C3:

- C3-2 (b), a threshold: item 2 becomes "A release is worth a tag when the
  changes since the newest tag include at least one security fix or one
  change of behavior or rule text (`skills/`, `agents/`, `scripts/`,
  `.claude-plugin/`, `vendor/`). A release with only other changes is
  worth a tag only when the assessment gives a reason."
- C3-3 (b): a new item, marked as an agent addition: "The version follows
  this rule for `0.y.z`: a security fix or a change of behavior or rule
  text raises `y`; a release with only other changes raises `z`. This is a
  rule of this project; Semantic Versioning lets anything change in
  `0.y.z`." The non-goal "a version-number rule" goes. The open point of
  the first draft (whether a security fix with no rule text change raises
  `y`) is answered by this text: it does.
- C3-4 (b): item 1 adds "The notes of the GitHub Release are the matching
  `CHANGELOG.md` section", a duty of the release work.
- C2-1 (b) adds an item to REQ-031: the notes of a release that contains a
  security fix tell Cowork users to do Check for Updates and then
  reinstall.

The class list in item 2 lists every top-level tracked entry at the base
(Facts). It adds `vendor/` (the vendored Core contracts; `CHANGELOG.md:8`:
"Every change of the Core pin gets its own entry") and does not name
`hooks/`, which does not exist (findings DR-005, SR-008). Item 3 uses one
term, "main agent", for the agent that dispatches and chooses (residual
RR-7).

### D6. Stale texts

| Place (base) | Change |
| --- | --- |
| `skills/dev-retro/SKILL.md:196-201` | D1 |
| REQ-026 Acceptance `:275-281` | D1 |
| REQ-026 `sources` | Add entries: 「C1 e」 (relayed by the orchestrator session, 2026-11-30); the answers to the cards of `.dev/issue-120/cards-1.md`. `:52` and `:67` stay (records of earlier answers) |
| REQ-026 Notes | With C1-1 (e): the new aid item of D1, before the FU-027 note |
| REQ-026 Notes FU-027 note `:619-626` | Rewrite: card C1 (e) replaces the Issue #114 card C2 (a) definition and the review card V3 (a) definition of D-019 PR-4 (`docs/requirements/log.md:90`; residual RR-9); a tag on a commit that `main` reaches is in every install that follows `main` after that install's next update (Claude Code: official docs; an install pinned to an older tag or a branch does not get it); in Cowork only after Check for Updates and then an uninstall and an install (FU-069 item 5, closed by Issue #122; REQ-030), the "Cowork: not verified" text goes; the card C2-1 answer and, with C2-1 (a) or (b), the accepted risk text word for word; with C1-2 (e), the accepted limit; with C1-3 (c) or C2-3 (a), the measure of D8 (one item for both); with C1-3 (d) or C2-3 (b), the accepted risk; card C3 (a) of Issue #114 sentence stays |
| REQ-026 Related `:628` | Add REQ-031 (with C3-1 (a)) |
| REQ-030 Note `:81-82` | No change. It stays true: the new definition still depends on REQ-030 (installs follow `main`; a tag marks a reviewed snapshot). The card cite is a record. This keeps "REQ-030 does not change" (Issue #120 Decision). Card C3-4 (a) (dispatch U4) changes the REQ-030 Need half sentence, a source entry and Related, not this Note |
| FU-027 row `.dev/followups.md:39` | With C2-1 (a), (b) or (d): Status Done (Issue #120), with the definition, the C2-1 answer and the card IDs; the older text stays after "Earlier:". With C2-1 (c): stays open, with the reason. MR121-02: replace `skills/dev-retro/SKILL.md:192-195` with the section name "Word-for-word review and posting" (the header rule of `.dev/followups.md:7-9`) |
| FU-069 row `:80` | Add the 2026-12-01 reinstall record as relayed and unverified (answers SEC124-01); change the current-risk sentence from "(merged to `main`, ...)" to the tagged-release definition, and from "FU-027 stays reopened" to its new status |
| FU-070 row `:81` | With C2-2 (a): the Issue #120 design review fired the trigger and considered the row; the spent trigger goes; the row stays Open. With C2-1 (d): the Remaining risk adds the Cowork-reach risk of a tagged release. No version-bump test in Issue #120 (Out of scope) |
| `docs/requirements/index.md` | Add the REQ-031 row (C3-1 (a)) |
| `docs/requirements/log.md` | One row per write node that changes a requirement file (D7) |
| `CHANGELOG.md` `[Unreleased]` | One entry (D7) |
| README | No change: the Cowork step already gives the order Check for Updates, then uninstall and install (`README.md:37`, `:186`); the README does not state the "released" definition |
| `CHANGELOG.md:183-186` (`[0.1.0]`) and `:952` | No change: release notes of `v0.1.0` (historical); the new entry supersedes them |
| `docs/design-proposal.md:2175-2176` | No change: "only after the fix is released" stays true |

In the new REQ-026 Acceptance text, the cite "(review card V3 (a); card
D19-PR4-C2 (2a); D-019 PR-4)" stays after the residual-risk sentence only,
because that sentence still comes from those cards; the definition
sentence that V3 (a) also gave is replaced (residual RR-9).

No new D-0xx decision entry: the decision is card C1 (e) and the
`.dev/issue-120/cards-1.md` answers, recorded in the REQ sources, the log,
the CHANGELOG and FU-027 (the same pattern as Issues #114, #119 and #122;
inference from Facts).

### D7. Tests and records

- Tests: no test pins the changed sentence (Facts). Recommended: no new
  test. A test that pins rule text is a new validator with no requirement
  (R-RIG-3), and REQ-026 has "A validator or script that checks lessons"
  as a non-goal. `bash scripts/validate.sh` must pass.
- CHANGELOG `[Unreleased]`, "Changed": the new definition with card C1 (e)
  and the card answers of this Issue (quoted); "Added": REQ-031; FU-027
  closed (or not, by C2-1); the 2026-12-01 Cowork reinstall record
  (relayed, unverified). The entry says that it supersedes the "released"
  sentence of the `[0.1.0]` notes.
- `docs/requirements/log.md`: one row per write node and fix round that
  changes a requirement file (co-change rule 1): REQ-026 (U1), REQ-031 and
  REQ-026 (U2). Each row quotes the answer that it records.
- REQ-026 source entry for 「C1 e」: `type: chat`, locator "Claude Code
  session 2026-11-30 (orchestrator session, relayed), user answer to card
  C1 of `.dev/issue-119/cards-1.md`, second version, option (e): ...",
  quote 「C1 e」 (the answer line `.dev/issue-119/cards-1.md:8`).

### D8. The interim period and installs that keep the old text

Recommended: no rule text change. With C2-3 (a), REQ-026 Notes (with the
FU-027 note) record the measure below; that is a requirement file change
of node U1 (finding R2-004). Until this work merges, the published rule
text says "merged to `main`". After the merge, an install has the new text
only after its next update (Cowork: after the reinstall; an install pinned
to an older tag or a branch: not until it is pinned again). A session with
the old text has no source for the new definition, so the upkeep is an
action of the user, not of the session (finding R2-004).

Management measure (Core `workflow.md:93`; card C2-3). It is the same kind
of measure as C1-3 (c): with both answers, one Notes item records it. The
text for REQ-026 Notes:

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

- Owner: the user, who alone posts a lesson or gives the separate
  instruction to post (`skills/dev-retro/SKILL.md:192-195`).
- Verifiable premise: the FU-027 row records card C1 (e) and Issue #120
  (`.dev/followups.md:39`).
- Upkeep: the user's instruction names the definition and the section.
  No command checks that the user does this (inference).
- Stop and handover: a session that cannot apply them does not promote or
  post the lesson and tells the user (finding SR-007).
- When it fails (a pack security lesson is posted after a merge to `main`
  but before a tagged release contains the fix): the lesson can reach
  readers before a release, the same exposure as the published rule allows
  now (inference).

The measure names the four parts that Core asks for. It does not make
sure that the user names them each time (inference; the earlier card
claimed that it meets Core's four requirements, finding R2-004).

Unverified: whether a security lesson draft waits now
(`.dev/issue-119/cards-1.md:61`).

## Cards before implementation

`.dev/issue-120/cards-1.md` (Traditional Chinese, the format of
`.dev/issue-122/cards-1.md` and the pack decision-card format). Each card
ID asks one question (finding R2-006); the shared terms, texts and
evidence are at the head of each group.

- Group C1, the rule text of D1: C1-1 the form of the rule ((e) or the
  command procedure (a)) and the agent additions; C1-2 the revert; C1-3
  the mark and the posting agent; C1-4 the check result to the user (no
  effect with C1-1 (e)). Findings DR-001, SR-005, DR-002, SR-001 (c);
  round 2: R2-005, R2-007, SR2-003; the R-VER-2 re-evaluation.
- Group C2: C2-1 the named acceptance and FU-027; C2-2 FU-070; C2-3 the
  interim measure. Findings DR-008, SR-006, SR-007; round 2: R2-003 =
  SR2-002, R2-004, SR2-008.
- Group C3, REQ-031: C3-1 the place; C3-2 the criterion; C3-3 the version
  rule; C3-4 the notes duty. Findings DR-004 (option), DR-005, SR-008,
  DR-006; round 2: residuals RR-7, RR-8.

D6, D7 and D8 follow the recommendations and the card answers.

## Answers and implementation (dispatch U)

Answers (relayed; section "Relayed instructions") and where dispatch U
wrote them. Each chosen card text is in its file word for word (the
check is in "Verification (dispatch U)" below).

| Card | Answer | Implemented in |
| --- | --- | --- |
| C1-1 | (e) | `skills/dev-retro/SKILL.md`, section "Word-for-word review and posting" (the (e) text of D1 replaces the six lines of the base); REQ-026 Acceptance (the (e) text); REQ-026 Notes (the aid) |
| C1-2 | (c) | in the (e) texts: the revert sentence and the evidence item "each later commit on `main` that changes a file of the fix"; Notes aid step 7 (search by path) |
| C1-3 | (a) | the mark "publish only after the fix is released (`dev-retro`, Word-for-word review and posting)" in SKILL and REQ-026 |
| C1-4 | not applicable (C1-1 is (e)) | nothing |
| C2-1 | (a) | the accepted risk text, word for word, in the REQ-026 FU-027 note and in the FU-027 row (`.dev/followups.md`); FU-027 is Done (Issue #120) |
| C2-2 | (a) | FU-070 row: the spent trigger moves into the Status, which records it; the row stays Open |
| C2-3 | (a) | the measure text of D8, word for word, as a REQ-026 Notes item after the FU-027 note |
| C3-1 | (a) | new `docs/requirements/REQ-031-release-policy.md` (number: Facts), `status: active`; `index.md` row; REQ-026 Related |
| C3-2 | (a) | REQ-031 Acceptance item 2 |
| C3-3 | (a) | no version-number rule; REQ-031 non-goal and Notes |
| C3-4 | first version: not the recommendation; second version: (a) (「C3-4 a」, relayed; dispatch U4) | dispatch U: nothing; REQ-031 Notes recorded the open item. Dispatch U4: REQ-031 Acceptance item 4 (the card text word for word), a `sources` entry, the Notes item on the origin of item 4 (it replaces the open item), the Need names card C3-4 (a); REQ-030 Need loses the half sentence, a `sources` entry, Related adds REQ-031; the `CHANGELOG.md` header sentence (the card text) and the `[Unreleased]` Issue #120 entry; two `log.md` rows |

Other writes of dispatch U: `docs/requirements/log.md` (three rows: U1
REQ-026, U2 REQ-031, U2 REQ-026); the FU-027 row (MR121-02: the section
name replaces `skills/dev-retro/SKILL.md:192-195`); the FU-069 row (the
2026-12-01 reinstall record, relayed and unverified, which answers
SEC124-01; the current-risk sentence with the tagged-release definition
and "FU-027 is done"); `CHANGELOG.md` `[Unreleased]`, one entry under
"Changed" (D7; it also names REQ-031, so no separate "Added" entry; it
supersedes the "released" sentence and the FU-027 sentence of the
`[0.1.0]` notes; the C3-4 part is left out).

Differences of form, not of words: in REQ-026, the Acceptance text is
indented four spaces inside its bullet, and the line before it ends at
"reads back the URL."; in the FU-027 row, the accepted risk text is on
one line of the table cell.

Not written by dispatch U: `.dev/issue-120/graph.json` (dev-plan step 7;
the brief did not ask for it); the Issue #120 body update (the "Issue text
gap" above; the main session); REQ-030, README, the manifests.

Other writes of dispatch U4: the FU-069 row (relayed, unverified: no
restart of the app was needed, and a new session loaded the plugin from
the plugin cache folder of `22ad9a97421f`; the results support
(inference) the order of card C2 (a) of `.dev/issue-122/cards-1.md`;
dispatch U4 wrote "confirm", and dispatch VF changed it to "support
(inference)" after node V); the C3-4 answer line and
「回答紀錄」 of the cards file; this plan. Not written by dispatch U4:
README, the manifests, `skills/`, `docs/requirements/index.md`, the Issue
#120 body.

### Card C3-4, second version (answered: (a))

Answer (relayed, 2026-12-01; section "Relayed instructions"): (a).
Dispatch U4 implements it (the table above). The card says that the main
session updates the Decision and Scope of the Issue #120 body (option
(a)). Dispatch U4 read the body before that update (`updatedAt`
2026-12-01T01:44:52Z). Dispatch VF read it again (`gh issue view 120
--repo jeffery777/claude-dev-skills --json body,updatedAt`, 2026-12-01;
`updatedAt` 2026-12-01T08:06:08Z): the Decision has a paragraph "Update
(2026-12-01)" on card C3-4 (a), the words "REQ-030 does not change" occur
0 times in the body (`grep -c`), and Scope 6, 7 and 8 name MR121-02,
SEC124-01 and REQ-031. The text below is the record from before the
answer.

Card C3-4 (second version) of `.dev/issue-120/cards-1.md` asks how the
user's release-notes direction goes into the requirements. Its new text
is REQ-031 item 4 (a summary for users and their managers since the
previous tag, with a link to the `CHANGELOG.md` section).

- Conflict with "REQ-030 does not change": yes, by the words.
  `docs/requirements/REQ-030-plugin-version-policy.md:41-42` says that the
  GitHub Release carries the matching section of `CHANGELOG.md`, and
  `CHANGELOG.md:10-11` says that each release section serves as the
  release notes of its tag. A summary with a link does not carry the
  whole section (inference). The Issue #120 Decision says that REQ-030
  does not change, in the sentence about the manifest `version` (Facts).
  So a change of REQ-030:41-42 needs the user's explicit answer on the
  card.
- Options on the card: (a) item 4 in REQ-031, and REQ-030 Need loses the
  half sentence ", and its GitHub Release carries the matching section of
  `CHANGELOG.md`" (recommended; the user's explicit OK on the card); (b)
  item 4 in REQ-031, REQ-030 unchanged, a REQ-031 note that reads
  "carries" as a summary and a link; (c) the item in REQ-030 itself; (d)
  no duty, the notes stay the whole section. With (a), (b) or (c) the
  `CHANGELOG.md` header sentence changes (the card gives the text).
- The "released" definition (C1-1 (e)) needs only release notes that are
  not empty, so no option changes the definition, SKILL or REQ-026.
- With (a) or (c), REQ-030 changes: the Issue #120 body (Decision and
  Scope) needs an update by the main session first, and the brief of
  that change owns `docs/requirements/REQ-030-plugin-version-policy.md`.
- Until the answer: the next release (for example `v0.2.0`) would follow
  the current texts and paste the whole section (inference).

## Nodes and review units

`strict`: each slice is a review unit of its own, one at a time
(dev-plan step 6). The task graph `.dev/issue-120/graph.json` is written
before implementation (dev-plan step 7; not part of this dispatch).

| Node | Content | Requirements | Depends on |
| --- | --- | --- | --- |
| R0 | Design review round 1 of this plan: deep (`dev-reviewer`) and security (`dev-security-reviewer`); done, `reviews/design-round-1.md` | R-RIG-1 | none |
| R0-C | Narrow confirmation of the plan fixes of round 1 (R-REV-4): design review round 2, deep and security; done, `reviews/design-round-2.md`. No round-3 review of the plan before the cards | R-REV-4 | R0 |
| H1 | Cards C1-1 to C3-4; the user's answers | R-AUTH-6 | R0-C |
| U1 | `skills/dev-retro/SKILL.md` (D1); REQ-026 Acceptance, `sources`, Notes (the aid with C1-1 (e); the FU-027 note; the measure with C1-3 (c) or C2-3 (a)); `log.md` row | REQ-026 | H1 |
| U2 | `docs/requirements/REQ-031-*.md` (number read again, Facts); `index.md`; REQ-026 Related; `log.md` row | REQ-031, REQ-026 | H1, U1 |
| U3 | FU-027, FU-069, FU-070 rows; CHANGELOG entry | REQ-018, REQ-026 | U1, U2 |
| U4 | Card C3-4 (a): REQ-031 item 4, `sources`, Notes, Need; REQ-030 Need, `sources`, Related; the `CHANGELOG.md` header sentence and entry; two `log.md` rows; the FU-069 row (2026-12-01 facts) | REQ-031, REQ-030, REQ-018 | H1, U2, U3 |
| V | Deep review of each unit (R-REV-6), which is also the next confirmation review of the round-2 fixes on the implemented text (R-REV-4); Security Diff Scan (R-REV-7); completeness checks; R-REV-9 commit, push and PR text scans; exact-head gate | R-RIG-1, R-REV-4 | U1, U2, U3, U4 |

Fake-edge test: U2 edits REQ-026 after U1 (the same file); U3 cites the
U1 and U2 results. All units go in one PR (the pattern of Issue #114).

Node status (dispatch U, 2026-12-01): R0 and R0-C done (earlier). H1
answered, except card C3-4 (second version), which is open. U1, U2 and U3
implemented in the worktree in one dispatch, as the brief asked; not
committed; the C3-4 part is not implemented. V not run. The parts of each
unit, for the reviews of node V: U1 = `skills/dev-retro/SKILL.md`, REQ-026
Acceptance, `sources`, Notes (the aid, the FU-027 note, the measure) and
the first new `log.md` row; U2 = REQ-031, the `index.md` row, REQ-026
Related and the second and third new `log.md` rows; U3 = `.dev/followups.md`
(FU-027, FU-069, FU-070) and the `CHANGELOG.md` entry. The diff of the
worktree holds all three units together, so a reader cannot tell the
units apart by the diff alone (dev-plan step 6, co-change rule 1).

Node status (dispatch U4, 2026-12-01): H1 is answered in full (card C3-4
(a), relayed). U4 is implemented in the worktree, not committed; its
parts are in the U4 row above. U4 also edits files of U2 and U3
(REQ-031, `CHANGELOG.md`, `log.md`, the FU-069 row), so the diff holds
U1 to U4 together. V not run.

Node status (dispatch VF, 2026-12-01): V ran its deep review and its
Security Diff Scan (dispatched by the main session; record
`.dev/issue-120/reviews/impl-round-1.md`). Open: `MUST-FIX` V3-001 =
S3-002 and S3-001, `SHOULD-FIX` S3-003 and V3-002 = S3-004, NIT S3-005,
`REQ-GAP` V3-003 = S3-006; each goes to a card of
`.dev/issue-120/cards-2.md` (V1 to V5). Fixed by dispatch VF: the NITs
V3-004 and S3-007, the FU-069 wording, the stale sections of this plan,
and one `log.md` row. Stop: the user answers cards V1 to V5. Then a
`dev-implementer` dispatch applies the answers, a narrow confirmation
review checks the fixes (R-REV-4), and the rest of node V runs (R-REV-9
scans, exact-head gate).

Node status (dispatch VA, 2026-12-02): cards V1 to V5 are answered (each
(a); V2 (a) with its two points; relayed). Fix round 1 is applied in the
worktree, not committed: SKILL item 1 (V1) and item 3 (V2, V3, V5);
REQ-026 Acceptance (V1, V2, V5), the Notes aid (V4: the opening
paragraph, step 3 and step 7), a `sources` entry; one `log.md` row; the
`CHANGELOG.md` entry; the answer lines and the answer record of
`.dev/issue-120/cards-2.md`; the dispositions of
`.dev/issue-120/reviews/impl-round-1.md`. Results: section "Verification
(dispatch VA, 2026-12-02)". Next: the narrow confirmation review
(R-REV-4) of the round-1 fixes and of the NIT fixes of dispatch VF; then
the R-REV-9 scans and the exact-head gate.

Node status (dispatch VC, 2026-12-02): V ran its narrow confirmation
review and its security confirmation scan (review round 4; record
`.dev/issue-120/reviews/impl-round-2.md`). Deep review: PASS, NIT V4-001
(fixed by dispatch VC in the FU-027 row of `.dev/followups.md`). Scan:
S3-001 to S3-007 fixed; `SHOULD-FIX` S4-001 and S4-002, each to a card
of `.dev/issue-120/cards-3.md` (W1, W2); no blocker. Stop: the user
answers cards W1 and W2. Not committed. Results: section "Verification
(dispatch VC, 2026-12-02)".

Node status (node V fix round 2 dispatch, 2026-12-02): cards W1 and W2
are answered (W1 (a), W2 (a); the user's own message in the Issue #120
session; item 1 does not change). Fix round 2 is applied in the
worktree, not committed: SKILL item 3 (W1, W2); REQ-026 Acceptance (W1)
and a `sources` entry; one `log.md` row; the `CHANGELOG.md` entry; the
FU-027 citation in `.dev/followups.md`; the answer lines and the answer
record of `.dev/issue-120/cards-3.md`; the dispositions of
`.dev/issue-120/reviews/impl-round-2.md`. Results: section
"Verification (node V fix round 2 dispatch, 2026-12-02)". Next: the
narrow confirmation review (R-REV-4); then the R-REV-9 scans and the
exact-head gate.

Node status (node V close-out records dispatch, 2026-12-02): V ran its
narrow confirmation review and its security confirmation scan of fix
round 2 (review round 5; record `.dev/issue-120/reviews/impl-round-3.md`):
node V review and Security Diff Scan: PASS, no finding; S4-001, S4-002 and
V4-001 closed. The R5 re-wrap of `CHANGELOG.md` and the completeness
checks with K1 to K36 are done (results in section "Completeness checks
(dev-plan step 6)"; checks in section "Verification (node V close-out
records, 2026-12-02)"). Next: the R-REV-9 commit scan and the exact-head
gate; then the push and PR text scans. Not committed.

## DoD

Dispatch U (the brief of the orchestrator session, 2026-12-01):

- Each answered card is implemented, and the file text of each chosen card
  text is the card text word for word (result: "Verification (dispatch
  U)").
- Card C3-4 (second version) is written with an empty answer line; nothing
  that depends on it is implemented.
- `bash scripts/validate.sh` passes.
- No local path, account name, email or host in a changed or new file
  (the repository name is allowed); the `awk` check prints no line on
  each changed file and on `git diff`.

Earlier dispatch (P3):

- `.dev/issue-120/plan.md` has every round-2 disposition of
  `reviews/design-round-2.md`, the R-VER-2 re-evaluation, both C1-1 texts
  (e) and (a) for SKILL and REQ-026, and the full source trace.
  `cards-1.md` has one question per card ID and an empty answer line for
  each card. Each rule text block of the cards is the same as the plan
  block, word for word. `reviews/design-round-2.md` exists. No file has a
  local path, an account name of the host or an email. The public
  repository name `jeffery777/claude-dev-skills` stays: the rule text
  already names it (`skills/dev-retro/SKILL.md:191`), and the proposed
  texts need it.

Issue #120 (proposed):

1. `skills/dev-retro/SKILL.md` and REQ-026 state the card C1 (e)
   definition in the wording that the user approves (cards C1-1 to C1-4),
   with the evidence duty (C1-1 (e)) or the check (C1-1 (a)), and the
   fail-closed sentence.
2. REQ-026 has the new source entries, the rewritten FU-027 note, the
   Notes items that the answers need, and its `log.md` rows.
3. A requirement (REQ-031, or the place of card C3-1) gives the
   worth-a-tag criterion and the advisory assessment; `index.md` and
   `log.md` rows.
4. FU-027 is Done with the C2-1 answer (or stays open, by C2-1 (c)); the
   MR121-02 cite is fixed; FU-069 has the 2026-12-01 record (SEC124-01);
   FU-070 records the trigger.
5. The CHANGELOG `[Unreleased]` entry exists.
6. `bash scripts/validate.sh` exits 0; the completeness checks are
   recorded; the reviews and scans of node V pass; the exact-head gate
   passes.

## Risks

- Security lessons of this pack wait for a release. This is the intended,
  stricter direction. REQ-031 item 2 makes an unreleased security fix the
  heaviest input of the release assessment, which bounds the wait
  (inference).
- With C1-1 (e): the user can confirm without reading the evidence, and
  the agent can give wrong evidence (for example a pull request of the
  same number from another repository). A wrong pull request or tag is
  visible in the links and titles, but no command checks that the user
  reads them (inference). Each post costs one more round-trip. The Notes
  aid is not a rule, so an agent can collect the evidence in another way
  (inference).
- With C1-1 (a): a false "released" result lets a lesson out early. The
  main-reach part, the `origin` check, the fetch, the fix pull request
  source, the text checks, the Release check, the revert step and
  fail-closed reduce this; the agent's judgment of step 7 can still be
  wrong (finding SR2-003). With C1-4 (a), the user can read the result only
  after the post (inference). The (a) text has 62 lines of public rule
  text (6 at the base; D1), and later changes of `git` or `gh` can make
  its steps wrong (inference).
- The revert search by path lists almost every later commit (Facts); the
  search by message misses a revert in a topic commit (inference). An
  unclear commit keeps a lesson waiting.
- A check that cannot run (no clone, no `gh` login) keeps lessons waiting
  (safe direction).
- The Cowork gap stays (D4); FU-070 is open.
- The interim period and installs that keep the old text (D8).

## Security Diff Scan (R-REV-7)

Applies. The change touches an open security concern (FU-027 is reopened,
`.dev/followups.md:39`) and a security rule (the wait before a lesson from
a security problem that is not fixed is published). Scope: the whole diff
of U1 to U3; this plan and the cards are inputs. Reviewer:
`dev-security-reviewer`, role `review-security`, at the review and scan
floor of R-DEL-2. The early security review of the design (nodes R0 and
R0-C) is a separate step (R-RIG-1).

## Completeness checks (dev-plan step 6)

Values checked by reading before use: the base ID has 40 characters, all
`[0-9a-f]`; each string below is not empty and has only printable
characters, with no `'`, `\`, line break or Unicode format character;
`docs/requirements` is the requirements folder (`.dev/config.json` sets no
`requirements_dir`).

Search list. Command for each string, alone, from the top of the worktree,
on the index after the content of the commit is staged:
`git --no-replace-objects --literal-pathspecs -c core.quotePath=false grep --cached -c -F -i -e '<string>' --`

| ID | String | Why |
| --- | --- | --- |
| K1 | `FU-027` | closed follow-up |
| K2 | `MR121-02` | finding fixed here |
| K3 | `SEC124-01` | finding answered here |
| K4 | `FU-070` | trigger recorded |
| K5 | `merged to` | old wording |
| K6 | `counts as released` | old and new wording |
| K7 | `released definition` | old wording |
| K8 | `"released"` | old wording |
| K9 | `tagged release` | new wording |
| K10 | `not verified, FU-069` | stale REQ-026 note |
| K11 | `dev-retro/SKILL.md:` | line cites that the edit moves |
| K12 | `REQ-026-lessons-skill.md:` | line cites that the edit moves |
| K13 | `REQ-030-plugin-version-policy.md:` | line cites (no change expected) |
| K14 | `publish only` | the mark text (changed with C1-3 (a)) |
| K15 | `fix status` | the unknown-status sentence |
| K16 | `REQ-031` | new ID |
| K17 | `worth a tag` | new wording |
| K18 | `「released」` | zh term in cards |
| K19 | `released` | finds "fix is released" and every other form across a line break; with `-i` it also hits "Unreleased" and `[Unreleased]`, so each hit is read |
| K20 | `Word-for-word review and posting` | the section that the mark and REQ-026 name |

Discover run on the base index (2026-12-01; clean tree,
`git rev-parse --show-prefix` printed an empty line; K1 to K18 by the first
dispatch, K19 and K20 by the second dispatch). Expected dispositions for
the non-historical files; every hit in an older `.dev/issue-*/` folder is
`historical`:

- K1: `.dev/followups.md` 2 (changed: FU-027 row; FU-069 row), `CHANGELOG.md`
  4 (historical, plus the new entry), REQ-026 3 (changed: Notes; sources
  noted), `log.md` 3 (historical, append-only). Historical:
  `.dev/issue-114/` (5 files), `.dev/issue-119/` (3), `.dev/issue-122/plan.md`,
  `.dev/issue-57-d019-pr4/events.jsonl`.
- K2, K3: no hit at the base (exit 1); new hits only in the FU-027 and
  FU-069 rows.
- K4: `.dev/followups.md` 2 (changed), `CHANGELOG.md` 1 (noted).
- K5: `skills/dev-retro/SKILL.md` 1 (changed, then 1 hit in the new "merged
  to `main` but" sentence), REQ-026 2 (changed), `.dev/followups.md` 2
  (changed), `CHANGELOG.md` 1 (historical, `[0.1.0]`), `log.md` 1
  (historical).
- K6: SKILL.md 1, REQ-026 1, `.dev/followups.md` 2 (changed), `log.md` 1
  (historical).
- K7: REQ-026 2 (sources, noted: records of earlier answers), `log.md` 2
  (historical).
- K8: REQ-026 1 (changed), REQ-030 1 (noted, D6), `.dev/followups.md` 2
  (changed), `CHANGELOG.md` 1 (historical).
- K9: REQ-018 2 (noted: still true), REQ-026 1 (noted, source `:52`),
  `.dev/followups.md` 4 (FU-027 and FU-070 rows changed; FU-001 and FU-036
  rows noted, still true), `CHANGELOG.md` 4 (header and Issue #119 entry
  noted; `[0.1.0]` historical), `log.md` 2 (historical).
- K10: REQ-026 1 (changed), `.dev/followups.md` 1 (historical: the
  "Earlier" part of the FU-027 row, which the new status supersedes),
  `CHANGELOG.md` 1 (historical, `[0.1.0]`), `log.md` 2 (historical).
- K11: `.dev/followups.md` 2 (FU-027: changed, MR121-02; FU-022 row:
  noted, an earlier row whose cites the header rule leaves as they are,
  `.dev/followups.md:7-9`), others historical.
- K12: `.dev/followups.md` 1 (FU-022 row, noted as in K11).
- K13: only `.dev/issue-122/` (historical).
- K14: SKILL.md 1 (changed with C1-3 (a); otherwise noted). The search
  misses the full mark "publish only after the fix is released" because of
  a line break (`skills/dev-retro/SKILL.md:197-198`); K19 finds it.
- K15: SKILL.md 1, REQ-026 2 (noted, unchanged sentence), `CHANGELOG.md` 1
  and `log.md` 1 (historical).
- K16, K17: no hit at the base (exit 1).
- K18: `.dev/issue-114/cards-1.md` 1, `.dev/issue-119/cards-1.md` 5
  (historical).
- K19: SKILL.md 3 (changed), REQ-026 5 (changed: Acceptance; sources and
  Notes noted or changed), REQ-030 1 (noted, D6), REQ-018 1 and REQ-020 1
  (noted: `[Unreleased]`), `.dev/followups.md` 2 (changed), `CHANGELOG.md`
  6 (`[Unreleased]` noted; `[0.1.0]` historical; new entry),
  `docs/design-proposal.md` 1 (noted, D6), `log.md` 5 (historical),
  `vendor/engineering-workflow-core/` 4 files (noted: upstream Core text,
  not this pack's rule), older `.dev/` folders (historical).
- K20: SKILL.md 1 (the section heading; noted), `.dev/followups.md` 1
  (noted).

Limit: the search finds only these strings; another wording is found only
by reading. The final table (one row per file, path, count, disposition,
reason; no line numbers) is written before the commit.

Co-change rule 1: before the commit, the two `git diff --cached` commands
of dev-plan step 6 on `'docs/requirements'` and
`'docs/requirements/log.md'`, each with exit 0; each changed REQ file
(REQ-026, REQ-031) has its ID in a `+|` row, and there is no `-|` row.

Co-change rule 2: each user answer of this work (「C1 e」 and the
answers to cards C1-1 to C3-4) is quoted in every record that lists the
decisions of the change: the REQ-026 and REQ-031 `sources`, the `log.md`
rows, the CHANGELOG entry, the FU-027 row and the answer lines of
`.dev/issue-120/cards-1.md`.

### Results (dispatch U, 2026-12-01)

Value rule, checked by reading before use: the base ID
`22ad9a97421f75fa8b95f6dea552b41011e7098b` has 40 characters, all
`[0-9a-f]`; K1 to K20 are not empty and hold no `'`, `\`, line break or
Unicode format character; `docs/requirements` matches the folder pattern,
and `.dev/config.json` sets no `requirements_dir`.

How they ran (a difference from the command text above): no commit was
authorized, and the shared index is not to be changed by this dispatch.
So dispatch U built a temporary index in its scratchpad (`GIT_INDEX_FILE`
set to a file outside the repository; `git read-tree HEAD` at the base,
then `git add` of the seven changed or new files and `.dev/issue-120`)
and ran each command of the search list and of co-change rule 1 alone,
from the top of the worktree (`git rev-parse --show-prefix` printed an
empty line), with that index; the output of each went to a file, with no
pipeline. The shared index did not change (`git status --porcelain
--untracked-files=all` after the run: the same six modified files and
five untracked files). Before the commit, the main agent runs both again
on the real staged index (dev-plan step 6); the content can differ after
node V.

Co-change rule 1: the `--name-only` command exited 0 and listed
`docs/requirements/REQ-026-lessons-skill.md`,
`docs/requirements/REQ-031-release-policy.md`,
`docs/requirements/index.md` and `docs/requirements/log.md`; the `-U0`
command on `log.md` exited 0 with three `+|` rows (REQ column: REQ-026,
REQ-031, REQ-026) and no `-|` row. Each changed REQ file has its ID in a
`+|` row. Result: pass.

Co-change rule 2: the answers are quoted in the REQ-026 and REQ-031
`sources`, the three new `log.md` rows, the CHANGELOG entry, the FU-027
row (and the FU-070 row) and the answer lines of
`.dev/issue-120/cards-1.md` (checked by reading; the C3-4 words are not in
the CHANGELOG entry or the FU-027 row, because card C3-4 decides nothing
yet).

Search list (every exit code is 0; no row for `.dev/issue-120/`):

| ID | String | Exit | File | Count | Disposition | Reason |
| --- | --- | --- | --- | --- | --- | --- |
| K1 | `FU-027` | 0 | `.dev/followups.md` | 2 | changed | FU-027 row is Done (Issue #120); FU-069 row says that FU-027 is done |
| K1 | `FU-027` | 0 | `.dev/issue-114/cards-1.md` | 9 | historical | a record of earlier work; the records of Issue #120 (FU-027 row, CHANGELOG entry, REQ-026 sources) supersede what it says about this topic |
| K1 | `FU-027` | 0 | `.dev/issue-114/graph.json` | 2 | historical | a record of earlier work; the records of Issue #120 (FU-027 row, CHANGELOG entry, REQ-026 sources) supersede what it says about this topic |
| K1 | `FU-027` | 0 | `.dev/issue-114/plan.md` | 19 | historical | a record of earlier work; the records of Issue #120 (FU-027 row, CHANGELOG entry, REQ-026 sources) supersede what it says about this topic |
| K1 | `FU-027` | 0 | `.dev/issue-114/reviews/design-round-1.md` | 1 | historical | a record of earlier work; the records of Issue #120 (FU-027 row, CHANGELOG entry, REQ-026 sources) supersede what it says about this topic |
| K1 | `FU-027` | 0 | `.dev/issue-114/reviews/impl-u1-round-1.md` | 2 | historical | a record of earlier work; the records of Issue #120 (FU-027 row, CHANGELOG entry, REQ-026 sources) supersede what it says about this topic |
| K1 | `FU-027` | 0 | `.dev/issue-119/cards-1.md` | 15 | historical | a record of earlier work; the records of Issue #120 (FU-027 row, CHANGELOG entry, REQ-026 sources) supersede what it says about this topic |
| K1 | `FU-027` | 0 | `.dev/issue-119/graph.json` | 4 | historical | a record of earlier work; the records of Issue #120 (FU-027 row, CHANGELOG entry, REQ-026 sources) supersede what it says about this topic |
| K1 | `FU-027` | 0 | `.dev/issue-119/plan.md` | 34 | historical | a record of earlier work; the records of Issue #120 (FU-027 row, CHANGELOG entry, REQ-026 sources) supersede what it says about this topic |
| K1 | `FU-027` | 0 | `.dev/issue-122/plan.md` | 12 | historical | a record of earlier work; the records of Issue #120 (FU-027 row, CHANGELOG entry, REQ-026 sources) supersede what it says about this topic |
| K1 | `FU-027` | 0 | `.dev/issue-57-d019-pr4/events.jsonl` | 1 | historical | a record of earlier work; the records of Issue #120 (FU-027 row, CHANGELOG entry, REQ-026 sources) supersede what it says about this topic |
| K1 | `FU-027` | 0 | `CHANGELOG.md` | 7 | changed | the new entry says that FU-027 is done; the Issue #119 and #122 entries and the `[0.1.0]` lines are historical, and the new entry supersedes them |
| K1 | `FU-027` | 0 | `docs/requirements/REQ-026-lessons-skill.md` | 5 | changed | new source, FU-027 note and measure; two older sources are records of earlier answers (noted) |
| K1 | `FU-027` | 0 | `docs/requirements/log.md` | 4 | changed | one new row; the older rows are append-only history |
| K2 | `MR121-02` | 0 | `.dev/followups.md` | 1 | changed | FU-027 row records the MR121-02 fix |
| K3 | `SEC124-01` | 0 | `.dev/followups.md` | 1 | changed | FU-069 row: the 2026-12-01 reinstall record answers SEC124-01 |
| K3 | `SEC124-01` | 0 | `CHANGELOG.md` | 1 | changed | the new entry names the record |
| K4 | `FU-070` | 0 | `.dev/followups.md` | 2 | changed | FU-070 row Status and trigger edited; FU-069 row still names FU-070 for the version-bump test |
| K4 | `FU-070` | 0 | `.dev/issue-122/plan.md` | 9 | historical | a record of earlier work; the records of Issue #120 (FU-027 row, CHANGELOG entry, REQ-026 sources) supersede what it says about this topic |
| K4 | `FU-070` | 0 | `CHANGELOG.md` | 2 | changed | the new entry (card C2-2 (a)); the Issue #122 entry stays true (noted) |
| K4 | `FU-070` | 0 | `docs/requirements/REQ-026-lessons-skill.md` | 1 | changed | the new source names card C2-2 (a) |
| K5 | `merged to` | 0 | `.dev/followups.md` | 1 | changed | the hit is in the Earlier part of the edited FU-027 row; the new Done status supersedes it |
| K5 | `merged to` | 0 | `.dev/issue-114/cards-1.md` | 2 | historical | a record of earlier work; the records of Issue #120 (FU-027 row, CHANGELOG entry, REQ-026 sources) supersede what it says about this topic |
| K5 | `merged to` | 0 | `.dev/issue-114/plan.md` | 1 | historical | a record of earlier work; the records of Issue #120 (FU-027 row, CHANGELOG entry, REQ-026 sources) supersede what it says about this topic |
| K5 | `merged to` | 0 | `.dev/issue-119/cards-1.md` | 1 | historical | a record of earlier work; the records of Issue #120 (FU-027 row, CHANGELOG entry, REQ-026 sources) supersede what it says about this topic |
| K5 | `merged to` | 0 | `.dev/issue-119/plan.md` | 7 | historical | a record of earlier work; the records of Issue #120 (FU-027 row, CHANGELOG entry, REQ-026 sources) supersede what it says about this topic |
| K5 | `merged to` | 0 | `.dev/issue-122/plan.md` | 1 | historical | a record of earlier work; the records of Issue #120 (FU-027 row, CHANGELOG entry, REQ-026 sources) supersede what it says about this topic |
| K5 | `merged to` | 0 | `CHANGELOG.md` | 3 | changed | the new entry; the `[0.1.0]` sentence is historical, and the new entry says that it supersedes it |
| K5 | `merged to` | 0 | `docs/requirements/REQ-026-lessons-skill.md` | 2 | changed | the new Acceptance sentence and the FU-027 note that names the replaced definition |
| K5 | `merged to` | 0 | `docs/requirements/log.md` | 1 | historical | the D-019 PR-4 row of the old definition; the new REQ-026 row supersedes it |
| K5 | `merged to` | 0 | `skills/dev-retro/SKILL.md` | 1 | changed | the new sentence: merged to `main` but in no tagged release is not released |
| K6 | `counts as released` | 0 | `.dev/followups.md` | 2 | changed | FU-027 row (new status; old text after Earlier) and FU-069 current-risk sentence |
| K6 | `counts as released` | 0 | `.dev/issue-114/cards-1.md` | 1 | historical | a record of earlier work; the records of Issue #120 (FU-027 row, CHANGELOG entry, REQ-026 sources) supersede what it says about this topic |
| K6 | `counts as released` | 0 | `.dev/issue-119/cards-1.md` | 1 | historical | a record of earlier work; the records of Issue #120 (FU-027 row, CHANGELOG entry, REQ-026 sources) supersede what it says about this topic |
| K6 | `counts as released` | 0 | `.dev/issue-122/plan.md` | 1 | historical | a record of earlier work; the records of Issue #120 (FU-027 row, CHANGELOG entry, REQ-026 sources) supersede what it says about this topic |
| K6 | `counts as released` | 0 | `CHANGELOG.md` | 1 | changed | the new entry |
| K6 | `counts as released` | 0 | `docs/requirements/REQ-026-lessons-skill.md` | 2 | changed | the new source and the Acceptance |
| K6 | `counts as released` | 0 | `docs/requirements/REQ-031-release-policy.md` | 1 | changed | new file, the source of the C1 e answer |
| K6 | `counts as released` | 0 | `docs/requirements/log.md` | 2 | changed | the new U1 row; the D-019 PR-4 row is history |
| K6 | `counts as released` | 0 | `skills/dev-retro/SKILL.md` | 1 | changed | the new definition |
| K7 | `released definition` | 0 | `.dev/issue-119/graph.json` | 1 | historical | a record of earlier work; the records of Issue #120 (FU-027 row, CHANGELOG entry, REQ-026 sources) supersede what it says about this topic |
| K7 | `released definition` | 0 | `docs/requirements/REQ-026-lessons-skill.md` | 2 | noted | two sources that record earlier answers; a source is not rewritten |
| K7 | `released definition` | 0 | `docs/requirements/log.md` | 2 | historical | rows of D-019 PR-4 and Issue #114; the new REQ-026 row supersedes them |
| K8 | `"released"` | 0 | `.dev/followups.md` | 3 | changed | FU-027, FU-069 and FU-070 rows edited |
| K8 | `"released"` | 0 | `.dev/issue-114/plan.md` | 4 | historical | a record of earlier work; the records of Issue #120 (FU-027 row, CHANGELOG entry, REQ-026 sources) supersede what it says about this topic |
| K8 | `"released"` | 0 | `.dev/issue-114/reviews/design-round-1.md` | 1 | historical | a record of earlier work; the records of Issue #120 (FU-027 row, CHANGELOG entry, REQ-026 sources) supersede what it says about this topic |
| K8 | `"released"` | 0 | `.dev/issue-119/cards-1.md` | 1 | historical | a record of earlier work; the records of Issue #120 (FU-027 row, CHANGELOG entry, REQ-026 sources) supersede what it says about this topic |
| K8 | `"released"` | 0 | `.dev/issue-119/plan.md` | 1 | historical | a record of earlier work; the records of Issue #120 (FU-027 row, CHANGELOG entry, REQ-026 sources) supersede what it says about this topic |
| K8 | `"released"` | 0 | `.dev/issue-122/plan.md` | 1 | historical | a record of earlier work; the records of Issue #120 (FU-027 row, CHANGELOG entry, REQ-026 sources) supersede what it says about this topic |
| K8 | `"released"` | 0 | `CHANGELOG.md` | 2 | changed | the new entry; the `[0.1.0]` line is historical, and the new entry supersedes it |
| K8 | `"released"` | 0 | `docs/requirements/REQ-030-plugin-version-policy.md` | 1 | noted | the new definition still depends on REQ-030 (plan D6) |
| K8 | `"released"` | 0 | `docs/requirements/log.md` | 1 | changed | the new U1 row |
| K9 | `tagged release` | 0 | `.dev/followups.md` | 5 | changed | FU-027, FU-069 and FU-070 rows edited; the FU-001 and FU-036 rows stay true (noted) |
| K9 | `tagged release` | 0 | `.dev/issue-114/cards-1.md` | 2 | historical | a record of earlier work; the records of Issue #120 (FU-027 row, CHANGELOG entry, REQ-026 sources) supersede what it says about this topic |
| K9 | `tagged release` | 0 | `.dev/issue-114/graph.json` | 1 | historical | a record of earlier work; the records of Issue #120 (FU-027 row, CHANGELOG entry, REQ-026 sources) supersede what it says about this topic |
| K9 | `tagged release` | 0 | `.dev/issue-114/plan.md` | 11 | historical | a record of earlier work; the records of Issue #120 (FU-027 row, CHANGELOG entry, REQ-026 sources) supersede what it says about this topic |
| K9 | `tagged release` | 0 | `.dev/issue-114/reviews/design-round-1.md` | 1 | historical | a record of earlier work; the records of Issue #120 (FU-027 row, CHANGELOG entry, REQ-026 sources) supersede what it says about this topic |
| K9 | `tagged release` | 0 | `.dev/issue-119/cards-1.md` | 6 | historical | a record of earlier work; the records of Issue #120 (FU-027 row, CHANGELOG entry, REQ-026 sources) supersede what it says about this topic |
| K9 | `tagged release` | 0 | `.dev/issue-8-decisions-changelog-core-feedback/reviews/round-1.md` | 1 | historical | a record of earlier work; the records of Issue #120 (FU-027 row, CHANGELOG entry, REQ-026 sources) supersede what it says about this topic |
| K9 | `tagged release` | 0 | `CHANGELOG.md` | 7 | changed | the new entry; the header and the Issue #119 entry stay true (noted); the `[0.1.0]` lines are historical |
| K9 | `tagged release` | 0 | `docs/requirements/REQ-018-changelog.md` | 2 | noted | the first tagged release is still `0.1.0` |
| K9 | `tagged release` | 0 | `docs/requirements/REQ-026-lessons-skill.md` | 10 | changed | new source, Acceptance, FU-027 note, accepted risk text and measure; one older source is a record (noted) |
| K9 | `tagged release` | 0 | `docs/requirements/REQ-031-release-policy.md` | 6 | changed | new file |
| K9 | `tagged release` | 0 | `docs/requirements/log.md` | 4 | changed | two new rows; two older rows are history |
| K9 | `tagged release` | 0 | `skills/dev-retro/SKILL.md` | 2 | changed | the new definition |
| K10 | `not verified, FU-069` | 0 | `.dev/followups.md` | 1 | historical | in the Earlier part of the FU-027 row; the new Done status supersedes it (REQ-026 has no hit now: its stale note is rewritten) |
| K10 | `not verified, FU-069` | 0 | `.dev/issue-119/plan.md` | 1 | historical | a record of earlier work; the records of Issue #120 (FU-027 row, CHANGELOG entry, REQ-026 sources) supersede what it says about this topic |
| K10 | `not verified, FU-069` | 0 | `.dev/issue-122/cards-1.md` | 2 | historical | a record of earlier work; the records of Issue #120 (FU-027 row, CHANGELOG entry, REQ-026 sources) supersede what it says about this topic |
| K10 | `not verified, FU-069` | 0 | `.dev/issue-122/plan.md` | 9 | historical | a record of earlier work; the records of Issue #120 (FU-027 row, CHANGELOG entry, REQ-026 sources) supersede what it says about this topic |
| K10 | `not verified, FU-069` | 0 | `CHANGELOG.md` | 1 | historical | the `[0.1.0]` notes; the Issue #122 entry and the new entry supersede the Cowork part |
| K10 | `not verified, FU-069` | 0 | `docs/requirements/log.md` | 2 | historical | Issue #114 rows; later rows supersede them |
| K11 | `dev-retro/SKILL.md:` | 0 | `.dev/followups.md` | 1 | noted | the FU-022 row; the header rule of `.dev/followups.md` leaves the cites of earlier rows as they are; the FU-027 cite is replaced (MR121-02) |
| K11 | `dev-retro/SKILL.md:` | 0 | `.dev/issue-101/cards-12.md` | 1 | historical | a record of earlier work; the records of Issue #120 (FU-027 row, CHANGELOG entry, REQ-026 sources) supersede what it says about this topic |
| K11 | `dev-retro/SKILL.md:` | 0 | `.dev/issue-106/plan.md` | 2 | historical | a record of earlier work; the records of Issue #120 (FU-027 row, CHANGELOG entry, REQ-026 sources) supersede what it says about this topic |
| K11 | `dev-retro/SKILL.md:` | 0 | `.dev/issue-119/cards-1.md` | 2 | historical | a record of earlier work; the records of Issue #120 (FU-027 row, CHANGELOG entry, REQ-026 sources) supersede what it says about this topic |
| K11 | `dev-retro/SKILL.md:` | 0 | `.dev/issue-119/plan.md` | 2 | historical | a record of earlier work; the records of Issue #120 (FU-027 row, CHANGELOG entry, REQ-026 sources) supersede what it says about this topic |
| K11 | `dev-retro/SKILL.md:` | 0 | `.dev/issue-122/plan.md` | 1 | historical | a record of earlier work; the records of Issue #120 (FU-027 row, CHANGELOG entry, REQ-026 sources) supersede what it says about this topic |
| K12 | `REQ-026-lessons-skill.md:` | 0 | `.dev/followups.md` | 1 | noted | the FU-022 row, as for K11 |
| K12 | `REQ-026-lessons-skill.md:` | 0 | `.dev/issue-122/plan.md` | 1 | historical | a record of earlier work; the records of Issue #120 (FU-027 row, CHANGELOG entry, REQ-026 sources) supersede what it says about this topic |
| K13 | `REQ-030-plugin-version-policy.md:` | 0 | `.dev/issue-122/cards-1.md` | 2 | historical | a record of earlier work; the records of Issue #120 (FU-027 row, CHANGELOG entry, REQ-026 sources) supersede what it says about this topic |
| K13 | `REQ-030-plugin-version-policy.md:` | 0 | `.dev/issue-122/plan.md` | 2 | historical | a record of earlier work; the records of Issue #120 (FU-027 row, CHANGELOG entry, REQ-026 sources) supersede what it says about this topic |
| K14 | `publish only` | 0 | `docs/requirements/REQ-026-lessons-skill.md` | 1 | changed | the new mark (card C1-3 (a)) |
| K14 | `publish only` | 0 | `skills/dev-retro/SKILL.md` | 1 | changed | the new mark (card C1-3 (a)) |
| K15 | `fix status` | 0 | `CHANGELOG.md` | 1 | historical | the `[0.1.0]` notes; the sentence is still true |
| K15 | `fix status` | 0 | `docs/requirements/REQ-026-lessons-skill.md` | 2 | changed | the Acceptance keeps the sentence in the new text; one source records card D19-PR2-C1 (noted) |
| K15 | `fix status` | 0 | `docs/requirements/log.md` | 1 | historical | the D-019 PR-2 row; the sentence is still true |
| K15 | `fix status` | 0 | `skills/dev-retro/SKILL.md` | 1 | changed | the sentence is kept in the new text |
| K16 | `REQ-031` | 0 | `CHANGELOG.md` | 2 | changed | the new entry |
| K16 | `REQ-031` | 0 | `docs/requirements/REQ-026-lessons-skill.md` | 2 | changed | the new source and Related |
| K16 | `REQ-031` | 0 | `docs/requirements/REQ-031-release-policy.md` | 1 | changed | new file |
| K16 | `REQ-031` | 0 | `docs/requirements/index.md` | 1 | changed | the new row |
| K16 | `REQ-031` | 0 | `docs/requirements/log.md` | 2 | changed | the two U2 rows |
| K17 | `worth a tag` | 0 | `CHANGELOG.md` | 1 | changed | the new entry |
| K17 | `worth a tag` | 0 | `docs/requirements/REQ-031-release-policy.md` | 4 | changed | new file |
| K17 | `worth a tag` | 0 | `docs/requirements/index.md` | 1 | changed | the new row |
| K17 | `worth a tag` | 0 | `docs/requirements/log.md` | 1 | changed | the U2 REQ-031 row |
| K18 | `「released」` | 0 | `.dev/issue-114/cards-1.md` | 1 | historical | a record of earlier work; the records of Issue #120 (FU-027 row, CHANGELOG entry, REQ-026 sources) supersede what it says about this topic |
| K18 | `「released」` | 0 | `.dev/issue-119/cards-1.md` | 5 | historical | a record of earlier work; the records of Issue #120 (FU-027 row, CHANGELOG entry, REQ-026 sources) supersede what it says about this topic |
| K19 | `released` | 0 | `.dev/followups.md` | 3 | changed | FU-027, FU-069 and FU-070 rows edited |
| K19 | `released` | 0 | `.dev/issue-106/plan.md` | 1 | historical | a record of earlier work; the records of Issue #120 (FU-027 row, CHANGELOG entry, REQ-026 sources) supersede what it says about this topic |
| K19 | `released` | 0 | `.dev/issue-114/cards-1.md` | 4 | historical | a record of earlier work; the records of Issue #120 (FU-027 row, CHANGELOG entry, REQ-026 sources) supersede what it says about this topic |
| K19 | `released` | 0 | `.dev/issue-114/cards-2.md` | 1 | historical | a record of earlier work; the records of Issue #120 (FU-027 row, CHANGELOG entry, REQ-026 sources) supersede what it says about this topic |
| K19 | `released` | 0 | `.dev/issue-114/plan.md` | 17 | historical | a record of earlier work; the records of Issue #120 (FU-027 row, CHANGELOG entry, REQ-026 sources) supersede what it says about this topic |
| K19 | `released` | 0 | `.dev/issue-114/reviews/design-round-1.md` | 2 | historical | a record of earlier work; the records of Issue #120 (FU-027 row, CHANGELOG entry, REQ-026 sources) supersede what it says about this topic |
| K19 | `released` | 0 | `.dev/issue-115/plan.md` | 1 | historical | a record of earlier work; the records of Issue #120 (FU-027 row, CHANGELOG entry, REQ-026 sources) supersede what it says about this topic |
| K19 | `released` | 0 | `.dev/issue-119/cards-1.md` | 10 | historical | a record of earlier work; the records of Issue #120 (FU-027 row, CHANGELOG entry, REQ-026 sources) supersede what it says about this topic |
| K19 | `released` | 0 | `.dev/issue-119/graph.json` | 2 | historical | a record of earlier work; the records of Issue #120 (FU-027 row, CHANGELOG entry, REQ-026 sources) supersede what it says about this topic |
| K19 | `released` | 0 | `.dev/issue-119/plan.md` | 10 | historical | a record of earlier work; the records of Issue #120 (FU-027 row, CHANGELOG entry, REQ-026 sources) supersede what it says about this topic |
| K19 | `released` | 0 | `.dev/issue-122/plan.md` | 1 | historical | a record of earlier work; the records of Issue #120 (FU-027 row, CHANGELOG entry, REQ-026 sources) supersede what it says about this topic |
| K19 | `released` | 0 | `.dev/issue-8-decisions-changelog-core-feedback/graph.json` | 1 | historical | a record of earlier work; the records of Issue #120 (FU-027 row, CHANGELOG entry, REQ-026 sources) supersede what it says about this topic |
| K19 | `released` | 0 | `.dev/issue-96-model-config/plan.md` | 1 | historical | a record of earlier work; the records of Issue #120 (FU-027 row, CHANGELOG entry, REQ-026 sources) supersede what it says about this topic |
| K19 | `released` | 0 | `CHANGELOG.md` | 10 | changed | the new entry; the header and the `[Unreleased]` heading stay true (noted); the `[0.1.0]` lines are historical |
| K19 | `released` | 0 | `docs/design-proposal.md` | 1 | noted | "only after the fix is released" stays true (plan D6) |
| K19 | `released` | 0 | `docs/requirements/REQ-018-changelog.md` | 1 | noted | the hit is `[Unreleased]` |
| K19 | `released` | 0 | `docs/requirements/REQ-020-minimal-ci.md` | 1 | noted | the hit is `[Unreleased]` |
| K19 | `released` | 0 | `docs/requirements/REQ-026-lessons-skill.md` | 8 | changed | new source, Acceptance and FU-027 note; two older sources are records (noted) |
| K19 | `released` | 0 | `docs/requirements/REQ-030-plugin-version-policy.md` | 1 | noted | the new definition still depends on REQ-030 (plan D6) |
| K19 | `released` | 0 | `docs/requirements/REQ-031-release-policy.md` | 2 | changed | new file |
| K19 | `released` | 0 | `docs/requirements/log.md` | 6 | changed | the new U1 row; the older rows are history (some hit `[Unreleased]`) |
| K19 | `released` | 0 | `skills/dev-retro/SKILL.md` | 4 | changed | the new text |
| K19 | `released` | 0 | `vendor/engineering-workflow-core/CHANGELOG.md` | 3 | noted | upstream Core text, not a rule of this pack |
| K19 | `released` | 0 | `vendor/engineering-workflow-core/README.md` | 1 | noted | upstream Core text, not a rule of this pack |
| K19 | `released` | 0 | `vendor/engineering-workflow-core/docs/maintenance/2026-10-31-consumer-feedback.md` | 1 | noted | upstream Core text, not a rule of this pack |
| K19 | `released` | 0 | `vendor/engineering-workflow-core/docs/maintenance/2026-11-01-remaining-feedback.md` | 1 | noted | upstream Core text, not a rule of this pack |
| K20 | `Word-for-word review and posting` | 0 | `.dev/followups.md` | 2 | changed | the FU-027 row now cites the section (MR121-02); the FU-069 row cites it |
| K20 | `Word-for-word review and posting` | 0 | `docs/requirements/REQ-026-lessons-skill.md` | 1 | changed | the measure names the section |
| K20 | `Word-for-word review and posting` | 0 | `skills/dev-retro/SKILL.md` | 1 | noted | the section heading |

### Results (node V close-out records, 2026-12-02)

Run by the node V close-out records dispatch (`dev-implementer`), after
review round 5 (`reviews/impl-round-3.md`) and after the R5 re-wrap of
`CHANGELOG.md`, before this dispatch wrote its records in
`.dev/issue-120/` (files there get no rows). HEAD = base
`22ad9a97421f75fa8b95f6dea552b41011e7098b`.

Value rule, checked by reading before use: the base ID has 40 characters,
all `[0-9a-f]`; K1 to K36 are not empty and hold only printable
characters, with no `'`, `\`, line break or Unicode format character (K8
holds `"`, and K18 holds the brackets 「 and 」, which are printable);
`docs/requirements` matches the folder pattern, and `.dev/config.json`
sets no `requirements_dir`.

Added strings. The later rounds (dispatch U4, card C3-4 (a); fix rounds
1 and 2, cards V1 to V5 and W1, W2; review rounds 3 and 4) changed a
requirement, wordings and findings that K1 to K20 do not cover. By the
method of `dev-plan` step 6 (IDs of changed rules, decisions and findings
first, then each changed wording), this run adds K21 to K36. The main
agent's run on the staged index before the commit uses K1 to K36.

| ID | String | Why |
| --- | --- | --- |
| K21 | `REQ-030` | changed requirement (card C3-4 (a)) |
| K22 | `issue-120/cards-2.md` | decisions V1 to V5 (fix round 1); the card IDs alone are too short for a search |
| K23 | `issue-120/cards-3.md` | decisions W1 and W2 (fix round 2) |
| K24 | `V3-00` | findings V3-001 to V3-004 (review round 3) |
| K25 | `S3-00` | findings S3-001 to S3-007 (review round 3) |
| K26 | `V4-00` | finding V4-001 (review round 4) |
| K27 | `S4-00` | findings S4-001 and S4-002 (review round 4) |
| K28 | `carries the matching section` | old REQ-030 Need wording (card C3-4 (a)) |
| K29 | `release notes of its tag` | old `CHANGELOG.md` header wording (card C3-4 (a)) |
| K30 | `release notes` | REQ-031 item 4 changes what the notes hold; also finds the zh README text, which uses these English words |
| K31 | `not fixed` | V1 wording |
| K32 | `promotes or publishes` | V2 wording (the session of the confirmation) |
| K33 | `contains the fix` | V3 and W2 wording |
| K34 | `accepted by name` | W1 wording |
| K35 | `accepted in a card` | the item-1 wording; W1 makes the item-3 wording narrower |
| K36 | `only deferred` | W1 wording |

Limits of the added strings: K24 to K27 are prefixes, so they also find
longer IDs of other Issues that contain them (for example `FU25S3-001`)
and IDs of other Issues in the same form; each such row is read. K22 and
K23 find only citations with the folder name.

How they ran: as in "Results (dispatch U)". A temporary index in the
scratchpad of this dispatch (`GIT_INDEX_FILE` set to a file outside the
repository; `git read-tree HEAD` at the base, then `git add` of the eight
changed or new files and `.dev/issue-120`; exit 0 each); `git diff
--cached --name-status HEAD` on it listed the seven modified files and
nine added files (eight in `.dev/issue-120/` and REQ-031). Each command of
the search list and of co-change rule 1 ran alone, from the top of the
worktree (`git rev-parse --show-prefix` printed an empty line), with that
index; the output of each went to a file, with no pipeline. The shared
index did not change: its SHA-256 was the same before and after the run,
and `git status --porcelain --untracked-files=all` gave the same 16 lines
(seven modified files, nine untracked files). The `git add` wrote blob
objects to the object store of the repository; no ref changed. Before the
commit, the main agent runs both again on the real staged index (dev-plan
step 6).

Co-change rule 1: the `--name-only` command exited 0 and listed
`docs/requirements/REQ-026-lessons-skill.md`,
`docs/requirements/REQ-030-plugin-version-policy.md`,
`docs/requirements/REQ-031-release-policy.md`,
`docs/requirements/index.md` and `docs/requirements/log.md`. The `-U0`
command on `log.md` exited 0 with eight `+|` rows (REQ column: REQ-026;
REQ-031; REQ-026; REQ-031; REQ-030; REQ-026, REQ-031; REQ-026; REQ-026)
and no `-|` row. Each changed REQ file (REQ-026, REQ-030, REQ-031) has its
ID in a `+|` row (a Python check of the second cell). Result: pass. Limit
(dev-plan step 6): one row per change of a file is found only by reading.

Search list: every exit code of K1 to K36 is 0. K26 and K29 hit only
files in `.dev/issue-120/`, so they have no row: the old header wording
of K29 is gone from every other file.

K1 to K20: a Python comparison with the table of "Results (dispatch U)"
gives 117 rows with the same path and count, 10 rows with a new count and
1 new row (K16, REQ-030); there is no row that has gone. The 117 rows keep
their disposition and reason: the older `.dev/` folders and the other
files with those rows did not change since, and for the eight changed
files this dispatch read each hit again. The 11 rows that differ:

| ID | String | Exit | File | Count | Disposition | Reason |
| --- | --- | --- | --- | --- | --- | --- |
| K1 | `FU-027` | 0 | `docs/requirements/log.md` | 5 | changed | the U1 row and the row of the record fixes of dispatch VF; the older rows are append-only history |
| K9 | `tagged release` | 0 | `CHANGELOG.md` | 9 | changed | the new entry, which has more hits after fix rounds 1 and 2; the header and the Issue #119 entry stay true (noted); the `[0.1.0]` lines are historical |
| K9 | `tagged release` | 0 | `docs/requirements/REQ-026-lessons-skill.md` | 12 | changed | the Acceptance after fix rounds 1 and 2, the new sources, the FU-027 note, the accepted risk text and the measure; one older source is a record (noted) |
| K9 | `tagged release` | 0 | `docs/requirements/log.md` | 5 | changed | the U1, U2 and V1 to V5 rows; two older rows are history |
| K9 | `tagged release` | 0 | `skills/dev-retro/SKILL.md` | 4 | changed | item 1 (V1), the definition and the confirmation of item 3 |
| K16 | `REQ-031` | 0 | `CHANGELOG.md` | 4 | changed | the header sentence (card C3-4 (a)) and the new entry |
| K16 | `REQ-031` | 0 | `docs/requirements/REQ-030-plugin-version-policy.md` | 2 | changed | the source entry of card C3-4 (a) and Related |
| K16 | `REQ-031` | 0 | `docs/requirements/log.md` | 5 | changed | the U2, U4 and record-fix rows |
| K19 | `released` | 0 | `docs/requirements/REQ-026-lessons-skill.md` | 9 | changed | new source, Acceptance and FU-027 note; two older sources are records (noted); the count changed with the fix rounds |
| K19 | `released` | 0 | `docs/requirements/REQ-031-release-policy.md` | 3 | changed | new file; the Notes item on item 4 adds one hit |
| K20 | `Word-for-word review and posting` | 0 | `docs/requirements/REQ-026-lessons-skill.md` | 2 | changed | the Acceptance names the section, and the measure names it; the count changed after dispatch U |

K21 to K36 (no row for `.dev/issue-120/`):

| ID | String | Exit | File | Count | Disposition | Reason |
| --- | --- | --- | --- | --- | --- | --- |
| K21 | `REQ-030` | 0 | `.dev/followups.md` | 3 | noted | FU-069 and FU-070 cite the `version` part of REQ-030, which does not change; the hit in the Earlier part of the FU-027 row records the C1 (e) answer, and the REQ-030 `sources` entry of card C3-4 (a) supersedes it |
| K21 | `REQ-030` | 0 | `.dev/issue-114/cards-1.md` | 2 | historical | a record of earlier work; it cites REQ-030 for the `version` policy, which does not change, or for the Release text that the REQ-030 `sources` entry and the `log.md` row of card C3-4 (a) supersede |
| K21 | `REQ-030` | 0 | `.dev/issue-114/cards-2.md` | 6 | historical | a record of earlier work; it cites REQ-030 for the `version` policy, which does not change, or for the Release text that the REQ-030 `sources` entry and the `log.md` row of card C3-4 (a) supersede |
| K21 | `REQ-030` | 0 | `.dev/issue-114/graph.json` | 11 | historical | a record of earlier work; it cites REQ-030 for the `version` policy, which does not change, or for the Release text that the REQ-030 `sources` entry and the `log.md` row of card C3-4 (a) supersede |
| K21 | `REQ-030` | 0 | `.dev/issue-114/plan.md` | 20 | historical | a record of earlier work; it cites REQ-030 for the `version` policy, which does not change, or for the Release text that the REQ-030 `sources` entry and the `log.md` row of card C3-4 (a) supersede |
| K21 | `REQ-030` | 0 | `.dev/issue-114/reviews/impl-u1-round-1.md` | 5 | historical | a record of earlier work; it cites REQ-030 for the `version` policy, which does not change, or for the Release text that the REQ-030 `sources` entry and the `log.md` row of card C3-4 (a) supersede |
| K21 | `REQ-030` | 0 | `.dev/issue-114/reviews/impl-u1-round-2.md` | 3 | historical | a record of earlier work; it cites REQ-030 for the `version` policy, which does not change, or for the Release text that the REQ-030 `sources` entry and the `log.md` row of card C3-4 (a) supersede |
| K21 | `REQ-030` | 0 | `.dev/issue-114/reviews/impl-u2-round-1.md` | 1 | historical | a record of earlier work; it cites REQ-030 for the `version` policy, which does not change, or for the Release text that the REQ-030 `sources` entry and the `log.md` row of card C3-4 (a) supersede |
| K21 | `REQ-030` | 0 | `.dev/issue-114/reviews/impl-u3-round-1.md` | 3 | historical | a record of earlier work; it cites REQ-030 for the `version` policy, which does not change, or for the Release text that the REQ-030 `sources` entry and the `log.md` row of card C3-4 (a) supersede |
| K21 | `REQ-030` | 0 | `.dev/issue-119/cards-1.md` | 11 | historical | a record of earlier work; it cites REQ-030 for the `version` policy, which does not change, or for the Release text that the REQ-030 `sources` entry and the `log.md` row of card C3-4 (a) supersede |
| K21 | `REQ-030` | 0 | `.dev/issue-119/graph.json` | 5 | historical | a record of earlier work; it cites REQ-030 for the `version` policy, which does not change, or for the Release text that the REQ-030 `sources` entry and the `log.md` row of card C3-4 (a) supersede |
| K21 | `REQ-030` | 0 | `.dev/issue-119/plan.md` | 18 | historical | a record of earlier work; it cites REQ-030 for the `version` policy, which does not change, or for the Release text that the REQ-030 `sources` entry and the `log.md` row of card C3-4 (a) supersede |
| K21 | `REQ-030` | 0 | `.dev/issue-122/cards-1.md` | 27 | historical | a record of earlier work; it cites REQ-030 for the `version` policy, which does not change, or for the Release text that the REQ-030 `sources` entry and the `log.md` row of card C3-4 (a) supersede |
| K21 | `REQ-030` | 0 | `.dev/issue-122/plan.md` | 21 | historical | a record of earlier work; it cites REQ-030 for the `version` policy, which does not change, or for the Release text that the REQ-030 `sources` entry and the `log.md` row of card C3-4 (a) supersede |
| K21 | `REQ-030` | 0 | `CHANGELOG.md` | 6 | changed | the new entry says what the REQ-030 Need lost; the Issue #119 and #122 entries and the `[0.1.0]` lines cite the `version` policy, which does not change (noted) |
| K21 | `REQ-030` | 0 | `README.md` | 2 | noted | zh and EN: the manifests set no `version`, still true; README is out of scope (plan D6) |
| K21 | `REQ-030` | 0 | `docs/requirements/REQ-018-changelog.md` | 1 | noted | a Related link; still true |
| K21 | `REQ-030` | 0 | `docs/requirements/REQ-026-lessons-skill.md` | 5 | changed | the new C1 (e) source records the answer of 2026-11-30 with its words on REQ-030 (for the Need, the REQ-030 source of card C3-4 (a) supersedes them); the FU-027 note cites REQ-030 for the Cowork path; an older source, `depends_on` and Related stay true (noted) |
| K21 | `REQ-030` | 0 | `docs/requirements/REQ-028-user-level-read-grant.md` | 2 | noted | cites REQ-030 for no `version` in the manifests; still true |
| K21 | `REQ-030` | 0 | `docs/requirements/REQ-030-plugin-version-policy.md` | 2 | changed | the ID of the file and the new source entry of card C3-4 (a) |
| K21 | `REQ-030` | 0 | `docs/requirements/REQ-031-release-policy.md` | 7 | changed | new file |
| K21 | `REQ-030` | 0 | `docs/requirements/index.md` | 1 | noted | the REQ-030 row title stays true after card C3-4 (a) |
| K21 | `REQ-030` | 0 | `docs/requirements/log.md` | 10 | changed | the card C3-4 (a) row; the older rows are append-only history |
| K21 | `REQ-030` | 0 | `scripts/check_pack.py` | 1 | noted | the check that refuses `version` in the manifests; that part of REQ-030 does not change |
| K21 | `REQ-030` | 0 | `tests/test_core_checks.py` | 1 | noted | a test of that check; still true |
| K21 | `REQ-030` | 0 | `vendor/engineering-workflow-core.lock.json` | 1 | noted | the consumer version note (commit SHA, no `version`); still true |
| K22 | `issue-120/cards-2.md` | 0 | `.dev/followups.md` | 1 | changed | the FU-027 Done status cites cards V1 to V5 (fix of V4-001) |
| K22 | `issue-120/cards-2.md` | 0 | `CHANGELOG.md` | 1 | changed | the new entry |
| K22 | `issue-120/cards-2.md` | 0 | `docs/requirements/REQ-026-lessons-skill.md` | 5 | changed | the V1 to V5 source entry, the Acceptance citations and the citation of the Notes aid |
| K22 | `issue-120/cards-2.md` | 0 | `docs/requirements/log.md` | 1 | changed | the V1 to V5 row |
| K23 | `issue-120/cards-3.md` | 0 | `.dev/followups.md` | 1 | changed | the FU-027 Done status cites cards W1 (a) and W2 (a) |
| K23 | `issue-120/cards-3.md` | 0 | `CHANGELOG.md` | 2 | changed | the new entry |
| K23 | `issue-120/cards-3.md` | 0 | `docs/requirements/REQ-026-lessons-skill.md` | 2 | changed | the W1 and W2 source entry and the Acceptance citation |
| K23 | `issue-120/cards-3.md` | 0 | `docs/requirements/log.md` | 1 | changed | the W1 and W2 row |
| K24 | `V3-00` | 0 | `docs/requirements/log.md` | 1 | changed | the row of the record fixes of dispatch VF |
| K25 | `S3-00` | 0 | `.dev/followups.md` | 5 | noted | IDs of findings of another Issue or review, in their own number space; not a finding of Issue #120, and the text stays true |
| K25 | `S3-00` | 0 | `.dev/issue-119/plan.md` | 3 | noted | IDs of findings of another Issue or review, in their own number space; not a finding of Issue #120, and the text stays true |
| K25 | `S3-00` | 0 | `.dev/issue-12-minimal-ci/reviews/round-3.md` | 1 | noted | IDs of findings of another Issue or review, in their own number space; not a finding of Issue #120, and the text stays true |
| K25 | `S3-00` | 0 | `.dev/issue-31-fu005-pr3/reviews/round-0-security-design.md` | 1 | noted | IDs of findings of another Issue or review, in their own number space; not a finding of Issue #120, and the text stays true |
| K25 | `S3-00` | 0 | `.dev/issue-31-fu005-pr3/reviews/round-2-narrow-and-scan.md` | 2 | noted | IDs of findings of another Issue or review, in their own number space; not a finding of Issue #120, and the text stays true |
| K25 | `S3-00` | 0 | `.dev/issue-31-fu005-pr3/reviews/round-3-narrow-and-scan.md` | 3 | noted | IDs of findings of another Issue or review, in their own number space; not a finding of Issue #120, and the text stays true |
| K25 | `S3-00` | 0 | `.dev/issue-31-fu005-pr3/reviews/round-4-confirmation-and-scan.md` | 3 | noted | IDs of findings of another Issue or review, in their own number space; not a finding of Issue #120, and the text stays true |
| K25 | `S3-00` | 0 | `.dev/issue-64-fu025-skill-paths/plan.md` | 4 | noted | IDs of findings of another Issue or review, in their own number space; not a finding of Issue #120, and the text stays true |
| K25 | `S3-00` | 0 | `.dev/issue-66-user-level-install/plan.md` | 7 | noted | IDs of findings of another Issue or review, in their own number space; not a finding of Issue #120, and the text stays true |
| K25 | `S3-00` | 0 | `.dev/issue-73-model-routing/plan.md` | 2 | noted | IDs of findings of another Issue or review, in their own number space; not a finding of Issue #120, and the text stays true |
| K25 | `S3-00` | 0 | `.dev/issue-73-model-routing/reviews/round-3.md` | 3 | noted | IDs of findings of another Issue or review, in their own number space; not a finding of Issue #120, and the text stays true |
| K25 | `S3-00` | 0 | `.dev/issue-73-model-routing/reviews/round-4.md` | 1 | noted | IDs of findings of another Issue or review, in their own number space; not a finding of Issue #120, and the text stays true |
| K25 | `S3-00` | 0 | `docs/design-proposal.md` | 2 | noted | IDs of findings of another Issue or review, in their own number space; not a finding of Issue #120, and the text stays true |
| K25 | `S3-00` | 0 | `docs/requirements/REQ-009-subagent-model-effort.md` | 2 | noted | IDs of findings of another Issue or review, in their own number space; not a finding of Issue #120, and the text stays true |
| K25 | `S3-00` | 0 | `docs/requirements/REQ-011-security-review-before-commit-push.md` | 2 | noted | IDs of findings of another Issue or review, in their own number space; not a finding of Issue #120, and the text stays true |
| K25 | `S3-00` | 0 | `docs/requirements/REQ-026-lessons-skill.md` | 2 | noted | IDs of findings of another Issue or review, in their own number space; not a finding of Issue #120, and the text stays true |
| K25 | `S3-00` | 0 | `docs/requirements/log.md` | 4 | changed | the row of the record fixes of dispatch VF; the other rows name findings of other Issues (history) |
| K25 | `S3-00` | 0 | `tests/test_core_checks.py` | 6 | noted | IDs of findings of another Issue or review, in their own number space; not a finding of Issue #120, and the text stays true |
| K26 | `V4-00` | 0 | (none outside `.dev/issue-120/`) | - | - | every hit is in `.dev/issue-120/`, which gets no row |
| K27 | `S4-00` | 0 | `CHANGELOG.md` | 1 | noted | IDs of findings of another Issue or review, in their own number space; not a finding of Issue #120, and the text stays true |
| K27 | `S4-00` | 0 | `docs/design-proposal.md` | 2 | noted | IDs of findings of another Issue or review, in their own number space; not a finding of Issue #120, and the text stays true |
| K27 | `S4-00` | 0 | `docs/requirements/REQ-011-security-review-before-commit-push.md` | 2 | noted | IDs of findings of another Issue or review, in their own number space; not a finding of Issue #120, and the text stays true |
| K27 | `S4-00` | 0 | `docs/requirements/REQ-026-lessons-skill.md` | 1 | changed | the W1 and W2 source entry names S4-001 and S4-002 |
| K27 | `S4-00` | 0 | `docs/requirements/log.md` | 2 | changed | the W1 and W2 row; the other row names a finding of another Issue (history) |
| K27 | `S4-00` | 0 | `tests/test_push_precheck.py` | 1 | noted | IDs of findings of another Issue or review, in their own number space; not a finding of Issue #120, and the text stays true |
| K28 | `carries the matching section` | 0 | `docs/requirements/REQ-030-plugin-version-policy.md` | 1 | changed | the new source entry names the deleted half sentence; the Need no longer has it |
| K28 | `carries the matching section` | 0 | `docs/requirements/log.md` | 1 | changed | the card C3-4 (a) row names the deleted half sentence |
| K29 | `release notes of its tag` | 0 | (none outside `.dev/issue-120/`) | - | - | every hit is in `.dev/issue-120/`, which gets no row |
| K30 | `release notes` | 0 | `.dev/followups.md` | 3 | noted | one row is about R-REV-9 scan targets; the Earlier part of the FU-027 row records the C1 (e) answer; the FU-069 row says that the `[0.1.0]` notes name the limits, still true |
| K30 | `release notes` | 0 | `.dev/issue-106/plan.md` | 1 | noted | release notes as a target of the R-REV-9 scans, another topic; still true |
| K30 | `release notes` | 0 | `.dev/issue-106/pr2-c12-design.md` | 1 | noted | release notes as a target of the R-REV-9 scans, another topic; still true |
| K30 | `release notes` | 0 | `.dev/issue-106/reviews/pr3-round-1.md` | 1 | noted | release notes as a target of the R-REV-9 scans, another topic; still true |
| K30 | `release notes` | 0 | `.dev/issue-114/cards-1.md` | 1 | historical | a record of earlier work; where it says that a release section serves as the release notes, the `CHANGELOG.md` header sentence and REQ-031 item 4 (card C3-4 (a)) supersede it; other hits are earlier completeness tables or still true |
| K30 | `release notes` | 0 | `.dev/issue-114/plan.md` | 4 | historical | a record of earlier work; where it says that a release section serves as the release notes, the `CHANGELOG.md` header sentence and REQ-031 item 4 (card C3-4 (a)) supersede it; other hits are earlier completeness tables or still true |
| K30 | `release notes` | 0 | `.dev/issue-114/reviews/design-round-1.md` | 2 | historical | a record of earlier work; where it says that a release section serves as the release notes, the `CHANGELOG.md` header sentence and REQ-031 item 4 (card C3-4 (a)) supersede it; other hits are earlier completeness tables or still true |
| K30 | `release notes` | 0 | `.dev/issue-119/cards-1.md` | 1 | historical | a record of earlier work; where it says that a release section serves as the release notes, the `CHANGELOG.md` header sentence and REQ-031 item 4 (card C3-4 (a)) supersede it; other hits are earlier completeness tables or still true |
| K30 | `release notes` | 0 | `.dev/issue-119/plan.md` | 2 | historical | a record of earlier work; where it says that a release section serves as the release notes, the `CHANGELOG.md` header sentence and REQ-031 item 4 (card C3-4 (a)) supersede it; other hits are earlier completeness tables or still true |
| K30 | `release notes` | 0 | `.dev/issue-12-minimal-ci/reviews/round-1.md` | 1 | noted | release notes as a target of the R-REV-9 scans, another topic; still true |
| K30 | `release notes` | 0 | `.dev/issue-122/plan.md` | 1 | historical | a record of earlier work; where it says that a release section serves as the release notes, the `CHANGELOG.md` header sentence and REQ-031 item 4 (card C3-4 (a)) supersede it; other hits are earlier completeness tables or still true |
| K30 | `release notes` | 0 | `.dev/issue-4-commit-security/reviews/round-2.md` | 1 | noted | release notes as a target of the R-REV-9 scans, another topic; still true |
| K30 | `release notes` | 0 | `CHANGELOG.md` | 5 | changed | the header sentence and the new entry (card C3-4 (a); the definition); one older entry is about R-REV-9 scan targets (noted) |
| K30 | `release notes` | 0 | `README.md` | 2 | noted | zh and EN: a tag with release notes, still true; README is out of scope (plan D6) |
| K30 | `release notes` | 0 | `docs/requirements/REQ-011-security-review-before-commit-push.md` | 2 | noted | release notes as a target of the R-REV-9 scans, another topic; still true |
| K30 | `release notes` | 0 | `docs/requirements/REQ-020-minimal-ci.md` | 1 | noted | release notes as a target of the R-REV-9 scans, another topic; still true |
| K30 | `release notes` | 0 | `docs/requirements/REQ-021-platform-profile.md` | 1 | noted | release notes as a target of the R-REV-9 scans, another topic; still true |
| K30 | `release notes` | 0 | `docs/requirements/REQ-026-lessons-skill.md` | 2 | changed | the C1 (e) source and the Acceptance definition |
| K30 | `release notes` | 0 | `docs/requirements/REQ-030-plugin-version-policy.md` | 1 | changed | the new source entry of card C3-4 (a) |
| K30 | `release notes` | 0 | `docs/requirements/REQ-031-release-policy.md` | 4 | changed | new file (item 4 and its sources) |
| K30 | `release notes` | 0 | `docs/requirements/log.md` | 4 | changed | the U2 and U4 rows; one older row is about R-REV-9 scan targets (history) |
| K30 | `release notes` | 0 | `skills/dev-retro/SKILL.md` | 2 | changed | the definition and the evidence list |
| K30 | `release notes` | 0 | `vendor/engineering-workflow-core/CHANGELOG.md` | 1 | noted | upstream Core text, not a rule of this pack |
| K30 | `release notes` | 0 | `vendor/engineering-workflow-core/docs/maintenance/issue-22-23-upstream-candidate.md` | 3 | noted | upstream Core text, not a rule of this pack |
| K30 | `release notes` | 0 | `vendor/engineering-workflow-core/docs/provenance/source-map.md` | 1 | noted | upstream Core text, not a rule of this pack |
| K30 | `release notes` | 0 | `vendor/engineering-workflow-core/docs/releases/v0.4.0.md` | 1 | noted | upstream Core text, not a rule of this pack |
| K31 | `not fixed` | 0 | `.dev/followups.md` | 1 | noted | another topic: a finding that is not fixed in the same round |
| K31 | `not fixed` | 0 | `.dev/issue-106/plan.md` | 1 | noted | another topic: a finding or note that is not fixed in a round; still true |
| K31 | `not fixed` | 0 | `.dev/issue-114/cards-1.md` | 1 | historical | quotes the item-1 rule text of the base; the V1 records (REQ-026 `sources`, `log.md` row) supersede it |
| K31 | `not fixed` | 0 | `.dev/issue-64-fu025-skill-paths/plan.md` | 1 | noted | another topic: a finding or note that is not fixed in a round; still true |
| K31 | `not fixed` | 0 | `.dev/issue-95-readback-gate-reviews/plan.md` | 1 | noted | another topic: a finding or note that is not fixed in a round; still true |
| K31 | `not fixed` | 0 | `.dev/issue-96-pr2/plan.md` | 1 | noted | another topic: a finding or note that is not fixed in a round; still true |
| K31 | `not fixed` | 0 | `CHANGELOG.md` | 2 | changed | the new entry (V1); the D-019 entry on an unknown fix status stays true (noted) |
| K31 | `not fixed` | 0 | `docs/design-proposal.md` | 3 | noted | two hits are about findings that are not fixed in a round (another topic); one is the security wait, which stays true (plan D6) |
| K31 | `not fixed` | 0 | `docs/requirements/REQ-014-requirement-relation.md` | 2 | noted | another topic: a REQ-GAP is not fixed in the same round |
| K31 | `not fixed` | 0 | `docs/requirements/REQ-026-lessons-skill.md` | 7 | changed | Acceptance item 1 with the V1 sentence and the V1 source; older sources and Notes stay true (noted) |
| K31 | `not fixed` | 0 | `docs/requirements/log.md` | 3 | changed | the V1 to V5 row; two older rows are history |
| K31 | `not fixed` | 0 | `skills/dev-retro/SKILL.md` | 3 | changed | item 1 with the V1 sentence |
| K31 | `not fixed` | 0 | `skills/dev-review/references/review-report.md` | 1 | noted | another topic: a REQ-GAP is not fixed in the same round |
| K32 | `promotes or publishes` | 0 | `.dev/followups.md` | 1 | changed | the FU-027 Done status |
| K32 | `promotes or publishes` | 0 | `CHANGELOG.md` | 2 | changed | the new entry |
| K32 | `promotes or publishes` | 0 | `docs/requirements/REQ-026-lessons-skill.md` | 3 | changed | the Acceptance and the V1 to V5 source |
| K32 | `promotes or publishes` | 0 | `docs/requirements/log.md` | 2 | changed | the U1 row and the V1 to V5 row |
| K32 | `promotes or publishes` | 0 | `skills/dev-retro/SKILL.md` | 2 | changed | item 3 (the evidence duty and the confirmation) |
| K33 | `contains the fix` | 0 | `CHANGELOG.md` | 2 | changed | the new entry |
| K33 | `contains the fix` | 0 | `docs/requirements/REQ-026-lessons-skill.md` | 4 | changed | the Acceptance, the V and W sources and the measure |
| K33 | `contains the fix` | 0 | `docs/requirements/REQ-031-release-policy.md` | 1 | changed | new file |
| K33 | `contains the fix` | 0 | `docs/requirements/log.md` | 2 | changed | the V1 to V5 row and the W1 and W2 row |
| K33 | `contains the fix` | 0 | `skills/dev-retro/SKILL.md` | 3 | changed | items 1 and 3 (V1, W2) |
| K34 | `accepted by name` | 0 | `.dev/issue-119/plan.md` | 1 | historical | Issue #119 residual risks that named the gap for Issue #120; the W1 (a) records of this change supersede them |
| K34 | `accepted by name` | 0 | `CHANGELOG.md` | 1 | changed | the new entry (W1) |
| K34 | `accepted by name` | 0 | `docs/requirements/REQ-026-lessons-skill.md` | 2 | changed | the W1 source entry and the Acceptance |
| K34 | `accepted by name` | 0 | `docs/requirements/log.md` | 2 | changed | the U1 row (card C2-1 (a)) and the W1 and W2 row |
| K34 | `accepted by name` | 0 | `skills/dev-retro/SKILL.md` | 1 | changed | item 3 (W1) |
| K35 | `accepted in a card` | 0 | `.dev/followups.md` | 1 | historical | the older cells and the Earlier part of the FU-027 row (Issue #114 card C3 (a)); the Done status with cards W1 (a) and W2 (a) supersedes them |
| K35 | `accepted in a card` | 0 | `.dev/issue-114/cards-1.md` | 1 | historical | Issue #114 card C3 (a) records; the W1 (a) records supersede them for item 3; item 1 keeps the words |
| K35 | `accepted in a card` | 0 | `.dev/issue-114/plan.md` | 2 | historical | Issue #114 card C3 (a) records; the W1 (a) records supersede them for item 3; item 1 keeps the words |
| K35 | `accepted in a card` | 0 | `CHANGELOG.md` | 2 | noted | the D-019 PR-4 entry and the `[0.1.0]` entry state the item-1 exemption, whose words do not change (W1 (a) without a change of item 1) |
| K35 | `accepted in a card` | 0 | `docs/requirements/REQ-026-lessons-skill.md` | 3 | noted | Acceptance item 1 keeps the words (W1 (a) without a change of item 1); two sources record the answers to Issue #114 card C3 (a) and to card V5 (a), and the W1 (a) source supersedes the V5 words |
| K35 | `accepted in a card` | 0 | `docs/requirements/log.md` | 2 | historical | the D-019 PR-4 row and the V1 to V5 row (V5 words); the W1 and W2 row supersedes the V5 words; item 1 keeps the words |
| K35 | `accepted in a card` | 0 | `skills/dev-retro/SKILL.md` | 1 | noted | item 1 keeps the words (W1 (a) without a change of item 1); residual risk R3 of review round 5 reads the difference to item 3 as fail-safe |
| K36 | `only deferred` | 0 | `docs/requirements/REQ-026-lessons-skill.md` | 2 | changed | the W1 source entry and the Acceptance |
| K36 | `only deferred` | 0 | `docs/requirements/log.md` | 1 | changed | the W1 and W2 row |
| K36 | `only deferred` | 0 | `skills/dev-retro/SKILL.md` | 1 | changed | item 3 (W1) |

Classification result: no hit is classified "needs change". Two
observations for the main agent (not rows of the search list):

- Co-change rule 2, by reading (not part of the command run): the FU-027
  row of `.dev/followups.md` cites cards V1 to V5 and cards W1 (a) and
  W2 (a) as decisions of the change, but it does not quote the answers
  「照建議並加兩點」 and 「W1 a，W2 a」 (`grep -c -F`: 0 each in
  `.dev/followups.md`; 1 each in REQ-026, `log.md` and `CHANGELOG.md`).
  The co-change rule 2 text of this plan names only 「C1 e」 and the
  answers to cards C1-1 to C3-4; `dev-plan` step 6, co-change rule 2,
  asks for each user decision that a write node records in every record
  that lists the decisions of the change. Whether this is a missing quote
  (at least `NIT`) is for the main agent; this dispatch changed nothing.
- The C1 (e) sources of REQ-026 and REQ-031 (new in this change) record
  that answer with its words "REQ-030 does not change". They are records
  of the answer of 2026-11-30; the REQ-030 `sources` entry and the
  `log.md` row of card C3-4 (a) record the later change of the REQ-030
  Need against those words (rows K21 above).

## Verification (dispatch U, 2026-12-01)

- `bash scripts/validate.sh` at the base (before the edits; the only
  untracked files were those of `.dev/issue-120/`): exit 0, "validate.sh:
  all checks passed". After the edits: exit 0; core vendor OK, core
  coverage OK, pack structure OK, 424 tests OK (3 skipped, as at the
  base), `claude plugin validate` passed with the same `version` warnings
  as at the base (REQ-030); "validate.sh: all checks passed".
- Word-for-word check (a Python script in the scratchpad of dispatch U,
  run with `python3 -I`; it normalizes whitespace and compares every word
  and mark): the C1-1 (e) SKILL text (28 lines) is in
  `skills/dev-retro/SKILL.md`; the C1-1 (e) REQ-026 Acceptance (24 lines),
  the Notes aid (30 lines), the C2-1 (a) risk text (7 lines) and the C2-3
  (a) measure (13 lines) are in REQ-026; the C2-1 (a) risk text is in
  `.dev/followups.md`; the REQ-031 Acceptance (24 lines) is in REQ-031;
  each block is the same in this plan; the old sentence "a fix counts as
  released when it is merged to `main`" is in neither SKILL nor REQ-026;
  the SKILL section ends with the (e) block. Result: 16 checks pass, 0
  fail, exit 0.
- The R-REV-9 `awk` check of the brief, on each changed or new file
  (`skills/dev-retro/SKILL.md`, REQ-026, REQ-031, `index.md`, `log.md`,
  `.dev/followups.md`, `CHANGELOG.md`, `.dev/issue-120/cards-1.md`, this
  plan) and on the output of `git diff`: exit 0 for each. On `git diff`,
  on SKILL, REQ-026, REQ-031, `index.md`, the cards and this plan, it
  printed no line. On `log.md`, `.dev/followups.md` and `CHANGELOG.md` it
  printed one, one and two line numbers. Each of these four lines is a
  line of the base that this work does not change (the SHA-256 of each
  line equals that of the base line; the `CHANGELOG.md` lines moved down
  by the 37 new lines), and each matches only the part of the pattern for
  a PEM header line (a check of the pattern parts; the values are not
  recorded). The check ran again after this text was written.
- Completeness checks: "Results (dispatch U)" above.
- Not run: node V (deep review, Security Diff Scan, R-REV-9 scans, the
  gate); `graph.py validate` (no graph file yet).

## Verification (dispatch VA, 2026-12-02)

- Word-for-word check (a Python script in the scratchpad of dispatch VA,
  run with `python3 -I`; whitespace normalized): SKILL item 1 is the
  V1 (a) block of the section 「全部照建議時的全文」 of
  `.dev/issue-120/cards-2.md`; SKILL item 3 and the REQ-026 Acceptance
  block are the blocks of that section with the two V2 points of the
  Relayed answers bullet of R-DEL-2 (the list "another session, an agent,
  a hook, a tool, or a scheduled or background task", and the sentence
  "When this session cannot tell that a message is the user's own, the
  message is a relay.", which REQ-026 writes with "when" in its
  semicolon chain); SKILL item 2 is unchanged; the REQ-026 Notes aid has
  the three V4 (a) blocks; the old aid step 3 (`files`), the old step-7
  range and the old confirmation wording are gone. Result: 22 checks
  pass, 0 fail, exit 0. A mutation run on a scratch copy (one changed
  word in SKILL item 3, one in the REQ-026 block) gave 2 fail, exit 1.
  For items 1 and 3, this check replaces the C1-1 (e) result of
  dispatch U above.
- `bash scripts/validate.sh`: exit 0; core vendor OK, core coverage OK,
  pack structure OK, 424 tests OK (3 skipped), "validate.sh: all checks
  passed".
- `git diff --check`: no output, exit 0. The three files of
  `.dev/issue-120/` that this dispatch changed have no line with trailing
  whitespace; the seven changed files have no Unicode format character.
- Counts of `/Users/`, `/private/`, `@` and `Library/`: 0 each in the
  added lines of `git diff HEAD` and in `cards-2.md`, this plan and
  `reviews/impl-round-1.md`.

## Verification (dispatch VC, 2026-12-02)

- Card text check (Python scripts in the scratchpad of dispatch VC, run
  with `python3 -I`): each proposed block of `.dev/issue-120/cards-3.md`
  is the current text of the worktree with only the change that its
  option names (whitespace normalized), and each "current" block is the
  worktree text line for line: 18 checks (12 text, 6 width) of the SKILL
  and REQ-026 blocks, 7 checks (4 text, 3 width) of the item-1 add-on and
  the W1 (c) Notes text, and 12 exact block matches in `cards-3.md`; all
  pass, each script exits 0. Line widths: SKILL blocks at most 74,
  REQ-026 blocks at most 77 with the indent of 4.
- V4-001 check (Python, whitespace normalized): the old words occur 0
  times in `.dev/followups.md:39`, the new citation once, and the C2-1 (a)
  quote of the row is still the quote of REQ-026 Notes `:709-715`.
- `bash scripts/validate.sh`: exit 0; core vendor OK, core coverage OK,
  pack structure OK, 424 tests OK (3 skipped), "validate.sh: all checks
  passed".
- `git diff --check`: no output, exit 0. The new files `cards-3.md` and
  `reviews/impl-round-2.md` and this plan have no line with trailing
  whitespace; these files and `.dev/followups.md` have no Unicode format
  character.
- The four private-string counts of the brief (a home-folder prefix, a
  temporary-folder prefix, the at sign and an application-folder name):
  0 each in `cards-3.md`, `reviews/impl-round-2.md` and the added lines
  of `.dev/followups.md`. In this plan, each occurs once, in the
  verification of dispatch VA, which names the search strings.

## Verification (node V fix round 2 dispatch, 2026-12-02)

- Word-for-word check (a Python script in the scratchpad of this
  dispatch, run with `python3 -I`): SKILL item 3 is the first block of
  the section 「全部照建議時的全文（W1 a、W2 a）」 of
  `.dev/issue-120/cards-3.md`, whitespace normalized and line for line
  (22 lines); the REQ-026 Acceptance text from "relay; without that
  confirmation" to "an aid, not a rule." is the second block, with the
  indent of 4, whitespace normalized and line for line; the item-1
  sentence "accepted in a card" is unchanged; the old V5 sentence and
  the old evidence phrase "the output that shows that `main` reaches it"
  are gone; the REQ-026 Acceptance pointer to the evidence list of the
  SKILL is unchanged (W2 (a) does not change REQ-026). Each of
  `skills/dev-retro/SKILL.md`, REQ-026, `log.md` and `CHANGELOG.md`, with
  only the edits of this dispatch reversed, has the SHA-256 that dispatch
  VC recorded before its edits (`reviews/impl-round-2.md`, Binding), so
  this dispatch changed no other byte of these files. Result: 17 checks
  pass, 0 fail, exit 0 (plus the `CHANGELOG.md` check, pass). A mutation
  run on scratch copies (one changed word in SKILL item 3, one in the
  REQ-026 block) gave 4 fail, exit 1.
- `bash scripts/validate.sh`: exit 0; core vendor OK, core coverage OK,
  pack structure OK, 424 tests OK (3 skipped), "validate.sh: all checks
  passed".
- `git diff --check`: no output, exit 0. The three files of
  `.dev/issue-120/` that this dispatch changed have no line with trailing
  whitespace; the changed files have no Unicode format character.
- The four private-string counts of the brief (a home-folder prefix, a
  temporary-folder prefix, the at sign and an application-folder name):
  0 each in the added lines of `git diff HEAD`, in `cards-3.md` and in
  `reviews/impl-round-2.md`. In this plan, each occurs once, in the
  verification of dispatch VA (the same count as before this dispatch).

## Verification (node V close-out records, 2026-12-02)

- R5 re-wrap check (a Python script in the scratchpad of this dispatch,
  run with `python3 -I`, against a copy of `CHANGELOG.md` from before the
  edit): the same words in the same order (whitespace split: `True`),
  1209 lines before and after, and only lines 87 to 93 differ.
- Completeness checks: subsection "Results (node V close-out records,
  2026-12-02)" above.
- `bash scripts/validate.sh`: exit 0; core vendor OK, core coverage OK,
  pack structure OK, 424 tests OK (3 skipped), "validate.sh: all checks
  passed". `claude plugin validate` passed with the `version` warnings of
  REQ-030 and one plugin directory warning (ICON_MISSING) that the
  earlier verification records of this plan do not name (unverified
  whether it is new).
- `git diff --check`: no output, exit 0. `reviews/impl-round-3.md`, this
  plan and `CHANGELOG.md` have no line with trailing whitespace and no
  Unicode format character.
- The four private-string counts of the brief (a home-folder prefix, a
  temporary-folder prefix, the at sign and an application-folder name),
  and a count of the local account name: 0 each in
  `reviews/impl-round-3.md`, in the lines that this dispatch added to this
  plan and in the re-wrapped lines of `CHANGELOG.md`.

## Files to change (after the cards)

- `skills/dev-retro/SKILL.md`
- `docs/requirements/REQ-026-lessons-skill.md`
- `docs/requirements/REQ-031-release-policy.md` (new; the number is
  checked in Facts, dispatch U)
- `docs/requirements/index.md`
- `docs/requirements/log.md`
- `.dev/followups.md` (FU-027, FU-069, FU-070 rows)
- `CHANGELOG.md`
- `.dev/issue-120/cards-1.md` (answer lines), `.dev/issue-120/graph.json`
  (new; not written yet), this plan
- `docs/requirements/REQ-030-plugin-version-policy.md` (card C3-4 (a),
  dispatch U4: the Need half sentence, a `sources` entry, Related); with
  it, REQ-031 item 4, the `CHANGELOG.md` header sentence and two `log.md`
  rows. The Issue #120 body update (Decision and Scope) is the main
  session's (section "Card C3-4, second version (answered: (a))"); it is
  done (read by dispatch VF, 2026-12-01).
- `.dev/issue-120/reviews/impl-round-1.md` and `.dev/issue-120/cards-2.md`
  (new, dispatch VF); after the answers to cards V1 to V5, the files that
  the answers name.
- `.dev/issue-120/reviews/impl-round-2.md` and `.dev/issue-120/cards-3.md`
  (new, dispatch VC); the FU-027 row of `.dev/followups.md` (V4-001);
  after the answers to cards W1 and W2, the files that the answers name.
- `.dev/issue-120/reviews/impl-round-3.md` (new, node V close-out records
  dispatch); `CHANGELOG.md` (R5: a re-wrap of lines 87 to 93, no word
  changed).

Not changed: `docs/requirements/REQ-018-changelog.md`, `README.md`,
`tests/`, `scripts/`, the manifests.

## Open questions

The open questions of the first draft went to the design review; the
answers of rounds 1 and 2 are in `reviews/design-round-1.md` and
`reviews/design-round-2.md`. Cards C1-1 to C3-4 are answered (relayed,
2026-12-01; card C3-4 (second version): (a), dispatch U4). The Issue #120
body has the update for card C3-4 (a) and Scope 6 to 8 (section "Card
C3-4, second version (answered: (a))"). Still open:

- Cards V1 to V5 of `.dev/issue-120/cards-2.md` are answered (each (a);
  V2 (a) with its two points; relayed, 2026-12-02) and applied by
  dispatch VA. The narrow confirmation review of the fixes ran (review
  round 4, `reviews/impl-round-2.md`). Cards W1 and W2 of
  `.dev/issue-120/cards-3.md` (S4-001, S4-002) are answered (W1 (a),
  W2 (a); the user's own message in the Issue #120 session, 2026-12-02)
  and applied by the node V fix round 2 dispatch. The narrow confirmation
  review (R-REV-4) of these fixes ran (review round 5,
  `reviews/impl-round-3.md`): PASS, no finding. Open: the R-REV-9 commit
  scan and the exact-head gate; the observation on co-change rule 2 in
  "Results (node V close-out records, 2026-12-02)" (the FU-027 row) is
  for the main agent.
- `.dev/issue-120/graph.json` (dev-plan step 7) is not written; the main
  session decides.
