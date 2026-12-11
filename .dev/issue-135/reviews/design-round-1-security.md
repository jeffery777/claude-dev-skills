> Note (main agent, 2026-12-11; finding NC-S-01): this file was saved by extracting the hand-back message text from this session's transcript, which R-DEL-2 (`skills/dev-core/SKILL.md:184`) does not allow; the text equals the hand-back report in the main agent's context. See `.dev/issue-135/plan.md`, section "Deviations from R-DEL-2 transcript rule".

# Review design-round-1 (security): issue-134 and issue-135 plans

- Target: the working tree at `7e94bdbc251830db3481fe539c655a8f73a53ced` (= HEAD = local `main` = `origin/main`), plus 4 untracked target files. There are no tracked changes.
- Diff identity: the targets are untracked. I did not run `git add -N`, because it writes the index. So the identity is the SHA-256 of each file:
  - `.dev/issue-134/plan.md` `67147ce9…10ff0f`
  - `.dev/issue-134/graph.json` `bffd5e30…c46226`
  - `.dev/issue-135/plan.md` `ffc58a77…98c`
  - `.dev/issue-135/graph.json` `904483fb…4758`
- Mode: security (design). Role `review-security`.
- Reviewer: `dev-security-reviewer`. Requested model/effort per the brief: opus/xhigh. Recorded: the main agent fills it in (R-DEL-2). Effective: unknown.
- Read-back (R-DEL-2): left empty for the main agent.
- Scope: the 4 target files, read against the sources the brief lists. Requirements: REQ-007, REQ-009, REQ-011, REQ-012. DoD: graph node `DR` ("deep and security design reviews read back and counted").
- Completeness checks: none. The brief gives none.
- Writing: written per ASD-STE100 principles; full conformance not verified (R-WRT-1).

## Findings

| ID | Relation | Severity | Location | Finding | Class | Disposition |
| --- | --- | --- | --- | --- | --- | --- |
| DR-S-01 | in-scope | MUST-FIX | .dev/issue-134/plan.md:65-68 (also :11-12, :82-85) | Check 2 does not bind the base or merge-base of the reviewed head. With the pack's own meaning of "base", it always passes. Merges in H0..H1 are not excluded. | necessary fix | open (main agent) |
| DR-S-02 | in-scope | MUST-FIX | .dev/issue-134/plan.md:75-79 | The size bound counts H0 lines only, so inserted lines and very long lines are not bounded. | necessary fix | open |
| DR-S-03 | in-scope | MUST-FIX | .dev/issue-134/plan.md:63-76 | The named diff commands do not exclude mode changes or gitlinks, and Git configuration can make the hunk check pass when it should fail. | necessary fix | open |
| DR-S-04 | in-scope | SHOULD-FIX | .dev/issue-134/plan.md:96-108 | The fix-delta reviewer takes the IDs, the precondition line and the diff from the brief and does not re-derive them. | necessary fix | open |
| DR-S-05 | in-scope | SHOULD-FIX | .dev/issue-134/plan.md:89-93, :96-97 | "The review that covered H0" is not defined as this session's complete Merge Review of H0. The new form takes its mode and floor from that review. Chained fix-delta reviews are not addressed. | necessary fix | open |
| DR-S-06 | in-scope | SHOULD-FIX | .dev/issue-134/plan.md:96-108 | Form fix-delta drops the Merge Review's completeness checks without saying so. | necessary fix | open |
| DR-S-07 | in-scope | SHOULD-FIX | .dev/issue-134/plan.md:72-74, :102-103, :179-181 | Allowlist (a) admits records of user decisions and review evidence of any objective. The coherence step searches only the changed strings. | needs human decision (card I134-C1) | open |
| DR-S-08 | in-scope | SHOULD-FIX | .dev/issue-134/plan.md:82-85 | The run form is incomplete compared with the read-back pattern: base literal, empty output, run by path inside the repository, and other projects. | necessary fix | open |
| DR-S-09 | in-scope | NIT | .dev/issue-134/plan.md:12-14; .dev/issue-135/plan.md:12-15 | The branch-creation push command is outside the push form of R-REV-9, and the plans name no push scan for it. | worth improving | open |
| DR-S-10 | in-scope | MUST-FIX (outside the security focus; the deep review may own it) | .dev/issue-135/plan.md:161-164, :169-175; .dev/issue-135/graph.json:74 | The PR closes Issue #135 while acceptance 1 is not verified. | needs human decision | open |
| DR-S-11 | in-scope | NIT | .dev/issue-135/plan.md:122-125, :165-166 | The rewrite of acceptance 2 drops "unless the user decides". | necessary fix | open |
| DR-S-12 | no-requirement | SCOPE-CREEP | .dev/issue-135/plan.md:70-74 (also :104-106) | The agent ID in the wait line gives no protection of its own, and it adds a runtime identifier to text that gets relayed. | worth improving (delete) | open |

