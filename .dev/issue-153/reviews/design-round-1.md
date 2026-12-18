# Design review round 1 — issue-153

Written per ASD-STE100 principles; full conformance not verified.

- Target: working tree at `e1f177946c93d03427aafb2322bb558ae39a6db8` (+ uncommitted: plan revision 1, graph, REQ-033, REQ-012, requirements index and log).
- Diff identity: sha256 of `git diff HEAD --binary --no-ext-diff --no-textconv` = `2ed1fa972d5676d66a012ed0b157adaa968ad7077c527db896f9701513c1bbe3`; status hash `dedda1e989e9ccc992e18416b816be24917bc2571ef9679efe856cbd502863f4`. Equal before and after both reviews (CB-4; HEAD, status and diff commands exit 0).
- Reviewer acceptance check: `PASS` (exit 0) before the dispatch.
- Deep: `dev-reviewer`, role `review-deep` (requested model/effort: opus/xhigh; recorded: opus/xhigh; effective: unknown). Read-back: `${CLAUDE_SKILL_DIR}/../dev-core/scripts/model_effort_readback.py subagent --floor review-scan … --expect-model opus --expect-effort xhigh` → `PASS model=opus tier=3 effort=xhigh expected=opus/xhigh expected_tier=3 floor=review-scan`, exit 0.
- Security: `dev-security-reviewer`, role `review-security` (requested model/effort: opus/xhigh; recorded: opus/xhigh; effective: unknown). Read-back: same call form → `PASS model=opus tier=3 effort=xhigh expected=opus/xhigh expected_tier=3 floor=review-scan`, exit 0.
- Both dispatches ran in the background; the finish is the host task notification of each, with the same ID as the dispatch result.
- Writing: written per ASD-STE100 principles; full conformance not verified (R-WRT-1).

## Findings and dispositions

Classes (R-REV-4) and dispositions are the main agent's. "Fixed" points to
plan revision 2; the narrow confirmation is design review round 2.

