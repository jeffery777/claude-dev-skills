# Issue #135 plan: a child session that waits for a task notification is resumed

Written per ASD-STE100 principles; full conformance not verified.

Revision 3 (after the shared design review round 1 with Issue #134, the
answers to `cards-1.md`, and the narrow confirmations of revision 2:
`.dev/issue-135/reviews/design-round-2-confirm-security.md` (NC-S-01 to
NC-S-04) and `design-round-2-confirm-deep.md` (NC-D-01 to NC-D-11)). The
triage of round 1 is `.dev/issue-135/reviews/design-round-1-triage.md`; the
triage of the confirmations is `design-round-2-triage.md` in the same folder.
Revision 3 was written after both confirmations had handed back; revision 2
was changed while the deep confirmation still ran (NC-S fixes), which that
review reports, so its findings bind revision 2.

## Objective and scope

- Objective: GitHub Issue #135 (`gh issue view 135`, body read 2026-12-11,
  no comments).
- Base: `7e94bdbc251830db3481fe539c655a8f73a53ced` (`git merge-base HEAD
  origin/main` after `git fetch`, 2026-12-11). Branch:
  `135-wait-line-resume`, created from the full base ID after a dry-run and
  the push scan (`push-scan.md`): `git push --no-recurse-submodules 'origin'
  7e94bdbc251830db3481fe539c655a8f73a53ced:refs/heads/135-wait-line-resume`
  (DR-S-09; not the Issue page's "create branch", which links a closing ref).
  When `origin/main` has moved, the base is re-read first.
- Rigor: `strict`. Reason: it changes published rule text in `skills/` and
  the read-back gate of R-DEL-2 (R-RIG-1). The Issue body, section Process,
  gives the same tier.
- Requirements: REQ-009 (read-back of each dispatch; the finish rule stays),
  REQ-017 (new item for the orchestrator duty, card I135-C3 (a)), REQ-007
  (Core authority).
- Out: the review-form work of Issue #134 (separate PR); FU-067 (session
  read-back); a change of Core `wf-delegation`; a change of the finish rule
  of `readback-gate.md:18` (card I135-C1 (a)).

## Decisions

The user's words 「全照建議」 (2026-12-11, relayed by the orchestrator
session; `cards-1.md`, section 回答): I135-C1 (a), C2 (a), C3 (a), C4 (b),
C5 (a).

| Card | Choice | Meaning |
| --- | --- | --- |
| I135-C1 | (a) | The finish rule does not change (DL-042 stays) |
| I135-C2 | (a) | One-shot self check-in of the child after 15 minutes, the orchestrator as the second layer, then the user |
| I135-C3 | (a) | The orchestrator duty gets a new item in REQ-017, source: this answer |
| I135-C4 | (b) | Host test in this child session before the merge; `Closes #135` only when it passes, otherwise `Refs #135` |
| I135-C5 | (a) | Draft host report; the user chooses the channel when the draft is ready |

## Model and effort of this session

- Turn 1 (2026-12-11): the transcript of this session records
  `claude-opus-5-5` with `output_config.effort` `medium` (fact: transcript
  read in this session). The brief asked for `opus`/`high`; the host did not
  apply the requested effort (inference from the record). The floor check of
  R-DEL-2 did not pass (work floor: tier 3 and `high`). Effort deviation of
  turn 1: the session only read the Issues and the rules, wrote no file and
  dispatched nothing, and asked the orchestrator session.
- From turn 2: the orchestrator session set the effort to `high` (its message
  of 2026-12-11, relayed). The transcript records `output_config.effort`
  `high` for each later turn that wrote (fact). `opus` is tier 3 in
  `skills/dev-core/model-config.json` at the base. The check runs again
  before each write. Implement row: role `implement` (`opus`, `high`).

## Facts (problem)

- `skills/dev-core/references/readback-gate.md:18`: for a dispatch that
  runs in the background, only the task notification that the run has ended
  counts as its finish; a read before that notification does not count.
- DL-042 (`skills/dev-core/deltas.md:65`) records this as a pack tightening
  of R-DEL-2. Core `wf-delegation` (`workflow.md:57`) asks each interface to
  check the effective model and effort and names no finish signal (fact:
  text read; "names no finish signal" is my reading of the paragraph).
