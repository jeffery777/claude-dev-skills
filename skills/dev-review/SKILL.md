---
name: dev-review
description: Independent read-only review of code, docs or mixed changes - routine, deep, or security - with stable finding IDs, requirement relations, severities including SCOPE-CREEP and REQ-GAP, and dispositions. Use for review requests and for the Review-and-Fix stage of standard or strict work.
allowed-tools:
  - Read(/${CLAUDE_PLUGIN_ROOT}/skills/**)
  - Read(/${CLAUDE_PLUGIN_ROOT}/vendor/engineering-workflow-core/contracts/**)
---

# dev-review

Read `${CLAUDE_SKILL_DIR}/../dev-core/SKILL.md` first, then the Core files that its stage map lists for `dev-review`.
Read, run or copy each file that this skill names with a `${CLAUDE_SKILL_DIR}`
path only with that full absolute path, never with a path relative to the
working directory; when such a path does not resolve or cannot be read, stop
and report it (CB-6).

Review stays read-only unless the user asks for fixes (R-REV-1).

## Choose the mode

| Mode | When | Reviewer |
| --- | --- | --- |
| routine | low or medium risk | `dev-reviewer`, role `review-routine`; at the `light` tier, role `review-routine-light` unless an escalation trigger below applies |
| deep | high or unknown risk, cross-module contracts, packaging, migrations, integrations (R-REV-6) | `dev-reviewer`, role `review-deep` |
| security | trust boundaries, auth, permissions, sensitive data, dependencies, installers (R-REV-7) | `dev-security-reviewer`, role `review-security` |
| commit / push scan | before every commit and every push, and at merge readiness, at any tier (R-REV-9) | `dev-security-reviewer`, role `scan` |

Escalation triggers for `light` routine review (Issue #73, C4). Decide them
before the dispatch from the diff and the plan, and check them again after
the review. When any of them applies, the routine review uses the role
`review-routine`:

1. The R-DEL-2 floor applies: security, a trust boundary or another R-REV-7
   case, data, persistent state, migration, or a public contract.
2. The change touches packaging, installation, CI or dependencies.
3. The change touches more than one module.
4. A finding is disputed: the main agent or the author rejects a finding, or
   two reviews of the same change disagree.
5. The reviewer reports a part of the target that it could not check.

A trigger found after the review re-runs the review at the role
`review-routine` on the same target; the first report and its findings
stay. The brief of a `light` routine review at the role
`review-routine-light` lists triggers 1 to 3 and asks the reviewer to
report, for each of them, whether it holds (card I73-R2-C2 (a)). When the
reviewer reports one, the review re-runs at the role `review-routine`, as
for trigger 5, and the node keeps that role. A report that does not say,
for each of triggers 1 to 3, whether it holds counts as trigger 5: the
review re-runs at the role `review-routine` (card I73-R3-C1 (a)). Once a
trigger applies to a node, every later review round of that node uses the
role `review-routine`, never the role `review-routine-light` again (R-DEL-2:
an escalated setting is never lowered for the rest of the node). The
`standard` and `strict` tiers always use the role `review-routine` for
routine review.

Decide the mode from the actual impact, not the file type (R-REV-7). When unsure, use
the stronger mode. A required security review or scan always uses
`dev-security-reviewer`, never `dev-reviewer` (R-REV-1).

Before the main agent uses a review or a scan, it reads back the
reviewer's recorded model and effort by R-DEL-2 (`dev-core`); a review or
scan that does not count by R-DEL-2 is not the required review or scan.

For a commit / push scan, the target is exactly what will be published: the
staged diff plus the author, committer, message and trailers the commit will
carry, or everything the push sends, or the range and the merge or squash
commit at merge readiness, or the PR or Issue text to be posted (R-REV-9).
Review records are committed or posted too, so both reviewer agents mask any
secret or private identifier they report (R-REV-8).

## Workflow

1. Fix the review target. Record the base and head revisions, or the
   working-tree diff including untracked files (R-REV-6). A review that the
   commit gate uses has the staged candidate as its target (`dev-gate`
   step 1). The main agent stages the commit content first, gives HEAD and
   the staged hash in the brief, and lists the unstaged changes and the
   untracked files apart, as not in the target. The main agent takes the
   staged hash and the CB-4 values, each with its exit-status check, before
   and after the review (a resume included); when the staged hash differs,
   the review is not a review of the candidate: report it and keep its
   record (R-REV-6). Apart from staging the commit content, nobody stages a
   file or changes the working tree to bind or read a target. The brief
   tells the reviewer to read a staged file by the full blob ID that
   `git --no-replace-objects diff --cached --raw --no-abbrev --no-relative --ignore-submodules=none`
   gives for it, with `git --no-replace-objects show <blob ID>` after a
   check in the text that the ID matches `[0-9a-f]{40}` or `[0-9a-f]{64}`,
   because Read, Grep and Glob show the working-tree copy; and to read an
   untracked file with Read. Note the scope, DoD and requirement IDs.
2. Gather the context the reviewer needs: requirement files, the plan or graph
   node, and the verification output. When `dev-plan` step 2 requires a
   source trace (a spec or REQ from a user decision), the brief tells the
   reviewer to check it: a missing trace, or a condition of the user's
   words dropped without a reason, is a finding.
   For a routine (including light), deep or separate security review,
   follow `${CLAUDE_SKILL_DIR}/references/project-rules.md` before dispatch.
   The main agent gathers the rules. The reviewer independently rebuilds
   the list and reads all required pages before tests. In security mode
   apply only security-related rules. In an R-REV-9 scan never run the
   project rule tool or use project rules, even in a combined dispatch.

   For routine and deep reviews, including Merge Reviews, the main agent
   fills Tool evidence when the target is bound. Apply R-REV-8, R-CAP-3
   and R-EXH-3. Check each source, including CI and worker results.
   A receipt alone is insufficient. Verify the job definition as well as
   its result when the change edits CI. Compare the stage, committed and
   local changes, actual file bytes, effective configuration, dependencies,
   tool version, arguments,
   environment and result. Compare with index or commit blobs as applicable.
   Use read-only comparisons without filters, external diffs or index writes.
   For packaged settings check the package version and actual content.
   Recheck affected evidence on change. Give no credit for weaker checks
   than the base, uncertain matches, empty selections or unfinished rules.
   Keep failures visible. The main agent verifies gaps when safe.
   Keep the command rule of the brief. When it excludes a command, give
   a masked evidence locator and the verified invocation details as data
   without copying the command. If the reviewer cannot verify them, leave
   that coverage unverified. No change to independent project rule checks.

   For a Merge Review only, prepare earlier reports of the same work by
   `${CLAUDE_SKILL_DIR}/references/earlier-reports.md`. Apply its comparison
   and coverage steps before dispatch or resume and after hand-back.
   Never include this intake in an R-REV-9 scan.

   The brief of an implementation review and of a fix round review (not
   of an R-REV-9 scan) gives the completeness checks of the plan: the
   search list and the co-change rules with their commands in the forms of
   `dev-plan` step 6, and only the values come from the plan (Issue #101).
   The reviewer checks each value by the value rule; when its target is staged, it runs the
   commands on the index and compares them with the outputs in the plan, if
   the plan has any; it always checks co-change rule 1 by reading the diff
   that it reviews (for a fix round, the fix diff), and on a cumulative
   diff its report says that it cannot tell the rounds apart and that
   this item does not count as passed.
   The Merge Review lists the commits with
   `git --no-replace-objects rev-list --reverse '<base ID>..<head ID>'` and
   runs co-change rule 1 on each commit, with
   `'<commit ID>^1' '<commit ID>'` in place of `--cached`; it reads a merge
   commit by hand, and the report says so. The search list runs on the head
   with
   `git --no-replace-objects --literal-pathspecs -c core.quotePath=false grep -c -F -i -e '<string>' '<head ID>' --`.
   When GitNexus is available, add
   `gitnexus detect-changes` to map the hunks to affected symbols and flows,
   and label it advisory (CB-3).
3. Dispatch the reviewer subagent with a brief from
   `${CLAUDE_SKILL_DIR}/../dev-deliver/references/task-brief.md` (R-DEL-1).
   Its Core review criteria are the files that the subagent table of the
   `dev-core` stage map names for the agent, by the rules of that field; its
   facts given and sources to read first come from step 2 and from the
   references of the mode. Every review request to a reviewer subagent of
   this session follows that template, whatever channel carries it, and
   carries every field that applies; a field that does not apply says
   `none`. A request that is not a new dispatch is a resume of the dispatch
   that it continues (`${CLAUDE_SKILL_DIR}/../dev-core/references/readback-gate.md`):
   its model and effort fields name that dispatch, the check of R-REV-1 runs
   before it and the CB-4 commands run before and after it, as for a
   dispatch, and whether it counts follows `readback-gate.md`. The reviewer
   returns the receipt of the template, and its Findings are the report in the output
   format named below. A scan keeps the scope of R-REV-9, and the native
   option below keeps its own rules. Pass the model
   and the effort in the dispatch call; the values of
   that call are the expected values of the read-back (R-DEL-2). Give the target, the
   context paths, the mode, and the output format in
   `${CLAUDE_SKILL_DIR}/references/review-report.md`. Never review your own
   change as the required reviewer (R-REV-1). The brief tells the reviewer to look for
   problems beyond the requirements, to give every finding a
   `requirement_relation`, and to rate severity by the R-REV-3 thresholds
   for its mode. Include those thresholds in the brief.
   - Native option (D-005): `/code-review` and `/security-review` can be the
     primary review pass. Run it in a context that did not write the change,
     for example a fresh subagent; when the author's own session runs it, it
     is not the independent review. Map its findings into the report format
     below, run the requirement-trace and SCOPE-CREEP pass through
     `dev-reviewer` (never yourself as the author), and record which tool ran
     and in which context. A native pass in a subagent is read back by
     R-DEL-2 and is the primary pass only when it counts; a native pass that
     does not run in a subagent of this session never counts (`dev-core`). A native pass that runs in a context with write
     tools is an extra pass only; the required review still needs
     `dev-reviewer` (`dev-security-reviewer` for a security review or scan), and without them the work
     stops at the gate (R-REV-1, CB-4).
4. Read the report back. After the review has finished, read back the
   reviewer's model and effort by R-DEL-2 (`dev-core`) and fill in `recorded` and the Read-back line from its result. Check that each finding has a file and line and
   evidence (R-REV-2). Mark claims you could not reproduce as unverified.
5. Assign IDs (`F-001`, …). Before any fix, classify each finding and
   propose a disposition (R-REV-3, R-REV-4). Raise each `REQ-GAP` and each
   Needs Human Decision as a decision card
   (`${CLAUDE_SKILL_DIR}/references/decision-card.md`); do not fix a
   `REQ-GAP` in the same round (R-REV-3, R-AUTH-6). Save the report to
   `.dev/<objective-id>/reviews/<round>.md` for standard and strict work.
   When the main session does this itself for work under the R-DEL-2 floor,
   the floor check of R-DEL-2 applies (`dev-core`).
   Once a PR exists, store the records of a review of its head by
   R-EXH-3.
   For NITs of routine and deep reviews:
   - After the review, the main agent checks for a repeat of a NIT in
     the same work. Never reuse a verdict or suppress a finding. Verify
     the cited lines, basis and impact. When all are unchanged, map the
     same NIT to its earlier ID and keep its recorded disposition, with
     one exception. If a NIT marked `Fixed` recurs, verify the fix and
     its evidence again (R-REV-3). Reassess the finding if the fix no
     longer holds or the lines, basis or impact changed.
   - Keep each ID, class and disposition in the review and gate records.
     NITs of one review may share a disposition and reason when the same
     rationale applies. Keep all evidence required by R-REV-3 for each ID.
     For `Rejected` (class `keep as is`), give the source and reason.
   - When the round needs a fix, also fix the NITs you can safely address
     within the authorized scope. Other NITs need a disposition but no
     separate fix round. After a complete Merge Review of the head, never
     create a new head for NITs alone unless the user asks.
6. When fixes follow, apply them with `dev-implement` or `dev-docs`, then
   re-review proportionally (R-REV-4). Before the main session fixes a node
   under the R-DEL-2 floor itself, the floor check of `dev-deliver` step 2
   runs first. Before a push, an independent
   reviewer confirms the fixes in a narrow review. Apply the re-assessment
   and the re-evaluation of R-VER-2. For the complete review of a new head,
   `dev-gate` step 3 gives the forms `full` and `fix-delta`.

## Output

The report format in `${CLAUDE_SKILL_DIR}/references/review-report.md`. Findings come first (R-REV-2).