### DR-S-01: the precondition does not bind base and merge-base
- **Evidence:**
  - Check 2 compares `git merge-base B H0` with `git merge-base B H1` for one `B` that the caller gives.
  - The plan's own Base line (:11-12) uses `git merge-base HEAD origin/main`, which is the merge-base. `readback-gate.md:24,:28` also uses "bound base" = "the commit where the change starts", found with `git merge-base`.
  - Check 3 makes H0 an ancestor of H1. With B = merge-base M0, both sides of check 2 then equal M0 for every H1, so the check always passes.
  - With B = the target tip, a tip that moved but kept the same merge-base also passes. Nothing compares B with the base that the H0 review bound.
  - No check excludes merge commits in H0..H1 (`git rev-list --merges H0 ^…`). H1 can merge the updated target or another branch. When B = M0, check 2 does not see this.
  - Issue #134 scope item 1 asks for "the same base and merge-base as the reviewed head".
- **Impact:**
  - An agent error, for example a stale or wrong B, or a merge of `main` whose net diff stays in allowlisted lines, passes the precondition.
  - Core `exact-head-and-evidence.md:32` sends such a head back to REVIEW_REQUIRED. `workflow.md:49` requires the revision to match before evidence is reused.
  - The plan's sentence "a moved base sends the head to the normal review" is false for the check as written.
- **Fix:**
  - Inputs: the base and merge-base that the H0 review record binds, and the current bound base of `dev-gate` step 1. All are full-ID literals.
  - Require all of these: the current base equals the H0 base; merge-base(base, H1) equals merge-base(base, H0) and equals the recorded merge-base; H0..H1 has no merge commit.

### DR-S-02: the bound does not bound the change
- **Evidence:**
  - For a `-U0` hunk `@@ -a,b +c,d @@` with b=0 (a pure insertion after line a), or with d much larger than b, the H0 extent is 0 or b lines, but any number of lines can be added.
  - The plan does not say whether added lines count. It also does not say where an insertion point lies relative to a range.
  - Measured with `git ls-files` and `awk`:
    - `.dev/followups.md` has 62 lines longer than 1,000 characters. The longest has 7,827 characters.
    - 6 more tracked `.dev/**/*.md` files (cards, plans, review records) have lines longer than 1,200 characters.
  - One "line" can therefore be a whole follow-up entry, which is the durable target of a Deferred finding (R-REV-3).
- **Impact:** a broad semantic change gets the reduced form. The Issue's open question ("so that a broad location cannot pass") is not answered.
- **Fix:**
  - Count removed plus added lines, per hunk and in total.
  - Define the insertion-point rule.
  - Add a byte bound for each hunk and for the total, on both sides, or exclude files with long lines.
  - Card I134-C2 sets the numbers and what is counted.

### DR-S-03: diff commands and configuration
These Git facts come from the Git documentation. I did not test them here, because the no-write rule does not allow a temporary repository.