- Issue #135 body: the hand-back report starts a turn; the task
  notification arrives seconds later and in some cases starts no turn; the
  child stays idle until a message comes (Issue #132 child: about three
  times, longest about three hours; Issue #128 child: four times).
- Observed in this session (2026-12-11; unverified for another reader), the
  security design review of round 1: its hand-back report started a turn;
  that turn ended with a wait line; no new turn started when its task
  notification came; the next turn started with a message of the
  orchestrator session, and that turn had the task notification in its
  context. The orchestrator session reported that it saw this session as not
  running through the host's session tool (relayed by
  the orchestrator session, 2026-12-11). The task notification of the deep
  review of the same round arrived during a turn of this session and was in
  its context.
- Finish of the round-1 security review (finding S-2 of the deep
  confirmation): the finish that this session used was the harness task
  notification in its own context, at the start of the turn that the
  orchestrator's message started, with a `<task-id>` field equal to the
  agent ID of the harness line of the dispatch result (fact: this session's
  context). It was not the transcript record and not the orchestrator's text.
- Unverified (source: the system prompt of this child session, which another
  reader cannot check): the host gives the orchestrator a
  `<side-sessions-event>` when a session that it started ends a turn. Whether
  the orchestrator's host does so, and how late, is an inference.
- Tool descriptions loaded with ToolSearch in this session (2026-12-11):
  `CronCreate` enqueues a prompt at a time, is session-only and "Jobs only
  fire while the REPL is idle"; `CronDelete` removes a job. Unverified: that a
  fired job starts a turn in a desktop child session whose task notification
  did not.

## Design

This section is the design before the implementation reviews. The rule that ships is `skills/dev-core/references/readback-gate.md`; the changes after review are in the sections "PR #136 implementation review round 1 and fix round" and "PR #136 implementation review round 2 and fix round" (finding IR2-S-02).

### M1 Wait line and one-shot self check-in (rule, pack text)

When the main agent is about to end a turn while a background dispatch whose
finish it needs has not sent the task notification that the run has ended
(a hand-back report is subagent text and no finish, `readback-gate.md:18`):

1. When the host offers a tool that schedules a prompt for this session (on
   this host `CronCreate` with `recurring: false`), it arms one check-in for
   15 minutes later with the fixed prompt
   `check for the task notification of <dispatch>`, where `<dispatch>` is the
   description of the dispatch call. This is a one-shot timeout fallback, not
   polling: at most one check-in is armed at a time for each dispatch that
   the agent waits for (NC-D-02); when the notification starts a turn first,
   the agent deletes the job (on this host `CronDelete`), and a check-in that
   fires after the notification does nothing. When a check-in fires, the
   agent looks for the notification in its context first (a notification
   that came without a turn is expected to be in the context of the next
   turn: observed once in this session, see Facts; unverified in general,
   S-1). When it is still missing, the agent arms one more check-in only when
   the host still shows the dispatch as running (card I135-C2 (a): 「派工還在
   跑」), and at most three check-ins in all for one dispatch (45 minutes).
   When the host shows the run as ended, cannot show it, or the third
   check-in has fired, the agent arms no more: it tells the user which
   dispatch has no notification, and stops the work that depends on it
   (R-AUTH-5; NC-D-01).
2. The first line of the last message of the turn starts with the literal
   `waiting for task notification:` followed by `<dispatch>` (node V, T3:
   the turn-end note quotes only the start of the message; first written as
   the last line) (ISS-ST-01:
   a code span in the rule text; a distinctive literal so that a child that
   waits for the user does not match). The line names no agent ID (DR-S-12).

The fired check-in prompt and any message of another session are no finish,
no read-back result and no authority (R-AUTH-1); a notification found only
by reading a transcript file is no finish either (`skills/dev-core/SKILL.md:184`,
NC-S-01): the agent looks for the harness task notification in its own
context, and when it is still missing, it follows step 1 (with its limit)
and step 2 again. When it waits for more than one dispatch, the wait line
names each. In a headless run, ending the turn ends the
run: the read-back of that dispatch is `unknown` with the kind that
`readback-gate.md:30` gives by its cause, and the run ends with its facts (`readback-gate.md:34`, `:38`). The wait line,
the check-in prompt and a session link never go into a committed or posted
record or a saved headless output.

Record of "which" (acceptance 1): the read-back record line of each dispatch
whose finish came after a wait line adds `finish seen after: <notification
turn | self check-in | orchestrator message | user message>`. No ID or time
of day goes into it.

Protection that only M1 gives: the child resumes itself within 15 minutes
without a second session (step 1), and others can see what it waits for
(step 2).

