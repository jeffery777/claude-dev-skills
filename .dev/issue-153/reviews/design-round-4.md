# Issue #153 design review round 4 (narrow: plan revision 5)

Written per ASD-STE100 principles; full conformance not verified.

## Target and setting

- Target: the working tree at `e1f177946c93d03427aafb2322bb558ae39a6db8`
  with plan revision 5, `trial-1.md` (part 1), `cards-1.md` to
  `cards-5.md`, REQ-033 (revision 5), `index.md`, `log.md`, `graph.json`.
- Reviewer acceptance check before the dispatch: `PASS`. CB-4 before the
  dispatch and after both reports: HEAD as above, status hash
  `b1116649b48fb7bd855abedd0654c2e396e5ec4a1b750d16a9955a815f7b6638`, diff
  hash `c400d9d4190d127760323367d3efcb2e6a66388739a6803ddf9fc087011ee17e`,
  all exit 0.
- Briefs: every field of `task-brief.md`, with "Requested model/effort",
  "Why this model/effort" and "Authority" (the gap of round 3 is closed).
- `dev-reviewer`, role `review-deep`, and `dev-security-reviewer`, role
  `review-security`, both opus/xhigh. Read-back of each after its task
  notification: `PASS model=opus tier=3 effort=xhigh expected=opus/xhigh
  expected_tier=3 floor=review-scan`, exit 0.
- Earlier verdicts were not reused.

## Findings and classes

Duplicates are joined. "Orch." marks a point that the orchestrator relayed
(2026-12-18) and this session checked on the fixture (`trial-1.md` H1 to
H5). Classification order: threat model (agent, host and parse errors),
then requirement (REQ-033), then fix; deletion first.

| ID | Sources | Severity | Finding (short) | Class | Planned disposition |
| --- | --- | --- | --- | --- | --- |
| X1 | DR4-01, SR4-01, Orch. H1 | MUST-FIX | `ls-tree` paths resolve from the shell folder; a name with `/`, `.` or `..` passes the value rule; both agents get the same wrong answer, exit 0 | host and agent error, REQ-033 source check | fix (form depends on card I153-C6) |
| X2 | DR4-02, SR4-02, DR4-08, S-a | MUST-FIX | the source check compares the field with itself; its base and changed paths are not tied to the review target; no rule for a brief without the field | agent error, REQ-033 "base judges", no self-exemption | fix: the field's base is the base of the whole change (also in fix rounds, narrow confirmations and the Merge Review); changed paths come from the reviewer's own diff (`--no-renames`, and untracked files in a working-tree review); a missing field, path or level is a finding; a dispatch that does not go through `dev-review` (`dev-retro`) states it as a limit |
| X3 | DR4-03, Orch. H3-H4 | SHOULD-FIX | a pathspec that is a folder prefix of another opens that folder; `.claude` and `.claude/CLAUDE.md` overlap | host behavior, REQ-033 | fix: one-part names only; `.claude` is a level of its own |
| X4 | DR4-04, SR4-04 (c) | SHOULD-FIX | a rule file larger than the host output limit cannot be read in full under "blob ID only" | host limit, REQ-033 "unreadable rule is a finding" | depends on card I153-C6 |
| X5 | DR4-05 | SHOULD-FIX | the severity sentence is circular: a project rule is "another valid project requirement", and an unmet requirement is a Core blocker | REQ-033 severity point | fix: "a break alone is not a Core blocker; it is `MUST-FIX` only when its impact is a security, data-loss, authorization or integrity failure, or a `REQ-…` acceptance or the DoD is not met" |
| X6 | DR4-06, SR4-04 (a), S-j | SHOULD-FIX | a document that a verified instruction file requires for the work, absent from the field and not a limit, is not a finding | agent error, Issue Cause 1 | fix: it is a finding; a document that a required document requires is required too (cost: more reads; priority of fewer misses) |
| X7 | DR4-07 | SHOULD-FIX | a file in another folder whose stated scope covers a changed path is never found; REQ-033 says more than the design does | record only (the risk is in card I153-C5) | fix: state the limit in REQ-033 and in the trace row |
| X8 | SR4-03, S-i | SHOULD-FIX | a limit with a disposition is skipped with no check of its reason | agent error | fix: the reviewer confirms each limit's reason from its own checks; a limit it cannot confirm, or one that covers a level of a changed path, is a finding |
| X9 | SR4-04 (b) | SHOULD-FIX | how a relative reference resolves is not stated | agent error | fix: it resolves from the folder of the file that holds it, and the requiring `path:line` must name that path |
| X10 | DR4-09 | SHOULD-FIX | trace rows missing: Issue item 4, the source of 2026-12-17 | dev-plan step 2 | fix: two rows; build the trace from the `sources` list entry by entry |
| X11 | DR4-10 | SCOPE-CREEP | "this allows no reuse of a reviewer" sets a reuse policy, a non-goal | no requirement | delete in E6 and REQ-033 |
| X12 | DR4-11 | NIT | the search list has no translated strings (README zh) | dev-plan step 6 | fix: add the zh strings |
| X13 | SR4-05 | NIT | the "complete" version-3 list in card I153-C4 omits one item | record | fix: one note in REQ-033 Notes; the C4 answer stands (same item in versions 3 and 4) |
| X14 | S-b | (doubt) | non-ASCII names are quoted without `-c core.quotePath=false` | parse error | fix: add it (as the other pack forms do) |
| X15 | S-d, S-e | (doubt) | `.claude/CLAUDE.md` belongs to the top folder; the form for the last level (no next folder) is not stated | wording | fix |
| X16 | S-g | (doubt) | DL-060 is a tightening and also lets a non-mechanism change map to a project rule | record | fix: DL-060 records both directions |
| X17 | S-l | (doubt) | `graph.json` objective lists REQ-012, which does not change | record | no change: the cancelled node B cites REQ-012, and `graph.py validate` needs it in the objective (`UNKNOWN_REQUIREMENT` without it) |

