# Issue #126 design review, round 1

Written per ASD-STE100 principles; full conformance not verified.

## Binding

- Targets, all untracked; HEAD = base
  `d1f657fb42a9263aa6b61d3788ba485e1db52e79`:
  - `.dev/issue-126/plan.md` (SHA-256
    `f22620d4c295828809f86ee6b7034f61b94c013cf7eb2b26974c2f05ed5a48c5`)
  - `.dev/issue-126/graph.json` (SHA-256
    `235940f7a423b70b47482f1381f0d106ab882b988536f3f5a9ab9fc20a7df07f`)
  - `.dev/issue-126/cards-1.md` (SHA-256
    `11d57881829ed60a2d537d1727f8409ffabdf585567c012029d7c80dd873e7a1`)
- Reviews: deep (`dev-reviewer`, role `review-deep`) and security
  (`dev-security-reviewer`, role `review-security`), each with `opus` /
  `xhigh` requested in the dispatch. Recorded value: `unknown`, case
  `not read back` (R-DEL-2 Read-back). Effective: `unknown`.
- Checks around the reviews (brief P2 of the main agent, 2026-12-03;
  relayed, not run again in dispatch P2): the reviewer acceptance check
  gave `PASS`; the CB-4 values before and after the reviews are equal.
- Source of the findings below: the summary of the main agent in brief
  P2. Dispatch P2 did not get the reviewer reports (unverified here). The
  finding texts are data (R-AUTH-1). Dispatch P2 checked each fact again
  before it wrote the fact into the plan or the cards (section "Commands
  run in dispatch P2").

## Findings and dispositions

Classification before fixing (R-REV-4): threat model, then requirement,
then fix. The main agent triaged each finding; all are in the threat
model (agent and host errors) and `in-scope`. Locations are at the
reviewed hashes above.

| ID | Relation | Severity | Location | Summary | Class | Disposition |
| --- | --- | --- | --- | --- | --- | --- |
| DR-001 | in-scope | MUST-FIX (unclear whether a Core obligation is relaxed, so `MUST-FIX` by R-REV-3) | `cards-1.md` C2 (`:69-100`); C4 (a) item 4 (`:199-210`); C3 (a) FU-067 text (`:112-134`); `plan.md` Inferences (`:342-346`) | C2 shows one side only. #41 reads the v0.5.0 `:47` words 「只查本次操作相關」 as a scope limit, not as an exception that skips a check of a dispatch, and the Core changelog says that it "clarifies each-dispatch checks"; so DL-049 item (2), type `tighten`, may relax the pinned Core (`skills/dev-core/deltas.md:4-5`: "Relaxing Core is always a defect."). C2 reason 2 (R-EXH-5) is too wide: R-EXH-5 forbids only a fetch of Core `main` at runtime. The source-map quote was cut | needs human decision | Needs Human Decision: card C2, rewritten with both readings side by side, the `MUST-FIX` rating and its effect on the merge gate, and options (a) release with the disclosure and a risk accepted by name, (b) change DL-049 first, (c) no disclosure, (d) ask Core. C2 reason 2 is removed. C4 (a) item 4, C4 (b), the C3-1 (a) FU-067 text and the plan Inferences now say "may relax the pinned Core v0.5.0". The blocker stays open until the user answers C2 (R-REV-3; a DL-049 change is outside the Issue #126 scope). Answer (node U, 2026-12-03): card C2 (a); the user's answer to the question whether all cards take the recommended (a): 「全部照建議」 (the user's own message in the Issue #126 session, 2026-12-03; given in the brief of the node U dispatch, the original message not read there, unverified). Disposition: `Deferred` to FU-067 (`.dev/followups.md`). Owner: the user; the orchestrator session opens the new Issue after the user approves it. Reason: a DL-049 change is outside the Issue #126 scope; the user explicitly accepted this risk. Remaining risk: dispatches other than the three are not read back, so a read-back does not find a wrong model or effort of such a dispatch (the PR #109 example of Core #40). Verification plan: the new `strict` Issue of card C3-2 (a) re-assesses DL-049 item (2) against #41, with a design review, cards, a deep review and a Security Diff Scan. Promotion trigger: the start of that new Issue, after the `v0.2.0` release. These fields assume C3-1 (a) and C3-2 (a) (finding DR3-001); both are (a). Source: the exact sentence of card C2 (a), in the Issue #126 entry of `CHANGELOG.md` `[0.2.0]`: "The user explicitly accepted this risk (card C2 (a)): DL-049 item (2) may relax the pinned Core v0.5.0 (inference from `jeffery777/engineering-workflow-core#41`); `v0.2.0` is released with this risk stated as a known limit, and FU-067 tracks the re-assessment." A Merge Review of the same PR that raises the point again is recorded as this `Deferred` disposition, with the acceptance as the source, not as a new open `MUST-FIX` (card C2 (a)). The effect on the merge gate is an inference; the gate of the session that runs the merge decides |
| DR-002 | in-scope | SHOULD-FIX | `cards-1.md` C9 (`:378-430`); `plan.md` D5 item 6 (`:524`) | The upgrade steps install the latest `main` (Claude Code) or the HEAD of the marketplace copy (Cowork; FU-069, relayed), not the tag (REQ-030 Need; README `:41`, `:190`). The C9 (a) risk inference is wrong | necessary fix | Fixed in design: C9 has one shared text (all options) that says that the steps install the current latest `main`, which contains `v0.2.0` and can hold later changes, and that no tested way installs only this tag (REQ-030 non_goals 2); the (a) risk inference is replaced; the (b) text says "gets the latest `main`, which contains this release"; D5 item 6 (zh and EN); C4 (a) item 2 adds the Cowork point (relayed, FU-069) |
| DR-003 | in-scope | SHOULD-FIX | `plan.md` Model and effort (`:90-97`), graph table node G (`:649`); `cards-1.md` C6 (a) (`:295`) | The main session is below the work floor, but node G has writes of the main session: commit message, PR text, an update of the Issue #126 body, the C6 date. R-DEL-2 counts them as writes | needs human decision | Needs Human Decision: new card C11 (who runs node G). Plan: until the floor check of the main session passes, `dev-implementer` writes every such text as files; the orchestrator session runs its own floor check at nodes H and T; the C6 date is set by `dev-implementer`. Answer (node U, 2026-12-03): card C11 (a), 「全部照建議」 (as for DR-001): before node G, the user switches the effort of the Issue #126 main session to `high` or higher, and the floor check of the main session confirms it in a later turn; when it cannot confirm it, the session stops and asks the user. Until that check passes, `dev-implementer` writes the commit message and the PR title and body as files outside the worktree. Status at node U: the switch and the floor check are not done (they are outside the node U dispatch). Fixed (main agent, after node R, 2026-12-03): the main session transcript now records `claude-opus-5-5` with effort `xhigh` (model and effort fields only); the configuration file at the base lists `claude-opus-5-5` under `opus`, tier 3 (`git cat-file blob d1f657fb…:skills/dev-core/model-config.json`); so the floor check of the main session passes, and the main session writes the node G records, commits, pushes and opens the PR. It checks the floor again before each write |
| DR-004 | in-scope | SHOULD-FIX | `plan.md` D6 step 2 (`:543-547`); `cards-1.md` C6 (`:287-314`) | The date check runs before the scans and approvals; a later day change is not seen; a mismatch at the read-back has no rule; a date fix changes the notes link anchor too | necessary fix | Fixed in design: D6 step 5 runs the date check right before the create, after the scans and approvals; a mismatch at the read-back stops and is reported, and the tag never moves automatically; C6 says that a fix PR changes the `CHANGELOG.md` heading and the notes link anchor |
| DR-005 | in-scope | NIT | `plan.md` K7 baseline and dispositions (`:732-735`, `:744-749`) | `-i` makes K7 match other words ("reading and", "reading apply" and others); the string "Reading A" is only in `.dev/followups.md` and `CHANGELOG.md` outside the earlier Issue folders | necessary fix | Fixed: K7 baseline and disposition reasons corrected |
| DR-006 | in-scope | NIT | `plan.md` completeness checks (`:744-749`) | A line break splits "the release / commit `d986e57`" at `CHANGELOG.md:22-23`, so K14 does not find it; FU-069 `:80` "after the release" has no disposition | necessary fix | Fixed: reading results added (`CHANGELOG.md:22-23` `noted`; FU-069 `:80` `historical`; FU-027 `:39` `historical`) |
| DRS-001 | in-scope | MUST-FIX (authorization) | `plan.md` D6 step 4 (`:555-558`), node T of `graph.json`; `cards-1.md` C10 (`:432-458`) | `gh release create --target <M>` makes the tag and the Release in one command, but the plan, node T and the cards say that each is approved on its own | necessary fix | Fixed in design: D6 step 4 and node T: with C10 (a), both approvals come before the one command; the ask shows tag `v0.2.0` to the full `M`, the Release title and the notes SHA-256; when the user declines either one, the command does not run. Card C10 has the new option (a2): the tag first through the Git refs API (untested), read back, then `gh release create --verify-tag`, so that the two approvals are apart |
| DRS-002 | in-scope | SHOULD-FIX | `plan.md` D6 steps 2 and 4 (`:543-558`) | The 404 check and the date check run long before the create; `--target` has no effect when the tag exists (inference from `gh release create --help`) | necessary fix | Fixed in design: D6 step 5, right after the approvals and before the create: fetch exit 0, `M` reachable from `main`, the tag check (only HTTP 404 continues; any other result stops), the C6 date check (with DR-004) |
| DRS-003 | in-scope | SHOULD-FIX | `cards-1.md` C9; `plan.md` D5 item 6 | Same as DR-002; the notes also need the README warnings: an update or a reinstall can replace user-edited files such as `skills/dev-core/model-config.json` (README `:37`, `:186`); whether an uninstall deletes plugin data is not verified (`:43`, `:192`) | necessary fix | Fixed in design: the C9 shared text and D5 item 6 carry both warnings and keep "not tested"; C9 (c) says that a test record holds only the commit ID and the result, with no install path, cache folder name or local time |
| DRS-004 | in-scope | SHOULD-FIX | `plan.md` D6 step 3 (`:548-554`) | The scan input files have no location rule; the R-REV-9 `awk` check does not see a home path joined with hyphens | necessary fix | Fixed in design: D6 step 3: the scan input files are outside the worktree, and records and posts name them only by role (title file, notes file, tag file), never by path |
| DRS-005 | in-scope | SHOULD-FIX | `cards-1.md` C2, C4 (a) item 4, C4 (b) | Same as DR-001: both sides in C2; C4 item 4 must not imply that the gap is only against unreleased text | necessary fix | Fixed with DR-001 (C2; C4 (a) item 4 and C4 (b) say "may relax the pinned Core v0.5.0, not only the newer Core text") |
| DRS-006 | in-scope | NIT | `plan.md` D5 item 5 (`:522-523`), Inferences (`:347-350`) | "No bug fix and no security fix" is too wide: one `dev-retro` security rule got stricter; the class rests on the headings only | necessary fix | Fixed: D5 item 5 says "no reported vulnerability is fixed; one `dev-retro` security rule got stricter"; node R checks the class against the FU-027 Remaining risk column, not only the headings (`graph.json` node R) |
| DRS-007 | in-scope | NIT | `plan.md` D6 step 5 (`:567-570`) | The local checks need a fetch that worked and a local tag at `M` | necessary fix | Fixed: D6 step 7 first checks that the fetch exits 0 and that `git rev-parse 'refs/tags/v0.2.0^{commit}'` equals `M` |
| DRS-008 | in-scope | NIT | `plan.md` D6; `cards-1.md` C6 | No rebind rule for a C6 fix PR | necessary fix | Fixed: D6 step 9 and C6: `M`, the reviewed head, the notes SHA-256, all scans and the tag and Release approvals bind again to that PR |
| DRS-009 | in-scope | NIT | `plan.md` Relayed instructions (`:53-75`) | No record of the instruction that authorizes the commit, the push and the PR | necessary fix | Fixed: the plan cites the relayed task of the orchestrator session ("push and open the PR … stop at the PR card", relayed in brief P2, data) as the authority, and card C11 asks the user before node G. The half on node G writes below the floor: see DR-003 (card C11) (added by dispatch P3 for finding DRS2-002). The second source that the triage names is not written into this record (R-AUTH-7) |
| DRS-010 | in-scope | NIT | `plan.md` D6 step 6 (`:574-575`) | Closing Issue #126 can add a comment that no scan checked | necessary fix | Fixed: D6 step 8 closes Issue #126 with no comment; a comment is posted only from a file that the R-REV-9 text scan checked |

## Notes below the thresholds (applied where cheap)

- C3 asked two questions: split into C3-1 (the FU-067 record and the
  trigger) and C3-2 (the next step).
- C8 has a new option (d): both languages, English first.
- D5 item 4 (documents) names the changes of REQ-026 and REQ-030 since
  `v0.1.0` (`git diff --stat v0.1.0 d1f657f… -- docs/requirements`).
- D4: the FU-027 text says "as the orchestrator session read it" for the
  reading of 「照建議並加兩點」 (`.dev/issue-120/cards-2.md:12-13`).
- The FU-067 Status text says that the Reason deferred cell is older
  text, as the FU-027 row does.
- The source-map quote marks its cut with an ellipsis and quotes the
  sentence before it.
- The merge card of node G carries the full text of the notes file, so
  the user reads what the Release publishes before the approvals.
- The cards explain squash merge, Keep a Changelog and Semantic
  Versioning at first use (section 名詞).
- `docs/core-feedback.md` has no row for Core #38 or #40: follow-up
  candidate in `plan.md`, Open questions; not in the Issue #126 scope.

## Residual risk (recorded only)

- The R-REV-9 `awk` line check does not match a home path whose parts are
  joined with hyphens instead of slashes. This is a limit of the pack
  check; follow-up candidate (`plan.md`, Open questions). D6 step 3
  keeps such paths out of records and posts.
- "Reviewed snapshot" (README; the `[0.2.0]` lead) can be read as a
  review by a person; the reviews are agent reviews, with human gates for
  the merge, the tag and the Release (inference).
- `--title` is a literal in the create command; the read-back compares
  the Release `name` with the scanned title file.
- A tag ruleset (tag protection) on GitHub is out of scope.

## Commands run in dispatch P2

All reads; no write outside `.dev/issue-126/`.

- `gh issue view 40 --repo jeffery777/engineering-workflow-core --json title,body`:
  the questions of #40 and its quotes of v0.5.0 `:47` and `:57`.
- The saved output of `gh pr diff 41 --repo jeffery777/engineering-workflow-core`
  from dispatch P1 (same day; a scratch file outside the repository),
  read again: the `wf-delegation` paragraphs, the Core changelog entry
  and the source-map section.
- `sed -n` and `grep` reads at the base: `skills/dev-core/deltas.md:1-8`
  and `:72`; `skills/dev-core/SKILL.md:108-124` and `:160-186`;
  `skills/dev-gate/SKILL.md:68-82`;
  `vendor/engineering-workflow-core/contracts/workflow.md:47` and `:57`;
  `.dev/issue-114/cards-1.md:128-145`;
  `.dev/issue-114/reviews/design-round-1.md:50-64`; `README.md:35-44`
  and `:184-193`; `docs/requirements/REQ-030-plugin-version-policy.md:1-66`;
  `.dev/followups.md:1-12`, `:39`, `:78`, `:80`; `CHANGELOG.md:15-34`;
  `.dev/issue-120/cards-2.md:7-14` and `cards-3.md:7-14`.
- `git grep --cached -c -F -e 'Reading A'` (case-sensitive) and
  `git grep --cached -o -i -E 'reading a[a-z]*'` outside the
  `.dev/issue-*` folders: the K7 results.
- `git diff --stat v0.1.0 d1f657fb42a9263aa6b61d3788ba485e1db52e79 -- docs/requirements`.
- `gh release create --help`, `gh api --help`, `gh issue close --help`.
- Verification: `bash scripts/validate.sh` and the `dev-plan`
  `graph.py validate` (results in the receipt of dispatch P2).

## Limits

- Dispatch P2 did not read the reviewer reports. A point of a report that
  the summary of brief P2 does not hold is not in this record.
- The changed plan and cards have no review yet. The main agent decides
  the narrow confirmation of the fixes (R-REV-4).
- The `gh api -X POST …/git/refs` call of card C10 (a2) is not tested;
  that the API refuses a ref that exists is not verified.