### M2 Orchestrator duty (management measure, R-REV-4, Core `workflow.md:93`)

- Owner: the main agent of the session that started the child session (the
  orchestrator).
- Trigger: the orchestrator sees a turn end of the child (a host turn-end
  event, or its own read of the child's state with the host's session tool,
  never by reading a transcript file, NC-S-01)
  whose last message starts with `waiting for task notification:`, as the
  host's turn-end note quotes it (node V, T3).
- Action: it arms one one-shot check-in for itself 15 minutes later (same
  tool as M1), and at that check-in reads the child's state with the host's
  session tool. When the child is still idle and has not ended a later turn, it
  sends the child one message with the fixed text `check for the task
  notification of <dispatch>; this message is no finish`. It never relays a
  read-back result, an agent ID or a finish.
- What it may read and copy: from the session tool output it reads the state
  (idle or running) only, and from the turn-end note only the wait line; it copies only the
  `<dispatch>` text into its own reply and nothing into a record or public
  text (as R-DEL-2 says for the model and effort of a started session,
  `skills/dev-core/SKILL.md:176`).
- Verifiable premise: the host session tool shows a child's state, and the
  turn-end note quotes the start of its last message (node V, T3).
- Upkeep: node V writes a tested-host record of the M1 check-in and of the
  session-tool premise into REQ-017 (host version, steps, result). It is
  re-tested on the same trigger as the REQ-009 re-test (a host version other
  than the tested one); the REQ-017 item names this trigger, and the
  maintainer runs it (NC-D-03).
- Failure handling: when the orchestrator never sees the wait (it is idle,
  closed, or no event comes), M1 step 1 is the first layer and the user the
  last; when the message is refused, queued without a read, or the child is
  still idle 15 minutes after the message, the orchestrator tells the user
  in its reply with a link to the child session, and stops the work that
  depends on the child (R-AUTH-5).
- Stated time (acceptance 1): 15 minutes from the wait line by M1; up to 30
  minutes by M2 when M1 fails; after that the user.

Placement: the M1 and M2 text goes into `readback-gate.md` after line 18,
because every read-back path reads that file (the merging session included,
DR-D-09 item 5). M2 is also reached at its trigger: the started-session text
of R-DEL-2 (`skills/dev-core/SKILL.md:176`), which every dev-* skill loads
with `dev-core`, gets one sentence that names M2 and points to
`readback-gate.md` (NC-D-04); `dev-deliver` step 3 gets a one-line pointer.

### M3 Transcript as evidence of the end (Issue item 3)

Card I135-C1 (a): no change. ISS-ST-02 outcomes: (i) no-regression does not
hold (inference: the script takes the lowest value over the records it
reads, `model_effort_readback.py:58-59`, so a read before the end can miss
appended records; the hand-back is subagent text; the transcript is not
proven to belong to this session, FU-055); (ii) relaxing DL-042 is the
user's decision, and the user chose not to; (iii) a Core change is out of
scope.

### M4 Host report (card I135-C5 (a))

`.dev/issue-135/host-report-draft.md`: the observation without session IDs,
paths or account data. The user chooses the channel when the draft is ready:
(a1) `/feedback` by the user, or (a2) a public issue in `anthropics/claude-code`
by the orchestrator after the user approves the final text, scanned first
(R-REV-9), and then Issue #135 item 4 changes, scanned as its own post.

## Issue body corrections (before implementation, R-REV-9 text scan)

- ISS-ST-01: the wait line as a code span (now
  `waiting for task notification: <dispatch>`).
- ISS-ST-02: item 3 lists the three outcomes; acceptance 2: "No read-back
  counts before the run has ended; item 3 may change only the evidence of
  the end, and such a change changes DL-042 and needs the user's decision
  (card I135-C1)." (DR-S-11)
- ISS-ST-03: item 2 names owner, verifiable premise, upkeep and failure
  handling (R-REV-4, Core `workflow.md:93`).
- ISS-ST-04: "can wait for hours (longest observed: about three hours)".
- A section "Decisions" with the card answers and item 1 with the one-shot
  check-in (card I135-C2 (a)).

## Records and tests (node U)

- `skills/dev-core/references/readback-gate.md`: M1 and M2 paragraphs.
- `skills/dev-deliver/SKILL.md`: pointer in step 3.
- `skills/dev-core/deltas.md`: new row DL-053, type `tighten` (Core names no
  wait line, check-in or orchestrator duty; the finish rule of DL-042 stays).
