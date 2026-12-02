# Issue #120 design review, round 2

Written per ASD-STE100 principles; full conformance not verified.

## Binding

- Targets, all untracked; HEAD = base
  `22ad9a97421f75fa8b95f6dea552b41011e7098b`:
  - `.dev/issue-120/plan.md`, SHA-256
    `f5c186c0cc47ca369957e748aa0103c16ef1e697f69e13ea70c46e2f18efd3d7`;
  - `.dev/issue-120/cards-1.md`, SHA-256
    `ad71fa96ffc0fe5402d788ef23f774b195355f917e817d576a2e3c970e356fda`;
  - `.dev/issue-120/reviews/design-round-1.md`, SHA-256
    `ac3186472e45c508a37487e373e8af85881d4f5ef5bb910d166020395581cf51`.

  The third `dev-implementer` dispatch (P3) read the three hashes and HEAD
  back before its edits (`shasum -a 256`, `git rev-parse HEAD`,
  2026-12-01); each value was the value of its brief.
- Mode: narrow confirmation of the round-1 fixes (R-REV-4; node R0-C of
  the plan), deep and security.
- Reviews, both dispatched by the main session on 2026-12-01:
  - R0-C: deep narrow confirmation, `dev-skills:dev-reviewer` (role
    `review-deep`); requested `opus`/`xhigh`; recorded `unknown`, case
    `not read back` (R-DEL-2 Read-back); effective `unknown`.
  - SR2: security narrow confirmation, `dev-skills:dev-security-reviewer`
    (role `review-security`); requested `opus`/`xhigh`; recorded
    `unknown`, case `not read back`; effective `unknown`.
- Before both reviews: `reviewer_acceptance.py check` printed `PASS`, and
  the CB-4 snapshot was taken. After both reviews: the same snapshot
  values, and the file hashes did not change. Source: the main session's
  brief to P3 (relayed, 2026-12-01); P3 did not run these commands. Limit
  (CB-4): edits inside an untracked file are seen only through its file
  hash; `.git`, ignored files and effects outside the repository are not
  seen.
- Finding text: summaries by the main session in its brief (data,
  R-AUTH-1). P3 did not read the reviewer reports. The Evidence column says
  what P3 read back itself; any other claim is marked unverified (R-EVD-3).
- Both reviews confirm (relayed; unverified by P3): every round-1 finding
  is fixed or correctly carded; the card text is the same as the plan text,
  word for word; the private-data scan is clean.
- Fixes: after the fixes of this round, `plan.md` has SHA-256
  `0c24ec1e527abcd88b1a435ba519b69b6444cbd0d524b63515034457d1051387` and
  `cards-1.md` has SHA-256
  `eea7a13bb64eb4fd45b0fad70b58c9a086eecc5c7f937f8eaf434108bb08da6f`
  (`shasum -a 256`, P3).
- Re-review: no round-3 review of the plan before the cards. After the
  user answers, the main agent runs the next confirmation review on the
  implemented text (node V of the plan); it also confirms the fixes of this
  round (R-REV-4).
- Requirements: REQ-026, REQ-030, REQ-018, REQ-008, REQ-027.

## Round-1 findings after round 2

Source: the brief (relayed) and `reviews/design-round-1.md`. P3 checked
that the plan and the cards still carry each disposition.

| ID | Status |
| --- | --- |
| SR-001 (plan part), SR-002, SR-003, SR-004, DR-003, DR-004, DR-005 (class list), SR-008, DR-007 | Fixed in plan; confirmed by round 2 (relayed). R2-001 and SR2-001 reopened parts of the SR-001 fix (below) |
| DR-001, SR-005 | Needs Human Decision, card C1-2; open until the answer (R-REV-3) |
| DR-002 | Needs Human Decision, card C1-3; open until the answer (R-REV-3) |
| SR-001 (c) | Needs Human Decision, card C1-4 |
| SR-006, SR-007 | Needs Human Decision, cards C2-1 (SR-006) and C2-3 (SR-007) |
| DR-005 (threshold), DR-006, DR-008 | Needs Human Decision, cards C3-2, C3-3, C2-1 and C2-2 (round-1 disposition; the brief names DR-001, DR-002 and SR-005 to SR-007 only and does not change these) |
| RJ-1 | Rejected, outside the threat model (round-1 disposition stays) |

## Round-2 findings and dispositions