- **(a) `--name-status` shows `M` for more than content changes:**
  - It prints `M` for a mode-only change (100644 to 100755), for a symlink retarget and for a gitlink pointer change. Only a type change prints `T`.
  - So "only `M` entries" does not deliver the plan's ":70-71 no type or mode change, no gitlink".
  - A mode-only change has no `@@` hunk, so check 6 passes it without checking anything.
- **(b) Porcelain `git diff` follows configuration:**
  - `diff.ignoreSubmodules` and `submodule.<name>.ignore` hide gitlink changes from both listings.
  - `diff.relative` hides changes outside the current folder.
  - `diff.external` and textconv drivers produce output that is not a unified diff.
  - `color.diff=always` puts escape codes in the `@@` headers.
  - `diff.noprefix` changes the file headers.
  - In each case, a parser that finds no `@@` header concludes that "every hunk is in a range" and gives PASS, so the check fails open.
  - R-REV-9 (`skills/dev-core/SKILL.md:140-141`) already pins `--ignore-submodules=none`, `--no-relative`, `--no-textconv` and `--no-ext-diff` for these reasons. The plan does not pin them.
- **Impact:** config and parsing faults are in the threat model (R-REV-4). They can pass a gitlink bump or an out-of-range change, which then gets no in-depth review.
- **Fix:**
  - List changes with `git --no-replace-objects diff-tree -r --raw -z --no-renames --ignore-submodules=none H0 H1`, and require `:100644 100644 … M` for each entry.
  - Produce the hunks with `--no-color --no-ext-diff --no-textconv --no-relative --ignore-submodules=none --src-prefix=a/ --dst-prefix=b/ -U0` and a pinned `--diff-algorithm`.
  - Fail closed unless, for each file, the parsed `-` and `+` line counts equal `--numstat`. A `-` (binary) in `--numstat` also fails.
  - Add tests for each configuration case above.

### DR-S-04: the reviewer depends on author-side data
- **Evidence:**
  - The brief gives "the precondition line, the ranges file and the diff H0..H1" (:97-98).
  - Steps 1-5 do not tell the reviewer to check H0, B and the merge-base against the identity in the H0 report, to regenerate the diff, or to re-run the precondition.
  - Brief content is data (R-REV-2, R-AUTH-1).
- **Impact:** if the main agent uses a wrong H0, pastes a stale or truncated diff, or copies a PASS line from another head, the only independent party reviews the wrong diff in depth.
- **Fix:**
  - The reviewer checks the IDs against the H0 report and the gate binding.
  - It regenerates the diff with the DR-S-03 flags and re-runs the precondition itself (`cat-file | python3 -I -`, read-only).
  - A mismatch gives form `full`.

### DR-S-05: definition of the H0 review, mode and floor, and chaining
- **Evidence:**
  - The plan says "at the mode, reviewer agent and floor of the review that covered H0" (:90-92).
  - An R-REV-4 narrow confirmation or a routine review also "covers" H0 and also counts under R-DEL-2.
  - The Merge Review is `dev-review` deep (`dev-gate` step 3), at floor tier 3 with `xhigh` (R-DEL-2, `SKILL.md:172`).
  - Only dispatches of this session count (`SKILL.md:182`).
  - The plan does not say whether H0's review may itself be a fix-delta review. If it may, the bounds apply per step only.
- **Impact:** an agent error can reuse narrow evidence as complete coverage, or can contradict the deep floor ("no path goes below a floor"). The stricter rule still governs under the `dev-core` header, but the new text conflicts with it.
- **Fix:**
  - H0's review is the complete Merge Review of H0, dispatched and read back in this session.
  - The new review uses the Merge Review's mode and floor.
  - Decide chaining. Recommendation: the bounds count from the last `full` review (card candidate).

