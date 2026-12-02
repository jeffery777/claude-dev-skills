# Issue #120 implementation review, round 1 (node V)

Written per ASD-STE100 principles; full conformance not verified.

## Binding

- Target: the uncommitted work of nodes U1 to U4 in the worktree of branch
  `120-released-means-tagged`; HEAD = base
  `22ad9a97421f75fa8b95f6dea552b41011e7098b` (`git rev-parse HEAD`,
  dispatch VF, 2026-12-01).
- Dispatch VF (the fix preparation of node V, this record) read these
  SHA-256 values with `shasum -a 256` before its edits, 2026-12-01. No
  command shows that they are the values that the reviewers read
  (unverified); the CB-4 values below are the reviewers' own.
  - `skills/dev-retro/SKILL.md`:
    `053be2b6ec0f8859b23bccc1762ecf3ddce71868af78d17ab1856f27cadcc96c`
  - `docs/requirements/REQ-026-lessons-skill.md`:
    `f388672a860a9106afa8af00b843859033e7fa6afe1d0605f986300485d9b341`
  - `docs/requirements/REQ-030-plugin-version-policy.md`:
    `815ce2b027027bcd38a361c4ae6431efaad390f4008218ad7b1433b263247172`
  - `docs/requirements/REQ-031-release-policy.md`:
    `1456472fa1c5c386cdf582de1d316a9c1325fd55c06b32223f4624f5ade6f33e`
  - `docs/requirements/index.md`:
    `6051c0ed2a71a172c93332d7a5fd3a8d10a44e37a45a820d2e6907c1cf72a538`
  - `docs/requirements/log.md`:
    `c71d90696091cdc1e11fd19b96a6a541043ecd396c955144567fe3df868d9712`
  - `.dev/followups.md`:
    `2b2210fe6a59decb773933bb11e1b6d95b0aff6516ac42f3c3898cd1659ac1b1`
  - `CHANGELOG.md`:
    `559e9dfcffef71165ea05ca4a2e317df1d24ddfe274d886533037d35193bf0db`
  - `.dev/issue-120/plan.md`:
    `6debadd82e9586d0208a2e447d9b0c1650834a5febdab153f4fb221510e3b3b2`
  - `.dev/issue-120/cards-1.md`:
    `7e2709ab33a6adf20f4c7a032d6307595e739bbb530cbb6c456648d486987964`
- Mode (plan, section "Nodes and review units", row V): the deep review
  of each unit (R-REV-6), which is also the next confirmation review of the
  round-2 fixes on the implemented text (R-REV-4), and the Security Diff
  Scan (R-REV-7).
- Reviews, both dispatched by the main session on 2026-12-01:
  - Deep review: `dev-skills:dev-reviewer` (role `review-deep`);
    requested `opus`/`xhigh`; recorded `unknown`, case `not read back`;
    effective `unknown`.
  - Security Diff Scan: `dev-skills:dev-security-reviewer` (role
    `review-security`); requested `opus`/`xhigh`; recorded `unknown`, case
    `not read back`; effective `unknown`.
- CB-4 (relayed in the brief of dispatch VF; dispatch VF did not take the
  snapshot): both reports give the status-hash prefix `5ff4f2268bc0a48c`
  at the start and at the end; the security report gives the content-hash
  prefix `22bf257103247f28` at the start and at the end. Limit (CB-4):
  edits inside an untracked file are seen only through its file hash;
  `.git`, ignored files and effects outside the repository are not seen.
- Finding text: summaries by the main session in the brief of dispatch VF
  (data, R-AUTH-1). Dispatch VF did not read the reviewer reports. The
  column "Evidence read back" says what dispatch VF read itself; any other
  claim is relayed and unverified (R-EVD-3).
- Requirements: REQ-026, REQ-030, REQ-031, REQ-018, REQ-008, REQ-027.

## Findings and dispositions

Classification before fixing (R-REV-4): threat model, then requirement,
then fix. The dispositions are the main session's (relayed in the brief of
dispatch VF). The brief gives no relation for most findings; a relation
marked "(inference)" comes from the severity and the cited cards (R-REV-3).
The cards are in `.dev/issue-120/cards-2.md`. The user answered cards V1
to V5 on 2026-12-02: 「照建議並加兩點」 (relayed by the orchestrator
session; unverified in dispatch VA; `.dev/issue-120/cards-2.md`, section
「回答紀錄」): each (a), and card V2 (a) with its two points. Dispatch
VA (node V fix round 1) applied the answers. The next confirmation review
(R-REV-4) checks the fixes; until it passes, no finding of this table is
closed by review.

