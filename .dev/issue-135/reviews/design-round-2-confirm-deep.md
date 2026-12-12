> Note (main agent, 2026-12-11): written by the main agent from the hand-back report in its own context (no transcript read). The findings table and the new findings are kept in full; the confirmation table, the verification evidence and the command list are shortened, marked [shortened].

# Review design-round-2-confirm (deep): narrow confirmation of revision 2, Issues #134 and #135

- Target: working tree at HEAD = base `7e94bdbc251830db3481fe539c655a8f73a53ced`; targets untracked. Reviewed revision by SHA-256: `.dev/issue-135/plan.md` `137370b44aa042b30fe09fac7bac913ced3249267811bae14bb7ec67afc297b8`; `.dev/issue-134/plan.md` `768383f0c55ebb71bf380679d865115fa058cec41a8f57455514f5cea3741b11`; `.dev/issue-135/graph.json` `af603eb8a0f3699d7a9cf03e47eb500205950a7ef2e486ea1f910d414a64a5bc`; `.dev/issue-134/graph.json` `bffd5e30…c46226` (unchanged since round 1).
- **The tree changed during this review**: both plans got new hashes, the round-1 report files changed, and `reviews/design-round-2-confirm-security.md` appeared (not read by this reviewer). Every finding binds the revision above; line numbers are lines of that revision.
- Mode: deep (narrow independent confirmation, R-REV-4). Reviewer: `dev-reviewer`, role `review-deep`. Requested opus/xhigh.
- Read-back (R-DEL-2, main agent): after the task notification, `PASS model=opus tier=3 effort=xhigh expected=opus/xhigh expected_tier=3 floor=review-scan`, exit 0. This confirmation counts.
- Scope: DR-D-01..11, DR-S-01..12, card faithfulness, and the rev-2 text that the brief names. Requirements: REQ-007, REQ-009, REQ-011, REQ-012, REQ-017, REQ-029.
- Writing: written per ASD-STE100 principles; full conformance not verified.

## Round-1 findings [shortened]

14 resolved, 6 settled by cards, 3 partly resolved:

- DR-D-04 partly: co-change rule 2 lists only the CHANGELOG (NC-D-11); the #135 search list leaves out REQ-009 (residual).
- DR-D-09 partly: the upkeep cannot be carried out (NC-D-03); the placement does not reach the orchestrator at its trigger (NC-D-04).
- DR-S-04 resolved in text, but a read-only reviewer cannot carry it out (NC-D-07).
- DR-D-03: two suggested tests not listed (insertion at line 0; file without final newline), residual.
- DR-D-06: D3 does not name the `dev-gate` sentence at `skills/dev-gate/SKILL.md:56-57` (residual).
- Residual items #134: the bilingual decision record (REQ-005) not stated. Residual items #135: plan text keeps "resume".

Card faithfulness: no option chosen that the user did not choose. Conditions only partly kept: I134-C1 (a) "of this PR" (NC-D-08); I135-C2 (a) re-arm only while "the dispatch is still running" (NC-D-01) and one check-in at a time (NC-D-02); I135-C4 (b) the example waits for a real background scan (NC-D-05).

## New findings (rev-2 text)

| ID | Relation | Severity | Location | Finding | Class (proposed) | Disposition |
| --- | --- | --- | --- | --- | --- | --- |
| NC-D-01 | in-scope | SHOULD-FIX | .dev/issue-135/plan.md:107-112, :118-121 | M1 re-arms the check-in with no end, and the child never hands the wait to the user | necessary fix | open |
| NC-D-02 | in-scope | SHOULD-FIX | #135 :108 vs :143-144 | M1 allows "at most one check-in per session", but M2 arms one more in the orchestrator session | necessary fix | open |
| NC-D-03 | in-scope | SHOULD-FIX | #135 :157-158; records :210-213 | The upkeep of M2 cannot be carried out as planned | necessary fix | open |
| NC-D-04 | in-scope | SHOULD-FIX | #135 :140-142, :168-170 | The placement of M2 does not reach the orchestrator at its trigger | necessary fix | open |
| NC-D-05 | in-scope | SHOULD-FIX | #135 :236-247, :218-223; `cards-1.md:98` | The host test that decides `Closes #135` does not check the state of acceptance 1, and the rule-text tests leave out the "finish seen after" record | necessary fix | open |
| NC-D-06 | in-scope | SHOULD-FIX | #135 :74-79 (also M4 :184-185) | A fact source is a transcript read that R-DEL-2 does not allow, and transcript values were copied into a committed record | needs human decision (record an exception, or remove the values) | open; the newer revision appears to address it, not reviewed |
| NC-D-07 | in-scope | SHOULD-FIX | #134 :92-95, :152-164 | The fix-delta brief does not give the inputs that D2 steps 1 and 3 need | necessary fix | open |
| NC-D-08 | in-scope | SHOULD-FIX | #134 :93, :108-109, :156-159 | Nothing ties `--objective <id>` to this PR | necessary fix | open |
| NC-D-09 | in-scope | NIT | #134 :139-141 | "outside the repository of the change (another project)" treats two different cases as one | worth improving | open |
| NC-D-10 | in-scope | NIT | .dev/issue-135/graph.json:7-10, :32-35 | The objective and node U list REQ-007 and REQ-009, but not REQ-017 | necessary fix | open |
| NC-D-11 | in-scope | NIT | #135 :230-232; #134 :242-244 | Co-change rule 2 names only the CHANGELOG | necessary fix | open |