Classification before fixing (R-REV-4): threat model, then requirement,
then fix. Dispositions: the main session's classification (relayed in the
brief), applied by P3. Relation: the brief gives `in-scope` for R2-001 and
SR2-001; for the other findings, `in-scope` is an inference from the
severity (R-REV-3).

| ID | Relation | Severity | Finding (summary) | Evidence read back by P3 | Class | Disposition |
| --- | --- | --- | --- | --- | --- | --- |
| R2-001 | in-scope | MUST-FIX | The PR number `<n>` from a record goes into `gh pr view <n> --repo ...` with no text check; the text-check sentence names only the fix commit and the tag name; `gh pr view` accepts a number, a URL or a branch | `gh pr view --help` (gh 2.88.1): usage `gh pr view [<number> \| <url> \| <branch>]`; plan (reviewed version) D1, bullets 3 and 4 | necessary fix | Fixed in plan, both C1-1 texts. (a): the text-check sentence comes before every command and names the pull request number (`[0-9]+`), the commit ID, the tag name and the path; `gh pr view` moves into step 3. (e): the rule text puts no value into a command; the REQ-026 Notes aid has the same text checks |
| SR2-001 | in-scope | MUST-FIX | The fix-commit source can still give a wrong but valid commit: (a) a Core pull request number read as a pull request of this repository; (b) a fix with PR-1 merged and PR-2 open, where "the one merged last" picks PR-1 | `docs/core-feedback.md:89` cites `engineering-workflow-core#23`; `gh pr view 23 --repo github.com/jeffery777/claude-dev-skills --json state,baseRefName,mergeCommit,mergedAt`: `MERGED`, `main`, a merge commit that starts with `c821a97`; `git merge-base --is-ancestor` of that commit and `refs/tags/v0.1.0`: exit 0 | necessary fix | Fixed in plan, both C1-1 texts. (a): "A fix pull request is a pull request of `jeffery777/claude-dev-skills` that the record of the fix names ... A pull request or an Issue of another repository (for example of Core) gives no fix commit. Each pull request of the fix shows `MERGED` and the base `main`, and the fix commit is the merge commit of the one that was merged last. Otherwise the fix commit is not known."; REQ-026 has the same meaning; step 3 reads `mergedAt`; the C1-4 (a) result lists each fix pull request. (e): the evidence lists each fix pull request of this repository with its link, title, state, base and merge commit; the Notes aid step 3 excludes other repositories |
| R2-002 | in-scope (inference) | SHOULD-FIX | The fail-closed list does not cover step 1 (an `origin` URL that does not match, exit 0) or a `gh pr view` result that is not `MERGED` or not on `main`; REQ-026 has 3 items and SKILL 5 | Plan (reviewed version) D1, last paragraph of the SKILL text and REQ-026 text | necessary fix | Fixed in plan, (a): SKILL and REQ-026 have one list, written by deletion: "When the fix commit is not known, a value fails its text check, a step does not show what it says, or a result is not clear". (e) has no such list: without the user's confirmation, the lesson waits |
| R2-003 = SR2-002 | in-scope (inference) | SHOULD-FIX | Card C2 item 4 of the accepted risk text (an install that keeps the old rule text) contradicts its last sentence (not a fix that no tagged release contains), so C2-1 does not accept SR-007 | Cards (reviewed version) `:263`, `:270-280` and `:286`; plan (reviewed version) D4 (a) | necessary fix | Fixed in plan and cards: item 4 and its Chinese clause deleted; "four" became "three"; SR-007 only in card C2-3; the finding mapping of group C2 updated |
| R2-004 | in-scope (inference) | SHOULD-FIX | D8 upkeep is a session action, but a session with the old text has no source for it; the card claims that the measure meets Core's four requirements; plan "no repository change" against card "REQ-026 Notes record the measure"; the C3 dependency note is wrong (C2-3 (a) also writes the REQ-026 Notes of U1) | Plan (reviewed version) D8; cards (reviewed version) `:333`, `:337-338`, `:480` | necessary fix | Fixed in plan and cards: the upkeep is the user's instruction (D8 measure text, card C2-3, word for word); the claim is replaced by "the measure names the four parts; no command checks the upkeep"; D8 and D6 record the measure in REQ-026 Notes (node U1); the group C3 note says that U1 needs the C1 answers, C2-1 and C2-3; C1-3 (c) and C2-3 (a) are the same kind of measure, recorded once |
| R2-005 | in-scope (inference) | SHOULD-FIX | Missing real options: a revert search by path; "show the result and wait for the reply before posting" | `git log --oneline d986e57..refs/remotes/origin/main -- CHANGELOG.md` prints `22ad9a9` and `7bf1c7b`; a path search for four merge commits lists 8 of 8, 8 of 9, 9 of 11 and 26 of 26 later commits (plan Facts) | necessary fix | Fixed in cards and plan: C1-2 (c) search by path (now recommended; reason in the card) and C1-4 (c) wait for the user's confirmation, each with method, result, risk and cost; plan D1 variants and D3 |
| R2-006 | in-scope (inference) | SHOULD-FIX | One card asks one question | `skills/dev-review/references/decision-card.md:8` at the base: "One card asks one question" | necessary fix | Fixed in cards: card IDs C1-1 to C3-4, each with one question and its own empty answer line; the shared terms, texts and evidence are at the head of each group |
| R2-007 | in-scope (inference) | NIT | C1-3 (a) counts the stop sentence as its own benefit, but the stop sentence is in the C1-1 text for every option | Cards (reviewed version) `:197`, `:201`, `:217` | necessary fix | Fixed in cards and plan: card C1-3 says that every option has the stop sentence; it is removed from the method, the cost and the reason of (a); plan D1 variant C1-3 says the same |
| SR2-003 | in-scope (inference) | SHOULD-FIX | Step 6 replaces a deterministic stop with an agent judgment (`git show`); a partial revert can be judged unrelated, which gives a false "released"; the C1-4 result does not list the step-6 commits and reasons | Plan (reviewed version) D1 step 6; cards (reviewed version) C1 sub-question 2 (a) | necessary fix | Fixed in cards and plan: the misjudgment risk in C1-2 (a) and (c); the strict variant is C1-2 (b) (any listed commit stops, the user decides); the (a) result lists each commit of step 7 with the reason (SKILL and REQ-026); with C1-1 (e) the user judges each listed commit |
| SR2-004 | in-scope (inference) | NIT | (a) the PR number has only digits (= R2-001); (b) "40-character" becomes lowercase hex `[0-9a-f]{40}`; (c) the CHANGELOG and revert steps use `refs/tags/vX.Y.Z`; (d) `--repo github.com/jeffery777/claude-dev-skills` fixes the host | `gh pr view --help`: `-R, --repo [HOST/]OWNER/REPO`; `gh release view v0.1.0 --repo github.com/jeffery777/claude-dev-skills --json isDraft,isPrerelease,url`: exit 0; `git show refs/tags/v0.1.0:CHANGELOG.md`: 1 line that starts with `## [0.1.0]` | necessary fix | Fixed: (a) and (b) in the text-check sentence of (a) and of the Notes aid; (c) step 6 of (a) and of the aid (the revert step no longer has a tag range, SR2-007); (d) every `gh` command of (a) and of the aid |
| SR2-005 | in-scope (inference) | NIT | Step 1 prints the URL; add "compare it; do not record a value that does not match" (R-REV-8) | Plan (reviewed version) D1 step 1 | necessary fix | Fixed: step 1 of (a) and of the aid |
| SR2-006 | in-scope (inference) | NIT | In a clone with a narrowed fetch refspec, `refs/remotes/origin/main` can stay old; step 2 becomes `git fetch origin --tags +refs/heads/main:refs/remotes/origin/main` | Not tested: P3 ran no `git fetch` | necessary fix | Fixed: step 2 of (a) and of the aid; plan Facts mark it not tested |
| SR2-007 | in-scope (inference) | NIT | The first command of step 6 (`<fix>..vX.Y.Z`) is a subset of `<fix>..refs/remotes/origin/main` | Inference from the two ranges: the tag is on a commit that `main` reaches, so the first range is in the second | necessary fix | Fixed: the first command is deleted |
| SR2-008 | in-scope (inference) | NIT | Delete the example acceptance sentence in C2-1 (a) | Cards (reviewed version) `:284` | necessary fix | Fixed: the example sentence is deleted |

