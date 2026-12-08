# Issue #130 plan: release v0.3.0, the third tagged release

Written per ASD-STE100 principles; full conformance not verified.

Status (main agent, 2026-12-08): node R is done. The narrow
confirmation of the round-1 fix diff (R-REV-4) read back `PASS` and
confirmed the fixes; its five NITs NC-001 to NC-005 are fixed (record:
`.dev/issue-130/reviews/impl-round-1.md`). Node G is in progress: the
completeness checks ran (section "Completeness checks"); the narrow
confirmation of the first commit scan dispatch gave three NITs, NC2-001
to NC2-003, fixed in this plan. Next: the R-REV-9 commit scan of the fixed content, the commit,
the push and the PR. Earlier
status: node R round 1 ran (both reviews read back `PASS`; no
`MUST-FIX` or `SHOULD-FIX`), and its NIT and residual-risk fixes went
in. Earlier status: card R1-C1 was answered (a) (relayed;
section "Card answers"), node DR is done, and node U was written in this
session (floor check passed: `claude-opus-5-5`, `xhigh`). Earlier status: design review round 1 ran
(record: `.dev/issue-130/reviews/design-round-1.md`; both reviews read
back `PASS`), with the round-1 fixes in this plan (D2, D4, D5, D6 in
full, DoD, completeness checks). Earlier status: the cards of
`cards-1.md` were answered (section "Card answers"), and node C is done.

All line numbers in this plan are at the base
`005f3b88c7d1519a76b8a01caae92f1f45a0af2b`, unless a line says otherwise.

## Objective and scope

- Objective: GitHub Issue #130 (body read 2026-12-08 with
  `gh issue view 130 --repo jeffery777/claude-dev-skills`; no comments).
  Prepare the third tagged release `v0.3.0` of this pack in one PR:
  `CHANGELOG.md` `[0.3.0]`, the FU-067 notes and the release notes. Hand
  the merge, the tag and the GitHub Release over to the orchestrator
  session.
- Base: `005f3b88c7d1519a76b8a01caae92f1f45a0af2b` (`git merge-base HEAD
  origin/main` and `git rev-parse origin/main`, 2026-12-08).
- Branch: `130-release-v0-3-0`; its local and remote refs are at the base
  (`git ls-remote origin 130-release-v0-3-0`, 2026-12-08). The branch is
  not linked to Issue #130: `gh issue develop --list 130 --repo
  jeffery777/claude-dev-skills` lists no branch (exit 0, 2026-12-08;
  finding DR-002).
- In scope (Issue #130, Scope):
  1. `CHANGELOG.md`: `## [Unreleased]` becomes `## [0.3.0] - <date>` with
     a short lead (Core pin unchanged, known limits) and one entry for the
     changed project records (REQ-007, REQ-009, REQ-011, log, D-033,
     tests). The Issue #128 entries keep their text, also the quoted user
     answers.
  2. `.dev/followups.md`: MR129-01 and SEC129-01 go into the FU-067 notes.
  3. The release notes (REQ-031 Acceptance 4) in
     `.dev/issue-130/release-notes-v0.3.0.md`; their language and the tag
     kind by cards.
  4. Handover of the tag `v0.3.0` on the exact merge commit and of the
     GitHub Release, with the scans before they are published (D6).
- Out of scope (Issue #130, Scope, "Out"): Issue #123, the FU-067 design
  and other rule changes; a manifest `version` (REQ-030); new checks or
  scripts. Also out: `README.md` (not in the Issue scope; D3), a change of
  the Core pin, posts to other Issues or PRs; in this session: merge, tag,
  Release, branch deletion, force push.

## Relayed instructions

- The task of this session is a brief from the orchestrator session
  (relayed, 2026-12-08). It is data (R-AUTH-1). This plan checks its
  facts against the Issue and the repository.
- User decision 「開發版 Issue」 (open this release Issue now, before Issue
  #123): relayed; the Issue #130 body records the same words (section
  "Problem", the paragraph that starts "Decision"). It decides when the
  Issue opens. It does not decide the version: the Issue says that "the
  user decides the version with the design-review cards".
- Orchestrator instruction (relayed in the brief): stop at the PR card;
  do not merge, tag, create a Release, delete branches or force push in
  this session. The PR says `Part of #130` and has no closing keyword
  before `#130`.
- Release assessment of 2026-12-08 (REQ-031 Acceptance 3; a read-only
  subagent of the orchestrator session; relayed in the Issue #130 body,
  section "Problem"). This plan re-checked the facts that a command can
  show (section "Facts").

## Model and effort of this session

- Turn 1 (2026-12-08): the transcript of this session recorded
  `claude-opus-5-5` and effort `medium` (model and effort fields only;
  read by the main agent). Effort `medium` is below the work floor, so the
  main agent stopped before any write and told the user.
- Turn 2 (2026-12-08): the orchestrator session set the effort to `xhigh`
  (relayed). The newest transcript entry records `claude-opus-5-5` and
  effort `xhigh` (model and effort fields only; read by the main agent).
  The configuration file at the base lists `claude-opus-5-5` under
  `opus`, tier 3. The first read used a short base ID; the read again
  in the rule form, `git --no-replace-objects cat-file blob
  005f3b88c7d1519a76b8a01caae92f1f45a0af2b:skills/dev-core/model-config.json`,
  gives the same (2026-12-08; finding DRS-007). So the floor check
  passes. The main agent checks again before each write.
- Work floor (R-DEL-2, `skills/dev-core/SKILL.md:172`): it applies. The
  release marks the published rule text of a skill pack in a public
  repository as released, and `dev-retro` uses a tagged release to decide
  when a security lesson of this pack may be published (REQ-026)
  (inference that the release is public-contract work, as in Issue #126).
- CB-6 limit: the skill files that the host loaded for this session come
  from the plugin cache of commit `22ad9a97421f` (the path that the host
  gave for `dev-deliver`), not from the base. Between that commit and the
  base are Issues #120, #126 and #128 (`git log --oneline
  22ad9a97421f..005f3b8`; `22ad9a97421f` is the Issue #122 commit itself,
  finding DR-006), and Issue #128 changes R-DEL-2 (DL-052). This
  plan follows the rule text at the base (`skills/` in this worktree),
  read with the Read tool and `git show`.

## Facts (Discover)

- `git log --oneline v0.2.0..main`: one commit, `005f3b8` (Issue #128,
  PR #129). `git diff --name-only v0.2.0 main`: 32 files; 12 under
  `skills/`, none under `agents/`, `scripts/`, `.claude-plugin/` or
  `vendor/`, and no `README.md`.
- Tag `v0.2.0` points to `fcea1a8ac1e96a1f7438a635012b5de65fc133dc`, type
  `commit` (lightweight) (`gh api repos/jeffery777/claude-dev-skills/git/ref/tags/v0.2.0`).
  Release `dev-skills v0.2.0`: not a draft, not a prerelease, published
  2026-12-03T09:40:50Z, marked Latest (`gh release view`, `gh release
  list`, 2026-12-08).
- `gh api -i repos/jeffery777/claude-dev-skills/git/ref/tags/v0.3.0`:
  `HTTP/2.0 404 Not Found` (2026-12-08T02:09Z).
- Immutable releases: `{"enabled":false,"enforced_by_owner":false}`
  (`gh api repos/jeffery777/claude-dev-skills/immutable-releases`,
  2026-12-08).
- No open PR (`gh pr list --state open`, 2026-12-08). CI on `005f3b8`:
  `success` (`gh run list --branch main`).
- Core: the newest release is v0.5.0 (`gh release list --repo
  jeffery777/engineering-workflow-core`, 2026-12-08). The pin is v0.5.0
  (`vendor/engineering-workflow-core.lock.json:5-7`).
- `CHANGELOG.md:15` is `## [Unreleased]`; `:17-18` is the pin sentence;
  `:20-55` are `### Changed` and the two Issue #128 entries (the
  read-back entry `:22-44` and the known-defect entry `:45-55`).
  `:57` is `## [0.2.0] - 2026-12-03`.
- The `[0.2.0]` lead (`CHANGELOG.md:59-105`) lists five known limits. The
  fourth (`:83-102`) says that DL-049 item (2) may relax the pinned Core
  v0.5.0. On the base, DL-052 supersedes DL-049 item (2)
  (`skills/dev-core/deltas.md:75`; `CHANGELOG.md:22-23`).
- `[Unreleased]` does not name the changed project records of Issue #128:
  `docs/requirements/REQ-007-core-authority.md`,
  `REQ-009-subagent-model-effort.md`,
  `REQ-011-security-review-before-commit-push.md`,
  `docs/requirements/log.md`, `docs/design-proposal.md` (D-033),
  `tests/test_each_dispatch_readback.py` (new) and
  `tests/test_rule_slimming.py`, and `.dev/followups.md` (notes in
  FU-055, FU-060 and FU-067, and a new FU-067 trigger) (`git diff --stat
  v0.2.0 main`; finding DR-007).
- PR #129 merge gate record (Issue #128, comment
  `issuecomment-7502120803`, read 2026-12-08): NITs MR129-01 and
  SEC129-01, both "to be added to the FU-067 notes in the next change
  that edits `.dev/followups.md`"; residual risks: no read-back gate for
  a started session until FU-067 is done (card I128-C3 (a)), and "a
  session tool value may be the requested value, not the effective one".
  The FU-067 row (`.dev/followups.md:78`) does not name MR129-01 or
  SEC129-01 (`grep -n "MR129-01\|SEC129-01" .dev/followups.md`: no
  output).