| ID | Relation | Severity | Location | Finding (summary) | Evidence read back by dispatch VF | Class | Disposition |
| --- | --- | --- | --- | --- | --- | --- | --- |
| V3-001 = S3-002 | in-scope (inference: card C1 (e) of `.dev/issue-119/cards-1.md`; cards C1-1 (e) and C1-3 (a) of `.dev/issue-120/cards-1.md`) | MUST-FIX | `skills/dev-retro/SKILL.md:196-199`; REQ-026 Acceptance `:285-288` | The mark goes only on a lesson from "a security problem that is not fixed". Under the new definition, a fix that is merged but that no tagged release contains is "not released", not "not fixed". So a lesson captured after the merge gets no mark; the path of round-1 finding DR-002 opens again, and the protection of card C1-3 (a) does not act in the main case | SKILL `:196-201`: the mark sentence names only "a security problem that is not fixed"; SKILL `:211-212`: "A fix that is merged to `main` but that no tagged release contains is not released"; no sentence says that such a problem counts as not fixed | needs human decision | Fixed per card V1 (a) (dispatch VA, 2026-12-02) |
| S3-001 | in-scope (inference: card C1-1 (e); R-AUTH-1) | MUST-FIX | SKILL `:219-221`; REQ-026 `:304-306` | "until the user confirms, in the user's own message" names no session and does not exclude relayed text or text that tools, hooks or agents add. The only definition is the Relayed answers bullet of R-DEL-2, which is limited to the model and the effort | SKILL `:219-221` and REQ-026 `:304-306` say "in the user's own message" with no session; `skills/dev-core/SKILL.md:177` defines a confirmation "only for the model and effort"; `:183` says "the user's own message in this session, as the Relayed answers bullet defines a confirmation" | needs human decision | Fixed per card V2 (a), with the two points of the Relayed answers bullet of R-DEL-2 (dispatch VA, 2026-12-02) |
| S3-003 | in-scope (inference: the definition of REQ-026 Acceptance) | SHOULD-FIX | SKILL `:213-219` | The evidence list has no proof that `main` reaches the tag, and no state of the Release (not a draft, not a prerelease, has notes). Only Notes aid steps 4 and 5 cover them, and the aid does not bind | SKILL `:213-219` lists "the tag; the link of its GitHub Release"; REQ-026 Notes aid steps 4 and 5 (`:663-669`) give `git tag --merged refs/remotes/origin/main --contains` and `isDraft,isPrerelease,body` | needs human decision | Fixed per card V3 (a) (dispatch VA, 2026-12-02) |
| V3-002 = S3-004 | in-scope (inference: card C1-2 (c); the evidence item "each later commit on `main` that changes a file of the fix", SKILL `:217-219`) | SHOULD-FIX | REQ-026 Notes aid step 3 (`:657-662`) and step 7 (`:672-675`) | Step 3 takes the merge commit of the fix pull request that was merged last; step 7 searches `<fix commit>..refs/remotes/origin/main`. A commit between the first and the last fix merge that changes a file of an earlier fix pull request is not listed. S3-004 adds (unverified): `gh pr view --json files` can cap the file count; `git log -- <path>` does not follow renames; it suggests a search for each fix pull request from its own merge commit with its own paths (`git diff --name-only <merge>^1 <merge>`) | Reproduced with the three Issue #96 merges of the brief: `git diff --name-only 1eb28de^1 1eb28de` lists 17 paths; `git log 1eb28de..c818e4d^ -- <those paths>` lists one commit, `c78d53c`; the step-7 range `c818e4d..refs/remotes/origin/main` does not hold `c78d53c` (2026-12-01). The cap and the rename claims: not tested | needs human decision (the aid text is card text, card C1-1 (e)) | Fixed per card V4 (a) (dispatch VA, 2026-12-02) |
| S3-005 | in-scope (inference) | NIT | REQ-026 Notes aid (`:646-675`) | The aid has no "stop when a step fails" (for example, a tag fetch that would clobber an existing tag) | The aid text has no stop sentence (read `:646-675`). The fetch case: not tested | needs human decision (card text) | Fixed per card V4 (a) (dispatch VA, 2026-12-02) |
| V3-003 = S3-006 | gap | REQ-GAP | SKILL `:200-201` against `:213-221` | Item 1 says that a residual risk accepted in a card is not a security problem that is not fixed. Item 3 (evidence and the user's confirmation for each lesson from a security problem of this pack) has no exemption and assumes a fix, so such a lesson waits with no end (fail-safe) | SKILL `:200-201` has the exemption; `:213-221` has none and asks for "the fix" | needs human decision (`REQ-GAP`, R-REV-3) | Fixed per card V5 (a): the requirement is added (dispatch VA, 2026-12-02) |
| V3-004 | in-scope (inference) | NIT | REQ-031 `:16`, `:19`; REQ-026 `:73` | Stale locators: REQ-031 `:19` "card C3-4 (second version) ... is open (Notes)"; REQ-031 `:16` "the three cards show the Acceptance below word for word" (item 4 now comes from card C3-4); REQ-026 `:73` "(second version, open)" | The three locators have these words (read); card C3-4 (second version) is answered (a) (`.dev/issue-120/cards-1.md:737`); REQ-031 item 4 is at `:80-88`. None of the three locators is card text: `grep -F` finds the words only in these files | necessary fix | Fixed by dispatch VF: the locators only; each `quote` is unchanged |
| S3-007 | in-scope (inference) | NIT | REQ-026 `:684-685` | The sentence on the Cowork update path states an inference as a fact | The FU-069 row calls the same result an inference (`.dev/followups.md:80`). The sentence is not in a word-for-word block of card C2-1 or C2-3 (`.dev/issue-120/cards-1.md:480-486`, `:552-564`); it comes from plan D6 | necessary fix | Fixed by dispatch VF: the sentence has the mark "inference" |

Sensitive data (Security Diff Scan, relayed): clean.

## Residual items of the deep review

| Item | Evidence read back by dispatch VF | Disposition |
| --- | --- | --- |
| FU-069 row: "These results (relayed) confirm the order" states more than relayed runs show | `.dev/followups.md:80` has the words; the Issue #120 body, Scope 7, says "These facts support (inference) the order" (`gh issue view 120 --repo jeffery777/claude-dev-skills --json body`, 2026-12-01) | Fixed by dispatch VF: "support (inference)"; the plan sentence that reports it is changed too |
| REQ-026 `:684-685` has no inference mark | = S3-007 | Fixed (above) |
| Plan sections "Open questions" and "Card C3-4, second version (answered: (a))" are stale: the Issue #120 body was updated on 2026-12-01 | `gh issue view 120 --repo jeffery777/claude-dev-skills --json body,updatedAt` (2026-12-01): `updatedAt` 2026-12-01T08:06:08Z; the Decision has a paragraph "Update (2026-12-01)" on card C3-4 (a); "REQ-030 does not change" occurs 0 times (`grep -c`); Scope 6, 7 and 8 name MR121-02, SEC124-01 and REQ-031 | Fixed by dispatch VF in the plan; the plan also records node V and the stop for `cards-2.md` |
| `.dev/issue-120/graph.json` is not written (dev-plan step 7) | `ls .dev/issue-120/`: no `graph.json` | Open; the main session decides (plan, section "Open questions") |

## R-VER-2 re-evaluation

The main agent's re-evaluation (relayed in the brief of dispatch VF,
2026-12-01).