## Residual items

Labels of the brief. The brief lists RR-1, RR-5 to RR-9 and RR-11; it
gives no text for RR-2 to RR-4 or RR-10, so this record has none for them
(unverified whether they exist).

| Label | Item | Disposition |
| --- | --- | --- |
| RR-1 | The squash message of Issue #120 will likely contain "revert" | Recorded: plan D3 and card C1-2 (a), (b) (inference) |
| RR-5 | The C1-1 list of agent additions lacks "the last merged PR" and `git cat-file -t` | Applied: card C1-1 lists the additions for both texts, (e) only and (a) only, with both items |
| RR-6 | Source or unverified marks for the reviewer example (cards `:198` of the reviewed version) and the model and effort read (plan `:80-82`) | Applied: card C1-3 (a) marks the example as relayed and unverified; plan "Model and effort" marks the transcript read as unverified in the implementer dispatches |
| RR-7 | REQ-031 item 3 mixes "orchestrator session", "main agent" and "its agent" | Applied: item 3 says "the main agent of the orchestrator session" once and then "that main agent" and "the subagent"; the source trace keeps the user's word "Orchestrator" |
| RR-8 | C2-1 (b) depends on C3-1 (a) | Applied: plan D4 (b) and D5, card C2-1 (b) and the group C3 note |
| RR-9 | The REQ-026 cite "(review card V3 (a); ...)" stays only after the residual-risk sentence; V3 (a) also gave the old definition (`docs/requirements/log.md:90`) | Applied: plan Facts (`log.md:90` read by P3) and D6 (card C1 (e) replaces the V3 (a) definition too) |
| RR-11 | Does "a security problem of this pack" include the vendored Core? | Applied: yes; both C1-1 texts say "For this pack, with its files under `vendor/`"; source trace and card C1-1 mark it as an agent addition |

