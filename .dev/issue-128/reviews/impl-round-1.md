# Issue #128 implementation review, round 1

Written per ASD-STE100 principles; full conformance not verified.

## Binding

- Target: the staged index against the base
  `fcea1a8ac1e96a1f7438a635012b5de65fc133dc` (HEAD = base), index tree
  `155ecad5e268b043ebdb7eacde9642d9c24e37e8`, 29 files. SHA-256 of `git
  --no-replace-objects diff --cached --binary --no-ext-diff --no-textconv
  <base>`: `14e9a177…a985`.
- Checks before and after (same Bash command as the CB-4 commands): reviewer
  acceptance check `PASS`, exit 0, both times. CB-4: HEAD `fcea1a8…`,
  status hash `713212e2…d1cd`, diff hash `14e9a177…a985`, every exit 0,
  equal before and after; `plan.md` SHA-256 `c53c6c65…4c771` equal before
  and after; the index tree is `155ecad5…` after both reviews.
- Deep review: `dev-reviewer`, role `review-deep`, requested `opus`/`xhigh`.
  Read-back: `python3 -I ${CLAUDE_SKILL_DIR}/../dev-core/scripts/model_effort_readback.py subagent --floor review-scan --projects-dir <DIR> --agent-id <ID> --expect-model opus --expect-effort xhigh`
  -> `PASS model=opus tier=3 effort=xhigh expected=opus/xhigh expected_tier=3 floor=review-scan`, exit 0.
  Effective: `unknown`.
- Security review: `dev-security-reviewer`, role `review-security`,
  requested `opus`/`xhigh`. Read-back: the same call form -> `PASS
  model=opus tier=3 effort=xhigh expected=opus/xhigh expected_tier=3
  floor=review-scan`, exit 0. Effective: `unknown`.
- Both ran in the background. The finish of each is its task notification;
  its `<task-id>` equals the agent ID of the harness line of the dispatch
  result. Each report came as a hand-back message before the notification;
  the read-back ran after the notification.
- Side effect, reported by both reviewers: each ran `git write-tree` once
  to confirm the tree ID. It can write a tree object and the cache-tree of
  the index; no staged entry, ref or file changed (CB-4 values above).
- The finding texts below are the main agent's summary of the two reports
  (data, R-AUTH-1).

## Findings and dispositions

| ID | Severity | Summary | Class | Disposition |
| --- | --- | --- | --- | --- |
| IR1-S-01 | REQ-GAP | New sentence 4 lets the main agent read a started session's model and effort with the host's session tool, but does not say "only with that tool, never with another command or tool"; the two privacy limits bind only the output of that tool. Option (a) of card I128-R2-C2 had "no other command or tool"; the user's change named the session tool only | needs human decision | card I128-IR1-C1 (`cards-4.md`) |
| IR1-S-02 | NIT | `reviews/design-round-2.md` (residual risks) and the plan ("Conditions not kept: none") still describe the session sentence of card I128-R2-C2 before the user changed it | necessary fix | after card I128-IR1-C1: a note in both records |
| IR1-S-03 | NIT | "no rule stops a session's work on these values" is not true as written: the started session's own floor check stops its work under the floor. The deep review adds that "no rule" can read as wider than the pack, against the dev-core header | necessary fix | fixed: "no rule of this pack stops a session's work on the values that the main agent reads" |
| IR1-S-04 | NIT | 23 bare references `#41` in the new records of `.dev/issue-128/`; in this repository a bare `#41` is another item | necessary fix | fixed: the full form `jeffery777/engineering-workflow-core#41`, or a code span where the text names the literal test string; a note in `cards-1.md` and `cards-2.md` |
| IR1-D-01 | NIT | DL-046 and the D-029 PR-3 supplement (zh and en) still say that the R-DEL-2 sentences on required reviews apply to the review of `dev-retro`; card I128-R2-C1 (a) puts it in the other set | necessary fix | fixed: an Issue #128 note at each place; the search list gets `dev-retro` |
| IR1-D-02 | NIT | `CHANGELOG.md` `[Unreleased]` and the FU-067 note name card decisions of this change without the user's words (co-change rule 2) | worth improving | fixed: the quotes are added |
| IR1-D-03 | NIT | The FU-067 trigger cell has no boundary between the old list and the added list; "the next `strict` Issue after Issue #123 is merged" can read as the merge of the next Issue | worth improving | fixed: a period ends the old list; "after Issue #123 is merged, the next `strict` Issue starts" |

Other fixes from the reports, inside the requirements (R-REV-4):

- New sentence 4 gives the kind `read failed or restricted` for a session
  tool read that fails or that the host restricts (security residual risk;
  the kinds of card I128-C1 (a)).
- The tell of new sentence 4 comes at the latest with the question of
  REQ-017 that confirms the session (security residual risk; deep residual
  risk on the `dev-continue` offer). The basis is DR2-S-02.
- `task-brief.md`: "(R-DEL-2)" was given twice in one sentence; the inner
  one is removed. `dev-continue`: one short line is re-wrapped.

## Residual risks named by the reports (no change)

- The session part relaxes Core under the reading of DL-052; the user
  accepted it by name (card I128-C3 (a)). The merge card cites that
  acceptance.
- M13 covers a work-floor finding only until the node is complete.
- The `light` re-run sentence (M36) and the stop of a failed read-back are
  restored word for word from before Issue #104.
- The session tool value can be the requested value only (Core case 40-F);
  the effective value stays `unknown`.
- The tests check that sentences are present, not where they are; the
  negative tests find only the exact phrases; the `#41` test does not find
  another form of the reference.
- Each `haiku` or `sonnet` explore gives `WARN`, which the main agent puts
  into its reply each time (FU-060).
- The README cases that stop (the read-back script run by its path) now
  apply to every subagent dispatch.
- Text that acts against the gate on purpose is outside the threat model
  (FU-051, FU-054, FU-055).

## Lesson candidates (from the reports; not adopted here)

- When a change moves a named item from one set to another, the search
  list holds the name of that item (IR1-D-01, DR2-D-01; two events).
- When the user changes only part of an option, the plan lists each part of
  the option as kept, changed or removed (IR1-S-01, IR1-S-02; one event).
- The search list holds the bare form of a reference to another
  repository (IR1-S-04; one event).