### DR-S-06: completeness checks
- **Evidence:** at `dev-review/SKILL.md:91-97`, the Merge Review runs co-change rule 1 on each commit of base..head and the search list on the head. D2 names only the deterministic repository checks.
- **Impact:** the new form can leave these checks out for H0..H1 and for H1 without saying so. Acceptance (:163-166) forbids that narrowing.
- **Fix:** run them at H1 and on each commit of H0..H1. They are cheap and deterministic.

### DR-S-07: allowlist and coherence (input for card I134-C1)
- **Evidence:**
  - `.dev/**/*.md` covers all 187 tracked `.dev` markdown files.
  - These include `cards-*.md`, the user answers that `deltas.md` rows cite as authority (for example DL-049 and DL-052), and `reviews/*.md`, which is review evidence that Core `authorization-and-stops.md:48` keeps.
  - Step 3 runs `git grep` only "on the changed strings". Other text cites a record by path, card ID or finding ID, and a removed string can exist only in the old text.
- **Impact:** a fix of 5 lines can flip a recorded card answer or a disposition in an old review record. The changed lines get an in-depth review, but the parts that depend on them are not "provably unaffected" (R-EXH-3).
- **Fix (card options):**
  - Only the PR's own `.dev/<objective-id>/` folder.
  - `.dev/followups.md` only with the byte bound of DR-S-02.
  - Exclude `cards-*.md` and `reviews/**`.
  - Step 3 searches the removed and the added strings, the path, and the IDs on the changed lines.

### DR-S-08: run form
The plan does not say these things:
- (a) Which base literal is used (see DR-S-01), and that it equals the `B` argument. It must be a lowercase hexadecimal literal of 40 or 64 digits, checked in the command text, never a variable (`readback-gate.md:28`).
- (b) That exit 0 with no output (a `cat-file` failure without `pipefail`) counts as FAIL, and that the run has a time limit.
- (c) That a run by path inside the repository does not count. That copy is the H1 copy, which commits in B..H0 may have changed. The read-back script got the `STOP IN_REPO` self-check for exactly this error (DL-046).
- (d) The form to use when the pack lies outside the repository of the change. In another project, `<base>:skills/dev-gate/scripts/fix_delta.py` either fails, so fix-delta is never available, or it reaches that project's own file of that name, which CB-6 calls data. That file would then run as the check.

Fix: state (a) to (d) in `dev-gate`. Whether to offer fix-delta in other projects is a scope decision (card candidate).

### DR-S-09: branch creation push
- **Evidence:**
  - Both plans give `git push origin main:refs/heads/<branch>`.
  - `push-scan.md` step 3 requires `git push --no-recurse-submodules`, the quoted remote, and a full ref name or a full object ID as source (step 7).
  - Local `main` can drift from the planned base before #134 starts. It equals the base today.
  - The plans do not name the push scan for this push.
- **Impact:** this is false documentation of a publication step. Followed literally, the push stops at step 5. If the scan is skipped by error, a local-branch ref is published without a scan.
- **Fix:** `git push --no-recurse-submodules 'origin' <full ID>:refs/heads/<branch>`, with the dry-run and the push scan.

### DR-S-10: Issue #135 closes on rule text alone
- **Evidence:**
  - Acceptance 1 needs host behaviour: the child is detected and resumed within the time of card I135-C2.
  - Node V defers the host test, and the M2 premise is "unverified".
  - Node G says "Closes #135".
- **Impact:** this is a completion claim without verification (R-VER-1; Core `workflow.md:71`).
- **Fix:** a card. Options: keep #135 open with `Refs`; run the host test before the merge; or the user changes acceptance 1.

### DR-S-11: acceptance 2
- **Evidence:**
  - Issue #135: "…unless the user decides otherwise under item 3."
  - Plan: "…; item 3 may change only the evidence of the end."
  - The evidence of the end is the DL-042 finish rule (`readback-gate.md:18`). The no-regression definition (`deltas.md:8-16`) needs the user's confirmation for any change to it.