Evidence and impact, per finding:

- NC-D-01: card I135-C2 (a) (`cards-1.md:50`) re-arms only when 「派工還在跑」; the plan re-arms "when the check-in fires and the run has still not sent its notification" and at :118-121 "follows steps 1 and 2 again", with no limit and no stop. A run that never ends, or a notification that never enters the context, makes the child arm a check-in every 15 minutes without end; the read-back can never run (`readback-gate.md:18`); with the orchestrator closed (:264) no one tells the user. "Not polling" (:107-108) is false in this case. R-AUTH-5 asks for a stop and a handover.
- NC-D-02: both rules go into `readback-gate.md` (:168-170), read by every main agent. An orchestrator that waits for its own background Merge Review (M1 check-in armed) and sees a child's wait line needs a second check-in, which M1 forbids; two children have the same problem.
- NC-D-03: "re-tested with the REQ-009 host re-test", but node U adds to REQ-009 only one sentence; the REQ-009 re-test reads only model and effort (`REQ-009…md:226`); other reads are a maintainer exception (`:430`). No record adds a test of the session-tool premise or of the check-in, so M2 is not yet a valid management measure (Core `workflow.md:93`).
- NC-D-04: `readback-gate.md` is read "Before a read-back" (`skills/dev-core/SKILL.md:181`); the started-session text (`:176`) and `dev-continue` get no pointer; only `dev-deliver` step 3. An orchestrator that has not read the file at the trigger does not apply M2.
- NC-D-05: T1 does not require a background dispatch whose notification is pending; card (b) gives 「用 C2 (a) 的鬧鐘實際等一次背景掃描」; T2 is only recorded; the test list (:218-223) has no test of `finish seen after:` (:127-130), the headless sentence (:121-123) or the "never in a record" sentence (:123-125); node U DoD is "each rule sentence has a test". `Closes #135` can follow from a test that only repeats the documented tool behaviour.
- NC-D-06: (fact: `grep` and a `python3 -I` read of the transcript) with a timestamp and a queue field copied into the plan; R-DEL-2 (`SKILL.md:184`) "read only the model and effort fields…, never the message text, and copy only these two values"; `REQ-009…md:430` treats such reads as a maintainer exception. Not a secret; below a Core blocker.
- NC-D-07: (1) step 1 has the reviewer run D1 with `--ranges <file>`; the brief gives the content only; `dev-reviewer` "Write[s] no file anywhere, including the session scratchpad" (`agents/dev-reviewer.md:31-34`). (2) Step 3 checks findings of later reviews and scans, but the brief gives only the report of `F`. Read literally, every fix-delta becomes `full`, or the reviewer writes a file against its rules; with chaining the mapping cannot be checked.
- NC-D-08: card I134-C1 (a) (`cards-1.md:24`) 「只限這個 PR 自己的 `.dev/<objective-id>/`」; D1 checks only the path prefix; reviewer step 1 checks commit IDs only. A wrong `<id>` gives PASS for edits to another objective's records.
- NC-D-09: #135 :281-283: in this repository the skill path of a child session lies in the plugin cache, outside the repository; fix-delta is then never available here (fail closed, no safety effect), so "(another project)" is false documentation.
- NC-D-10: plan :25-26, :210-212 and card I135-C3 (a) add an item to REQ-017; the graph does not list it.
- NC-D-11: the D-034 record, the REQ-017 and REQ-012 source entries, the DL rows and the log rows also list the card decisions; `dev-plan/SKILL.md:176-178` "The plan names those records"; precedent `.dev/issue-128/plan.md:478-480`.

Unverified suspicions:

