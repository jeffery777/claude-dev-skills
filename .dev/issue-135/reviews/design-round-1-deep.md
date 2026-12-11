> Note (main agent, 2026-12-11; finding NC-S-01): this file was saved by extracting the hand-back message text from this session's transcript, which R-DEL-2 (`skills/dev-core/SKILL.md:184`) does not allow; the text equals the hand-back report in the main agent's context. See `.dev/issue-135/plan.md`, section "Deviations from R-DEL-2 transcript rule".

# Design review round 1: Issues #134 and #135 (shared round)

Written per ASD-STE100 principles; full conformance not verified.

- Target: working tree at HEAD = base `7e94bdbc251830db3481fe539c655a8f73a53ced`. The four target files are untracked:
  - `.dev/issue-134/plan.md` (SHA-256 `67147ce9379e8d6774c9739942d05966ea8903632d80d0d468e3aac03510ff0f`)
  - `.dev/issue-134/graph.json` (`bffd5e30f85fb0ad6839da90166f2d6773cf8ade3b97d66189a6be3a45c46226`)
  - `.dev/issue-135/plan.md` (`ffc58a77c3adabdefee7d00d84c53a3cdc64697d75aa8b0b23dd2ad68f24498c`)
  - `.dev/issue-135/graph.json` (`904483fbf5972bac10b73069e399153f38af0043d403d5f103121f41391d4758`)
- Diff identity: a SHA-256 for each file. I did not run `git add -N`, because it writes the index. `git ls-files --others --exclude-standard` lists exactly these four files.
- Mode: deep (design).
- Reviewer: `dev-reviewer`, role `review-deep`. Requested model and effort: opus/xhigh, as the brief states. recorded: (the main agent fills this in, R-DEL-2). effective: unknown.
- Read-back: (the main agent fills this in).
- Scope: the two plans and the two graphs. I checked them against Issues #134 and #135 (bodies read 2026-12-11, 0 comments), the dev-core rules, `deltas.md`, `readback-gate.md`, `dev-gate`, `dev-review`, `dev-deliver`, `dev-plan` step 6, Core `workflow.md` and `exact-head-and-evidence.md`. Requirements: REQ-007, REQ-009, REQ-011, REQ-012 (REQ-029 checked as well). DoD: graph node DR.
- Completeness checks: none. The brief gave none.
- Worktree root, masked: `<home>/projects/claude-dev-skills/.claude/worktrees/<worktree>`. All other paths in this report are relative to the worktree root.

## Findings

| ID | Relation | Severity | Location | Finding (short) | Class (proposed) | Disposition |
| --- | --- | --- | --- | --- | --- | --- |
| DR-D-01 | in-scope | MUST-FIX | .dev/issue-134/plan.md:59-67, :89-93, :110-112 | D1 and D2 do not tie the reused evidence to the review it comes from: no check of the old base, the `H0` review need not be complete, `H0` and `B` have no named source | necessary fix | open |
| DR-D-02 | in-scope | MUST-FIX | .dev/issue-134/plan.md:63-80, :145-151 | D1's git commands are not hardened; a change outside the ranges can get PASS | necessary fix | open |
| DR-D-03 | in-scope | SHOULD-FIX | .dev/issue-134/plan.md:75-80 | The range limits count only the `H0` side; pure insertions are not defined | necessary fix | open |
| DR-D-04 | in-scope | SHOULD-FIX | .dev/issue-134/plan.md (no such section); .dev/issue-135/plan.md:155-157 | #134 has no completeness checks (REQ-029); #135 labels a rule-2 item as rule 1 and has no IDs in its search list | necessary fix | open |
| DR-D-05 | in-scope | NIT | .dev/issue-134/plan.md:27-30 | The corrected Out-of-scope line says R-REV-9 scans have scope rules they do not have | necessary fix | open |
| DR-D-06 | gap | REQ-GAP | .dev/issue-134/plan.md:95, :110-112, :128-129, :138-143 | Form `full` is "as today", and today the general partial-reuse path is still open. D1 can be bypassed, nothing becomes stricter, and the type `tighten` and the protection D1 alone gives are not shown | needs human decision | open (card) |
| DR-D-07 | gap | REQ-GAP | .dev/issue-134/plan.md:96-110 | Chaining (`fix-delta` on top of `fix-delta`) is undecided; the total change since the last `full` review has no limit | needs human decision | open (card) |
| DR-D-08 | in-scope | MUST-FIX | .dev/issue-135/plan.md:96-101, :107, :161-164, :177-180 | The design does not meet Issue acceptance 1: no time limit when the orchestrator is idle, no record for "which", the in-turn wait option is not examined | needs human decision | open (card) |
| DR-D-09 | in-scope | SHOULD-FIX | .dev/issue-135/plan.md:83-107 | M2 is not yet a valid management measure (R-REV-4, Core workflow.md:93) | necessary fix | open |
| DR-D-10 | gap | REQ-GAP | .dev/issue-135/plan.md:19-20, :147 | M2 (an orchestrator duty for the liveness of a started session) has no requirement source; the cards are not written | needs human decision | open (card) |
| DR-D-11 | in-scope | NIT | .dev/issue-135/plan.md:169-175; .dev/issue-135/graph.json | The plan names a "node V" that the graph does not have | necessary fix | open |

