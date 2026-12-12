# Issue #140 plan: a shorter check-in interval while a session waits for a task notification

Written per ASD-STE100 principles; full conformance not verified.

Revision 2 (after design review round 1; answered: cards I140-C1 (a), C2 (a), C3 (a), the user's words 「C1 a、C2 a、C3 a」, relayed word for word by the orchestrator session, 2026-12-12; review reports: `reviews/design-round-1-deep.md`,
`reviews/design-round-1-security.md`, triage `reviews/design-round-1-triage.md`).
Cards: `cards-1.md`. The design below uses the recommended options; the
answers to the cards can change it.

## Objective and scope

- Objective: GitHub Issue #140 (`gh issue view 140`, body read 2026-12-12,
  no comments).
- Base: `180080635e3a7c6aee20522cc0390225553a2a24` (`origin/main` after
  `git fetch`, 2026-12-12). Branch: `140-shorter-check-in-interval`, created
  from the Issue on GitHub (`gh issue develop 140 --base main`) at that
  base, as the brief of the orchestrator session asks.
- Rigor: `strict`. Reason: it changes published rule text in `skills/`
  (R-RIG-1). The Issue body, section Process, gives the same tier.
- Requirements: REQ-017 (acceptance item, stated times and premises of the
  wait rule), REQ-009 (the finish rule stays; no text change, `REQ-009:437`
  names no number), REQ-007 (Core authority).
- In: `skills/dev-core/references/readback-gate.md` (the check-in paragraph
  and the orchestrator duty), `skills/dev-core/deltas.md` (new row DL-055,
  pointer in DL-053), `docs/design-proposal.md` (new D-036 and a pointer in
  D-034, zh and en), REQ-017, `docs/requirements/log.md`, `CHANGELOG.md`,
  `tests/test_wait_line.py`.
- Out: what counts as a finish (the finish sentence of DL-042 stays word
  for word); the host report about notifications that start no turn
  (`.dev/issue-135/host-report-draft.md` stays as history; card question
  I140-C3); FU-067; the result paragraph of the tested-host record of
  REQ-017 (history).
- `skills/dev-core/SKILL.md` R-DEL-2 (`:176`) and `skills/dev-deliver/SKILL.md`
  step 3 name no time and no limit (fact: `grep` at the base; deep review
  answer 3), and "arm one check-in" stays true because only one is armed at
  a time. They do not change.

## Model and effort of this session

- Turn 1 (2026-12-12): the transcript of this session records
  `claude-opus-5-5` with effort `medium` (fact: only these two fields read).
  The work floor (tier 3 and `high`) did not pass. Turn 1 only read the
  Issue and the rules and created the branch on GitHub; it wrote no file and
  dispatched nothing, and asked the orchestrator session.
- From turn 2: the orchestrator session set the effort to `high` (its
  message, relayed). The transcript records `claude-opus-5-5` with effort
  `high` from turn 2 (fact). `opus` is tier 3 in
  `skills/dev-core/model-config.json` at the base. The check runs again
  before each write. Implement row: role `implement` (`opus`, `high`); this
  session is the writer (the orchestrator session's message: no
  `dev-implementer` dispatch).

## Facts (problem)

- `readback-gate.md:20` (base): one check-in 15 minutes later, re-armed
  while the notification is missing, at most three for one dispatch; then
  the user.
- `readback-gate.md:24` (base): the orchestrator arms a check-in 15 minutes
  after the turn end that it sees, sends at most one fixed message, arms one
  more check-in 15 minutes later, then tells the user. Stated time: 15
  minutes (self), 30 minutes (orchestrator), then the user.
- The Issue body: when a notification starts no turn, the wait is set by the
  check-in interval, not by the run time; one PR flow has many background
  dispatches. The Issue #134 session reports (relayed, not verified here)
  say that this lost hours in PR #139.
- The scheduling tool of this host (`CronCreate`; its description read by
  the main agent in this session, 2026-12-12): a 5-field cron expression in
  local time, so whole minutes; a one-shot job fires once and is deleted; a
  one-shot job that lands on minute `:00` or `:30` can fire up to 90 seconds
  early; jobs fire only while the session is idle; jobs live only in the
  session.