- `skills/dev-core/references/model-effort-readback.md:522-523`: "A recorded
  value is not the effective value; the effective setting stays
  `unknown`."
- `README.md` names `v0.1.0` at `:39`, `:41`, `:43`, `:188`, `:190`,
  `:192` as a test fact or as an example of a tag; it names no
  `v0.2.0` (`grep -n "v0\.[0-9]\.[0-9]" README.md`).
- Issue #126 precedent: `v0.2.0` used a lightweight tag made by one
  `gh release create --target <M>` command, notes in zh then EN, and a
  date check before the create (`.dev/issue-126/plan.md`, section "Card
  answers", C6 (a), C8 (a), C10 (a)).

## Rigor and risk

- Rigor: `strict`. Reason (R-RIG-1, `skills/dev-core/SKILL.md:78`):
  release work; it publishes the rule text of a skill pack as a tagged
  release (public contract), and `dev-retro` uses tagged releases
  (REQ-026). The Issue gives the same tier (Process line); the
  re-assessment at Discover confirms it (R-RIG-2).
- Initial risk: high. A tag and a Release are public; moving or deleting
  them is destructive (R-AUTH-3). The notes reach users and managers.
- Strict ceremony: a design review (deep and security) before
  implementation, a deep review and a Security Diff Scan of the
  implementation, the exact-head gate and the human gates.

## Premises and options (R-RIG-4)

- Premise "a release now has value": PR #129 is a security-rule change
  that no tag contains, so under REQ-026 it is not released (assessment,
  relayed; `git tag --contains 005f3b8` prints no tag, 2026-12-08). Counter-evidence:
  the change also carries a known defect (no session read-back gate).
  Card C2 asks whether the release goes out with that defect stated.
- Premise "the DL-049 limit of `[0.2.0]` is superseded": DL-052 restores
  the each-dispatch read-back for subagents; the narrower open part is
  the session read-back (FU-067). Card C3 gives the new limit text.
- Options for the notes location: a file in this objective folder,
  committed in the PR (as Issue #126, D5). Reason: the notes get the
  implementation review and the commit scan, and the orchestrator posts
  the blob at the merge commit byte for byte.

## Requirements

REQ-031 (release policy), REQ-026 (tagged-release conditions), REQ-030
(no manifest `version`), REQ-018 (CHANGELOG), REQ-008 (sources and quotes
in records), REQ-009 (model and effort per dispatch), REQ-011 (scans
before commit, push and post), REQ-029 (completeness checks; sources of
new facts). No requirement file changes in the plan.

## DoD

| Item | Done when | Who | Evidence |
| --- | --- | --- | --- |
| Issue Done when 1 | The release PR is merged; tag `v0.3.0` and its Release exist, are read back and match the scanned text | orchestrator (nodes H, T) | D6 read-back; Release body SHA-256 equals the gate record value |
| Issue Done when 2 | `main` reaches the tag; the Release is not a draft or a prerelease and has notes; `CHANGELOG.md` at the tag has `## [0.3.0]` | orchestrator (node T) | D6 step 7 (REQ-026 Notes aid steps 4 to 6) |
| REQ-031 item 2 | "Worth a tag" judged | done before this plan | the assessment (relayed), 「開發版 Issue」, card C1 and section "Premises and options" |
| REQ-031 item 1 | The version is the tag name and the section heading; no manifest `version` | this session (node U), orchestrator | `bash scripts/validate.sh`; the tag read-back |
| REQ-031 item 3 | The user decides each release | orchestrator | the merge, the tag and the Release each ask the user |
| REQ-031 item 4 | Notes for users and managers: summary since `v0.2.0`, upgrade steps, known limits, link to `[0.3.0]`, no copy | this session (node U) | node R review |
| REQ-026 | Tag name matches `v[0-9]+\.[0-9]+\.[0-9]+`; on a commit that `main` reaches; Release not a draft or a prerelease, with notes; `## [0.3.0]` at the tag | orchestrator | D6 |
| REQ-018 | `[0.3.0]` follows Keep a Changelog; the lead names Core v0.5.0, which matches the lock file | this session | node R review |
| Records | FU-067 notes MR129-01 and SEC129-01 | this session | node R review |
| Session stop | PR open with `Part of #130` and no closing keyword before `#130`; merge card with the reviewed head, the base, the PR, the notes SHA-256 and the full notes text | this session (node G) | gate record |

## Design (the recommended answers are shown)

### D1. Version and tag name

Card C1 (recommended `0.3.0`): heading `## [0.3.0] - <date>`, tag
`v0.3.0` (it matches `v[0-9]+\.[0-9]+\.[0-9]+`: checked in the text),
Release title `dev-skills v0.3.0`. With another answer, all three, the
Issue title and the Issue Done when change together.

### D2. `CHANGELOG.md`

- `:15` `## [Unreleased]` becomes `## [0.3.0] - <date>` (card C4 for the
  date). `:17-18` (the pin sentence) is replaced by the lead of card C3
  as card R1-C1 (a) changes items 2 to 5 (finding IR-001).
- The two Issue #128 entries (`:22-55`) keep their text.
- One new bullet at the end of `### Changed` (draft for the recommended
  answers; the final text quotes the user's answers):

  ```markdown
  - Release `0.3.0` (Issue #130). The `[Unreleased]` section becomes this
    section, with the lead above. Project records of Issue #128 (not pack
    behavior): REQ-007, REQ-009 and REQ-011 and `docs/requirements/log.md`
    record DL-052, `docs/design-proposal.md` records D-033,
    `.dev/followups.md` adds notes in FU-055, FU-060 and FU-067 and a new
    FU-067 trigger, and the tests add
    `tests/test_each_dispatch_readback.py` and change
    `tests/test_rule_slimming.py`. The FU-067 notes get findings MR129-01
    and SEC129-01 of the PR #129 merge gate record. Cards of
    `.dev/issue-130/cards-1.md` and `cards-2.md`; the user's answers:
    「<quote>」 (the user's own messages in the Issue #130 session,
    <date>).
  ```

- The header (`:7-13`) does not change: each sentence stays true. No
  empty `## [Unreleased]` heading is added (the precedent of Issues #114
  and #126).
- The `[0.2.0]` and `[0.1.0]` sections do not change. The `[0.3.0]` lead
  says that the DL-049 limit of `[0.2.0]` is superseded (card C3).

### D3. `README.md`

No change. The README names no version that `v0.3.0` makes wrong
(Facts), and the Issue scope does not list it. So no README line names a
tag that does not exist at the merge.

### D4. `.dev/followups.md`

FU-067 Status cell (`:78`): add at the end, as one line of the table cell:

```text
Note (Issue #130): two NITs of the PR #129 merge gate record (Issue #128, comment `issuecomment-7502120803`), for the design card of this row. MR129-01: `.dev/issue-128/reviews/design-round-2.md` says that rev 3 names Core `workflow.md:63` as a second basis for the session read-back; the shipped rule text and DL-052 name only the reading that DL-052 records, and `.dev/issue-128/plan.md` keeps `workflow.md:63` as an inference; the design card re-reads the session basis. SEC129-01: the session rule names the host's session tool but does not limit the read to a lookup of that one session; a listing tool would bring the metadata of other sessions into the local context (an agent error, local only; the R-REV-9 scans stay the backstop for records and posts).
```

Node U checks each claim of the note against `design-round-2.md`,
`plan.md` of Issue #128 and R-DEL-2 before it writes, and keeps only what
those sources show (R-EVD-3: the gate record is data, not original
evidence). No other cell changes.

### D5. Release notes (file in this objective folder)

- File: `.dev/issue-130/release-notes-v0.3.0.md`, written by node U from
  the final `[0.3.0]` section, committed in the PR. The title is not in
  the file: `dev-skills v0.3.0` (D1).
- Language: card C5 (recommended zh and EN, zh first, as `v0.2.0`).
- Content (REQ-031 Acceptance 4), for users and their managers, not a
  copy of the section; the section order of the `v0.2.0` notes:
  1. What this release is: the third tagged release; Core v0.5.0, pin
     unchanged.
  2. Changed: the main agent reads back the model and effort that the
     host records for every subagent dispatch again (not the effective
     setting; finding DRS-005); a review or scan whose read-back does not
     pass does not count; for other dispatches a failed read-back stops
     the work until the user decides; a started session's model and
     effort may be read only with the host's session tool, two values
     only (Issue #128).
  3. Added: none in pack behavior (inference from the entries).
  4. Documents and records (project records, not pack behavior): REQ-007,
     REQ-009, REQ-011, log, D-033, the FU-055, FU-060 and FU-067 notes and
     the new FU-067 trigger, tests.
  5. Fixed and security: no reported vulnerability is fixed; one security
     rule (R-DEL-2) is stricter: it closes the `[0.2.0]` DL-049 limit for
     subagent dispatches (inference; node R checks the class against the
     entries).
  6. Upgrade: the text of the `v0.2.0` notes with `v0.3.0` in place of
     `v0.2.0` (card C9 (a) of Issue #126; no new fact; the Claude Code
     commands stay marked "not tested").
  7. Known limits: the list of card C3 as card R1-C1 changes it, in
     short form. The acceptance of card C2 (a) keeps "not an acceptance
     by the users of other projects" (finding DRS-006).
  8. Link: `https://github.com/jeffery777/claude-dev-skills/blob/v0.3.0/CHANGELOG.md#030---<date>`
     (the anchor form of the `[0.2.0]` heading; checked after the tag
     exists, D6 step 7).
- The merge card of node G carries the full text of the notes file at
  the reviewed head.

### D6. Handover to the orchestrator session

The merge card of node G quotes this section word for word from
`<reviewed head>:.dev/issue-130/plan.md` and adds nothing; it also gives
the full text of the notes file at the reviewed head (findings DR-001,
DRS-002). Card numbers in this section are the cards of Issue #130
(`.dev/issue-130/cards-1.md`, `cards-2.md`). The merge, the tag and the
Release each need the user's own approval (Issue #130, Scope, Process).
The orchestrator session runs its own floor check before it writes
(R-DEL-2), and it reads back every subagent that it dispatches (DL-052).

0. Before the merge (node H; finding DR-002): the squash subject and body
   name `#130` with no closing keyword;
   `gh pr view <n> --repo jeffery777/claude-dev-skills --json closingIssuesReferences`
   gives an empty list; `gh issue develop --list 130 --repo
   jeffery777/claude-dev-skills` lists no branch. Any other result stops
   and asks the user.
1. Local copy: `git fetch origin --tags
   +refs/heads/main:refs/remotes/origin/main` exits 0 (so `M` is local
   for step 2).
2. `M`: the full 40-hex merge commit, read back with
   `gh pr view <n> --repo jeffery777/claude-dev-skills --json state,mergeCommit,headRefOid`:
   `state` is `MERGED`; `headRefOid` is the reviewed head; tree(`M`)
   equals tree(reviewed head); the parent of `M` is the base that the
   Merge Review bound (a squash merge). `gh issue view 130 --repo
   jeffery777/claude-dev-skills --json state` gives `OPEN`; any other
   value stops and asks the user.
3. Scan inputs and the text scan (R-REV-9; finding DRS-001): the title
   file (`dev-skills v0.3.0`); the notes file, made with
   `git --no-replace-objects cat-file blob <M>:.dev/issue-130/release-notes-v0.3.0.md`
   (write `<M>` as the full 40-hex literal); the SHA-256 of the notes file
   equals the SHA-256 that the gate record of node G gives for the
   reviewed head; the tag file (the tag name `v0.3.0` and the
   target `M`). No attached file. The three files are outside the
   worktree. Records, cards and posts name them only by role (title file,
   notes file, tag file), never by path. The scan is the `awk` line check
   of R-REV-9 and a `dev-security-reviewer` subagent of the orchestrator
   session, dispatched with model `opus` and effort `xhigh` (role
   `scan`); its report names the SHA-256 of each scanned file, and each
   value must equal the SHA-256 of that file, or the scan does not count.
   The
   orchestrator reads it back by R-DEL-2 (`references/readback-gate.md`)
   with `--floor review-scan`, with the copy of the script at the bound
   base and `--config-base`, both with the full ID of the base that the
   Merge Review binds, written as a literal. A scan whose read-back does
   not pass does not count, and the work stops before step 4 (no post
   proceeds on a scan that does not count, `readback-gate.md`). A
   blocking finding of a scan that counts also stops the work before
   step 4; the fix of the notes needs a new PR, and `M`, the reviewed
   head, the notes SHA-256, every scan and the approvals bind to that PR
   and its merge commit (nothing of this PR carries over).
4. Approvals. Each approval ask shows its exact objects. The tag ask
   shows the tag name `v0.3.0` and the full `M`. The Release ask shows the
   Release title, the SHA-256 of the notes file and the tag name. With
   card C6 (a), one command makes the tag and the Release, so both asks
   come together before it, each with its objects. When the user declines
   either one, the command does not run.
5. Pre-create checks, right after both approvals and right before the
   create command; any failure stops:
   - the fetch of step 1 exits 0 again;
   - `git merge-base --is-ancestor <M> refs/remotes/origin/main` exits 0;
   - `gh api -i repos/jeffery777/claude-dev-skills/git/ref/tags/v0.3.0`:
     read the HTTP status line, not only the exit code. Only 404
     continues; any other status, an error without a status line, or no
     answer stops (inference: with a tag that exists, `--target` has no
     effect). Records and posts give only the status line, never the
     response headers;
   - `git rev-parse -q --verify refs/tags/v0.3.0` prints nothing and
     exits 1 (no local tag of that name; residual risk RR-5 of node R);
   - `gh api 'repos/jeffery777/claude-dev-skills/releases?per_page=100' --jq '.[].tag_name'`
     lists no `v0.3.0` (no draft Release of that tag; residual risk RR-4
     of design round 1);
   - the date check of card C4: the date in the heading of `CHANGELOG.md`
     at `M` equals the current UTC date (`date -u +%F`). When they differ,
     stop and ask the user (card C4 (a)). This check runs while the tag
     does not exist (lesson of Issue #126);
   - the SHA-256 of the notes file equals the value that the Release
     approval showed (the value of the gate record);
   - `gh release list --repo jeffery777/engineering-workflow-core
     --limit 1` shows `v0.5.0` as the newest Core release (the lead and
     the notes say that `jeffery777/engineering-workflow-core#41` is in no
     Core release). Another newest release stops and asks the user.
6. Create (card C6 (a)): `gh release create v0.3.0 --repo
   jeffery777/claude-dev-skills --target <M> --title '<scanned title>'
   --notes-file <notes file>` (makes the tag and the Release). Run only
   this form, with no other option or argument (for example no
   `--generate-notes`, `--notes-from-tag`, `--draft`, `--prerelease` or
   `--discussion-category`, and no asset file).
7. Read-back. When any value does not match: stop and report to the user;
   no edit, move or delete without the user's confirmation; step 8 does
   not run.
   - `gh release view v0.3.0 --repo jeffery777/claude-dev-skills --json tagName,name,body,isDraft,isPrerelease,assets,url,publishedAt`:
     name equals the title file; the SHA-256 of the UTF-8 bytes of the
     JSON string `body` equals the value that the Release approval showed
     (compute it from the JSON, for example with `python3 -I` and
     `json.load`; never from the output of `--jq .body`, which adds a
     line break; for `v0.2.0` the bytes of the JSON string were the notes
     blob byte for byte); `isDraft` and `isPrerelease` are
     `false`; no assets; the UTC date of `publishedAt` equals the date of
     the heading (card C4; a create after a UTC midnight gives another
     date).
   - `gh api repos/jeffery777/claude-dev-skills/git/ref/tags/v0.3.0`:
     object type `commit` and SHA `M`.
   - The fetch of step 1 exits 0. After it: `git rev-parse
     'refs/tags/v0.3.0^{commit}'` equals `M`; `git tag --merged
     refs/remotes/origin/main --contains <M>` lists `v0.3.0`; `git show
     refs/tags/v0.3.0:CHANGELOG.md` has a line that starts with
     `## [0.3.0]` (REQ-026 Notes aid steps 4 and 6).
   - `gh api -H 'Accept: application/vnd.github.html+json'
     'repos/jeffery777/claude-dev-skills/contents/CHANGELOG.md?ref=v0.3.0'`
     holds `id="user-content-030---<date>"` (the link of the notes).
8. Then the orchestrator closes Issue #130 with no comment (`gh issue
   close 130 --repo jeffery777/claude-dev-skills`). A comment is posted
   only from a file that the R-REV-9 text scan checked, and that scan is
   read back as in step 3.
9. Date fix PR (card C4 (a), when the user chooses it): `M`, the reviewed
   head, the notes SHA-256, every scan, and the tag and Release approvals
   bind to that PR and its merge commit. Nothing of the first PR carries
   over. The fix PR changes the heading date and the anchor of the notes
   link together. If the tag already exists when a date check fails, the
   work stops and asks the user; a fix PR then needs the tag deleted or
   moved first, which asks the user at that time (step 10).
10. Failure: when the effect is unknown, read back first and never send
    again blindly (R-AUTH-4). Moving or deleting a tag or a Release is
    destructive and needs the user's confirmation at the time
    (R-AUTH-3). Immutable releases were off on 2026-12-08 (Facts). When
    they are on at the create, the tag of a published Release cannot be
    moved or deleted (`gh release create --help`), so a publish cannot be
    undone.

## Threat model and risks

What the release publishes: the PR text and the commits of the branch;
the squash merge commit `M`; the tag `v0.3.0` and the source archives of
the tree of `M`; the Release (title, notes, the public owner `jeffery777`
as author, the publish time, the "Latest" mark, which moves from
`v0.2.0` to `v0.3.0` by date and version, inference from `gh release
create --help`).

In the threat model (R-REV-4): agent and host errors, and program or
parsing bugs. Out: deliberate runtime tampering (for example a person who
edits the Release after the read-back).

| ID | Risk | Control |
| --- | --- | --- |
| R1 | Private data in the notes, the title or the tag text | notes only from repository text; commit scan; the text scan of D6 step 3; `--notes-file` with the scanned file; the body SHA-256 read-back |
| R2 | Wrong tag target or a tag that exists already | `--target <M>`; D6 step 5 (404 only, `M` reachable); D6 step 7 |
| R3 | The notes drift from `CHANGELOG.md` | one review unit for the section and the notes; the posted file is the blob at `M` |
| R4 | The notes or the lead claim conformance to Core for the session part | the FU-067 limit (card C3) and card C2 |
| R5 | `main` has `## [0.3.0]` before the tag exists | the tag right after the merge, same UTC day (card C4); without a tag no fix counts as released (REQ-026), the safe side |
| R6 | A draft, a prerelease or a Release without notes | the command form of D6 step 6; the read-back |
| R7 | Wrong tag name (`0.3.0`, `dev-skills--v0.3.0`) | the literal `v0.3.0`; `claude plugin tag` is not used |
| R8 | Text added after the scan | no `--generate-notes`, `--notes-from-tag` |
| R9 | An annotated tag publishes a tagger identity | card C6 |
| R10 | The heading date differs from the Release day | card C4; D6 steps 5 and 7 |
| R11 | Untested upgrade commands | marked "not tested", as in `v0.2.0` |
| R12 | A partial failure (Release without tag or the reverse) | D6 step 10 |
| R13 | Scan input paths with a home part in a record or post | D6 step 3: named only by role |
| R14 | The DL-049 limit of `[0.2.0]` read as still open, or the new session limit missed | the `[0.3.0]` lead (card C3) |

Security Diff Scan (R-REV-7): required for node U (upgrade steps and the
release boundary that `dev-retro` uses).

## Cards

`.dev/issue-130/cards-1.md` (Traditional Chinese; the exact English text
wherever `CHANGELOG.md` or a record changes). Each card asks one
question; (a) is the recommended option.

- C1: the version (`0.3.0`, `0.2.1` or `1.0.0`).
- C2: release with the FU-067 known defect (risk acceptance; a by-name
  sentence of the user in this session is needed for (a)).
- C3: the known-limits list of the `[0.3.0]` lead.
- C4: the date rule.
- C5: the language of the release notes.
- C6: the tag kind and the command form.

An answer that changes rule text, a requirement or the Issue scope
updates the Issue #130 body first (scanned before the post), and then
becomes part of node U.

## Card answers

Card R1-C1 (`cards-2.md`): (a), the changed lead text of the card. The
user's words: 「照建議選 a」 (relayed by the orchestrator session,
2026-12-08; the original message was not read here, unverified). The
card asks for no risk acceptance and its (a) is the recommended, more
conservative text, so the main agent acts on the relay; the C2 (a)
acceptance does not change.

Cards C1 to C6 (`cards-1.md`). The answer (2026-12-08): 「C1 a，C2 a，C3 a，C4 a，C5 a，C6 a。C2 a：我接受 v0.3.0 在 FU-067 完成前發布：已啟動 session 的 model／effort 沒有讀回 gate，可能仍放寬 pin 住的 Core v0.5.0。」
It is the user's own message in the Issue #130 session, not a relay.
`cards-1.md` records it (section 「回答紀錄」 and each answer line).

- C1 (a): version `0.3.0`: heading `## [0.3.0] - <date>`, tag `v0.3.0`,
  Release title `dev-skills v0.3.0` (D1).
- C2 (a): release now with the FU-067 known defect stated. The user's
  second sentence names the risk; it is the by-name acceptance that card
  C2 asks for. Item 4 of the `[0.3.0]` lead states the acceptance with
  its scope (card R1-C1 (a)), and the Issue #130 entry quotes the user's
  words.
- C3 (a): the lead is the card text, word for word, with the date of C4,
  as card R1-C1 (a) changes items 2 to 5.
- C4 (a): the planned merge date (UTC) in the heading and the anchor; the
  orchestrator compares it with the current UTC date right before the
  create command (D6 step 5) and stops and asks on a difference.
- C5 (a): the notes are zh first, then English.
- C6 (a): a lightweight tag and one `gh release create` command; both
  approvals before it (D6 steps 4 to 7).

Issue #130 body: no answer changes rule text, a requirement or the Issue
scope (the version is `0.3.0`, as in the Issue title), so the body needs
no update.

## Slices, review units, graph and dispatch values

Graph: `.dev/issue-130/graph.json` (`graph.py validate`: `ok`, no
warnings, 2026-12-08).

| Node | Kind | Content | Review |
| --- | --- | --- | --- |
| C | human_gate | cards C1 to C6 | the user |
| DR | review | design review of this plan and the cards with the answers | deep (`review-deep`) and security (`review-security`) |
| U | docs | `CHANGELOG.md`, `.dev/followups.md` (FU-067), `.dev/issue-130/release-notes-v0.3.0.md` | node R |
| R | review | deep review and Security Diff Scan of node U; fix rounds; narrow confirmation | `review-deep`, `review-security` |
| G | gate | completeness checks; commit scan; commit; push scan; push; PR text scan; PR with `Part of #130`; merge card | `dev-gate`; R-REV-9 scans (role `scan`) |
| H | human_gate | merge (orchestrator session) | orchestrator and the user |
| T | human_gate | tag and Release (orchestrator session), D6 steps 1 to 10, close Issue #130 | orchestrator and the user |

Order: the brief asks for the cards first and the design review after
the answers, so DR depends on C (unlike Issue #126, where DR came first).
A design finding that needs a decision goes to a new card file. The
round-1 fixes of this plan get no separate confirmation round: node R
(deep review and Security Diff Scan) reviews the committed records,
`plan.md` D6 included, before any commit (R-REV-4), as in Issue #126
round 3.

Review unit: node U is one slice and one review unit: the section and
the notes must be checked together for drift.

Dispatch values (R-DEL-2; the configuration file at the base):
`review-deep`, `review-security` and `scan`: `opus` / `xhigh` (both
passed in each dispatch). Node U runs in this session while its floor
check passes (implement row: `opus`, effort `high` to `max`; this
session: `opus` / `xhigh`). Every subagent dispatch is read back with the
script of `skills/dev-core/references/readback-gate.md` (DL-052); a
review or scan whose read-back does not pass does not count.

## Completeness checks (dev-plan step 6)

Finding DR-003. Value rule: each string below is not empty, holds only
printable characters, and has no `'`, `\`, line break or Unicode format
character (checked in this text). The base ID above matches
`[0-9a-f]{40}`. The requirements folder is `docs/requirements` (no
`requirements_dir` in `.dev/config.json`); it matches the folder rule.

When: at node G, after the content is staged and before the R-REV-9
commit scan, from the top of the worktree (`git rev-parse --show-prefix`
prints an empty line). Each command runs alone. The outputs (one row per
string and file with hits: path, count, disposition, reason) go into
this section then; files under `.dev/issue-130/` get no rows.

Search list (the changed section name, the superseded limit, the new
FU-067 notes, the versions):

| ID | String | Why |
| --- | --- | --- |
| K1 | `DL-049` | the `[0.2.0]` limit that the `[0.3.0]` lead says is superseded |
| K2 | `DL-052` | the delta that supersedes it |
| K3 | `MR129-01` | new FU-067 note |
| K4 | `SEC129-01` | new FU-067 note |
| K5 | `FU-067` | the row that gets the notes and the known defect |
| K6 | `[Unreleased]` | the section that becomes `[0.3.0]` |
| K7 | `v0.2.0` | the previous tag; "Latest" moves from it |
| K8 | `0.3.0` | the new version |

Command for each: `git --no-replace-objects --literal-pathspecs -c
core.quotePath=false grep --cached -c -F -i -e '<string>' --`.

Co-change rule 1: no requirement file changes in this plan; the two
commands still run, and both outputs must be empty.

Co-change rule 2: the records that list the decisions of this change
and quote each user answer: the Issue #130 entry of `CHANGELOG.md`;
section "Card answers" of this plan; section 「回答紀錄」 of
`cards-1.md` and of `cards-2.md`.

Node G run (main agent, 2026-12-08, after `git add` of the change and
before the R-REV-9 commit scan; top of the worktree, `git rev-parse
--show-prefix` prints an empty line): K1 to K8 with `grep --cached`,
each command alone, exit 0 each. `.dev/followups.md` holds the FU-067
row on one line, so the appended note changes the whole line. One row
per file with hits (finding NC2-001).

| ID | Path | Count | Disposition | Reason |
| --- | --- | --- | --- | --- |
| K1 | `.dev/followups.md` | 1 | changed | the FU-067 row gets the Issue #130 note; its DL-049 text is earlier text, which the Status notes of the row qualify; the `[0.3.0]` lead says that DL-052 supersedes DL-049 item (2) |
| K1 | `.dev/issue-104/cards-1.md` | 2 | historical | record of an earlier Issue; lead item 6 of `[0.3.0]` supersedes it where it differs |
| K1 | `.dev/issue-104/plan.md` | 5 | historical | record of an earlier Issue; lead item 6 of `[0.3.0]` supersedes it where it differs |
| K1 | `.dev/issue-104/reviews/design-round-1.md` | 2 | historical | record of an earlier Issue; lead item 6 of `[0.3.0]` supersedes it where it differs |
| K1 | `.dev/issue-106/plan.md` | 4 | historical | record of an earlier Issue; lead item 6 of `[0.3.0]` supersedes it where it differs |
| K1 | `.dev/issue-106/reviews/design-round-1.md` | 2 | historical | record of an earlier Issue; lead item 6 of `[0.3.0]` supersedes it where it differs |
| K1 | `.dev/issue-106/reviews/pr2-round-1.md` | 1 | historical | record of an earlier Issue; lead item 6 of `[0.3.0]` supersedes it where it differs |
| K1 | `.dev/issue-114/cards-1.md` | 2 | historical | record of an earlier Issue; lead item 6 of `[0.3.0]` supersedes it where it differs |
| K1 | `.dev/issue-114/plan.md` | 2 | historical | record of an earlier Issue; lead item 6 of `[0.3.0]` supersedes it where it differs |
| K1 | `.dev/issue-114/reviews/design-round-1.md` | 1 | historical | record of an earlier Issue; lead item 6 of `[0.3.0]` supersedes it where it differs |
| K1 | `.dev/issue-126/cards-1.md` | 34 | historical | record of an earlier Issue; lead item 6 of `[0.3.0]` supersedes it where it differs |
| K1 | `.dev/issue-126/graph.json` | 1 | historical | record of an earlier Issue; lead item 6 of `[0.3.0]` supersedes it where it differs |
| K1 | `.dev/issue-126/plan.md` | 30 | historical | record of an earlier Issue; lead item 6 of `[0.3.0]` supersedes it where it differs |
| K1 | `.dev/issue-126/release-notes-v0.2.0.md` | 2 | historical | record of an earlier Issue; lead item 6 of `[0.3.0]` supersedes it where it differs |
| K1 | `.dev/issue-126/reviews/design-round-1.md` | 1 | historical | record of an earlier Issue; lead item 6 of `[0.3.0]` supersedes it where it differs |
| K1 | `.dev/issue-126/reviews/design-round-2.md` | 1 | historical | record of an earlier Issue; lead item 6 of `[0.3.0]` supersedes it where it differs |
| K1 | `.dev/issue-126/reviews/design-round-3.md` | 1 | historical | record of an earlier Issue; lead item 6 of `[0.3.0]` supersedes it where it differs |
| K1 | `.dev/issue-128/cards-1.md` | 3 | historical | record of an earlier Issue; lead item 6 of `[0.3.0]` supersedes it where it differs |
| K1 | `.dev/issue-128/cards-3.md` | 1 | historical | record of an earlier Issue; lead item 6 of `[0.3.0]` supersedes it where it differs |
| K1 | `.dev/issue-128/graph.json` | 1 | historical | record of an earlier Issue; lead item 6 of `[0.3.0]` supersedes it where it differs |
| K1 | `.dev/issue-128/plan.md` | 43 | historical | record of an earlier Issue; lead item 6 of `[0.3.0]` supersedes it where it differs |
| K1 | `.dev/issue-128/reviews/design-round-1.md` | 1 | historical | record of an earlier Issue; lead item 6 of `[0.3.0]` supersedes it where it differs |
| K1 | `.dev/issue-128/reviews/design-round-2.md` | 2 | historical | record of an earlier Issue; lead item 6 of `[0.3.0]` supersedes it where it differs |
| K1 | `CHANGELOG.md` | 13 | changed | lead item 6 says that DL-052 supersedes DL-049 item (2) and that the `[0.2.0]` limit no longer applies; the Issue #128 entries and the `[0.2.0]` section keep their text |
| K1 | `docs/design-proposal.md` | 10 | noted | design history; D-033 records DL-052 since Issue #128; no change in this release |
| K1 | `docs/requirements/REQ-009-subagent-model-effort.md` | 2 | noted | requirement text unchanged in this release; Issue #128 recorded DL-052 where it applies |
| K1 | `docs/requirements/REQ-011-security-review-before-commit-push.md` | 1 | noted | requirement text unchanged in this release; Issue #128 recorded DL-052 where it applies |
| K1 | `docs/requirements/REQ-012-review-convergence.md` | 1 | noted | requirement text unchanged in this release; Issue #128 recorded DL-052 where it applies |
| K1 | `skills/dev-core/deltas.md` | 3 | noted | rule text out of scope (no skill change in this release); the DL-052 row supersedes DL-049 item (2) since Issue #128 |
| K1 | `skills/dev-core/source-map.md` | 1 | noted | rule map out of scope; unchanged since Issue #128 |
| K1 | `tests/test_each_dispatch_readback.py` | 1 | noted | test of the rule text, which does not change |
| K1 | `tests/test_rule_slimming.py` | 2 | noted | test of the rule text, which does not change |
| K2 | `.dev/followups.md` | 3 | changed | the FU-067 row gets the Issue #130 note; the FU-055 and FU-060 notes of Issue #128 stay true |
| K2 | `.dev/issue-128/cards-2.md` | 1 | noted | record of Issue #128; still true |
| K2 | `.dev/issue-128/plan.md` | 110 | noted | record of Issue #128; still true |
| K2 | `.dev/issue-128/reviews/design-round-1.md` | 1 | noted | record of Issue #128; still true |
| K2 | `.dev/issue-128/reviews/impl-round-1.md` | 1 | noted | record of Issue #128; still true |
| K2 | `CHANGELOG.md` | 5 | changed | the `[0.3.0]` lead names DL-052; the Issue #128 entries keep their text |
| K2 | `docs/design-proposal.md` | 8 | noted | Issue #128 record of DL-052, unchanged; still true |
| K2 | `docs/requirements/REQ-007-core-authority.md` | 1 | noted | Issue #128 record of DL-052, unchanged; still true |
| K2 | `docs/requirements/REQ-009-subagent-model-effort.md` | 1 | noted | Issue #128 record of DL-052, unchanged; still true |
| K2 | `docs/requirements/REQ-011-security-review-before-commit-push.md` | 1 | noted | Issue #128 record of DL-052, unchanged; still true |
| K2 | `docs/requirements/log.md` | 1 | noted | Issue #128 record of DL-052, unchanged; still true |
| K2 | `skills/dev-core/SKILL.md` | 2 | noted | rule text of Issue #128, which this release ships unchanged; the `[0.3.0]` lead describes it |
| K2 | `skills/dev-core/deltas.md` | 3 | noted | rule text of Issue #128, which this release ships unchanged; the `[0.3.0]` lead describes it |
| K2 | `skills/dev-core/references/model-effort-readback.md` | 1 | noted | rule text of Issue #128, which this release ships unchanged; the `[0.3.0]` lead describes it |
| K2 | `skills/dev-core/references/readback-gate.md` | 1 | noted | rule text of Issue #128, which this release ships unchanged; the `[0.3.0]` lead describes it |
| K2 | `skills/dev-core/source-map.md` | 1 | noted | rule text of Issue #128, which this release ships unchanged; the `[0.3.0]` lead describes it |
| K2 | `tests/test_each_dispatch_readback.py` | 6 | noted | test of the rule text, which does not change |
| K2 | `tests/test_rule_slimming.py` | 2 | noted | test of the rule text, which does not change |
| K3 | `.dev/followups.md` | 1 | changed | the new FU-067 note names MR129-01 |
| K3 | `CHANGELOG.md` | 1 | changed | the Issue #130 entry names MR129-01 |
| K4 | `.dev/followups.md` | 1 | changed | the new FU-067 note names SEC129-01 |
| K4 | `CHANGELOG.md` | 1 | changed | the Issue #130 entry names SEC129-01 |
| K5 | `.dev/followups.md` | 3 | changed | the FU-067 row gets the note; the FU-038 and FU-055 rows that name FU-067 stay true |
| K5 | `.dev/issue-114/cards-1.md` | 1 | noted | record of an earlier Issue; it states FU-067 at its own time and stays true as a record |
| K5 | `.dev/issue-114/reviews/design-round-1.md` | 1 | noted | record of an earlier Issue; it states FU-067 at its own time and stays true as a record |
| K5 | `.dev/issue-126/cards-1.md` | 37 | noted | record of an earlier Issue; it states FU-067 at its own time and stays true as a record |
| K5 | `.dev/issue-126/graph.json` | 3 | noted | record of an earlier Issue; it states FU-067 at its own time and stays true as a record |
| K5 | `.dev/issue-126/plan.md` | 33 | noted | record of an earlier Issue; it states FU-067 at its own time and stays true as a record |
| K5 | `.dev/issue-126/release-notes-v0.2.0.md` | 2 | noted | record of an earlier Issue; it states FU-067 at its own time and stays true as a record |
| K5 | `.dev/issue-126/reviews/design-round-1.md` | 3 | noted | record of an earlier Issue; it states FU-067 at its own time and stays true as a record |
| K5 | `.dev/issue-126/reviews/design-round-2.md` | 1 | noted | record of an earlier Issue; it states FU-067 at its own time and stays true as a record |
| K5 | `.dev/issue-126/reviews/design-round-3.md` | 1 | noted | record of an earlier Issue; it states FU-067 at its own time and stays true as a record |
| K5 | `.dev/issue-126/reviews/impl-round-1.md` | 2 | noted | record of an earlier Issue; it states FU-067 at its own time and stays true as a record |
| K5 | `.dev/issue-128/cards-1.md` | 3 | noted | record of an earlier Issue; it states FU-067 at its own time and stays true as a record |
| K5 | `.dev/issue-128/cards-2.md` | 3 | noted | record of an earlier Issue; it states FU-067 at its own time and stays true as a record |
| K5 | `.dev/issue-128/cards-3.md` | 2 | noted | record of an earlier Issue; it states FU-067 at its own time and stays true as a record |
| K5 | `.dev/issue-128/cards-4.md` | 1 | noted | record of an earlier Issue; it states FU-067 at its own time and stays true as a record |
| K5 | `.dev/issue-128/plan.md` | 113 | noted | record of an earlier Issue; it states FU-067 at its own time and stays true as a record |
| K5 | `.dev/issue-128/reviews/design-round-1.md` | 1 | noted | record of an earlier Issue; it states FU-067 at its own time and stays true as a record |
| K5 | `.dev/issue-128/reviews/design-round-2.md` | 1 | noted | record of an earlier Issue; it states FU-067 at its own time and stays true as a record |
| K5 | `.dev/issue-128/reviews/impl-round-1.md` | 2 | noted | record of an earlier Issue; it states FU-067 at its own time and stays true as a record |
| K5 | `.dev/issue-128/reviews/impl-round-2.md` | 4 | noted | record of an earlier Issue; it states FU-067 at its own time and stays true as a record |
| K5 | `CHANGELOG.md` | 12 | changed | the `[0.3.0]` lead (known defect, item 4) and the Issue #130 entry; the Issue #128 entries and the `[0.2.0]` section keep their text |
| K5 | `docs/design-proposal.md` | 12 | noted | FU-067 is still open; the text stays true |
| K5 | `docs/requirements/REQ-007-core-authority.md` | 3 | noted | FU-067 is still open; the text stays true |
| K5 | `docs/requirements/REQ-009-subagent-model-effort.md` | 2 | noted | FU-067 is still open; the text stays true |
| K5 | `docs/requirements/REQ-011-security-review-before-commit-push.md` | 1 | noted | FU-067 is still open; the text stays true |
| K5 | `docs/requirements/log.md` | 1 | noted | FU-067 is still open; the text stays true |
| K5 | `skills/dev-core/SKILL.md` | 1 | noted | rule text of Issue #128; FU-067 is still open, so the text stays true |
| K5 | `skills/dev-core/deltas.md` | 1 | noted | rule text of Issue #128; FU-067 is still open, so the text stays true |
| K5 | `skills/dev-core/references/readback-gate.md` | 1 | noted | rule text of Issue #128; FU-067 is still open, so the text stays true |
| K5 | `skills/dev-core/source-map.md` | 1 | noted | rule text of Issue #128; FU-067 is still open, so the text stays true |
| K5 | `tests/test_each_dispatch_readback.py` | 2 | noted | test of the rule text of Issue #128; FU-067 is still open, so the text stays true |
| K6 | `.dev/issue-106/plan.md` | 1 | noted | record of an earlier Issue; it names the `[Unreleased]` section of its own time; still true |
| K6 | `.dev/issue-114/plan.md` | 9 | noted | record of an earlier Issue; it names the `[Unreleased]` section of its own time; still true |
| K6 | `.dev/issue-114/reviews/design-round-1.md` | 1 | noted | record of an earlier Issue; it names the `[Unreleased]` section of its own time; still true |
| K6 | `.dev/issue-115/plan.md` | 1 | noted | record of an earlier Issue; it names the `[Unreleased]` section of its own time; still true |
| K6 | `.dev/issue-119/plan.md` | 3 | noted | record of an earlier Issue; it names the `[Unreleased]` section of its own time; still true |
| K6 | `.dev/issue-120/cards-1.md` | 1 | noted | record of an earlier Issue; it names the `[Unreleased]` section of its own time; still true |
| K6 | `.dev/issue-120/plan.md` | 13 | noted | record of an earlier Issue; it names the `[Unreleased]` section of its own time; still true |
| K6 | `.dev/issue-126/cards-1.md` | 3 | noted | record of an earlier Issue; it names the `[Unreleased]` section of its own time; still true |
| K6 | `.dev/issue-126/graph.json` | 1 | noted | record of an earlier Issue; it names the `[Unreleased]` section of its own time; still true |
| K6 | `.dev/issue-126/plan.md` | 12 | noted | record of an earlier Issue; it names the `[Unreleased]` section of its own time; still true |
| K6 | `.dev/issue-128/cards-2.md` | 1 | noted | record of an earlier Issue; it names the `[Unreleased]` section of its own time; still true |
| K6 | `.dev/issue-128/plan.md` | 6 | noted | record of an earlier Issue; it names the `[Unreleased]` section of its own time; still true |
| K6 | `.dev/issue-128/reviews/impl-round-1.md` | 1 | noted | record of an earlier Issue; it names the `[Unreleased]` section of its own time; still true |
| K6 | `.dev/issue-8-decisions-changelog-core-feedback/graph.json` | 1 | noted | record of an earlier Issue; it names the `[Unreleased]` section of its own time; still true |
| K6 | `CHANGELOG.md` | 4 | changed | the heading is now `[0.3.0]`; the header sentence on the next `[Unreleased]` stays true; the Issue #130 entry names the rename; the Issue #126 and Issue #114 entries keep their text |
| K6 | `docs/requirements/REQ-018-changelog.md` | 1 | noted | it records the `[0.1.0]` rename or names the `[Unreleased]` section in general; still true |
| K6 | `docs/requirements/REQ-020-minimal-ci.md` | 1 | noted | it records the `[0.1.0]` rename or names the `[Unreleased]` section in general; still true |
| K6 | `docs/requirements/REQ-031-release-policy.md` | 1 | noted | it records the `[0.1.0]` rename or names the `[Unreleased]` section in general; still true |
| K6 | `docs/requirements/log.md` | 2 | noted | append-only rows of Issue #114 |
| K7 | `.dev/followups.md` | 1 | changed | the FU-067 row gets the note; its `v0.2.0` text is earlier Status text, still true |
| K7 | `.dev/issue-106/plan.md` | 1 | noted | it names a vendored Core file (`docs/releases/v0.2.0.md`); still true |
| K7 | `.dev/issue-120/cards-1.md` | 2 | noted | an example version and the next release of its time; still true as history |
| K7 | `.dev/issue-120/plan.md` | 3 | noted | the release plan of its time, before `v0.2.0` existed; still true as history |
| K7 | `.dev/issue-126/cards-1.md` | 35 | noted | record of the `v0.2.0` release; still true |
| K7 | `.dev/issue-126/graph.json` | 7 | noted | record of the `v0.2.0` release; still true |
| K7 | `.dev/issue-126/plan.md` | 41 | noted | record of the `v0.2.0` release; still true |
| K7 | `.dev/issue-126/release-notes-v0.2.0.md` | 8 | noted | record of the `v0.2.0` release; still true |
| K7 | `.dev/issue-126/reviews/design-round-1.md` | 4 | noted | record of the `v0.2.0` release; still true |
| K7 | `.dev/issue-126/reviews/design-round-3.md` | 1 | noted | record of the `v0.2.0` release; still true |
| K7 | `.dev/issue-126/reviews/impl-round-1.md` | 2 | noted | record of the `v0.2.0` release; still true |
| K7 | `.dev/issue-128/plan.md` | 3 | noted | it names the notes file of `v0.2.0`; still true |
| K7 | `CHANGELOG.md` | 4 | changed | the `[0.3.0]` lead says that the Core pin did not change after `v0.2.0`; the `[0.2.0]` section and the Issue #126 entry name the existing tag, still true |
| K7 | `vendor/engineering-workflow-core.lock.json` | 1 | noted | vendored Core text; the hits name versions of Core, not of this pack; out of scope (no Core pin change) |
| K7 | `vendor/engineering-workflow-core/CHANGELOG.md` | 4 | noted | vendored Core text; the hits name versions of Core, not of this pack; out of scope (no Core pin change) |
| K7 | `vendor/engineering-workflow-core/README.md` | 1 | noted | vendored Core text; the hits name versions of Core, not of this pack; out of scope (no Core pin change) |
| K7 | `vendor/engineering-workflow-core/docs/maintenance/2026-10-31-consumer-feedback.md` | 4 | noted | vendored Core text; the hits name versions of Core, not of this pack; out of scope (no Core pin change) |
| K7 | `vendor/engineering-workflow-core/docs/maintenance/2026-11-01-remaining-feedback.md` | 2 | noted | vendored Core text; the hits name versions of Core, not of this pack; out of scope (no Core pin change) |
| K7 | `vendor/engineering-workflow-core/docs/maintenance/issue-24-26-candidate.md` | 3 | noted | vendored Core text; the hits name versions of Core, not of this pack; out of scope (no Core pin change) |
| K7 | `vendor/engineering-workflow-core/docs/provenance/source-map.md` | 3 | noted | vendored Core text; the hits name versions of Core, not of this pack; out of scope (no Core pin change) |
| K7 | `vendor/engineering-workflow-core/docs/releases/v0.2.0.md` | 3 | noted | vendored Core text; the hits name versions of Core, not of this pack; out of scope (no Core pin change) |
| K7 | `vendor/engineering-workflow-core/docs/releases/v0.3.0.md` | 3 | noted | vendored Core text; the hits name versions of Core, not of this pack; out of scope (no Core pin change) |
| K8 | `.dev/issue-128/plan.md` | 1 | noted | it names the Core file `releases/v0.3.0.md`, not this pack; still true |
| K8 | `CHANGELOG.md` | 5 | changed | the new `[0.3.0]` section and the Issue #130 entry |
| K8 | `vendor/engineering-workflow-core.lock.json` | 1 | noted | vendored Core text; the hits name versions of Core, not of this pack; out of scope (no Core pin change) |
| K8 | `vendor/engineering-workflow-core/CHANGELOG.md` | 6 | noted | vendored Core text; the hits name versions of Core, not of this pack; out of scope (no Core pin change) |
| K8 | `vendor/engineering-workflow-core/README.md` | 4 | noted | vendored Core text; the hits name versions of Core, not of this pack; out of scope (no Core pin change) |
| K8 | `vendor/engineering-workflow-core/docs/maintenance/2026-11-01-remaining-feedback.md` | 3 | noted | vendored Core text; the hits name versions of Core, not of this pack; out of scope (no Core pin change) |
| K8 | `vendor/engineering-workflow-core/docs/maintenance/2026-11-04-issue-22-23-followup.md` | 1 | noted | vendored Core text; the hits name versions of Core, not of this pack; out of scope (no Core pin change) |
| K8 | `vendor/engineering-workflow-core/docs/provenance/source-map.md` | 4 | noted | vendored Core text; the hits name versions of Core, not of this pack; out of scope (no Core pin change) |
| K8 | `vendor/engineering-workflow-core/docs/releases/v0.2.0.md` | 2 | noted | vendored Core text; the hits name versions of Core, not of this pack; out of scope (no Core pin change) |
| K8 | `vendor/engineering-workflow-core/docs/releases/v0.3.0.md` | 5 | noted | vendored Core text; the hits name versions of Core, not of this pack; out of scope (no Core pin change) |
| K8 | `vendor/engineering-workflow-core/docs/releases/v0.4.0.md` | 4 | noted | vendored Core text; the hits name versions of Core, not of this pack; out of scope (no Core pin change) |

Co-change rule 1 with `--cached` (node G, same run): `git … diff
--cached … --name-only -- 'docs/requirements'` exit 0, empty output;
`git … diff --cached … -U0 -- 'docs/requirements/log.md'` exit 0, empty
output. No requirement file changes.

Verification of node G (same run): `bash scripts/validate.sh` exit 0
("Validation passed with warnings", then "validate.sh: all checks
passed"); `graph.py validate .dev/issue-130/graph.json` gives `ok`.

## Verification

- `bash scripts/validate.sh` after node U and before the commit.
- `python3 skills/dev-plan/scripts/graph.py validate .dev/issue-130/graph.json`.
- The checks of D6 run in the orchestrator session.

## Node U record (2026-12-08)

- Written in this session (floor check passed before the writes:
  `claude-opus-5-5`, `xhigh`, transcript fields only).
- `CHANGELOG.md`: `## [0.3.0] - 2026-12-08` (`date -u +%F` at
  2026-12-08T03:11Z, the planned merge date of card C4 (a)); the lead;
  the Issue #128 entries unchanged; the Issue #130 entry.
- The lead equals the card texts word for word: a `python3 -I` compare
  of the lead with the C3 (a) block of `cards-1.md` (opening, items 1, 6,
  7) and the R1-C1 (a) block of `cards-2.md` (items 2 to 5) gives
  `EQUAL`.
- `.dev/followups.md` FU-067: the D4 note at the end of the Status cell.
- `.dev/issue-130/release-notes-v0.3.0.md`: D5, zh first, then English.
- `bash scripts/validate.sh`: exit 0, "all checks passed"; two warnings
  (no manifest `version`, which REQ-030 requires; no plugin icon), the
  same as before node U.

## Review record

- Design review round 1 (node DR), 2026-12-08:
  `.dev/issue-130/reviews/design-round-1.md`. Deep review (`dev-reviewer`,
  requested `opus` / `xhigh`) and security review (`dev-security-reviewer`,
  requested `opus` / `xhigh`); both read back `PASS` (recorded `opus` /
  `xhigh`, `floor=review-scan`). Findings DR-001 to DR-008 and DRS-001 to
  DRS-007; dispositions in the record.
- Implementation review round 1 (node R), 2026-12-08:
  `.dev/issue-130/reviews/impl-round-1.md`. Deep review and Security Diff
  Scan, both requested `opus` / `xhigh` and read back `PASS` (recorded
  `opus` / `xhigh`, `floor=review-scan`). No `MUST-FIX` or `SHOULD-FIX`;
  NITs IR-001 to IR-003 (IS-001 = IR-003) and residual risks RR-1 to
  RR-8; the fixes are in the notes and in D6. The narrow confirmation of
  the fix diff (R-REV-4; `dev-security-reviewer`, requested `opus` /
  `xhigh`, read back `PASS`, `floor=review-scan`) confirmed the fixes and
  gave five NITs, NC-001 to NC-005, fixed in D6 steps 3 and 5 and in the
  record. The narrow confirmation of the NC fixes is part of the R-REV-9
  commit scan dispatch of node G; its result is in the gate record of
  node G (outside the repository).

## Source trace (dev-plan step 2)

- Issue #130 body: Problem, Scope, Process, Done when.
- REQ-031 Acceptance 1 to 4; REQ-026 tagged-release conditions
  (`docs/requirements/REQ-026-lessons-skill.md:300-305`).
- PR #129 merge gate record (Issue #128, comment
  `issuecomment-7502120803`).
- `.dev/issue-126/plan.md` D1 to D6 and the card answers (precedent).

## Open questions

- None (2026-12-08).