## R-VER-2 re-evaluation

The main agent's re-evaluation (relayed in the P3 brief, 2026-12-01).
The plan section "R-VER-2 re-evaluation" has the full text.

- Trigger: two consecutive review rounds reported new blockers (round 1:
  DR-001, DR-002, SR-001; round 2: R2-001, SR2-001). The same mechanism
  needed fixes and produced new problems in both rounds: an agent-run
  command procedure in the published rule text, with values that must be
  checked in the text before they go into commands.
- Class: a premise or design problem, not a quality failure; no
  escalation.
- Growth: 6 lines at the base; 56 lines in the reviewed version; 62 lines
  for the C1-1 (a) text after the fixes of this round; 28 lines for the
  C1-1 (e) text (line counts of the plan blocks, P3).
- Premise check: a security lesson is posted only by the user, or by an
  agent on the user's separate instruction
  (`skills/dev-retro/SKILL.md:192-195`), and the wait protects the lesson
  text only (installs follow `main`; inference).
- Result: the new option C1-1 (e), recommended by the main agent; C1-1 (a)
  stays as the complete alternative. C1-2, C1-3 and C1-4 say what each
  option means with (e); C1-4 has no effect with (e).
- Stop: the cards already stop the work for the user (open `MUST-FIX`
  findings DR-001 and DR-002; a change of REQ-026); the re-evaluation goes
  to the user in card C1-1.

## Lesson candidates (R-VER-5)

Candidates only; no lesson is written or promoted here.

- The scope of an accepted-risk text was not clear in two rounds: round 1
  DR-008 (the text did not stop at a fix that a tagged release contains);
  round 2 R2-003 = SR2-002 (an item of the text contradicted its own scope
  sentence).
- Values went into commands without a text check in two rounds: round 1
  SR-001 and SR-004 (the fix commit and the tag name); round 2 R2-001 (the
  pull request number).
- The R-VER-2 re-evaluation fired (above).

## Residual risk and limits

- P3 did not read the reviewer reports, so this record has no requirement
  trace, security scan section or verification list of the reviewers. The
  commands that the reviewers ran and their effects are not recorded here
  (unverified).
- The C1-1 (e) texts and the REQ-026 Notes aid are new in this round. No
  independent reviewer has read them (inference: they were written after
  round 2). The next confirmation is node V, on the implemented text.
- P3 changed the C1-2 recommendation from the search by message to the
  search by path; the card gives the reason. The main agent can change
  it before the cards go to the user.
- Not tested: the fetch refspec of SR2-006; the GitHub API option C1-1
  (c); the commit message of the GitHub Revert button.
- Claims of the relayed runs, of the relayed assessment and of SemVer
  2.0.0 item 4 stay unverified.