- `.dev/issue-135/plan.md:372-373` (Issue #135 node V, T1): on the tested
  host, a check-in armed 2 minutes ahead started a turn by itself. A
  shorter interval than 5 minutes was observed to work once.
- `CHANGELOG.md`: the Issue #135 entry is under `[Unreleased]`; `v0.3.0` is
  `75429b2` and `git tag --contains ecc2815` is empty (deep review answer 3).

## Design

### M1 Interval and limit of the self check-in (card I140-C1)

Recommended option (a): a fixed interval of 5 minutes, at most nine
check-ins for one dispatch.

- Idle time after a run has ended without a notification: 5 to 6 minutes
  for every dispatch, short or long.
- The started session tells the user after the ninth check-in: 45 to about
  54 minutes after the first wait line (nine intervals of 5 to 6 minutes
  plus nine short turns); today 45 to about 48. A run of 15 to 40 minutes
  does not reach the limit.
- Cost: up to nine check-in turns per dispatch in the waiting session
  (today three); each ends with a wait line, so the orchestrator also gets
  up to about nine check-in turns per dispatch (today three).

Other options on the card: (b) a growing interval 3, 5, 10, 15, 15
minutes; (c) 3 minutes, at most fifteen.

Rule sentences (paragraph `readback-gate.md:20`; the other sentences stay):

- "First, when the host offers a tool that schedules a prompt for this
  session, it arms one check-in for the first whole minute that is at least
  5 minutes later, with the fixed prompt `check for the task notification
  of <dispatch> (check-in <n> of 9)`, where `<dispatch>` is the description
  of the dispatch call and `<n>` is the number of this check-in for that
  dispatch."
- "`<n>` is 1 for the first check-in of a dispatch, and otherwise one more
  than the highest `<n>` for that dispatch in this session's context (its
  own scheduling calls and the fired prompts). The number can only end the
  check-ins early, never extend them: the limit is the nine of this rule,
  not the text after `of`."
- "When a check-in fires and the notification is still missing from its
  context, the main agent arms one more check-in in the same way, 5 minutes
  later, at most nine check-ins in all for one dispatch (cards I135-IR2-C1
  (a) and I140-C1)."
- "When the host shows the run as ended, when the ninth check-in has fired,
  or when it would arm a tenth check-in or cannot tell `<n>` (for example
  because the context was summarized after the dispatch), it arms no more;
  only a host tool result ..." (rest of the sentence unchanged: it tells the
  user which dispatch has no notification and stops the dependent work).

The last sentence covers the case where the ninth check-in starts no turn
and a later turn comes (D140-S-03), and the case where the count is lost
(D140-S-01): the count can only stop the loop.

### M2 Orchestrator interval (card I140-C1, condition)

Order: the orchestrator's check-in must fire after the started session's
own check-in. Otherwise it can send its one message while the started
session's check-in has not fired yet; the next wait line of a long run then
names a dispatch for which the message was already sent, and the failure
handling stops the work although nothing failed (inference from
`readback-gate.md:24`; deep review answer 2).

Margin (inference from the tool facts above): the started session arms
before its turn ends; its check-in fires 5 to 6 minutes later, or at least
3.5 minutes later when it lands on `:00` or `:30`. The orchestrator arms at
or after the turn end that it sees; with 10 minutes, its check-in fires at
least 8.5 minutes later. Margin: at least 2.5 minutes. With equal intervals
there is no margin (at least 3.5 against at most 6). The equal 15/15
intervals of DL-053 have the same race (inference), so M2 also fixes it.

Rule sentences (paragraph `readback-gate.md:24`):

- Action: "it arms one one-shot check-in for itself for the first whole
  minute that is at least 10 minutes after it sees that turn end, and at
  that check-in reads the started session's state with the session tool;
  when that session is still idle and has not ended a later turn, it sends
  it one message with the fixed text `check for the task notification of
  <dispatch>; this message is no finish`, at most one such message for each
  `<dispatch>` of that session, and arms one more one-shot check-in for
  itself in the same way, 10 minutes later."