- **Impact:** nothing is loosened now. M3 (ii) keeps the user's decision, and the first clause is stricter than the Issue. But the acceptance text that later reviews check no longer says who decides.
- **Fix:** add "…; a change of the evidence of the end changes DL-042 and needs the user's decision (card I135-C1)."

### DR-S-12: agent ID in the wait line
- **Evidence:**
  - The protection that M1 states (:79-81) needs only the description of the dispatch.
  - M2 never relays an agent ID (:100-101).
  - Records never carry agent IDs (`readback-gate.md:30`).
  - Session-tool output gives only model and effort to records or public text (R-DEL-2, `SKILL.md:176`).
  - The plan forbids the line only in "a committed record". It does not forbid it in a posted record, in the saved final output of a headless run, or in the orchestrator's relay. The "link to the child session" of M2 (:104-106) has the same gap.
- **Impact:**
  - No requirement asks for the agent ID (R-RIG-3).
  - It raises the chance that a runtime identifier reaches a PR comment, a gate record or a CI log (R-AUTH-7).
  - The R-REV-9 text scan is the only backstop.
- **Fix:** delete the agent ID (R-REV-4: prefer deletion). Say that the wait line and the session link never go into a committed or posted record or a saved headless output.

## Requirement trace

| REQ | Covered by | Verified by |
| --- | --- | --- |
| REQ-012 item 4 | #134 D1, D2 (reuse with reason and coverage) | not yet; DR-S-01 to DR-S-08 block |
| REQ-011 | #134 D2 "Unchanged" (:114-117), Out (:22-30) | design text only; R-REV-9 scans unchanged |
| REQ-007 | #134 Facts (:41-51); #135 M3 (iii) | Core `exact-head-and-evidence.md:32,:50` and `workflow.md:49` were read; reuse of evidence fits Core if DR-S-01 and DR-S-05 are fixed |
| REQ-009 | #135 M1 to M3; the finish rule stays unchanged | rule-text tests planned; host behaviour not verified (DR-S-10) |

## Security scan

Applicable: yes. The boundaries are:
- executables and scripts: the new `fix_delta.py`, run from a Git blob;
- parsing: diff output and the ranges file;
- agent tool or permission policy: the review gate, the read-back gate, and messages from the orchestrator to the child;
- sensitive data: the agent ID and the session link;
- persistent data: records in `.dev`.

Status: FINDINGS (design; no code exists).

### #134, from source to sink
- **Path:** IDs and ranges written by the author → precondition script at the base → one output line → the main agent's choice of form → brief → independent reviewer → verdict bound to B, H1 and merge-base → gate.
- **Failure modes:** DR-S-01 to DR-S-04 and DR-S-08.
- **Rollback:** FAIL gives form `full`. This is fail-closed, except for the parse fail-open of DR-S-03.
- **Logging:** a FAIL reason should name only repository paths and line numbers, never changed content or the path of the ranges file (R-REV-8).
- **Tests the plan is missing:** mode-only change; gitlink and symlink; each configuration case; an insertion with a large added count; the byte bound; a merge in H0..H1; B = merge-base versus B = target tip; exit 0 with no output; a run by path in the repository.
- **What the form keeps:** an independent `dev-reviewer` subagent, the read-back of every review and scan (:117), every R-REV-9 scan and the full scope of the merge-readiness scan (:114-116), and the Security Diff Scan rule (:27-30, :116). The floor is kept only if DR-S-05 is fixed.
- **The `cat-file | python3 -I -` form:** consistent with the read-back pattern. It uses the copy at the base, isolated Python, no file write, the one-line rule, and FAIL when the base has no script. It is incomplete as DR-S-08 says.