- Trigger: this is the third consecutive review round with a new blocker
  (design round 1: DR-001, DR-002, SR-001; design round 2: R2-001,
  SR2-001; implementation round 1: V3-001 = S3-002, S3-001).
- Mechanism: different from rounds 1 and 2. Rounds 1 and 2 found problems
  in an agent-run command procedure in the published rule text. This round
  finds problems in the trigger of the mark and in the confirmation wording
  of the C1-1 (e) text, not in the command procedure. The command
  procedure is now a Notes aid; its findings (V3-002 = S3-004, S3-005) are
  `SHOULD-FIX` and `NIT`.
- Simpler alternative: card V2 option (b), by deletion: for this pack, an
  agent never promotes or publishes a lesson from a security problem, and
  only the user does. With it, cards V3 and V5 have no effect.
- Class: the brief gives no failure class; this record gives none. No
  model or effort escalation is recorded.
- Stop: R-VER-2 stops for the user with a decision card on a `MUST-FIX`.
  V3-001 and S3-001 are open `MUST-FIX` findings, so the work stops at
  cards V1 to V5 (`.dev/issue-120/cards-2.md`). The user answered them on
  2026-12-02 (relayed; section "Findings and dispositions").

## Lesson candidates (R-VER-5)

Candidates only; no lesson is written or promoted here.

- After a definition changed, the sentences that the old equivalence
  (merged = released) linked were not checked again: the mark trigger
  "not fixed" (V3-001 = S3-002).
- The R-VER-2 re-evaluation fired for the third consecutive round (above).
- Added by dispatch VF (inference, not in the brief): a word that a rule
  of this pack defines in one place ("the user's own message",
  `skills/dev-core/SKILL.md:177`) was used in a new rule without that
  definition (S3-001).

## Residual risk and limits

- Dispatch VF did not read the reviewer reports, so this record has no
  requirement trace, security scan section or verification list of the
  reviewers. The commands that the reviewers ran and their effects are not
  recorded here (unverified).
- Not tested: the file cap of `gh pr view --json files`; whether
  `git log -- <path>` follows a renamed file in the aid; the "would
  clobber existing tag" case of `git fetch`.
- The NIT fixes and the plan edits of dispatch VF are agent text. No
  independent reviewer has read them (inference: they were written after
  node V). The next confirmation (R-REV-4) covers them with the fixes that
  the answers to cards V1 to V5 give.
- Not run in node V yet: the R-REV-9 commit, push and PR text scans and
  the exact-head gate (plan, row V).
