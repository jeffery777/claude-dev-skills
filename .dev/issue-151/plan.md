# Issue #151 plan: release v0.4.0

Written per ASD-STE100 principles; full conformance not verified.

- Objective: publish `v0.4.0`, the fourth tagged release, as a reviewed snapshot for the trial in a real project.
- Base: `fd7aa3b2ea1d89e2442212d4be27388a6080a6e6`. Branch `151-release-v0-4-0`, made on the platform and not linked to the Issue, so that the merge does not close it.
- Rigor: `strict` (release, R-RIG-1). Requirements: REQ-031, REQ-026, REQ-030, REQ-018, REQ-011. No requirement changes, so `log.md` gets no row.
- Out: rule changes, FU-067, new checks or scripts, a manifest `version`, README, Core pin.

## Facts (2026-12-16; `gh` and Git at the base)

- `git log v0.3.0..main`: 8 commits, Issues #132, #135, #134, #140, #137, #123, #148, #146, all closed (`gh issue view`). `[Unreleased]` has an entry for each.
- `git diff --name-only v0.3.0 main`: 111 files; 19 under `agents/` (1) and `skills/` (18). No change in `scripts/`, `.claude-plugin/`, `vendor/`, `.github/` or `LICENSE`. `README.md` changes by one sentence in each language (#123: a relayed decision to lower the tier). Two pack scripts change: `fix_delta.py` (new) and `push_precheck.py`, both in `skills/dev-gate/scripts/`.
- No merged change fixes a reported vulnerability of the pack (inference from the entries). #146 fixes a defect with a security effect: one default read of `skills/dev-core/SKILL.md` did not return its end, which holds CB-1 to CB-7 (`.dev/issue-146/plan.md`, "Reason, corrected"). The cut was seen at 75,815 bytes. The file has 75,515 bytes at `v0.1.0` and `v0.2.0` and 77,009 bytes at `v0.3.0` (`git cat-file -s`), so all three tags have the defect too (inference).
- `v0.3.0` is a lightweight tag on `75429b2c4e78c16e91090bc98b08e6a596f0adfd`, marked Latest. `v0.4.0`: `HTTP/2.0 404 Not Found`. Immutable releases: off. No open PR. CI on the base: `success`.
- The newest Core release is v0.5.0, which is the pin; `jeffery777/engineering-workflow-core#41` merged after it.

## Decisions

1. The user, 2026-12-16, in this session (the orchestrator session): 「同意，照這個做」, to the question 「要改走『縮小版 #146 → 發布 → 先到實際專案試用』嗎？（同意，照這個做／停掉 #146）」 (REQ-032, `sources`); and 「清理並開始發布」, to the question 「要刪除 #146 的遠端與本機分支和工作資料夾、封存它的子 session，然後開始準備新版本嗎？（清理並開始發布／只清理）」. Neither approves the merge, the tag or the Release.
2. After the release (the first answer of item 1): the pack changes only for defects found in use; the trial has 3 to 5 `light` or `standard` tasks; then one card on deletions and FU-067.
3. Version `0.4.0`: recommended by this session, because rules and behavior change and some changes loosen project tightenings. The user confirms it in the one question before the merge (step 4), because the heading and the notes contain it.
4. No release assessment by a subagent: REQ-031 item 3 says "may", and the user already decided to release.
5. As for `v0.3.0` (`.dev/issue-130/plan.md`, D1 to D6): notes zh then English, lightweight tag, title `dev-skills v0.4.0`, heading date = UTC date of the merge and of the Release.
6. Main session: the design reviews found that effort `medium` is below the work floor for this work (RS-05, RD-01). The user then set this session to `high` (2026-12-16: 「已調成 High」), and the transcript of the session records `claude-opus-5-5` and `high`. So the floor check passes, and this session writes the files and runs every step, also the merge and the Release. It dispatches and reads back each review and scan itself (`opus`/`xhigh`). A `dev-implementer` (`opus`/`high`, read back) wrote the first drafts of the Issue and of this plan.

## Changes

1. `CHANGELOG.md`: `## [Unreleased]` becomes `## [0.4.0] - 2026-12-16`. The pin paragraph becomes the lead: fourth tagged release, Core v0.5.0 with no pin change after `v0.3.0`, the entry of the later merged change wins, and the limits below. One short entry for this Issue. The other entries keep their text.
2. `.dev/issue-151/release-notes-v0.4.0.md`: what it is; loosened; other changes; added; documents; fixed and security; upgrade (the `v0.3.0` text with the new tag); limits; link to `blob/v0.4.0/CHANGELOG.md#040---2026-12-16`.
   - Loosened (DL-057, DL-058): the orchestrator lowers or raises model and effort down to each floor that applies, without a question (work that no floor covers has no lower limit), also to `fable`, which the pack has not evaluated; a faithful relay of a user decision counts, with the four exceptions of R-AUTH-1, so a relay can also lower the rigor tier (and with it the floor of a routine review) and approve that a result whose read-back did not pass is kept as input; one redo of a review, scan or explore whose read-back did not pass, without a question; the user is asked only for a `gap`; an unrealistic wording edge of the pack is residual risk, never for a finding of a security review or scan; a user decision is no longer quoted in every record.
   - Did not change: the values of the floors, when a security review or a scan is needed, what each scan checks, and that a review or scan whose read-back does not pass never counts. `skills/dev-core/model-config.json`, the two reviewer agent files, `skills/dev-retro/` and `reviewer-acceptance.md` have no diff against `v0.3.0`. The Issue text says this shorter ("the security reviews, the scans and the floors did not change"); this line is the exact form.
   - Tightened or added: push step 4b (#137); partial reuse of review evidence only through `fix-delta` or E2 (#134); the wait line and the check-ins (#135, #140); a new stop, check, script or record field needs a requirement as its source (#148).
   - Not a loosening against `v0.3.0`: the nine check-ins of #140, because the rule that they change (#135) is also new in this release.
3. C1-A01, `docs/design-proposal.md`, D-040 item 4. zh: 「提問時已告訴使用者 FU-067 會延後、已知缺陷會多留一陣子」 becomes 「orchestrator session 表示，它在提問的同時另外告訴使用者：FU-067 會延後、已知缺陷會多留一陣子；」 (the next comma becomes this semicolon). en: "The question told the user that FU-067 comes later and that the known defect stays longer" becomes "The orchestrator session says that it told the user, together with the question, that FU-067 comes later and that the known defect stays longer". Source: REQ-032, `sources`.
4. C1-A02, `.dev/issue-146/plan.md`, row "Reading point": "Both implementation reviews agree (`reviews/impl-round-1.md`)" becomes "Both implementation review reports checked it; the condensed record `reviews/impl-round-1.md` does not state this (PR #150, Open findings, C1-A02)".
5. `.dev/issue-151/`: this plan, `graph.json` (required for `strict`, `dev-plan` step 7; written with its current statuses, so there is no `events.jsonl`), `reviews/design-round-1.md`, `reviews/impl-round-1.md`. No card file.

## Known limits for the lead and the notes

| ID | Limit | Status against `[0.3.0]` | Source |
| --- | --- | --- | --- |
| L1 | No manifest `version`; an unpinned install follows `main` | still true | REQ-030 |
| L2 | Cowork: Check for Updates does not switch an install; FU-069 items 1 to 4 and the dispatch read-back are not verified | still true | FU-069 (open) |
| L3 | An install older than Issue #120 keeps the older "released" text of `dev-retro` | still true | REQ-026 Notes |
| L4 | No read-back gate for a started session; a known defect, may not conform to Core v0.5.0 (inference) | still true; text changes: FU-067 now waits for the trial, and since #123 the orchestrator can lower the setting of a started session without a question. The text says that the maintainer keeps the defect until FU-067 is done (card I128-C3 (a)), and that this is no acceptance by users of other projects. That card covered the state of `main`, so the question of step 4 asks the user to accept it for this release | FU-067; D-040; card C2 of `.dev/issue-130/cards-1.md` |
| L5 | A recorded model or effort is not the effective one; a session tool value can be the requested one | still true | R-DEL-2; `[0.3.0]` |
| L7 | Reviewers keep Bash; runtime enforcement of the tool lists is not tested | still true (Issue #141 has only a self-report of the reviewers) | FU-004 |
| L8 | Form `fix-delta` works only where the pack lies inside the repository of the change; elsewhere only E2 and form `full` stay, while `v0.3.0` still allowed other partial reuse | new | Issue #138, FU-071, DL-054 |
| L9 | Push step 4b does not find every record and covers only branches with a GitHub profile. It sends the branch name and the repository name of the profile to the GitHub API before the scan, also when the push goes to another host; the maintainer accepted this risk for this repository (card I137-C5 (a)) | new | `push-scan.md`; DL-056; Issue #145 |
| L10 | In a later turn, the read of a pack reference can need an approval or a new skill call; a denied read stops the work | not new, but #146 moved text to references | CB-7; PR #150 |
| L11 | A started session cannot verify the words that the orchestrator relays; a later check does not repair a merge, a push or a post that a wrong relay caused | new | D-038, residual risk 1 |
| L12 | The wait rule was tested on one desktop host version, before the shorter intervals of #140 | new | REQ-017, tested-host record |

## DoD

- [ ] `[0.4.0]` has the lead and the limits of the table; a comparison with the base shows that each old entry keeps its text.
- [ ] The notes meet REQ-031 item 4 and name each loosening of "Changes", item 2.
- [ ] C1-A01 (zh, en) and C1-A02 are corrected; `bash scripts/validate.sh` and `graph.py validate` exit 0.
- [ ] Every review and scan counts (read-back passed), and no `MUST-FIX` or `SHOULD-FIX` is open.
- [ ] The user approved the version, L4, the notes, the merge, the tag and the Release in one answer before the merge; every read-back and check of steps 5 to 7 matches, and the Release text scan passed; then the Issue is closed.

## Steps

`<M>` is the full 40-hex squash commit, `R` is `jeffery777/claude-dev-skills`. Write both as literals in each command.

1. Design review of this plan (deep and security): done, `reviews/design-round-1.md`. Then the main session makes the changes.
2. Implementation review (deep) and a Security Diff Scan (R-REV-7: the upgrade steps and the release boundary of `dev-retro`); fixes.
3. Stage only the named files. Completeness checks on the index (`dev-plan` step 6); the rows are below. One `dev-security-reviewer` dispatch confirms the fixes and scans the commit, with two verdicts. Commit. One push scan, which also scans the PR title and body; push; open the PR: `Part of #151`, no closing keyword. The review records are in the commit before the PR exists; later records go into a PR comment (R-EXH-3, push step 4b).
4. Merge gate at the exact head: Merge Review (form `full`), Security Diff Scan, merge readiness scan (commits, PR text, squash text), CI and platform read-back. The squash subject and body name `#151` with no closing keyword. `gh pr view <n> --repo R --json closingIssuesReferences` is empty, and `gh issue develop --list 151 --repo R` lists no branch. One question to the user names: version `0.4.0`; the known defect L4 in plain words, with its acceptance for this release; the notes (full text); the gate record as a PR comment (posted in step 5); the merge of `<head>`; the lightweight tag `v0.4.0` on the resulting squash commit; the Release `dev-skills v0.4.0`; and the choice not to release. Right before the merge, `date -u +%F` equals the heading date, and the base, the head, the PR text and the checks are read again; else stop. Then `gh pr merge <n> --repo R --squash --match-head-commit <head> --subject '<scanned subject>' --body-file <scanned body>`.
5. Read back: `gh pr view <n> --repo R --json state,mergeCommit,headRefOid` gives `MERGED`, `<M>` and the reviewed head; `git fetch origin --tags +refs/heads/main:refs/remotes/origin/main`; tree(`<M>`) = tree(head); parent(`<M>`) = base; Issue #151 is `OPEN`; the author, committer, message and trailers in `git --no-replace-objects cat-file commit <M>` equal what the merge readiness scan covered (the signature of GitHub is recorded only). Make the notes file with `git --no-replace-objects cat-file blob <M>:.dev/issue-151/release-notes-v0.4.0.md`; its SHA-256 equals the value at the reviewed head. Text scan (R-REV-9: `awk` line check and `dev-security-reviewer`) of four files: the title, the notes, the tag name with its target `<M>`, and the final gate record, which has the result and the read-back line of the merge readiness scan and the answer of the user. After this scan passes: `gh pr comment <n> --repo R --body-file <scanned gate record>`; a later change of this text needs a new scan. No second question when every read-back of this step and every check of step 6 matches and this scan passes. On any mismatch or finding, or when the date changes, stop and ask the user.
6. Right before the create, each must hold, else stop: `git merge-base --is-ancestor <M> refs/remotes/origin/main` exits 0; `gh api -i repos/R/git/ref/tags/v0.4.0` has the status line 404; `git rev-parse -q --verify refs/tags/v0.4.0` prints nothing; `gh api 'repos/R/releases?per_page=100' --jq '.[].tag_name'` has no `v0.4.0`; `date -u +%F` equals the heading date. Then only this form, which makes a lightweight tag and the Release:

   ```
   gh release create v0.4.0 --repo jeffery777/claude-dev-skills --target <M> --title 'dev-skills v0.4.0' --notes-file <scanned notes file>
   ```

7. Read back; on any mismatch stop, with no edit or deletion:
   - `gh release view v0.4.0 --repo R --json tagName,name,body,isDraft,isPrerelease,assets,publishedAt`: the name is the title; the SHA-256 of the JSON string `body` (with `python3 -I`, not `--jq`) equals the notes; both flags are `false`; no assets; the UTC date equals the heading.
   - `gh api repos/R/git/ref/tags/v0.4.0`: type `commit`, SHA `<M>`.
   - After a new fetch: `git tag --merged refs/remotes/origin/main --contains <M>` lists `v0.4.0`; `git show refs/tags/v0.4.0:CHANGELOG.md` has `## [0.4.0]`; the rendered `CHANGELOG.md` at the tag has the anchor `040---2026-12-16`.
8. `gh issue close 151 --repo R`, with no comment, or with one that the text scan checked.

## Completeness checks

Run on the index before the commit scan (`dev-plan` step 6). Each search had exit 0. Files under `.dev/issue-151/` get no rows.

| String | File | Count | Disposition | Reason |
| --- | --- | --- | --- | --- |
| `D-040` | `docs/design-proposal.md` | 4 | changed | Item 4, zh and en, has the correction |
| `D-040` | `CHANGELOG.md` | 3 | changed | The lead and the entry of this release name it; the entry of #146 stays true |
| `D-040` | `.dev/followups.md`, `docs/requirements/log.md`, `.dev/issue-146/reviews/impl-round-1.md` | 1 each | noted | They point to the decision; the correction does not change what they say |
| `D-040` | `.dev/issue-146/plan.md` | 42 | noted | References to the decision stay true; the changed row does not name it |
| `C1-A01`, `C1-A02` | `CHANGELOG.md` | 1 each | changed | New entry |
| `C1-A02` | `.dev/issue-146/plan.md` | 1 | changed | The corrected row |
| `The question told the user`; `提問時已告訴使用者`; `Both implementation reviews agree` | none outside `.dev/issue-151/` | 0 | changed | The old wording is gone |

Co-change rule 1: no requirement file changes (exit 0, no name listed).

## Risks

| Risk | Control |
| --- | --- |
| The merge or the Release slips past midnight UTC | The approval does not cover another date: stop and ask the user. Before the merge, a corrected date and link also make a new head, which repeats its reviews |
| Wrong tag target, or the tag exists | `--target <M>`, the 404 check, step 7 |
| Private data in public text | Commit, push, PR, merge readiness and Release text scans; records name input files by role, not by path |
| A create with an unknown result | Read back first; never send it again blindly (R-AUTH-4). Moving or deleting a tag or Release needs the user at that time (R-AUTH-3) |
| A reader takes the loosenings for weaker security | The notes name each one and say what did not change |

## Not done

- No saving of tokens or time was measured for #146 (PR #150). The trial, the card on deletions, FU-067 and Issues #138, #141, #142 and #145 come later. The Claude Code upgrade commands are not tested as an upgrade path (`v0.3.0` notes). No human read the diffs line by line, unless the user says so.