Residual risk, not fixed here, with reasons:

- S-c: the closed list may miss other files that the host loads (for
  example a rules folder or an override file). Unverified; a later Issue
  if the host loads them.
- Partial clones (SR4 residual): a read can fetch a missing object.
  `--no-lazy-fetch` fails on older Git, so every check there would fail;
  recorded as a residual risk.
- `git show` on a verified blob line: `git cat-file blob` refuses objects
  that are not blobs and runs no diff machinery; adopted in the fix.
- S-m (isolation policy in a project file), S-k (`dev-implement` writer
  side), S-n (`review-report.md:92`, pre-existing, Issue #142): out of
  scope; follow-up candidates.
- CB-5 open items 1 to 5 of SR4: unchanged by this change; the accepted
  text of version 4 marks "authorize no command" as an instruction only.

## R-VER-2

The gather and check procedure had new `MUST-FIX` findings in rounds 3
and 4. The re-evaluation (R-RIG-4):

- Spec and acceptance: REQ-033 holds; X2, X5, X7 and X11 correct its text
  inside the user's decisions; no requirement is added or loosened.
- Approach: each round found a new Git or host edge (output limit, pathspec
  magic, shell folder, prefix overlap, file size) in a procedure of prose
  commands that two agents must type the same way. A deterministic script
  with tests would remove that class; it is a different method.
- With `MUST-FIX` findings open, R-VER-2 stops for the user: card I153-C6
  (`cards-6.md`, revised in `cards-7.md`). The safe work that holds under both options is recorded
  above; plan revision 6 follows the answer.

## Lesson candidates

- Trial a command procedure with different shell folders, every literal
  form, and the largest output that each command can give in a subagent
  (rounds 3 and 4).
- Build the source trace from the `sources` list entry by entry (DR3-09,
  DR4-09).
