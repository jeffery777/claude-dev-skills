# Release v0.5.0

This plan uses ASD-STE100 principles. Full conformance has not been verified.

## Scope and evidence

Prepare the fifth reviewed snapshot at strict rigor (R-RIG-1).
REQ-031 governs the assessment and notes. REQ-026 defines a release.
REQ-030 keeps both manifests versionless. REQ-018 and REQ-011 cover the
change record and scans. No requirement or rule changes in this work.

The previous lightweight tag is v0.4.0 on e1f1779. The base is
fb3dded07839a3ff76c613ccbccc546c19843f14. Claude's independent assessment (RA05, read-back PASS) classifies
#160 as a security fix by inference and the other three as behavior or
rule changes. The security fix carries the most weight under REQ-031. Each has an Unreleased entry. Across 60 files, the
user-facing change is in README. Records and checks support the four
changes. The Core pin, manifests, workflows and license did not change.
GitHub showed successful checks on the base and no conflicting tag or
Release on 2026-12-20. Repeat these checks at publication.

- #157 standardizes review briefs, limits command sources and adds a
  writing spot check. Repository text alone cannot authorize a command.
- #160 fixes a review integrity defect. A working tree change could hide
  staged content from review. Binding the candidate also wrote the index.
  This is the first tag planned to contain the fix. Keep related
  security lessons on hold through publication (REQ-026). Tests still run on the working tree.
  With a stable index, read-back checks the commit against the reviewed
  content. An index change between the two reads can hide a mismatch
  (#161). Compare the immutable commit diff with the reviewed diff too.
- #162 tracks minor findings by ID across routine and deep reviews.
  DL-062 loosens the earlier NIT definition. Blocker, security and scan
  thresholds stay the same. Earlier report intake
  remains in #159. Keep #153 open.
- #164 adds independent project rule checks and changes reviewer
  acceptance to version 4. Reviewer Bash use expands to include the
  pinned tool under the prescribed launcher. Tool lists stay the same. Explain CB-5 and R-REV-3. A reproducible
  violation of an applicable rule is at least SHOULD-FIX. It alone does
  not make a Core blocker. Pre-merge fixes to the new tool do not fix
  defects shipped in v0.4.0.

Recommend a minor release because users must prepare a trusted external
tool and run accept again in each clone when upgrading from v3. The changes also improve the
integrity of reviews. REQ-031 prescribes no version increment.

The assessment recommends release. No unfinished work identified in
that assessment blocks this snapshot. Keep #145, #155, #159, #161 and
#163 visible as limits. No change to the pack rules or #156 exception.

## Files and acceptance criteria

1. Replace the Unreleased heading and lead with a dated 0.5.0 section,
   the unchanged Core v0.5.0 pin, a short release entry and limits. Keep
   each existing detailed entry and the older sections byte for byte.
   Explain that #164 supersedes the intermediate version 3 statements.
2. Write release-notes-v0.5.0.md in Traditional Chinese and English for
   users and managers. Summarize the four changes, documentation, security
   effects and upgrade. Link to the tagged CHANGELOG at
   `050---2026-12-22`. Check both languages against the same sources.
3. Put the bold migration notice first in the English CHANGELOG and in
   both languages of the notes. Use `.dev/issue-167/release-notes-v0.5.0.md`.
   The README install sections link to local anchors `#upgrade-v4-zh`
   and `#upgrade-v4-en`. Both summaries and both Bash explanations
   mention fixed check and show outside R-REV-9. Keep one-time acceptance
   per clone and per acceptance version, while the environment and applicable rules stay unchanged.
   Leave reviewer-acceptance.md and all rules untouched.
4. Use the same upgrade sequence in both README and notes languages.
   In both README write-channel lists name the re-acceptance triggers
   in the paragraph about how to accept, including material host changes.
   State in both languages that acceptance establishes
   neither technical read-only status nor technical isolation.
   - Protect local changes and update as specified below. Before using
     any new pack script or its inputs, check the trusted external pack
     in either layout. For every file require a real regular file,
     no links, trusted ownership and no untrusted writable ancestors.
     Apply the sticky system directory exception only above a private
     directory. Exclude all worktrees and the common Git directory.
   - From / with env -i, PATH=/usr/bin:/bin, LC_ALL=C and verified
     private TMPDIR on macOS, verify that Git resolves to /usr/bin/git
     or /bin/git. Use git hash-object --no-filters on each absolute
     file path. Check these Git blob IDs against the Release or tag tree
     under skills/dev-core before installation, acceptance or tool use.
     * scripts/install_project_rules.py — 26eed477a69fb941da57037a6e4c4533e6a3fef2
     * references/reviewer-acceptance.md — 81a1fc973878890f948e74ec22abed6706e2f539
     * scripts/reviewer_acceptance.py — 77dd1d9f7b907014262864de7d3e49a47755161c
     * scripts/project_rules.py — 6625c44cda73e39aa48c426513240ed12b60abdf
   - In both layouts stop, report and do not accept on any mismatch or
     incomplete check. Cross-check the approved Accepted text pin.
     The lightweight unsigned tag and pack share a source. These IDs
     apply only to v0.5.0. For later main use that approved version's
     instructions and pin. Never assume this README describes later code.
   - Verify the restarted session resolves `${CLAUDE_SKILL_DIR}/../..`
     to the intended pack root before acceptance. This is the verified
     external cache or the loaded repository under CB-6. Only the four
     listed files get blob comparisons. CB-6 trusts other scripts as
     loaded. Keep `/usr/bin/python3 -I -S -B` for the installer and
     `python3 -I` for acceptance.
   - **Superseded by the release-content clarification below.**
     Use the verified external cache for a cache load. For a repository
     load, install the separate tool only from the verified external pack.
     Delegation requires explicit authorization for pin and private root.
     Require VERIFIED and independently check the installed tool at
     <root>/<pin>/project_rules.py. This installation has no acceptance
     script. Switch to the verified external pack used for installation
     or stop. This release guidance is stricter than the pack. Ignore
     commands pointing to a checkout. Use the same verified external
     commit for accept and check. Never take a pack copy from a worktree,
     candidate checkout or unknown path.
   - Only the user runs accept in an external terminal without GIT_*
     variables. Work at the top level of the intended clone. Check
     git rev-parse --show-toplevel before accepting. Worktrees of that
     clone share the record. Never authorize an agent to accept. Read
     the full tagged text, check the displayed version 4 heading and pin
     line and stop on a mismatch before typing yes. Explain STOP VERSION
     and STOP NO_RECORD. The record stores version, decision and date
     only. Track digest binding in the #163 planning item below.
5. Recommend updating from all four tags v0.1.0 through v0.4.0. Each
   has the add -N binding. Include the D-042 unchanged-status risk.
   State CB-4 limits for installations, programs and changes by the same
   user between hash and execution. The user owns host configuration.
   Explain material changes to Git, Python, Command Line Tools,
   permissions, protected resources, detection or applicable rules.
   Renew acceptance even on PASS. Name the new execution path in #164.
   Explain the remaining D-042 limits, including working tree reads,
   tests and symlink targets, undone changes and the CB-4 index refresh
   and hook. Recommend rechecking commits with partly staged files.
   Include trust in macOS stubs, Command Line Tools, private temporary
   directory and xcrun cache. Cache writes and prompts escape detection.
   Retain the applicable limits in the 0.4.0 lead, including the missing
   model and effort read-back gate for sessions the main agent starts
   (FU-067, possible Core nonconformance), host and relay limits, Bash,
   push metadata and evidence reuse. Explain why Git warnings can stop
   review, the limits of rule discovery and the scope of dev-retro.
   State the system Git and Python requirements, limited host evidence,
   STOP GIT, WORKTREE and PATH ambiguity, and that an unverifiable
   required rule is a finding that can block a merge.
   In records and posts, report whether the digests matched. Omit list
   and row digests, host paths, encoded host paths and the entire top row.
   Omit the external root. Inspect long hex strings in every scan.
6. Limit other files to this plan, graph and review records for this
   Issue. Check the staged file set, links, date, entries, manifests,
   graph, complete diff and co-change searches. Run scripts/validate.sh
   and inspect skips and warnings. Record review outcomes without
   committing records of an open PR head to its own branch.

## Review modes and recovery

| Mode | Required --floor |
| --- | --- |
| Deep and security design and implementation reviews, security review with Security Diff Scan, deep Merge Review, release content deep and security reviews | review-scan |
| R-REV-9 commit, push, PR text, merge readiness, Release text, tag and public record scans | review-scan |
| Other routine reviews outside the eligible light case | review-routine |

Use the higher floor when unsure. No light review applies here.
R-REV-4 narrow confirmation uses its mode's floor. Work subject to
a floor uses work. Other dispatches use none. RA05 had no specific
assessment row. Its reported review-routine setting was advisory only.
Claude fixes the mode and floor before dispatch, states both in the
brief and verifies the result with the same floor after each dispatch.
An incorrect floor invalidates the evidence even at opus/xhigh.
Do not change the floor on a second read. DD167, SD167, IR167,
SR167, IR167-2 and SR167-2 do not count. Keep the findings. RA05
was advice at review-routine. The corrected briefs require fresh
dispatches, outside the same-brief automatic redo in readback-gate
line 42. Require independent checks with no reuse of invalid evidence.

DD167R and SD167R used the correct floor and count. Both found items
for v7. The same floor error as in the first round affected the earlier Merge Reviews and security
reviews of #157 (all heads), #160 (including the #154 head review),
#162 and #164. Disclose it in the notes and
records. The requests used opus/xhigh but the reviews and their security
diff scans do not count as required reviews after review-routine
read-backs (readback-gate lines 32 and
46). The user decides the budget. Hold the release without approval.
Before publication require a fresh independent deep review
and security review of release content at the verified integration
base fb3dded, with a Security Diff Scan. Examine the complete
e1f1779..fb3dded diff as release evidence. These reviews cannot
retroactively validate any merge. A blocking finding stops publication
and goes to a separate fix Issue. Do not invoke a historical exception.

## Delivery

Stop on a mismatch, missing check or uncertain outcome before any
further write. Read back first. No blind retry or compensation.
Codex leads design, prepares and stages the candidate before freezing
it and independently checks it. Those checks are advisory. As the
main agent for dev-review, Claude rebinds and verifies the staged set,
requires no unstaged changes or untracked files and stops unless
`git --no-optional-locks status --porcelain=v1 --untracked-files=all --ignore-submodules=none` lists only the expected
staged set. Claude reruns all item 6 verification including
validate.sh on the frozen candidate before relying on it.

Claude reported its main session recorded claude-opus-5-5 at high
(tier 3, work floor met). Claude repeats the R-DEL-2 check before every
write, including records, reports, graph, saved raw list, commit message,
commit, push, PR text, Ready, squash and merge, tag and Release, gate
comment and Issue closure. Record the observed model and effort or
unknown with a reason. Unknown counts as failure. On failure stop
and ask the user.
Claude takes over the frozen candidate before the formal write gates.
In the same session Claude verifies HEAD, staged hash and raw list,
checks acceptance, gathers rules and dispatches and reads back all
required reviews and scans for its own actions. Claude alone commits,
pushes and opens the draft after its own gates pass. Claude also owns
the merge and publication gates. Codex checks results independently.
Codex leaves the index, worktree and branch untouched during takeover.
If fixes are needed, Claude pauses and returns ownership to Codex.
Claude binds the revised candidate again before reviewing it. Neither
session uses the other session's review as evidence for its own gate.

In #162 and #164 Codex relied on commit, push and PR text scans that
Claude dispatched and read back. They do not count in the writing
session under R-DEL-2. Independent checks in Codex cannot replace
those scans. Disclose this separate process error without changing
previous records.

1. Claude dispatches deep and security design reviews before implementation.
   For each counting review or scan check version 4 first. For reviews,
   the main agent gathers rules with the approved external tool at the
   merge base. Reviewers check independently and read all applicable
   pages. R-REV-9 scans omit project rules. No first-use exception applies.
2. Stage all intended files before the commit review. Bind review to HEAD
   and the staged diff under CB-4. Compare before and after. Recheck any
   revision including late record changes. Resolve findings, complete
   independent review and Security Diff Scan, then scan the exact commit
   content, message and identities. Verify the sole parent, staged hash,
   index, tree, message and identities after commit. For this release
   only, save the raw list at review time with
   `git --no-replace-objects diff --cached --raw --no-abbrev --no-relative --ignore-submodules=none <bound HEAD>`.
   Compare it byte for byte with
   `git --no-replace-objects diff --raw --no-abbrev --no-relative --ignore-submodules=none <bound HEAD> <new commit>`.
   Claude saves its own list at review time and performs all post-commit
   checks against that list. Require both commands to exit 0 and both lists to be nonempty.
   Use the saved list, never a fresh index read for this comparison.
   This guards against the index race in #161 and leaves it open.
   Before commit Claude gives dev-security-reviewer the output of
   git var GIT_AUTHOR_IDENT and git var GIT_COMMITTER_IDENT in the same
   environment as the commit. That reviewer scans both identities.
   Require the verified jeffery777 GitHub
   noreply address for both. Stop on mismatch. Use no overrides.
3. Claude alone runs the dry run, dispatches the push scan and pushes.
   Use the same full refspec for both commands (push-scan step 3).
   `refs/heads/codex/issue-167-release-v0-5-0:refs/heads/codex/issue-167-release-v0-5-0`
   Verify the source with
   `git rev-parse --verify refs/heads/codex/issue-167-release-v0-5-0`
   immediately before the dry run, when preparing the scan brief and
   immediately before the actual push. Each result must equal the full
   verified post-commit ID. Include that binding in the brief. After
   push run `git ls-remote 'origin' 'refs/heads/codex/issue-167-release-v0-5-0'`.
   Require exit 0 and exactly one line with the same ID and full ref.
   Keep stderr out of records. Stop on any mismatch or failed check.
   Exclusive ownership cannot exclude an external ref change between
   checks (push-scan residual risk). Scan the PR
   text before posting. Open an unlinked draft with no closing reference.
   Claude, the merging session, dispatches and reads back the full Merge
   Review, separate security review, Security Diff Scan and merge readiness
   scan at the exact head. Apply step 1 before each, including its scan
   exception. Codex checks cannot replace these reviews. Verify CI,
   platform, text and empty closing references.
   After the draft passes review, Claude switches it to Ready. Before the final decision, verify the PR is no longer a draft
   and repeat the base, head, CI and mergeability checks.
   Check all protection container and value types from raw JSON. Reject
   duplicate keys, string app IDs and non-list contexts. Recheck base and
   the head. The platform checker alone misses some cases (#155).
   Before step 4 require the user's budget decision and both independent
   release-content reviews at fb3dded described under Review modes.
   Hold publication without approval or if either review does not count.
   Resolve findings before proceeding. A blocker requires a separate fix.
4. Claude asks once about the version, date, FU-067 for this release,
   full notes, gate comment, exact base and head, squash text and merge,
   lightweight tag on the resulting commit and public GitHub Release
   titled `dev-skills v0.5.0`. Include the option to decline. Recheck
   date, refs, text and checks immediately before merging. A UTC date
   change before merge requires a new dated head and full re-review.
5. Verify merge state, reviewed head, sole parent, tree, identities,
   message, trailers and notes bytes against the reviewed candidate.
   Confirm the Issue remains open. Scan the final comment, title, notes,
   tag and exact target. Verify all four published blob IDs against
   the squash commit before publication. Keep the comment pending. Verify reachability
   from main, UTC date, local and remote tag absence and no Release
   conflict immediately before publication. Claude creates the lightweight
   tag and Release together on that exact commit with the scanned notes.
6. Verify the remote ref points directly to a commit with no peeled
   line to verify the lightweight tag agreed for this release. Verify target, main ancestry, inclusion of all four
   changes, heading and rendered anchor. Check the four IDs again
   with git ls-tree on the tag or its verified target commit when
   the tag is absent locally. Read back title, body bytes,
   publication date, no assets and both draft and prerelease flags false.
   Post the scanned gate comment and read it back. Close the release
   Issue and confirm closure. At any mismatch or uncertain outcome stop
   before further writes and read back. No retry or compensating write.
   Agents never replace or delete a tag. The user decides any remedy
   at that time. A Release edit needs a new scan, approval and read-back.

## Upgrade details and follow-up

Use `claude plugin marketplace update dev-skills`, then
`claude plugin update dev-skills@dev-skills`, then restart Claude Code.
The commands come from CLI help. The full workflow is untested. In Cowork use Check for
Updates, uninstall the plugin and reinstall from the same marketplace.
Verify the copy before accepting. REQ-005 covers README parity.
The #163 design discussion should evaluate digest binding and safe
command guidance for a repository load. This plan records the proposal
for the maintainers. No Issue edit, change of setup rules or approval
of the proposal is part of this release.

The initial implementation reviews of revisions 1 and 2 preceded
counting design review. Revisions 1 through 5 are superseded. Bind
fresh full implementation reviews to revision 6 or its replacement.
Claude reports using review-scan for R-REV-9 throughout the four PRs.
Those scans count in that session alone. The earlier wrong floors
for #157 and #160 come from that session's records. Their public
comments omit the floor. Preserve this distinction in the notes.

The digest-binding proposal exists only in this plan. Deferred to the
maintainers for evaluation when #163 design starts. Current records
do not prove the text shown. A change needs its own setup decision.
Verify the design with same-version changed-text and unchanged-text
cases and a repository load before proposing implementation.

## Completeness checks

The release heading supersedes the Unreleased heading for this cycle.
These fixed strings cover the headings and changed README statements.
The staged search in dev-plan step 6 excludes this objective's records
from the table. All searches completed. Keys without rows had no other
hits. Reading supplements the search for line breaks and paraphrases.

- K1 — `## [Unreleased]`
- K2 — `Reviewer 的寫入通道（一次性接受）`
- K3 — `Reviewer write channel (one-time acceptance)`
- K4 — `保留 Bash 以便跑測試`
- K5 — `They keep Bash to run tests`
- K6 — `升級到接受版本 4 前`
- K7 — `Before switching to acceptance version 4`
- K8 — `每位使用者要在自己的電腦上接受一次`
- K9 — `each user accepts once on their own machine`
- K10 — `也要在 repo 裡搜尋。`
- K11 — `and they search the repository.`
- K12 — ``After switching, run `accept` yourself``
- K13 — `切換套件後，每個使用中的 clone`
- K14 — `## [0.5.0] - 2026-12-22`

| Key | File | Lines | Disposition | Reason |
| --- | --- | --- | --- | --- |
| K1 | `.dev/issue-114/plan.md` | 3 | historical | That plan records an earlier release cycle. |
| K1 | `.dev/issue-115/plan.md` | 1 | historical | That plan records an earlier release cycle. |
| K1 | `.dev/issue-126/plan.md` | 4 | historical | That plan records an earlier release cycle. |
| K1 | `.dev/issue-130/plan.md` | 4 | historical | That plan records an earlier release cycle. |
| K1 | `.dev/issue-151/plan.md` | 1 | historical | That plan records an earlier release cycle. |
| K4 | `README.md` | 1 | changed | The same sentence now covers fixed rule commands. |
| K4 | `docs/design-proposal.md` | 1 | noted | The design principle still holds. Bash supports tests and lacks technical isolation. |
| K11 | `README.md` | 1 | changed | The next sentence now covers fixed commands. |
| K11 | `skills/dev-core/references/reviewer-acceptance.md` | 1 | noted | The reason remains true. The accepted text also covers project rule checks. |
| K14 | `CHANGELOG.md` | 1 | changed | This is the new dated section. |

Both co-change commands for docs/requirements completed with no output.
No requirement or log change applies. The design review record is in
`reviews/design.md`. Check the final staged content separately.

## Release-content clarification

RC167D-01 supersedes the switch-or-stop instruction in item 4. Switching to the external cache is a
stricter upgrade recommendation. If the user chooses it first, no
separate installation is needed. Repository loading still requires the
separate tool. The shipped procedure uses the loaded acceptance script
under CB-6. The rules have not changed. See reviews/implementation.md.
