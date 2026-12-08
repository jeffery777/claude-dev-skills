# Issue #128 implementation review, round 2 (narrow confirmation)

Written per ASD-STE100 principles; full conformance not verified.

## Binding

- Target: the fix round after round 1 (R-REV-4 narrow confirmation), that
  is the difference between the index tree that round 1 reviewed
  (`155ecad5e268b043ebdb7eacde9642d9c24e37e8`) and the index tree
  `c96f01ac51edd13fab690ef6828f5fd214ff1143` (18 files). Base
  `fcea1a8ac1e96a1f7438a635012b5de65fc133dc` (HEAD = base).
- Checks before and after (the same Bash command as the CB-4 commands):
  reviewer acceptance check `PASS`, exit 0, both times. CB-4: HEAD
  `fcea1a8…`, status hash `0035524d…945c`, diff hash `728fdcf3…b48a`,
  every exit 0, equal before and after; `plan.md` SHA-256 `c4813bb0…c36c`
  equal before and after.
- Review: `dev-reviewer`, role `review-deep`, requested `opus`/`xhigh`, in
  the background. Its report came as a hand-back message before its task
  notification; the `<task-id>` of the notification equals the agent ID of
  the harness line of the dispatch result. After the notification:
  read-back `python3 -I ${CLAUDE_SKILL_DIR}/../dev-core/scripts/model_effort_readback.py subagent --floor review-scan --projects-dir <DIR> --agent-id <ID> --expect-model opus --expect-effort xhigh`
  -> `PASS model=opus tier=3 effort=xhigh expected=opus/xhigh expected_tier=3 floor=review-scan`, exit 0.
  Effective: `unknown`.
- Side effects, reported by the reviewer: `git status` and `git diff
  --stat` without `--no-optional-locks` can refresh the stat cache of the
  index; no staged entry changed (CB-4 values above). It did not run
  `git write-tree`.
- The reviewer did not run the tests, `scripts/validate.sh` or the search
  list (the brief did not list them); it read the diff for co-change rules
  1 and 2. The main session ran them (plan, Verification).
- The finding texts below are the main agent's summary of the report
  (data, R-AUTH-1).

## Verdicts on the fixes of round 1

| Item | Verdict |
| --- | --- |
| IR1-S-01, card I128-IR1-C1 (a) | fixed; the rule sentence says option (a) and no more; each record that lists the decision quotes 「IR1-C1 a」 (see IR2-01 for the plan record) |
| IR1-S-02 | fixed |
| IR1-S-03 | fixed; no rule of the pack stops a session's work on the values that the main agent reads |
| IR1-S-04 | fixed; no bare `#41` in the new words of the change (see IR2-02 for the plan record) |
| IR1-D-01 | fixed; no other place says that the R-DEL-2 sentences on required reviews apply to the review of `dev-retro` |
| IR1-D-02, IR1-D-03 | fixed |
| Other fixes of round 1 | fixed; the tell "at the latest when it asks the user to confirm the session (REQ-017)" is the same as or earlier than "before such a session starts" (a tightening) |
| New defects of the fix round | none in rule text or tests; two NITs in records |

## Findings and dispositions

| ID | Severity | Summary | Class | Disposition |
| --- | --- | --- | --- | --- |
| IR2-01 | NIT | The plan's verification record says that the R-DEL-2 sentence quotes 「IR1-C1 a」; it names only the card (rule text holds no quotes). The Decisions section of the plan has no row for card I128-IR1-C1 | necessary fix | fixed: the record names the places that quote the answer and says that the rule sentence names only the card; the Decisions section gets the quote and the row |
| IR2-02 | NIT | The plan's verification record says that each non-full `#41` in the added lines is in a code span or test code (6 lines). The FU-067 row is an added line (this change edits it) and has 5 bare `#41` of the Issue #126 note at the base | necessary fix | fixed: the record gives the FU-067 row as the one exception, with its reason; the check ran again on the final index (plan) |

Residual risks of the report and their dispositions:

1. `skills/dev-retro/SKILL.md` calls its step 5 review "a deep review of the
   `dev-review` mode table", and `readback-gate.md` lists required reviews
   as "routine, deep or security"; read together, this can make an agent
   take it as a required review. `readback-gate.md` excludes it by name, so
   this is a risk of misreading only. No change: `dev-retro` is on the
   non-edit list (card I128-R2-C1 (a)).
2. `events.jsonl` seq 3 records an older SHA-256 of
   `reviews/design-round-2.md`. Fixed by a note in the plan.
3. The planned text of new sentence 4 in the plan is the text before the
   fix round, and the IR1-S-02 note of `design-round-2.md` said "this
   paragraph" for the paragraph after it. Fixed: a note after the planned
   text, and the note names "the next paragraph".
4. When FU-067 adds a session mode to the read-back script, that script is
   "another command" for the sentence of card I128-IR1-C1 (a), so FU-067
   needs a decision that changes that sentence. No change now; FU-067 is
   the place of that work.
5. The fix round changes the boundary of what the main agent may read of
   another session (it only tightens it). The security review of round 1
   covered the whole change; this narrow confirmation was a deep review. No
   security reviewer checked the fix round as a review; the R-REV-9 commit
   scan, the push scan and the PR text scan check what is published, and
   the orchestrator session runs the Security Diff Scan of base..head
   before the merge.
6. Not verified by the reviewer: the test, `validate.sh`, sentence
   comparison and non-edit results of the plan; the user's answer in
   `cards-4.md` (data); the real behavior of the host's session tool.
7. The brief did not list the Core review criteria files, so the reviewer
   did not check the fix round against Core contracts item by item.

## Lesson candidates

- Counts and "which places quote X" claims in a verification record come
  from a fixed-string command on the final index after all records of the
  round are staged, not from reading (IR2-01, IR2-02; one time each).
- When a fix round changes an evidence file whose SHA-256 a graph event
  records, the plan says so (Issue #126 `design-round-3.md`, Issue #128
  `design-round-2.md`; two times).