### DR-D-01 (MUST-FIX): the reused evidence is not tied to the review it reuses

Evidence:
- (a) D1 has one input `B` and checks `merge-base(B,H0) == merge-base(B,H1)`. With check 3 (`H0` is an ancestor of `H1`), the two values differ only when `H0..H1` brings in commits of `B`, for example a merge of the target branch. The check cannot see that `B` is a different base from the one the review of `H0` bound. So the plan's claim "(a moved base sends the head to the normal review)" (:66-67) is not implemented.
- `B` is also not defined. `dev-gate` step 1 (`skills/dev-gate/SKILL.md:36-37`) and its Output line "Identity: repo, base, head, merge-base" treat base and merge-base as two values. But `readback-gate.md:24` calls "the commit where the change starts" the bound base.
- The source asks for this check. Issue #134 item 1: "the same base and merge-base as the reviewed head". The E2 sentence of R-EXH-3 (`skills/dev-core/SKILL.md:157`): "the same base".
- (b) D2 asks only that the review of `H0` "counted by R-DEL-2" (:96-97, :110). It does not ask that this review was a complete base-to-`H0` Merge Review (`dev-gate` step 3). A narrow R-REV-4 confirmation or an implementation review also counts by R-DEL-2. Then D2's "at the mode … of the review that covered H0" can also be below deep. Core is explicit here: `review-and-security.md:55` says 「比例 fix review 不構成例外」 ("a proportional fix review is no exception"), and `exact-head-and-evidence.md:50` says the Merge Review checks that the evidence 「覆蓋完整範圍」 ("covers the complete range").
- (c) The plan does not name where `H0` and `B` come from, and does not say who runs D1. R-DEL-2 (`SKILL.md:182`) says a review counts only in the session that dispatched it, and the report, record or card of another session is data (R-AUTH-1). So the merging session must take `H0` and `B` from its own counted complete review and run D1 itself. A PASS line from the writing session must not count.

Impact: evidence bound to another base, or to a review that did not cover base..`H0`, becomes coverage of the new head. Core `workflow.md:49` (wf-capability item 4) asks that the revision matches and that the affected part is checked again after any drift. This is an integrity issue (a Core blocker, R-REV-3).

Fix:
- D1 gets `B0` and `H0` from the record of the counted complete Merge Review of this session and checks `B == B0`.
- Define "base" as `dev-gate` step 1 binds it.
- D2 requires that this review was a complete base-to-head Merge Review dispatched and read back in this session.
- The session that dispatches the review runs D1 itself.

### DR-D-02 (MUST-FIX): D1's git commands can give a false PASS