- S-1 (#135 M1): M1 assumes that a notification queued only to the transcript enters the agent's context at a later turn. If false, M1 and M2 wake the child but never deliver the finish, and NC-D-01 loops. Not stated or marked (R-EVD-3).
- S-2: not shown that the finish of the round-1 security review was the harness task notification in the main agent's own context; if it was the transcript record or the orchestrator's message, that review does not count and node DR is not done. The main agent should state what it saw.
- S-3: `recurring: false` of `CronCreate`, and whether a fired job starts a turn in a desktop child, are unverified (the plan marks this).

## Requirement trace

| REQ | Covered by | Verified by |
| --- | --- | --- |
| REQ-012 item 4 (narrowed, I134-C3 (a)) | #134 D1, D2, D3 | Reading; NC-D-07, NC-D-08 open |
| REQ-011 | #134 :28-35, :188-191 | Reading; holds |
| REQ-007 | #134 Out, Facts; #135 M3, DL-053 `tighten` | Reading against Core `exact-head-and-evidence.md:32, :50`, `workflow.md:49`; no Core relaxation found |
| REQ-009 | #135 M1, M3 | Reading; NC-D-01, NC-D-06 |
| REQ-017 (new item) | #135 M2 | Reading; NC-D-02..04; graph NC-D-10 |
| REQ-029 | completeness sections | NC-D-11 |
| #135 acceptance 1 | M1, M2, record, node V | Not verifiable before node V; NC-D-05 |
| #135 acceptance 2 | :255-256 | Met in the text |

## Security scan

Not applicable to the targets themselves (design records; a grep for private-data patterns found nothing). Applicable to the implementations (node U has review `security` in both graphs). Status: NOT_RUN as a Security Diff Scan (design confirmation).

## Verification evidence [shortened]

`graph.py validate` on both graphs: `ok: true`, exit 0. Python 3.13.2: a script from stdin has `__file__ == '<stdin>'` (the `BY_PATH` premise holds; `cat <working-tree copy> | python3 -I -` still passes it, the same residual as `IN_REPO`). `git diff --stat 75429b2 <base> -- skills agents vendor`: empty. `git grep -c` at the base: `E2` about 95 files, `waiting for` 9 files. Citations checked and matching: `readback-gate.md:18, :28, :30, :34, :38`; `SKILL.md:135, :157, :176, :181, :184`; `deltas.md:65`; `workflow.md:57, :91, :93`; `model_effort_readback.py:58-59`. Skipped: GitNexus, the test suite, host behaviour.

## Lesson candidates

1. A spec lost conditions of its source words ("of this PR", I134-C1; "while the dispatch is still running", I135-C2). L2. Lesson (inference): when a card answer becomes design text, list each condition of the chosen option and map it to a check or a sentence. Events: 1. Covered by R-REV-4 and `dev-plan` step 6. Worth improving; smallest fix: a condition list in the plan's Decisions section.
2. The same kind of finding came back in round 2 (co-change rule 2 records: DR-D-04 then NC-D-11; upkeep of a management measure: DR-D-09 then NC-D-03). L2. Lesson (inference): a fix of a management measure names the record that carries its upkeep. Events: 2. Covered by Core `workflow.md:93`. Worth improving.

## Residual risk and limits

- #134: D3 does not name `skills/dev-gate/SKILL.md:56-57`, DL-013 (`deltas.md:36`), REQ-012 acceptance (`:76-78`), `source-map.md:38`; the rule-text tests check R-EXH-3 only. D2 step 6 should state that the other R-CAP-3 conditions still match. With C3 (a) and C5 (a') other projects lose every partial reuse except E2 at rule level; the deltas row and the CHANGELOG should say so. The search string `E2` is noisy ("Issue #68, E2").
- #135: the 30-minute time of M2 holds only when the orchestrator sees the turn end at once; the "finish seen after" value is not defined for a message the child cannot tell from a user message; the wait line names one `<dispatch>` when more are pending; the Discover record does not say whether a tool exists that blocks and waits in the turn; the T1/T2 record is child-session data for the Merge Review.
- Limits: Core `workflow.md` and `exact-head-and-evidence.md` read only in part; `authorization-and-stops.md` and `review-and-security.md` not read; the revisions that appeared during the review not reviewed.

## Commands run [shortened]

Read-only, from the worktree root: `git rev-parse HEAD`, `git status`, `git ls-files --others --exclude-standard`, `ls -la`, `shasum -a 256` (start and end), `cat -n` of both graphs, Read of plans, cards, triage and round-1 reports, `sed`/`grep`/`cut` reads of the rule files, `agents/dev-reviewer.md`, the REQ files, `docs/design-proposal.md`, `.dev/issue-128/plan.md`, `.dev/issue-130/plan.md`, Core files and `model_effort_readback.py:52-62`; `git grep` for reuse and session-start text; `graph.py validate`; the `__file__` probe; `git grep -c` for two strings; `git diff --stat 75429b2 <base>`; a private-data `grep -E`.
