# Issue #120 design review, round 1

Written per ASD-STE100 principles; full conformance not verified.

## Binding

- Target: `.dev/issue-120/plan.md`, untracked, SHA-256
  `a48b53d88a1c9ef0ba75910366d9c6075fa53b1cf74a7f0bfdc87fdffccdc297`;
  HEAD = base `22ad9a97421f75fa8b95f6dea552b41011e7098b`. The second
  `dev-implementer` dispatch read both values back before its edits
  (`shasum -a 256`, `git rev-parse HEAD`, 2026-12-01).
- Mode: design review of a plan (R-RIG-1), deep and security.
- Reviews, both dispatched by the main session on 2026-12-01:
  - DR1: deep, `dev-skills:dev-reviewer` (role `review-deep`); requested
    `opus`/`xhigh`; recorded `unknown`, case `not read back` (R-DEL-2
    Read-back); effective `unknown`.
  - SR1: security, `dev-skills:dev-security-reviewer` (role
    `review-security`); requested `opus`/`xhigh`; recorded `unknown`, case
    `not read back`; effective `unknown`.
- Before both reviews: `reviewer_acceptance.py check` printed `PASS`, and
  the CB-4 snapshot (HEAD, status hash, diff hash) was taken. After both
  reviews: the same snapshot values, and the plan hash did not change.
  Source: the main session's brief to the second dispatch (relayed,
  2026-12-01); the second dispatch did not run these commands. Limit
  (CB-4): edits inside an untracked file are seen only through its file
  hash; `.git`, ignored files and effects outside the repository are not
  seen.
- Finding text: summaries by the main session in its brief (data,
  R-AUTH-1). The second dispatch did not read the reviewer reports. The
  Evidence column says what the second dispatch read back itself; any
  other claim is marked unverified (R-EVD-3).
- Fixes: the plan after the fixes of this round has SHA-256
  `f5c186c0cc47ca369957e748aa0103c16ef1e697f69e13ea70c46e2f18efd3d7`
  (`shasum -a 256`, second dispatch). Re-review: pending (narrow
  confirmation, node R0-C of the plan; the main session decides when).
- Requirements: REQ-026, REQ-030, REQ-018, REQ-008, REQ-027.

## Findings and dispositions

Classification before fixing (R-REV-4): threat model, then requirement,
then fix. Dispositions: the main session's classification (relayed in the
brief), applied by the second dispatch.

Relation: the brief states it for DR-001, DR-002, SR-001 (`in-scope`) and
DR-006 (`no-requirement`, from `SCOPE-CREEP`). For the other `SHOULD-FIX`
findings, `in-scope` is an inference from the severity: under R-REV-3,
`gap` gives `REQ-GAP` and `no-requirement` gives `SCOPE-CREEP`.