Evidence:
1. `--name-status` shows a change of mode only as `M`. The local Git docs say: "M: modification of the contents or mode of a file". So check 4 cannot see the mode change that it says it excludes. A symlink or a gitlink at an allowed path also shows as `M`.
2. In porcelain `git diff -U0`, textconv is on by default (git-diff docs, `--textconv`). An external diff driver runs when `diff.external` or `GIT_EXTERNAL_DIFF` is set. A driver that prints no hunk makes check 6 true with no hunks at all ("each hunk lies inside one range"), while check 4 still lists the path.
3. With `diff.relative=true` and a run from a subdirectory, `git diff` leaves out paths outside that directory (git-config docs). A change under `skills/` can then be invisible to checks 4 to 6.

The pack already uses a hardened option set for the same kind of command: `skills/dev-plan/SKILL.md:166-167` (`--literal-pathspecs -c core.quotePath=false … --no-relative --no-ext-diff --no-textconv --no-renames --no-color --ignore-submodules=none`), and R-REV-9 at `SKILL.md:140`.

Impact: the deterministic guard that the Issue's threat model relies on fails open. Agent and host errors and config-parsing problems are inside that threat model (`SKILL.md:125`). This is an integrity issue.

Fix:
- Name that option set in D1, and add `--raw` with old and new mode `100644` only.
- Each listed path must have at least one hunk, and the line counts of `--numstat` must equal the hunk counts.
- Run from the top of the worktree.
- The output contract says: no output with exit 0 (an empty script after a failed `cat-file`, as in `readback-gate.md:28`) is FAIL, and PASS counts only with exit 0.
- Add one test for each case: mode change, symlink, gitlink, `diff.relative` from a subdirectory, external diff driver, textconv, empty stdin.

### DR-D-03 (SHOULD-FIX): the range limits can be read as old-side only

Evidence: limits are given "in `H0` line numbers" (:76-78). A hunk `@@ -10,5 +10,500 @@` lies inside a 5-line `H0` range, and "all changed lines together are at most 20" can be read as 5 lines. A pure insertion (`-N,0`) has no `H0` line, so "inside a range" has no meaning for it.

Impact: under one valid reading, a 500-line insertion passes. That fails the open question of Issue #134 item 1 ("so that a broad location cannot pass").

Fix:
- Count removed plus added lines, for each hunk and in total.
- Define an insertion at `-N,0` as inside `[s,e]` when `s-1 <= N <= e`.
- Add tests: a large insertion, an insertion at line 0, and a change at the end of a file that has no final newline.

### DR-D-04 (SHOULD-FIX): completeness checks are missing (#134) or mislabelled (#135)

Evidence:
- The #134 plan changes R-EXH-3, `dev-gate` step 2 and `dev-review` step 6, and adds a deltas row. It still has no search list, no co-change rules and no list of the records for co-change rule 2. `dev-plan` step 6 (`skills/dev-plan/SKILL.md:135-141`) asks for these at `strict` when a slice changes a rule. A check that did not run stops the dependent commit ("Results and severity").
- #135 (:156-157) calls "a user quote goes into the CHANGELOG" co-change rule 1. That is rule 2 (`dev-plan/SKILL.md:176`). Its search list also has no IDs, although `:140-141` asks for "the IDs of the changed rules, deltas, decisions and findings first", for example `DL-042`.

Fix: add the section to the #134 plan, and correct the #135 section.

### DR-D-05 (NIT): false scope sentence about R-REV-9 scans

Evidence: the new Out-of-scope text says that "those scans" (R-REV-9 scans and a required Security Diff Scan) "already have" scope rules: "(R-REV-7: 'examine the affected boundary first'; R-REV-4: re-review proportional …)". R-REV-9 has no such rule. It scans "exactly what will be published", has "no exception for small or docs-only changes", and "any change … after the scan … needs a new scan" (`SKILL.md:139`, `:148`; DL-010). The R-REV-7 quote is the sentence about whether a scan applies (`:133`), not a reuse rule. The reuse rule for a Security Diff Scan is `:135`. R-REV-4 is about reviews, not scans.

Impact: this is false documentation that will go into the Issue body. It reads as if R-REV-9 scans may be limited to the affected boundary. If it is copied into rule text, that is an unstated loosening of DL-010.