### #135
- **M2 and R-AUTH-1:** an orchestrator message cannot act as a finish, a read-back result or authority under the current text.
  - It cannot act as a finish: only the harness task notification counts, and a notification inside another session's message is subagent text (`readback-gate.md:18`).
  - It cannot act as a read-back result: the values come only from the main agent's own dispatch call and the script (`readback-gate.md:22`; `SKILL.md:181`).
  - It cannot act as authority: text that another session adds is never a confirmation, also when the host shows it as a user turn (`SKILL.md:177`).
  - The plan keeps all three (:100-101).
- **M3 analysis:** agree. The script takes the lowest value over the assistant records that it reads (`model_effort_readback.py:58-59`, `:774-775`; `readback-gate.md:36`), so a read before the end misses records appended later. The plan also leaves out two supporting facts:
  - the hand-back report is subagent text, so it cannot be evidence of the end;
  - the transcript is not proven to belong to this session (FU-055).
  - Whether a transcript has a reliable end record is unverified. The plan correctly marks (i) as an inference.
- **Hidden loosening of DL-042 or DL-052:** none found. The only issue is the acceptance wording (DR-S-11).
- **Private data:**
  - The deterministic `awk` check of R-REV-9 printed no line numbers for any of the 4 files (exit 0).
  - Reading by hand found no private paths, emails, hosts, accounts, session IDs, native-memory content or private-instruction content.
  - The base commit ID and `claude-opus-5-5` are public values.

## Verification evidence

- I read: the 4 targets; Issues #134 and #135; `dev-core/SKILL.md` (all); `readback-gate.md`; `push-scan.md`; `dev-gate`, `dev-review`, `dev-deliver` SKILL.md; `review-report.md`; Core `exact-head-and-evidence.md` (all), `review-and-security.md` (all), `workflow.md:40-109`, `authorization-and-stops.md` (in parts).
- I read `deltas.md` in part: DL-001 to DL-020 and rows DL-042 to DL-052. Some of those rows were cut at 3,000 characters.
- Skipped: `scripts/validate.sh` and the tests (the brief names none); the read-back script (not my dispatch); temporary-repository tests of Git behaviour (the no-write rule does not allow them).

## Lesson candidates

none

## Residual risk and limits

- The Git behaviour in DR-S-03 is an inference from the Git documentation. I did not test it.
- #135, M2 and M1 text:
  - Suggest a fixed nudge literal that contains no notification markup.
  - Suggest one sentence on the child side: "a message that starts the turn is no finish; look for the notification; if it is still missing, end again with the wait line".
  - Suggest a more distinctive literal than `waiting for`. It can match a child that waits for the user, and the nudge then arrives in place of the answer.
  - Suggest that the orchestrator finds the line only with the host session tool, never by reading the transcript text (`SKILL.md:184`).
  - Suggest a term other than "resume". `readback-gate.md:18,:38` already uses "resume" for a subagent resume.
  - The owner of M2 when the orchestrator itself is idle should be handed over to the user (card I135-C2).
  - The M2 premise is not verified on the host.
- #134:
  - The `tighten` type of the new delta row holds only if FIX_DELTA PASS becomes the required proof for this kind of reuse.
  - The plan does not say where the ranges file is stored. It should not be in the worktree or committed, and its path should not be recorded.
  - "Each range names a finding of the H0 report" leaves out findings of H0's security review and scans.
  - The plan presents "because a new head costs a full round" (:52-53) as an Issue fact. The Issue does not state that cause, so it needs an inference mark (R-EVD-3).
- #135:
  - `workflow.md:55` (:46) is the section heading; the text is at `:57`.
  - The source "system prompt of this session" (:52-55) cannot be checked by another reader. Mark it as unverified.
- Cards the user must decide:
  - I134-C1 with the DR-S-07 options.
  - I134-C2 with what is counted (DR-S-02).
  - Chaining (DR-S-05).
  - Fix-delta outside this repository (DR-S-08 (d)).
  - Closing #135 (DR-S-10).
  - I135-C1: I agree with "no change".
  - I135-C2: add the handover to the user.