- Reason: "The interval of the orchestrator is twice the interval of the
  started session's own check-in, so that the started session's check-in
  fires first, also when a one-shot job fires early; the two intervals are
  never made equal (Issue #140)."
- Premise: "... and the host's turn-end note quotes the start of its last
  message; the host's scheduling tool works in whole minutes and fires a
  one-shot job at most 90 seconds early (Issue #140); REQ-017 keeps the
  tested-host record, ..." (upkeep unchanged: the REQ-009 re-test trigger).
- Stated time: "the started session resumes itself 5 to 6 minutes after its
  wait line and, when its notification never comes, tells the user after
  its ninth check-in, 45 to about 54 minutes after its first wait line; when
  its check-in fails, the orchestrator resumes it 10 to 11 minutes after it
  sees that turn end; when that fails too, the orchestrator tells the user
  20 to 22 minutes after it sees that turn end. A one-shot job can fire up
  to 90 seconds early, and a check-in fires later while the session that
  armed it is not idle."

### M3 Prompt with the count (card I140-C1, condition)

The prompt becomes `check for the task notification of <dispatch>
(check-in <n> of 9)`. The orchestrator message stays `check for the task
notification of <dispatch>; this message is no finish` (no count). The wait
line stays `waiting for task notification: <dispatch>` (no count). The
sentence that the check-in prompt never goes into a record stays, so the
count goes into no record.

### What does not change

- The finish sentence of DL-042 and every other sentence of the wait rule:
  one at a time, delete on notification, no finish and no authority,
  transcript, look again, headless, no record, `finish seen after:`.
- The orchestrator's owner, trigger, "never relays", "reads only" and
  failure handling.

## Records and tests (node U)

- `readback-gate.md`: M1, M2, M3 as above.
- `deltas.md`: new row DL-055 (`tighten`; it relaxes no Core text): the
  interval, limit, prompt and stated times of DL-053 change; under the
  no-regression definition the orchestrator tells the user earlier (20 to
  22 minutes instead of 30), the started session tells the user after its
  last check-in as before (45 to about 54 minutes instead of about 45 to
  48), the loop stays bounded, and the turn bound grows from three to nine
  check-ins per dispatch (card I140-C1 decides this); the equal-interval
  race of DL-053 is fixed. The DL-053 row gets the pointer "Interval,
  limit, prompt and stated times changed by DL-055 (Issue #140)." and keeps
  its numbers as history.
- `docs/design-proposal.md`: D-036 in zh and en (decisions, margin
  calculation, residual risk, the note that the workaround text of
  `.dev/issue-135/host-report-draft.md:41` describes Issue #135); D-034 gets
  a pointer line to D-036 in both languages.
- REQ-017: the acceptance item of Issue #135 gets the new numbers, the
  stated times and the IDs Issue #140, DL-055, D-036, I140-C1; a source
  entry for the card answer; premise (3) in the tested-host record section
  (the scheduling tool's whole minutes and early firing, from the tool
  description, not host-tested); the result paragraph stays word for word.
- `docs/requirements/log.md`: one row.
- `CHANGELOG.md` `[Unreleased]`: a new entry for Issue #140; the Issue #135
  entry (not released) drops its numbers and points to the new entry.
- `tests/test_wait_line.py`: every unchanged pin stays; the changed
  sentences (check-in, count, re-arm, stop, action, reason, premise, stated
  time) are pinned with 5, 9, 10 and the ranges; the REQ-017 item is pinned
  with its stated times; a negative test that `readback-gate.md`,
  `skills/dev-core/SKILL.md`, `skills/dev-deliver/SKILL.md` and REQ-017's
  acceptance item hold no `15 minutes`, `30 minutes`, `at most three` or
  `third check-in`; a test that the wait line and the orchestrator message
  have no count; the DL-055 row.

Completeness checks (dev-plan step 6, Issue #101):

- Search list (IDs first): `DL-053`, `DL-055`, `D-034`, `D-036`,
  `REQ-017`, `I140-`, `readback-gate`, then `check-in`, `15 minutes`,
  `30 minutes`, `at most three`, `third check-in`, `15 分鐘`, `最多三次`.
- Co-change rule 1: the REQ-017 change adds a `docs/requirements/log.md`
  row. Co-change rule 2: the user's quote for the cards goes into the
  CHANGELOG, D-036, the REQ-017 source entry, the DL-055 row and the log
  row.

## Acceptance (Issue)

1. The rule states the new interval and limit; the waiting session and the
   orchestrator duty agree (M2 order).
2. The stated times in REQ-017 match the rule.
3. `scripts/validate.sh` (with `check_pack`) and the tests pass; the tests
   pin the new numbers.

## Residual risk

- A check-in is a host-scheduled prompt; more check-ins per dispatch give
  more chances for one of them to start no turn (inference). The
  orchestrator and the user stay the next layers for that case.
- A self-loop whose count is lost and not noticed by the agent: the
  orchestrator does not stop it, because each loop turn ends a later turn
  (D140-S-02). The stop rule of M1 is the only layer; card I140-C2 (a)
  decided that the orchestrator does not count wait lines.
- When the orchestrator sends its message after a failed check-in and the
  run is still running, the next wait line of that dispatch makes the
  orchestrator tell the user and stop (rule unchanged). With nine
  check-ins, a long run can reach this more often (inference). The stop is
  safe.
- More turns that the user did not start, in both sessions (up to about
  nine per dispatch each); the no-authority and reads-only sentences stay
  (D140-S-05).
- After the machine sleeps, overdue jobs of both sessions can fire in any
  order; the work can stop for no reason (a safe stop; deep review S-3).
- The orchestrator's own check-in has no fixed prompt; with more check-ins
  it can mix up which wait line a check-in belongs to (a safe false stop;
  existed before; deep review S-4).
- The timing premise (3) comes from a tool description, not from a host
  test; a host change is caught only on the REQ-009 re-test trigger.

## Node U record (implementation, 2026-12-12)

- Floor check before the writes: the transcript of this session records
  `claude-opus-5-5` with effort `high` (fact; only these two fields read).
- No narrow confirmation of revision 2 ran before node U: the orchestrator
  session asked to go on with revision 2 after the answers; the complete
  implementation review of the PR head (deep and security) covers the
  design fixes.
- Changed: `skills/dev-core/references/readback-gate.md` (M1, M2, M3),
  `skills/dev-core/deltas.md` (DL-055, DL-053 pointer),
  `docs/requirements/REQ-017-automatic-handoff.md` (item, premise (3),
  source), `docs/requirements/log.md` (row), `docs/design-proposal.md`
  (D-036 zh and en, D-034 pointers), `CHANGELOG.md` (new entry, Issue #135
  entry without numbers), `tests/test_wait_line.py`.
- C3 (a): the orchestrator session relayed that the comparison was added to
  the posted host report `anthropics/claude-code#116573` (not verified in
  this session); D-036 cites it.
- Verification: `python3 -m unittest tests/test_wait_line.py` 12 tests OK;
  `bash scripts/validate.sh` exit 0 (`validate.sh: all checks passed`; one
  plugin-directory warning, ICON_MISSING, not from this change).
- Completeness checks (dev-plan step 6), `git grep -c -F --untracked` over
  `skills agents docs README.md CHANGELOG.md tests scripts`, files with a
  hit: `DL-053` 8, `DL-055` 7, `D-034` 6, `D-036` 5, `REQ-017` 12, `I140-`
  6, `readback-gate` 13, `check-in` 9, `15 minutes` 3, `30 minutes` 1,
  `at most three` 4, `third check-in` 1, `15 分鐘` 1, `最多三次` 1. Every hit
  of the old numbers is history (D-034 items, log rows of 2026-12-11, the
  DL-053 row), a record of this change (D-036, DL-055, the D-034 pointers)
  or the negative test. Co-change rule 1: REQ-017 changed, one log row
  added. Co-change rule 2: the quote 「C1 a、C2 a、C3 a」 is in the
  CHANGELOG, D-036 (zh and en), the REQ-017 source entry, the DL-055 row
  and the log row.