Fix (ISS-RF3-02): "This Issue adds no reuse inside an R-REV-9 scan (R-REV-9 allows none) or a required Security Diff Scan; the reuse that R-REV-7 already allows after a change (`SKILL.md:135`) stays as it is."

### DR-D-06 (REQ-GAP): D1 can be bypassed through the general reuse path

Evidence:
- Form `full` is "the review as today" (:95, :110-112). Today R-EXH-3 still allows "other partial reuse" under R-CAP-3, with no deterministic check (`SKILL.md:157`; `dev-gate/SKILL.md:56-57`).
- So an agent that wrongly claims "this is only a narrow fix" can leave out D1 and reuse evidence by the general path. The Issue says "the deterministic precondition and the complete-review verdict are the guards", and with the general path open that sentence does not hold.
- No existing rule becomes stricter. The new deltas row of type `tighten` (:128-129) therefore has no stricter rule behind it. For the similar E2 form, D-021 recorded it as "a deterministic form of the evidence reuse that Core exact-transition allows (DL-013, neutral)", as a note to DL-013 (`docs/design-proposal.md:2454-2457`).
- The plan does not state the protection that D1 alone gives (R-RIG-3; Core `workflow.md:91`). The savings section (:138-143) honestly says that the round keeps all its dispatches. Core `workflow.md:89` says a new guard does not aim at a cost saving that has not been measured.

Card options:
- (a) For a head whose change since a counted complete review is not an identity- or message-only change, evidence reuse is allowed only through form `fix-delta` with PASS. This is a real tightening of R-EXH-3 "other partial reuse", and it also affects heads outside the allowlist.
- (b) Keep the general path. D1 is an optional aid, the deltas entry is a note to DL-013 (as for E2), and the threat-model sentence of the Issue is corrected.
- (c) Do not add D1 or D2 (deletion first, R-REV-4). `dev-gate` only says how the general path records the reason and the coverage for a head that only fixes findings.

The card should tell the user that the saving is a part of one dispatch only. Cards I134-C1 and I134-C2 are named in the plan but are not in the target, so I could not review their options.

### DR-D-07 (REQ-GAP): chaining has no limit

Evidence: the review of `H0` can itself be a `fix-delta` review. Then `H0 → H1 → H2 …` each pass the 5/20 limits, while the total change since the last `full` review grows without a limit. Each step also reuses evidence that was itself partly reused. The Issue's open question asks for a limit so that a broad change cannot pass.

Card options:
- (a) The review of `H0` must be form `full`, or E2 on top of a `full` review.
- (b) Chaining is allowed with a total limit since the last `full` review.
- (c) Chaining is allowed without a limit; the user accepts this as residual risk.

### DR-D-08 (MUST-FIX): #135 acceptance 1 is not met

Evidence:
- M1 does not resume the child; it only makes the wait visible.
- M2 checks again "at its next turn, or at a stated interval when the host gives it a timer". The time comes from card I135-C2, which is not in the target.
- Inference from the Issue facts and the plan at :52-55: after the orchestrator has seen the wait line once, no further event comes. The late notification starts no child turn, so the child ends no turn, so the orchestrator gets no turn-end event.
- The plan's own residual risk (:179-180) says that when the orchestrator is idle, "only the user resumes it". That is the observed stall of about 3 hours. Issue #135 also says that the orchestrator found every stall only by checking the child.
- Acceptance 1 also asks that "the record says which" (resumed by itself or by the orchestrator). The plan names no record and no writer for it; M2's upkeep commits nothing (:102-103).
- Two options were not examined:
  - an in-turn wait: the child does not end its turn and waits with a native host tool that blocks until the task ends;
  - a self-wake timer in the child or the orchestrator: a background command whose end starts a turn.

  R-CAP-1 (`SKILL.md:168`) says to search for a tool (ToolSearch) before calling it unavailable. Both options are unverified on the host.

Impact: the DoD and the acceptance are not met. That is a Core blocker by R-REV-3.

Fix (needs a human decision): first find out which host tools exist (Discover). Then a card:
- (a) in-turn wait, if such a tool exists;
- (b) an orchestrator timer with a stated time limit;
- (c) the user narrows acceptance 1 (a requirement change).