| ID | Relation | Severity | Finding (summary) | Evidence read back by the second dispatch | Class | Disposition |
| --- | --- | --- | --- | --- | --- | --- |
| DR-001 | in-scope | MUST-FIX | The check reads ancestry only; a revert of the fix (before or after the tag) is not seen, so D3 "the existing not-fixed words cover it" does not hold | Plan (reviewed version) D3 makes that claim; `git log --oneline -i --grep=revert` on the ranges `d986e57..v0.1.0` and `d986e57..refs/remotes/origin/main` runs, no line, exit 0; no commit on `main` mentions "revert" (`wc -l`: 0) | needs human decision | Needs Human Decision: card C1, C1-2. The recommended D1 text has the revert sentence and step 6; D3 rewritten. The blocker stays open until the answer (R-REV-3) |
| SR-005 | in-scope (inference) | SHOULD-FIX | Same as DR-001; asks for a card | As DR-001 | needs human decision | Needs Human Decision: card C1, C1-2 (same root as DR-001) |
| DR-002 | in-scope | MUST-FIX | The agent that posts or promotes does not load `dev-retro`, so nothing gives it the check; the mark has no pointer to the rule. Options: (a) the mark names the rule; (b) the capture card names the check; (c) management measure with a stop | `skills/dev-retro/SKILL.md:35-40` (only the user invokes it; other skills never do), `:192-195` (posting on the user's separate instruction); Issue #120 Out of scope "Other changes to `dev-retro`" (`gh issue view 120`) | needs human decision | Needs Human Decision: card C1, C1-3. Recommended (a) with the stop of (c); (a) changes the mark text, which is outside the Issue scope. The blocker stays open until the answer (R-REV-3) |
| SR-001 | in-scope | MUST-FIX | "fix commit" has no source; a ref or an expression is accepted | `git tag --merged origin/main --contains v0.1.0` and `--contains 'origin/main~2'` each print `v0.1.0`, exit 0; `git cat-file -t v0.1.0` prints `commit`; `gh pr view 124 --repo jeffery777/claude-dev-skills --json state,baseRefName,mergeCommit`: `MERGED`, `main`, `22ad9a9...` | necessary fix | Fixed in plan: D1 fix-commit bullet (40-character form checked in the text, `git cat-file -t`, source record, `gh pr view ... mergeCommit`, the last PR, not known with no record), D2 rows. Part (c), the check result to the user, is an option: card C1, C1-4 |
| SR-002 | in-scope (inference) | SHOULD-FIX | Plan `:199` "a marked lesson" differs from REQ-026, which has no "marked" | Plan (reviewed version) `:199` | necessary fix | Fixed in plan: D1 bullet 4 says "a lesson from a security problem of this pack" |
| SR-003 | in-scope (inference) | SHOULD-FIX | No step checks the `origin` of the clone | Plan (reviewed version) D1 steps; `git remote get-url origin` in this worktree has the expected form (compared in a shell `case`, value not recorded); `man gitrevisions` items 3 to 5 (local refs before `refs/remotes/`); `git tag --merged refs/remotes/origin/main --contains d986e57...` prints `v0.1.0` | necessary fix | Fixed in plan: D1 step 1 (`git remote get-url origin`, https or ssh form) and `refs/remotes/origin/main` in steps 3 and 6; D2 rows |
| SR-004 | in-scope (inference) | SHOULD-FIX | The steps accept any tag name; only `v[0-9]+\.[0-9]+\.[0-9]+`, checked in the text before use | Plan (reviewed version) D1 steps 2 to 4 have no name check | necessary fix | Fixed in plan: D1 definition and step 3 (whole-name pattern), text check before a command; D2 row |
| DR-003 | in-scope (inference) | SHOULD-FIX | The check sentence is not limited to this pack; a security lesson of another project could never be published | Plan (reviewed version) D1 bullet 3 and REQ-026 text name only the clone of this repository | necessary fix | Fixed in plan: D1 bullet 4 and the REQ-026 text say "a lesson from a security problem of this pack" |
| DR-004 | in-scope (inference) | SHOULD-FIX | REQ-031 item 1 repeats and differs from the D1 definition ("notes are the CHANGELOG section" against "has release notes") | Plan (reviewed version) D5 item 1 and D1 | necessary fix | Fixed in plan: REQ-031 item 1 cites REQ-026; "notes = CHANGELOG section" is an option of card C3, C3-4. Consequence: REQ-031 `depends_on` REQ-026, and REQ-026 lists REQ-031 in Related only |
| DR-005 | in-scope (inference) | SHOULD-FIX | REQ-031 item 2 threshold too low (a README change alone is worth a tag, against the relayed "no release now"); the class list lacks `vendor/` and names `hooks/` | `ls -d hooks`: no such file; `vendor/` exists; `CHANGELOG.md:8` "Every change of the Core pin gets its own entry"; `git diff --stat v0.1.0 origin/main` has `README.md` (plan Facts). "No release now": relayed, unverified | class list: necessary fix; threshold: needs human decision | Class list: Fixed in plan (D5 item 2 lists every top-level tracked entry, `vendor/` in, `hooks/` out). Threshold: Needs Human Decision, card C3, C3-2 |
| SR-008 | in-scope (inference) | not given separately (the brief groups it with DR-005) | Same root as DR-005 (class list) | As DR-005 | necessary fix | Fixed in plan, as DR-005 class list |
| DR-006 | no-requirement | SCOPE-CREEP | REQ-031 item 3 (version rule for `0.y.z`) has no user sentence and gives Semantic Versioning a rule that it does not have (item 4 of SemVer 2.0.0: in `0.y.z` "Anything MAY change") | No user sentence in the source trace of the reviewed plan; `CHANGELOG.md:5` says that the project uses SemVer. The SemVer quote: unverified (semver.org not read by the second dispatch) | needs human decision | Needs Human Decision: card C3, C3-3 (recommended: drop item 3; the assessment recommends a version with its reason) |
| DR-007 | in-scope (inference) | SHOULD-FIX | The source trace lacks rows for the REQ-031 class list, "records are not worth a tag", item 3, the item 4 content list, D4 (b) | Plan (reviewed version) source trace has six rows | necessary fix | Fixed in plan: source trace rows, each marked "agent addition, shown in card C1, C2 or C3"; D4 (b) is an option of card C2, so its row names C2 |
| DR-008 | in-scope (inference) | SHOULD-FIX | Card C2 risk text omits installs pinned to an older tag or a branch; "A lesson can be published before its fix reaches an install" must be limited to a fix that a tagged release contains; the FU-070 trigger fired; add the option "close FU-027, keep the risk in FU-070" | Plan (reviewed version) D4 (a) text; REQ-026 Notes `:622-623` (pinned installs); `.dev/followups.md:81` (FU-070 trigger "the design review of Issue #120 starts", Status "Open") | needs human decision | Needs Human Decision: card C2 (C2-1 with the revised risk text and option (d); C2-2 for FU-070). Plan D4 and D6 revised |
| SR-006 | in-scope (inference) | not given separately (the brief groups it with DR-008) | Same root as DR-008 | As DR-008 | needs human decision | Needs Human Decision: card C2, C2-1 |
| SR-007 | in-scope (inference) | SHOULD-FIX | Installs that are not updated keep the old "merged to `main`" text after the merge; D8 has no stop or handover (Core `workflow.md:93`) | `vendor/engineering-workflow-core/contracts/workflow.md:93`; plan (reviewed version) D8 | needs human decision | Needs Human Decision: card C2 (C2-1 risk text, C2-3 the measure). Plan D8 has the stop and handover in the recommended form |
| RJ-1 (local label; the brief gives no reviewer ID) | out of the threat model | not given | A forged or moved tag by deliberate tampering | R-REV-4 (`skills/dev-core/SKILL.md:125`: "deliberate runtime tampering is out") | keep as is | Rejected: outside the threat model (R-REV-4). A local tag that differs from the remote tag by an agent error makes the fetch fail (plan Facts, scratchpad test of the first dispatch) |

## Residual items applied to the plan

Local labels RS-1 to RS-7 of this record; the brief lists them as
residuals of the reviews and does not say which reviewer gave each.

| Label | Item | Disposition |
| --- | --- | --- |
| RS-1 | D4 "Facts" that are inferences from two runs are not marked (R-EVD-3) | Fixed in plan: D4 separates the relayed facts and the inferences, with the Issue #120 comment as source |
| RS-2 | D1 text: drop "because it runs no network tool", the explanatory sentence of step 2, the "published ... not a draft" repeat; write the definition as a list | Fixed in plan: D1 |
| RS-3 | REQ-031 item 4: "R-DEL-2 chooses its model and effort" names no role of `model-config.json` | Fixed in plan: D5 item 3, "the main agent chooses its agent, model and effort by R-DEL-2 (for example the role `review-deep`)"; the role exists (`skills/dev-core/model-config.json`, read with `python3 -I`) |
| RS-4 | Search list: a term that finds "fix is released" across line breaks; `-i released` also hits "Unreleased" | Fixed in plan: K19 `released` with that note, and K20 for the section name; both run on the base index by the second dispatch |
| RS-5 | Possible REQ number collision with Issue #123 | Fixed in plan: Facts (Issue #123 Scope item 4, read with `gh issue view 123`) and node U2 (the number is read again) |
| RS-6 | Card C1 premise: installs follow `main`, so the wait protects the lesson text only | Fixed in plan: D1 premise; card C1 shows it |
| RS-7 | The Issue #120 body does not list the MR121-02 and SEC124-01 work | Fixed in plan: "Issue text gap" in Objective and scope (count of both IDs in the body and comment: 0); the main session updates the Issue |

## Residual risk and limits

- The second dispatch did not read the reviewer reports, so this record
  has no requirement trace, security scan section or verification list of
  the reviewers. The commands that the reviewers ran and their effects are
  not recorded here (unverified).
- Lesson candidates: the brief gives none. In this round, no `REQ-GAP`
  was raised, R-VER-2 did not fire, and this is the first round
  (inference from the finding list).
- The plan fixes are not yet confirmed by an independent reviewer
  (R-REV-4, node R0-C).
- Claims of the relayed runs, of the relayed assessment and of SemVer
  2.0.0 item 4 stay unverified in the second dispatch.
