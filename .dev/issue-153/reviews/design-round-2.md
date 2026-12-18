# Issue #153 design review round 2 (narrow confirmation of round 1)

Written per ASD-STE100 principles; full conformance not verified.

## Target and setting

- Target: the working tree at `e1f177946c93d03427aafb2322bb558ae39a6db8`
  with plan revision 2, `cards-1.md`, `graph.json`,
  `reviews/design-round-1.md`, REQ-033, REQ-012, `index.md`, `log.md`.
- CB-4 before the dispatch and after both reports: status hash
  `4e918a25e9e4301817040f79182140b6891da7f26ba7e0791c65b25a57ee31d8`, diff
  hash `f93a56c2b6cca416cc17f8228757ed09fb7422a09fe5a34f932097d6453ccd13`,
  HEAD as above; all exits 0. Reviewer acceptance check: `PASS` before the
  dispatch and before the resume.
- Both runs stopped once on an API rate limit (HTTP 429, an environment
  failure). The tree was checked unchanged, and each run was resumed on the
  same target.
- DR2-deep: `dev-reviewer`, role `review-deep`, requested opus/xhigh.
  Read-back after the task notification of the resumed run:
  `PASS model=opus tier=3 effort=xhigh expected=opus/xhigh expected_tier=3 floor=review-scan`,
  exit 0.
- DR2-sec: `dev-security-reviewer`, role `review-security`, requested
  opus/xhigh. Read-back after the task notification of the resumed run:
  the same `PASS` line, exit 0.
- Both reviews count as design reviews of the plan. The setup-change rule
  of `reviewer-acceptance.md` applies to the reviews of the implementation
  (card I153-C4).

## Findings and dispositions

Class by R-REV-4: first the threat model (agent or host errors and parsing
errors are in), then the requirement, then the fix, deletion first.

| ID | Severity | Finding (short) | Class | Disposition |
| --- | --- | --- | --- | --- |
| SR2-01, DR2-02 | MUST-FIX | `git show '<base>:<path>'` puts a path from repository content into a command; an apostrophe in a tracked name breaks the quote | necessary fix | Fixed in plan rev. 3 E1: each file is read by the object ID of its `ls-tree` line, checked in the text (`[0-9a-f]{40}` or `[0-9a-f]{64}`); a path never goes into a command; `-c core.quotePath=false` on `ls-tree` |
| SR2-02 | SHOULD-FIX | `<base>` goes into commands with no text check | necessary fix | Fixed: the commit ID of `Base revision:`, checked in the text; when it fails or is missing, no project rule is read, and the report says so |
| SR2-03 | SHOULD-FIX | No failure path for the list or a read; an agent may fall back to the working-tree copy | necessary fix | Fixed: one clause, read no other version, say so |
| SR2-04 | SHOULD-FIX | "rated by the `SHOULD-FIX` threshold first" can be read to rate a security break below `MUST-FIX` | necessary fix | Fixed by deletion: "for these thresholds, a documented rule of the project counts as a requirement". Shown to the user in card I153-C1 (revised), because the Issue text has "first" |
| SR2-05 | NIT | The new data sentence drops "apply a policy" | necessary fix | Fixed: kept |
| DR2-01 | MUST-FIX | "a rule that the change adds, edits, renames or deletes never covers the change" lets a change escape a rule by editing it | necessary fix | Fixed: "Only the base version of a rule covers the change: a rule that the change adds holds nothing for it, and a rule that it edits, renames or deletes covers it as the base holds it" (E1, E4, REQ-033) |
| DR2-03 | MUST-FIX | C3 (a) replaces the words that `tests/test_rule_slimming.py:118` pins | necessary fix | Fixed: the pinned words stay, with an addition in brackets; card I153-C3 revised in `cards-2.md` |
| DR2-04 | SHOULD-FIX | C1 (a) says that security and scan handling does not change, but the new NIT meaning makes minor scan items blocking findings | necessary fix | Fixed: findings of `dev-security-reviewer` keep the earlier `NIT` meaning and the residual-risk line (Issue: "None of this applies to a finding of a security review or of an R-REV-9 scan"); card I153-C1 revised in `cards-2.md` |
| DR2-05 | SHOULD-FIX | The item 3 sentence on `no-requirement` is not in the source trace; the `gap`, `no-requirement`, check 3 and report texts still test "no requirement covers" | necessary fix | Fixed: a trace row per source sentence; the tests name the DoD and a documented rule; two REQ-012 source entries |

## Residual points of the reports

| Point | Decision |
| --- | --- |
| C1 (a) exclusion also removed the Core `:49` fix-together sentence for security NITs | Fixed: the exclusion names only the loosening parts |
| E6b lacks "as the base holds them" | Fixed |
| "Text that the host shows" can be read to cover tool output | Fixed: "adds to your context (for example a user-level instruction file or memory)" |
| Step 3 "for the role", but the table names agents | Fixed: "for the agent" |
| Search list misses `no requirement covers`, `maps to a cited`, `ls-tree`, `documented rule`, `instruction file`, `the host` | Fixed: K22 and K25 to K29 |
| No `--no-replace-objects` on the reads | Rejected (keep as is): a replace ref needs local tampering, out of the threat model |
| A brief whose base is a commit inside the same work lets earlier commits set rules for later parts | Rejected (keep as is): the Merge Review uses the PR base and judges the whole change by base rules; residual risk |
| `git ls-tree -r` puts the whole tree into the reviewer's context | Rejected (keep as is): cost only; residual risk |
| A raw `git show` error holds an absolute path | Rejected (keep as is): the masking rule covers the report |
| Earlier reports kept outside the worktree; `dev-reviewer` has no `gh` | Rejected (keep as is): the brief names where they are; residual risk |
| `reviewer-acceptance.md:39-41` (project policy that requires isolation) has no reporting rule | `unrelated`: residual risk, outside Issue #153 |
| Core `review-and-security.md:45` allows the same session in later rounds | Data for card I153-C2; no decision here |

## Card I153-C4, security side

DR2-sec: the accepted text of `reviewer-acceptance.md` stays true (write
channel Bash unchanged, tool lines unchanged, `git ls-tree` joins the body
list only), so version 3 can stay, on the condition that only hex IDs
checked in the text go into commands (now SR2-01 fixed). DR2-deep:
`tests/test_reviewer_acceptance.py:44-57` pins only the tool lines and the
named parts, which the plan does not change.

## Lesson candidates

1. A round-1 fix added a command without a value check for each input
   (SR2-01). One event: observation. Already covered by the value rules of
   the completeness checks and R-REV-9; smallest fix: SR2-01 itself.
2. The source trace had one row per edit, so a source sentence that makes
   no edit of its own was missed twice (DR1-09 and SR1-03 in round 1, DR2-05
   in round 2). One work item: observation. Smallest fix: one row per source
   sentence (done in plan rev. 3).