In every option, name the record that says "which" and who writes it.

### DR-D-09 (SHOULD-FIX): M2 is not yet a valid management measure

R-REV-4 (`SKILL.md:125`) and Core `workflow.md:93` ask for an owner, a premise that can be verified, a feasible upkeep, and a stop or handover when the measure fails.

Evidence:
1. Failure handling (:104-106) covers only failures after the orchestrator has acted. There is no stop or handover when the orchestrator never sees the wait (it is idle or busy, or the event does not arrive). That is the observed case, so the failure is reproducible from the Issue facts.
2. The premise "the host's session tool shows the child as idle and its last message" (:94-95) has no source and no mark (R-EVD-3). The plan marks only the turn-end event as a fact, and its source is documentation in a system prompt (:52-55), not an observation.
3. Upkeep (:102-103) is a list in a reply. It is not upkeep of the premise, for example a re-test when the host changes, as REQ-009 does for the tested-host record.
4. R-DEL-2 (`SKILL.md:176`) lets the orchestrator read a started session with the session tool for model and effort only, and says "no other field of that output goes into any record or public text". M2 reads other fields (state, last message), and the plan does not reconcile this.
5. M2 is placed in `dev-deliver`, section Output (:86-87). The stalls happened in merge flows, which follow `dev-gate` step 3 and `SKILL.md:182`, so the orchestrator may not read `dev-deliver` there.

Fix:
- Fill in all four parts.
- Give the premise a source or mark it unverified.
- Say what the orchestrator may copy from the session tool output.
- Put M2 where the merging session reads it.

### DR-D-10 (REQ-GAP): M2 has no requirement source

Evidence: the plan maps M2 to REQ-009 and plans a new source entry and item there (:147). But the Need of REQ-009 is "Agents carry default model and effort; the main agent overrides them per task…". Issue #135 has no quote of the user; its facts are the orchestrator's observations. M2 adds a new orchestrator duty for the liveness of a started session. R-RIG-3 and Core `workflow.md:91` say a new mechanism without a requirement source stays out of this round. Cards I135-C1 to C3 are not in the target.

Card options:
- (a) Add a requirement with the user's words (a new item in REQ-009, or in REQ-017, which already covers started sessions).
- (b) Keep M2 out of the published pack and ship only M1.
- (c) Defer.

### DR-D-11 (NIT): "node V" does not exist

Evidence: the plan (:169) names "node V". `graph.json` has only DR, U and G, and the same paragraph calls the host test "a follow-up candidate".

Impact: false documentation (R-EVD-3).

Fix: remove "(node V)" or add the node. If it is a follow-up, name its row.

## Requirement trace

| REQ | Covered by | Verified by |
| --- | --- | --- |
| REQ-012 item 4 (Merge Review reuse with reason and coverage) | #134 D2, form `fix-delta` | Reading. Fits Core `exact-head-and-evidence.md:50` and `review-and-security.md:49` only after DR-D-01 and DR-D-02 are fixed |
| REQ-011 (R-REV-9 scans) | #134 D2 "Unchanged", D3 | Reading. Holds, apart from the Issue-text wording (DR-D-05) |
| REQ-007 (Core authority) | #134 "Out"; #135 M3 | Reading of Core. No open Core relaxation in M3: the finish rule is unchanged. #134 relaxes Core only through DR-D-01 and DR-D-02 |
| REQ-009 | #135 M1 (and M2, as the plan proposes) | M1 traces to the read-back finish rule (DL-042). M2: gap (DR-D-10) |
| REQ-029 (completeness checks) | missing in #134; partial in #135 | DR-D-04 |
| Issue #135 acceptance 1 | M1 + M2 | Not met (DR-D-08) |
| Issue #135 acceptance 2 | M3 recommendation; the new wording (:165-166) | Met. Line 18 stays; the new wording separates "after the run has ended" from "the evidence of the end" |
| Issue #134 ISS-RF3-01 / -03 | :22-26 / :163-166 | Handled |
| ISS-RF3-02 | :27-30 | Handled in intent; the wording is wrong (DR-D-05) |
| ISS-ST-01 / -02 / -04 | #135 :69-73, :111-125, :138 | Handled |
| ISS-ST-03 | #135 :83-107 | Partly handled (DR-D-09) |