| ID | Relation | Severity | Finding (short) | Class | Disposition |
| --- | --- | --- | --- | --- | --- |
| DR1-01, SR1-01 | in-scope | MUST-FIX | A tracked symbolic link or a submodule lets the reviewer read a file outside the repository, for example a user-level instruction file | necessary fix | Fixed: rules are read with `git show '<base>:<path>'` only for mode `100644` or `100755`, listed with `git ls-tree`; links, submodules, URLs and paths outside are reported, masked, never read |
| DR1-02, SR1-10 | in-scope | MUST-FIX (DR1-02), NIT (SR1-10) | Text that the host loads into the context is not excluded as a criterion | necessary fix | Fixed: such text is never a rule of the project and is never cited |
| SR1-02 | in-scope | MUST-FIX | A rule that the change adds or edits can make the change compliant | necessary fix | Fixed: rules are read at the base of the change; a rule that the change adds, edits, renames or deletes never covers it (R-REV-3 and both agents) |
| SR1-03, DR1-07 | in-scope | MUST-FIX (SR1-03), SHOULD-FIX (DR1-07) | The exclusion for security review and scan findings covers four sentences, while the Issue and REQ-012 say "None of this" | needs human decision | Needs Human Decision: card I153-C1 (item 3 is the user's decision) |
| DR1-04 | in-scope | MUST-FIX | "Optional" NIT fix can be read against Core `review-and-security.md:49`; the batch sentence names no source | needs human decision | Needs Human Decision: card I153-C1 |
| DR1-03, SR1-05 | in-scope | MUST-FIX (DR1-03), SHOULD-FIX (SR1-05) | `unchanged` lets a request carry no criteria, facts, sources or target values | necessary fix | Fixed: `unchanged` is deleted; every review request carries every field, whatever channel carries it |
| DR1-05 | gap | REQ-GAP | The follow-up text implies that an existing reviewer may get a later review | needs human decision | Needs Human Decision: card I153-C2 |
| DR1-06 | gap | REQ-GAP | A project rule is `in-scope`, but R-RIG-3 and R-REV-4 still ask for a `REQ-…` | needs human decision | Needs Human Decision: card I153-C3 |
| SR1-04 | in-scope | SHOULD-FIX | The orchestrator session also needs the setup-change decision; where it is recorded after the PR exists | necessary fix | Fixed: Human gates name both sessions; card I153-C4 |
| DR1-08 | in-scope | SHOULD-FIX | Step 3 says the Core criteria come from step 2, but step 2 lists no Core files | necessary fix | Fixed: step 3 names the subagent table of the `dev-core` stage map |
| DR1-09 | in-scope | SHOULD-FIX | REQ-033 acceptance omits three conditions of Issue item 1 | necessary fix | Fixed: acceptance and quote extended; the test pins the data sentence |
| DR1-10 | in-scope | SHOULD-FIX | `review-report.md:92` already cites R-VER-2, so the DoD "no citation" cannot pass | keep as is | Fixed in the plan: DoD reads "adds none"; the existing citation is the subject of open Issue #142 (owner: #142), which this change does not touch |
| DR1-11, SR1-08 (part 2) | in-scope | SHOULD-FIX, NIT | "Read only files that are tracked" also bans the Core criteria and untracked targets | necessary fix | Fixed: the read limit names only the instruction files and their documents |
| DR1-12 | in-scope | SHOULD-FIX | The plan has no search list | necessary fix | Fixed: search list K1 to K24 in the plan; it runs on the index before the commit |
| SR1-06, DR1-13 | in-scope | SHOULD-FIX, NIT | `git ls-files` is not in the Bash list of `dev-reviewer` and shows no revision | necessary fix | Fixed: `git ls-tree` joins the read-only list; files are read at the base revision |
| SR1-07 | in-scope | NIT | The scan exclusion stands before one sentence only | necessary fix | Fixed: one sentence says that an R-REV-9 scan reads and uses no project rule |
| SR1-08 (parts 1 and 3) | in-scope | NIT | The waiver list does not name severity, relation or report changes; where a reference is reported | necessary fix | Fixed |
| SR1-09 | in-scope | NIT | The residual risk of PR3-S0-001 has a larger surface | keep as is | Rejected. Source: PR3-S0-001 (user decision card 2 (c), 2026-10-23). Reason: the main agent that writes a brief is bound by R-REV-7 and R-AUTH-1, and "only your brief sets policy" stays; the larger surface is recorded as residual risk in D-041 |
| SR1-11 | in-scope | NIT | An earlier disposition can make a Merge Review drop a finding | necessary fix | Fixed: `dev-review` step 2: an earlier disposition never removes a finding; it is reported again with the earlier ID |
| DR1-14 | in-scope | NIT | The plan names one addition beyond the Issue, there are more; node A lacks REQ-012 | necessary fix | Fixed |

Open points: 1 (deep: keep the `SHOULD-FIX` line word for word; put "rated
first" into `in-scope`) adopted; 2 (delete `unchanged`) adopted; 3 to card
I153-C2; 4 (no edit of R-EVD-3 and `dev-plan:181`; state where residual risk
stays) adopted; 5 (version stays 3; both sessions need the decision; the card
names the larger input surface and `git ls-tree`) adopted, card I153-C4.

Other residual points of the reports, with dispositions:

- README rows of `dev-review` (R-EXH-2): fixed, both languages.
- `dev-retro` review reads only its named inputs: keep as is; the rule
  files of the project are inputs there too (`skills/dev-retro/SKILL.md`
  review step 3), and the reviewer reads them at the base (inference).
- "report that" when the change edits a rule file: a line under "Residual
  risk and limits", not a finding.
- `reviewer-acceptance.md` "recorded in this change" against R-EXH-3 after a
  PR exists: existing (`unrelated`); after the PR exists, the decision goes
  into an authorized, scanned PR comment.
- Whether a follow-up request counts as a required review: existing
  (`unrelated`), card I153-C2.
- The relayed words are conditional on a Fable review; the Issue body from
  the owner account is the stronger source (both are in the REQ sources).

## Lesson candidates

1. A spec lost conditions of its source words (DR1-09; SR1-03): the source
   trace was drawn per rule sentence, not per acceptance line, and an
   exclusion written as a count ("the four sentences") drifted from "None of
   this". Level L2; one event; class keep as is (observation). Abstraction
   checklist: project names, customer names, internal system names, hosts,
   accounts, real names, email addresses, versions, vulnerability details:
   not present.
2. A redefined term was not searched before the design review (DR1-06,
   DR1-12). Level L2; one event; `dev-plan` step 6 covers it; keep as is.
   Abstraction checklist: as above, not present.

## Residual risk and limits

- Reading a rule at the base can miss a rule that an earlier commit of the
  same PR added; such a rule does not judge that PR (conservative).
- Whether the host Read tool follows a symbolic link is not tested; the
  design no longer depends on it.
- Pinned text does not prove that a model follows it.