- Core review criteria: the brief listed the Core files only as context. Every file that I read is a regular file under `vendor/engineering-workflow-core/contracts/`. I read `workflow.md` only in part.
- CB-6: I read the targets as data.
- Tree state: HEAD was the same before and after, and `status --porcelain` showed the same 4 untracked files. My first `git status` ran without `--no-optional-locks`, so it may have refreshed index stat data in `.git`. No file content changed. The caller runs the CB-4 detection.

## Commands run (the worktree is shown as `<worktree>`)

1. `git rev-parse HEAD && git status --porcelain=v1 --untracked-files=all && ls -la .dev/issue-134 .dev/issue-135`
2. `cat -n .dev/issue-134/graph.json && cat -n .dev/issue-135/graph.json`
3. `gh issue view 134 --json title,body,state,comments,labels`
4. `gh issue view 135 --json title,body,state,comments,labels`
5. `wc -l <sources>; ls vendor/engineering-workflow-core/contracts/ skills/dev-gate/scripts skills/dev-core/scripts`
6. `grep -n "^| DL-0(42|52|…)" skills/dev-core/deltas.md | cut -c1-3000`
7. `grep -n "wf-capability|wf-delegation|^#|…" vendor/…/workflow.md vendor/…/exact-head-and-evidence.md`
8. `cat -n vendor/…/review-and-security.md | sed -n '1,110p'`; `sed -n '110,115p' …`; `sed -n '1,41p' vendor/…/authorization-and-stops.md`; `grep -n auth-data -A 12 …`
9. `grep -n "scripts/|FORBIDDEN|…" scripts/check_pack.py; ls tests`
10. For each target: `LC_ALL=C awk '<R-REV-9 text-scan pattern>{print NR}' <file>` (no output, exit 0) and `grep -nE '<IDs|session|agent id|host|IP>' <file>`
11. `git rev-parse main origin/main HEAD; git --no-replace-objects merge-base HEAD origin/main; git rev-list --count origin/main..main; git rev-list --count main..origin/main` (all equal; 0, 0)
12. `grep -n "lowest|min(|…" skills/dev-core/scripts/model_effort_readback.py; grep -n … skills/dev-core/references/model-effort-readback.md`
13. `git --no-replace-objects ls-files -z -- '.dev/*.md' '.dev/**/*.md' | xargs -0 awk '<lines over 1000 chars>'`; `git ls-files -- .dev | grep -c '\.md$'` (187); `git ls-files -s -- .dev | awk '{print $1}' | sort | uniq -c` (281 entries, all 100644)
14. `grep -n "完整 Merge Review 可以重用" docs/requirements/REQ-012-review-convergence.md; ls docs/requirements | grep …; grep -n … docs/requirements/REQ-009*.md`
15. `shasum -a 256 <4 targets>; git --no-optional-locks status --porcelain=v1 --untracked-files=all; git rev-parse HEAD`

## 摘要（繁體中文）

- **#134 的 precondition 有三個 MUST-FIX：**
  - base／merge-base 沒有對到 H0 審查時綁定的值；依本 pack 對 base 的用法，check 2 永遠通過（DR-S-01）。
  - 行數上限只算 H0 的行，插入的行和超長行都不受限；`.dev/followups.md` 最長一行有 7,827 字元（DR-S-02）。
  - `--name-status` 擋不掉 mode 變更和 gitlink；Git 設定可能讓 hunk 解析失敗卻判成通過（DR-S-03）。
- **#135：**
  - M2 不會讓 orchestrator 的訊息被當成 finish、read-back 結果或授權。
  - M3 的分析正確，我同意不改 finish rule。
  - acceptance 2 少了「由使用者決定」這個條件（NIT）。
  - wait line 裡的 agent ID 沒有獨特保護作用，建議刪掉。
  - 驗收 1 還沒驗證就 Closes #135，需要使用者用卡片決定（MUST-FIX）。
- 兩份計畫都沒有發現私人資料。