## Security scan

- Applicable to the targets themselves: no. They are design records under `.dev/` with no trust-boundary change; scope examined: the four files.
- Applicable to the implementations: yes.
  - #134 adds an executable script that decides how much review evidence is reused (R-REV-7: executables, a gate). It needs a Security Diff Scan and the separate security design review that the DR node's DoD names. DR-D-02 should be in its brief.
  - #135 crosses the message boundary between sessions (R-AUTH-1), so a security review is recommended.
- Status for this round: NOT_RUN. This is not part of a deep design review.

## Verification evidence

- `graph.py validate` on both graphs: `ok: true`, no errors and no warnings, exit 0 (run with `PYTHONDONTWRITEBYTECODE=1 python3 -I`).
- `git status --porcelain` before and after my commands: the same four untracked paths. The tree is unchanged.
- The Git behaviour that DR-D-02 relies on (`M` for a mode change, textconv on by default for `git diff`, `diff.relative`, `GIT_DIFF_OPTS`, `GIT_EXTERNAL_DIFF`) comes from the local Git docs (`git help -m`, Git 2.54). I did not run it in a temporary repository.
- Skipped: GitNexus (it is advisory, and the targets are untracked records), the test suite (no code changed), and any host test of sessions or notifications.

## Lesson candidates

1. **A REQ-GAP was raised, and a spec lost a condition of its source.**
   - Level: L2 (this pack).
   - Trigger: REQ-GAP raised (DR-D-06, DR-D-07, DR-D-10). A spec lost a condition of its source words: Issue #134 item 1 asks for "the same base … as the reviewed head", and D1 does not check it (DR-D-01).
   - Source: this review; `.dev/issue-134/plan.md:59-80`.
   - Observation (fact): the new `git diff`-based check names neither the hardened option set that `dev-plan` step 6 already uses nor the base of the evidence it reuses.
   - Lesson (inference): a new deterministic Git check in this pack should start from the option set the pack already uses, and should bind every identity that the reused evidence was bound to.
   - Independent events: 1, recorded as an observation.
   - Already covered by: R-REV-9 (scans only) and `dev-plan` step 6 (completeness checks only).
   - Judgment: worth improving.
   - Smallest fix: sentences in the #134 plan only; no new rule.
   - Abstraction checklist: project names not present; customer names not present; internal system names not present; hosts not present; accounts not present; real names not present; email addresses not present; versions not present; vulnerability details turned into a category.