- `docs/requirements/REQ-017-automatic-handoff.md`: item and source entry
  (relay quote); `docs/requirements/REQ-009-subagent-model-effort.md`: one
  sentence that the finish rule is unchanged and points to REQ-017;
  `docs/requirements/log.md` rows.
- `docs/design-proposal.md` section 7: decision record D-034 (number checked
  at implementation; language as that file uses).
- `CHANGELOG.md` Unreleased entry with the quote 「全照建議」.
- `.dev/issue-135/host-report-draft.md` (M4).
- `skills/dev-core/SKILL.md` R-DEL-2 started-session text: one sentence for
  M2 (NC-D-04).
- Tests: a new `tests/test_wait_line.py` that checks the rule text: the
  literal wait line (each pending dispatch named), the one-shot check-in
  sentences (one at a time per dispatch, delete on notification, re-arm only
  while the host shows the run, at most three, then the user), "no finish"
  for the check-in, the orchestrator message and a notification found only
  in a transcript file, the headless sentence, the sentence that the wait
  line, the check-in prompt and a session link never go into a record, the
  `finish seen after:` record line and its four values, the owner, premise,
  upkeep and failure handling of M2, the M2 sentence in R-DEL-2, the 15 and
  30 minute times, and that the finish sentence of `readback-gate.md:18` is
  unchanged word for word (NC-D-05).

Completeness checks (dev-plan step 6, Issue #101; DR-D-04):

- Search list (IDs first): `DL-042`, `DL-052`, `DL-053`, `REQ-009`,
  `REQ-017`, `readback-gate`, then `task notification`, `waiting for`,
  `has ended`, `check-in`.
- Co-change rule 1: each requirement change (REQ-009, REQ-017) adds a
  `docs/requirements/log.md` row. Co-change rule 2: the user quote
  「全照建議」 with the card list goes into these records: the CHANGELOG quote
  list, decision record D-034, the REQ-017 source entry, the DL-053 row and
  the log rows (NC-D-11).

## Host test before the merge (node V, card I135-C4 (b))

In this child session, after node U and before the PR is final:

- T1: while a background dispatch is pending (the R-REV-9 commit scan of
  node U) and its notification has not come, arm one `CronCreate` check-in
  2 minutes ahead, end the turn with the wait line, and record whether a
  turn started, what started it, and how long after the wait line (fact from
  the turns of this session; no time of day, no transcript read).
- T1b, only when the notification of T1 started the turn before the
  check-in fired: with no dispatch pending, arm one check-in 2 minutes ahead,
  end the turn, and record whether the check-in started a turn.
- T2: the read-back record of the T1 dispatch gets its `finish seen after:`
  value per M1.

- T3 (scan note SCAN135-IB-02: the M2 premise is otherwise untested): at
  the T1 wait line, this session asks the orchestrator once whether its
  session tool showed this child's state and last line; the answer is
  recorded as yes or no only (no value copied from the tool).

Pass: a check-in started a turn by itself (in T1 or T1b), the T2 record
line exists (NC-D-05), and T3 is yes. Then the PR says `Closes #135`. Fail or not
run: the PR says `Refs #135`, Issue #135 stays open, and a follow-up row
records the host test. The record of T1 and T2 goes into this plan before
the PR is final (no record of a PR head after the PR exists, R-EXH-3).

## Acceptance (Issue, with ISS-ST-02 and DR-S-11)

1. A child session that ends a turn while it waits for a needed task
   notification either resumes by itself within 15 minutes (M1) or is
   detected and resumed by the orchestrator within 30 minutes (M2), and the
   read-back record says which.
2. No read-back counts before the run has ended; item 3 may change only the
   evidence of the end, and such a change needs the user's decision.
3. `scripts/validate.sh` passes; the new rule text has tests.

## Residual risk

- The check-in tool is unverified on a desktop child until T1 runs.
- A fired check-in is a host notification too; it can have the same defect
  (inference). M2 and the user are the next layers.
- When the orchestrator session is closed, only M1 and the user remain.
- A host change can change when notifications start turns (upkeep above).

## Shared design review round 1 (Issues #134 and #135)

One round covers both plans (orchestrator brief). Reports: the security
report and the deep report, removed by card I135-IR1-C1 (b) (see
"Deviations from R-DEL-2 transcript rule"). Triage: `reviews/design-round-1-triage.md`. Cards:
`.dev/issue-134/cards-1.md`, `cards-1.md` (this folder).

| Review | Agent | Requested | Recorded (read-back) | Counts |
| --- | --- | --- | --- | --- |
| Security design review | `dev-security-reviewer` | `opus` / `xhigh` (role `review-security`) | `opus` / `xhigh`: `PASS model=opus tier=3 effort=xhigh expected=opus/xhigh expected_tier=3 floor=review-scan`, exit 0 | yes |
| Deep design review | `dev-reviewer` | `opus` / `xhigh` (role `review-deep`) | `opus` / `xhigh`: `PASS model=opus tier=3 effort=xhigh expected=opus/xhigh expected_tier=3 floor=review-scan`, exit 0 | yes |

Read-back call (each review, after its task notification, with a 120 s
limit): `python3 -I ${CLAUDE_SKILL_DIR}/../dev-core/scripts/model_effort_readback.py subagent --floor review-scan --projects-dir <DIR> --agent-id <ID> --expect-model opus --expect-effort xhigh`.
The copy on the skill path lies in the plugin cache at commit `75429b2`,
outside the repository of the change; `git diff --stat 75429b2 7e94bdb --
skills agents vendor` printed nothing (fact). The reviewer acceptance check
printed `PASS` (exit 0) before the dispatch.

## Deviations from R-DEL-2 transcript rule (finding NC-S-01)

R-DEL-2 (`skills/dev-core/SKILL.md:184`): from a transcript, read only the
model and effort fields, never the message text.

- This session (main agent), 2026-12-11: it read more than these fields from
  its own session transcript. (1) It saved the two round-1 reports by extracting the hand-back message text from the transcript with
  `python3 -I`, instead of writing them from its own context; the content is
  the hand-back text that was in its context. (2) It read the record fields of
  a task notification (a time and a queue field) and wrote them into this
  plan. Fix: the values are removed from this plan (revision 2, Facts); the
  two report files first kept their content with a note that they were
  extracted; the fix commit of PR #136 removes them by card I135-IR1-C1 (b)
  (finding IR1-S-05), and `reviews/design-round-1-triage.md` keeps each
  finding ID, severity and disposition. Later reports are written from this session's context only.
- The orchestrator session, 2026-12-11 (its message, relayed): it read this
  session's transcript beyond the model and effort fields and asked for the
  values to be recorded. It now checks this session's state only through the
  host's session tool (SCAN135-C-01: no field name or value of that
  output is kept here).
- The floor check reads of this session (`output_config.effort`) stay inside
  the rule (the effort field).

## Node U record (implementation, 2026-12-11)

- Floor check before the writes: this session's own transcript records effort `high` for its recent turns (only the effort field read, R-DEL-2); the model is the session model of this plan's section "Model and effort of this session".
- Branch `135-wait-line-resume`, local, created from `7e94bdbc251830db3481fe539c655a8f73a53ced` (equal to `origin/main` after `git fetch`); the remote branch is created by the first push after the push scan.
- Issue #135 body corrected before the implementation (ISS-ST-01 to -04, DR-S-11, Decisions section): two R-REV-9 text scans, both read back `PASS` opus/`xhigh` exit 0 after their task notifications; the first was `CLEAN` with NITs SCAN135-IB-01 to -04, all fixed; the second `CLEAN` with no finding. The posted body equals the scanned file (GitHub adds one final newline).
- Changed: `skills/dev-core/references/readback-gate.md` (three paragraphs after the finish paragraph: wait rule, no-finish and record line, orchestrator duty), `skills/dev-core/SKILL.md` (one sentence in the R-DEL-2 started-session bullet), `skills/dev-deliver/SKILL.md` (step 3 pointer), `skills/dev-core/deltas.md` (DL-053), `docs/requirements/REQ-017-automatic-handoff.md` (two source entries, acceptance item, tested-host section), `docs/requirements/REQ-009-subagent-model-effort.md` (note), `docs/requirements/log.md` (one row for both), `docs/design-proposal.md` (D-034 zh and en), `CHANGELOG.md`, `tests/test_wait_line.py` (6 tests), `.dev/issue-135/host-report-draft.md`.
- Verify: `bash scripts/validate.sh` exit 0 (`Ran 437 tests`, `OK (skipped=3)`, `validate.sh: all checks passed`; the plugin validator warns `ICON_MISSING`, which does not change the result).
- Completeness checks (dev-plan step 6), `git grep -c -F` over `skills agents docs README.md CHANGELOG.md tests scripts` (tracked files; the new test file is untracked at this point): files hit per term: `DL-042` 5, `DL-052` 13, `DL-053` 7, `REQ-009` 17, `REQ-017` 11, `readback-gate` 9, `task notification` 9, `waiting for` 8, `has ended` 4, `check-in` 8. Outside the new text, the hits state the finish rule of DL-042, which stays, or use "waiting for" in another sense (`docs/core-feedback.md:599`, `:626`; `docs/design-proposal.md:3572`, `:3665`); none became untrue.
- Co-change rule 1: REQ-009 and REQ-017 changed; `docs/requirements/log.md` has one new row that names both. Rule 2: 「全照建議」 appears in the diff of `CHANGELOG.md` (1), `docs/design-proposal.md` (2), `REQ-017` (1), `deltas.md` (1), `log.md` (1).
- Observation for node V (fact from this session's turns, no time of day): the self check-in armed while three dispatches were pending fired and started a turn by itself (the turn opened with its fixed prompt); one dispatch was still running then, and one more check-in was armed and later deleted when that notification came first.
- Commit scan of node U: read back `PASS` opus/`xhigh` exit 0 after its task notification; `CLEAN` with NIT SCAN135-C-01 (two session-tool field names in this plan), fixed by deleting them; the changed file goes to a new commit scan.
- Node V, T1 attempt 1 (fact from this session's turns): with the commit scan pending, a 2-minute check-in was armed and the turn ended with the wait line. The hand-back report of the scan started the next turn; its task notification arrived during that turn, so the check-in was deleted before it fired. T1 runs again with the new commit scan.
- Node V, T1 attempt 2 (fact from this session's turns): with the commit re-scan pending, a 2-minute check-in was armed and the turn ended with the wait line. The next turn was started by the check-in itself (its fixed prompt opened the turn); the task notification of the re-scan was not in context, and the main agent took the dispatch as still running from the modification time of its output file only (no content read); the rule as fixed after the implementation review (finding IR1-S-02) does not count that as the host showing the run, so by that rule this was "cannot show it" (deviation; the observations of host behaviour below stay facts). One more check-in was armed (second of at most three). T1: a check-in started a turn by itself — pass.
- Node V, T2 (fact from this session's turns): the hand-back of the commit re-scan started a turn, which ended with the wait line; the task notification of the re-scan then started no turn; the second check-in opened the next turn, and the notification was in its context (that the notification had arrived some minutes before the check-in is an inference from the order of the turns). The read-back record of the re-scan: `PASS` opus/`xhigh` exit 0, `finish seen after: self check-in`. This reproduced the stall of Issue #135, and the check-in ended it.
- Node V, T3 (answer of the orchestrator session, its own observation of its tools, relayed 2026-12-11): the host's session tool shows this session's state; it holds no message text. The orchestrator sees the last message only through the app's turn-end note, which quotes its first 400 characters; one report of 447 characters lost the wait line at its end. Recorded as: state visible yes; last line visible only when the whole message fits. Design fix by changing the place (no new rule): the wait line is the first line of the last message (`readback-gate.md`, R-DEL-2 sentence, `dev-deliver` step 3, DL-053, D-034, REQ-017, CHANGELOG, tests; Issue #135 body updated after its text scan).
- Node V result: pass condition (1) met in T1 attempt 2 and in T2; (2) the `finish seen after:` record line exists (T2); (3) T3 is yes for the state; for the wait line within the quoted start after the fix, the orchestrator session reported "yes" for five turn-end notes in a row (relayed, unverified here; the orchestrator records its own observation in its merge gate record, card I135-IR1-C2 (a)). Node V passes; the PR says `Closes #135`.
- Commit 1 of node U: `a5a9fa674c77d7ecb7d808dcdad7773522e5edf3`, tree `615741963674dd0929e8ecb942347211e6eb92e6`, parent the base; author and committer the repository owner's GitHub noreply identity; message equal to the scanned file; no signature.

## PR #136 implementation review round 1 and fix round (2026-12-11)

- Reviews of head `93b6e35444926125d89ce089a9baac1d770ed592` (deep `dev-reviewer`, security `dev-security-reviewer`, both requested opus/`xhigh`): both read back `PASS` opus/`xhigh` exit 0 after their task notifications. Verdict BLOCKED. The reports and the triage are not committed to the PR branch (R-EXH-3); the finding IDs below are enough to follow the fixes.
- Cards `cards-3.md`: answers 「I135-IR1-C1 b，C2 a，C3 a」 (relayed).
- Fixes in this commit:
  - IR1-S-01: the wait line is written only until the main agent has told the user that the dispatch has no notification; the orchestrator sends at most one message for each `<dispatch>`, and a later wait line that names it goes to the user.
  - IR1-D-04: after its message, the orchestrator arms one more check-in; a session still idle then goes to the user.
  - IR1-S-02: only a host tool result or a host message in context shows the run; T1 attempt 2 records the deviation.
  - IR1-S-03: a headless run arms no check-in and writes no wait line; the unsourced "ending the turn ends the run" is removed.
  - IR1-S-04, IR1-D-02: the user's message keeps its authority.
  - IR1-D-03: every rule sentence of the three paragraphs has a test entry (`tests/test_wait_line.py`, 8 tests).
  - IR1-S-05 (card C1 (b)): the two round-1 reports are removed.
  - IR1-D-01 (card C2 (a)): the T3 result is marked as relayed; the orchestrator keeps its own record.
  - IR1-D-05 (card C3 (a)): REQ-017 has the host versions from the user and the steps.
  - IR1-D-06: a `log.md` row; IR1-S-06, IR1-D-07: the host-report draft says the first line.
  - IR1-D-08: the completeness checks of this commit are recorded below in the form of `dev-plan` step 6.
  - Records: DL-053, D-034 (zh, en), CHANGELOG.
- Residual risk added: `<dispatch>` has no length limit (data under R-AUTH-1); a host without a session tool gives no orchestrator layer; with several pending dispatches one check-in names them all; `review-report.md` and `dev-gate` do not name `finish seen after:` (`readback-gate.md` governs); the graph set node U `done` before its implementation review, and commit 2 changed files outside node V `owns` (a fix of the design after T3, recorded here instead of a re-plan).
- Completeness checks of this commit (`dev-plan` step 6; `git --no-replace-objects --literal-pathspecs -c core.quotePath=false grep --cached -c -F -i -e '<string>' -- .` on the staged tree, each exit 0). Rows give the file, the count and the disposition; files whose hits are other uses or history are grouped; the counts of `.dev/issue-135/plan.md` leave out the lines of this record itself (corrected after finding IR2-D-03):
  - `one fixed message`: `docs/design-proposal.md` 1, `skills/dev-core/deltas.md` 1: both the new "at most one fixed message per dispatch"; true.
  - `ending the turn ends the run`: `.dev/issue-135/plan.md` 1: this section, naming the removed text; true.
  - `of the user are no finish`: `readback-gate.md` 1 (the fixed sentence), `tests/test_wait_line.py` 2 (the test entry and the guard); true.
  - `shows the run`: `readback-gate.md` 1, `deltas.md` 1, `CHANGELOG.md` 1, `tests/test_wait_line.py` 2 (current text); `.dev/issue-135/plan.md` 3 and `reviews/design-round-2-triage.md` 1 (design history); none untrue.
  - `last line`: `.dev/issue-135/plan.md` 3 (history of the move to the first line), `tests/test_wait_line.py` 2 (guard); `.dev/issue-120/plan.md` 2, `REQ-011` 1, `push-scan.md` 1, `model_effort_readback.py` 1, `dev-implement/SKILL.md` 1 (other uses); none untrue.
  - `design-round-1-`: `cards-1.md` 1, `cards-3.md` 3, `plan.md` 3: only the triage file and the removal; no link to a removed file stays.
  - `no authority`: `readback-gate.md` 1, `tests/test_wait_line.py` 2, `plan.md` 1 (current); `docs/design-proposal.md` 3, `REQ-009` 1, `agents/dev-implementer.md` 1, `decision-card.md` 1, three older `.dev/` files and one `vendor/` file (other uses); none says that a user's message has no authority.
  - `headless run`: 20 files; outside `readback-gate.md`, `tests/test_wait_line.py` and this plan they are the headless read-back of REQ-009 and its records, which this commit does not change.
  - Co-change rule 1: REQ-017 changed; `docs/requirements/log.md` has a new row that names it. Rule 2: 「I135-IR1-C1 b，C2 a，C3 a」 appears in `CHANGELOG.md`, `deltas.md`, `docs/design-proposal.md` (zh, en), `log.md` and `cards-3.md`.
  - `bash scripts/validate.sh`: exit 0, `Ran 439 tests`, `OK (skipped=3)`, `validate.sh: all checks passed` (the plugin validator warns `ICON_MISSING`).
- Host version note: the user supplied Claude Code 2.1.341 in the desktop app; the REQ-009 re-test reference is desktop 2.1.335, so the REQ-009 re-test trigger holds (offered to the user, not run here).

## PR #136 implementation review round 2 and fix round (2026-12-11)

- Reviews of head `9c5a41b00f01eaaa8af30c9252e39ab5aebdf660` (deep and security, both requested opus/`xhigh`): both read back `PASS` opus/`xhigh` exit 0 after their task notifications. Security: PASS with NITs IR2-S-01, IR2-S-02. Deep: BLOCKED by IR2-D-01, NITs IR2-D-02 to IR2-D-04. Reports and triage are not committed to the PR branch (R-EXH-3).
- IR2-D-01 (fact from this session's turns): at one check-in the round-2 deep review had no notification and no host message showed it as running (that it was still running then is an inference from its notification, which came later; card I135-IR2-C1 states it as a fact, and this record corrects that; the card's "10 to 18 minutes" for reviews and scans is an inference from the runs of this work; SCAN135D-03); by the round-1 rule this session told the user and stopped; the notification came about three minutes later and started a turn (`finish seen after: notification turn`). Discover (R-CAP-1, ToolSearch): no host tool reports the state of a background subagent. R-VER-2: the same mechanism had a MUST-FIX in two rounds in a row; card I135-IR2-C1, answer 「I135-IR2-C1 a」 (relayed): the re-arm no longer needs the host to show the run; at most three check-ins; a run that the host shows as ended still stops it, and only a host tool result or host message in context shows that end.
- NIT fixes: REQ-017 source entries (IR2-D-02); counts in the round-1 fix record (IR2-D-03); the PR body is updated after its text scan (IR2-D-04); a pointer at the start of the Design section (IR2-S-02); "node V" in `readback-gate.md`, D-034 and the Issue body marked as observed by the orchestrator session and relayed; the REQ-017 acceptance item points to `readback-gate.md` for the conditions; "several minutes" removed from the REQ-017 record.
- IR2-S-01 (retention of the removed round-1 reports): they stay in commits `a5a9fa6` and `93b6e35` of the branch; by inference (not verified) GitHub keeps them on the PR's Commits page after the branch is deleted; only a squash merge keeps them out of `main`. Card C1 (b) said "until the branch is deleted"; this record corrects that statement, and the answered card stays as written.
- Completeness checks of this commit (`dev-plan` step 6; `git --no-replace-objects --literal-pathspecs -c core.quotePath=false grep --cached -c -F -i -e '<string>' -- .` on the staged tree, each exit 0; the counts of this plan leave out the lines of this record):
  - `shows the run`: `readback-gate.md` 1, `docs/design-proposal.md` 1 (both "shows the run as ended", current); `tests/test_wait_line.py` 1 (test entry); `.dev/issue-135/plan.md` and `reviews/design-round-2-triage.md` (history); none untrue.
  - `still shows`: `tests/test_wait_line.py` 1 (the guard of the removed condition); `.dev/issue-135/plan.md` (history); no rule text keeps the condition.
  - `cannot show`: `readback-gate.md` 1 (`:42`, the read-back script, other use); `model-effort-readback.md` 3, `REQ-009` 2, `docs/design-proposal.md` 1, `.dev/followups.md` 1, `.dev/issue-119/plan.md` 1, `.dev/issue-38-fu004-after-pr4/report.md` 1 (other uses); `.dev/issue-135/plan.md` (history); none untrue.
  - `several minutes`: `docs/requirements/log.md` 1 (this row names the removed text), `.dev/issue-135/plan.md` (history).
  - `node V of Issue #135`: `readback-gate.md` 1 (now marked as relayed), `tests/test_wait_line.py` 2.
  - `I135-IR2-C1`: `cards-4.md`, `CHANGELOG.md`, `docs/design-proposal.md` (zh and en), `REQ-017` (source entry and record), `log.md`, `deltas.md`, `readback-gate.md`, `tests/test_wait_line.py`: co-change rule 2 holds for the quote 「I135-IR2-C1 a」.
  - `no authority`: as in round 1 (three older `.dev/` files and the other uses); none says that a user's message has no authority.
  - Co-change rule 1: REQ-017 changed; `docs/requirements/log.md` has a new row that names it.
  - `bash scripts/validate.sh`: exit 0, `Ran 440 tests`, `OK (skipped=3)`, `validate.sh: all checks passed`.