2. **A management measure without a stop for its main failure.**
   - Level: unclear (L2 or the user's own instructions).
   - Trigger: REQ-GAP raised (DR-D-10).
   - Observation (fact): the fix for the stall needs an orchestrator duty for a started session's liveness, and no requirement of the pack names such a duty. The measure has no stop or handover for its main failure mode.
   - Lesson (inference): a measure whose owner can itself be idle needs a time-bound trigger or a named human fallback before it counts as a measure.
   - Independent events: 2 child sessions (from the Issue facts).
   - Already covered by: R-REV-4 and Core `workflow.md:93`.
   - Judgment: needs human decision.
   - Smallest fix: the card of DR-D-10.
   - Abstraction checklist: all items not present.

## Residual risk and limits

**#134**
- D2 does not say what the reviewer does when its step 2 or step 3 fails: a range with no matching finding, or a part outside the ranges that depends on a changed line. Core `review-and-security.md:49` and `:85` say to widen the scope when document claims or assumptions change or the impact is unclear. A finding would still block the gate, so this fails closed in practice. Recommended sentence: the reviewer also reviews the affected parts and keeps them outside the reused coverage.
- The run form covers only a copy inside the repository. In another project, the base never holds `skills/dev-gate/scripts/fix_delta.py`, so D1 always gives FAIL there (fail-closed). The plan says "like the read-back script", which also has a form that runs from the skill path (`readback-gate.md:16`, `:24`). State the scope in the published text, or add that form (decide together with DR-D-06).
- Not stated: the full IDs as lowercase literals (never a variable); where the ranges file lives (outside the tree of `H1`; it is data); binding the diff identity of base...`H1` in D2 (gate step 1 covers it); the Merge Review completeness checks of `dev-review` step 2 in form `fix-delta` (with the `.dev/**/*.md` allowlist, co-change rule 1 has no input); writing the decision record in both languages (REQ-005).
- Facts :52-53: the "because" is an inference from how the Issue puts the two facts side by side.

**#135**
- M1 step 1 ("checks its context once more") names no way for a new notification to get into the context before the turn ends (the plan's :56-59 marks this unverified). Its own effect is not stated (R-RIG-3, Core :91). Recommended: delete the step, or name the tool call after Discover.
- The wait line also carries an agent ID, and the plan gives no reason why the description alone is not enough. Recommended: drop the ID (R-AUTH-7 exposure; deletion first).
- In a headless run, ending the turn ends the run. M1 should say that the read-back is then `unknown` and the run ends with its facts (`readback-gate.md:34`, `:38`).
- M3: the conclusion is marked inference and the recommendation is safe. But the analysis does not check whether the transcript holds a record that marks the end (for example the hand-back call). Reading such a record would need fields that the script does not read today (`model-effort-readback.md:177`; `SKILL.md:184`). Card I135-C1 should say both.
- Host statements:
  - The side-sessions event is stated as a fact (:52-54), but its source is documentation in the child session's own system prompt. Applying it to the orchestrator's host is an inference.
  - The `ReadNotifications` description has no locator.
  - `workflow.md:55` is the section heading; the sentence cited is at :57.
- The pointer in `dev-deliver` step 3 does not reach the `dev-gate`, `dev-review` step 4 or `dev-implement` scan paths. The paragraph in `readback-gate.md` is read before each read-back, so it is on those paths.

**Both**
- Node U owns `skills/**`, `docs/**` and `tests/**` in both graphs. The two PRs run one after the other, so there is no concurrent overlap, but the ownership is broad.

**Limits of this review**
- Cards I134-C1, I134-C2, I135-C1, I135-C2 and I135-C3 are not in the target, so I did not review them.
- No host behaviour was tested.
- The brief lists no separate Core review criteria files. I read Core `workflow.md:40-100` and `exact-head-and-evidence.md` in full, `review-and-security.md` only through grep hits, and did not read `authorization-and-stops.md`.
- Zero findings in an area does not prove there is no defect there.

## Commands run (read-only, from the worktree root)

`git rev-parse HEAD`; `git status --porcelain`; `ls -la .dev/issue-134 .dev/issue-135`; `gh issue view 134`; `gh issue view 135`; `sed`, `grep`, `cut` and `cat -n` reads of `skills/dev-core/SKILL.md`, `skills/dev-core/deltas.md`, `skills/dev-core/references/readback-gate.md`, `skills/dev-core/references/model-effort-readback.md`, `skills/dev-gate/SKILL.md`, `skills/dev-review/SKILL.md`, `skills/dev-review/references/review-report.md`, `skills/dev-deliver/SKILL.md`, `skills/dev-plan/SKILL.md`, `skills/dev-plan/references/graph-schema.md`, `docs/requirements/REQ-009-*.md`, `REQ-012-*.md`, `REQ-017-*.md`, `REQ-005-*.md`, `docs/design-proposal.md` (:2450-2470), `.dev/followups.md` (grep), vendored Core `workflow.md` (:40-100), `exact-head-and-evidence.md`, `review-and-security.md` (grep); `grep` of `graph.py` for writes; `PYTHONDONTWRITEBYTECODE=1 python3 -I skills/dev-plan/scripts/graph.py validate` on both graphs; `git grep` for `.dev/` users in scripts and tests, and for reuse and notification text in `README.md` and `docs/design-proposal.md`; `shasum -a 256` of the four targets; `git ls-files --others --exclude-standard`; `git --version`; `git help -m git-config`, `git-diff` and `git` (doc reads).
