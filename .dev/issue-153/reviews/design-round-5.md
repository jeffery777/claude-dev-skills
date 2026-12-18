# Issue #153 design review round 5 (narrow: plan revision 6)

Written per ASD-STE100 principles; full conformance not verified.

## Target and setting

- Target: the working tree at `e1f177946c93d03427aafb2322bb558ae39a6db8`
  with plan revision 6 (the tool `project_rules.py`, card I153-C6 (b)),
  REQ-033 revision 6, `cards-7.md`, `reviews/design-round-4.md`,
  `trial-1.md`, `graph.json`, `index.md`, `log.md`.
- Reviewer acceptance check before the dispatch: `PASS`. CB-4 before the
  dispatch and after both reports: HEAD as above, status hash
  `b239f17da51fffd07ad7e3a7dac9c49e70d928683b589ed9fac4c22471a4fedf`, diff
  hash `381c66f7644426793aaacfc883373c71cd329f34412b7f3603b26b6c14879c9b`.
- `dev-reviewer` (`review-deep`) and `dev-security-reviewer`
  (`review-security`), opus/xhigh, every brief field. Read-back of each
  after its task notification: `PASS model=opus tier=3 effort=xhigh
  expected=opus/xhigh expected_tier=3 floor=review-scan`, exit 0.
- Project rules: none applied (the tool is not in the loaded pack; the base
  has no instruction file).
- The security reviewer did not recompute the diff hash: it can refresh the
  index (`diff.autoRefreshIndex`). The main agent's own CB-4 commands now
  use `git --no-optional-locks diff` (same hash before and after).

## Findings and classes

Duplicates are joined. Classification order: threat model (agent, host and
parse errors), then requirement (REQ-033 and cards C5 (b), C6 (b)), then
fix; deletion first. Every row below is in the threat model and in
REQ-033, unless the row says otherwise.

| ID | Sources | Severity | Finding (short) | Planned disposition (revision 7) |
| --- | --- | --- | --- | --- |
| Y1 | DR5-01, SR5-02 | MUST-FIX | names from the repository (document paths, file paths for `show`) go into shell commands with no text check before the shell | delete the need: `show` selects a listed file by its number in the `check` output (digits only); a document path goes into a command only after the pack value rule (printable, no `'`, `\`, line break or format character; no empty, `.` or `..` part) and in single quotes, else it is a finding; the tool repeats the checks and calls Git with an argument list; IDs, digest, page and line numbers have exact forms |
| Y2 | DR5-02, SR5-01, S5 | MUST-FIX | `--upstream` is not defined and not checked; Git's upstream of a pushed branch, `HEAD` or a value with a leading `-` gives a wrong base and `PASS` | one input `--into <full ref>`: the branch that the change merges into (the PR base branch, or before a PR the target branch of the plan); only `refs/heads/…` or `refs/remotes/…`, no leading `-`; resolved with `--end-of-options`; `FAIL BASE` for `HEAD`, the current branch, its tracking ref, and a ref with the current branch's name; the ref and its commit ID go into the output; the reviewer confirms in the text that the ref is the base branch of the PR or of the plan |
| Y3 | DR5-03, S6 | SHOULD-FIX | "base" means the merge base in the tool and the base-branch tip in `dev-gate` | the tool computes the merge base itself (`git merge-base --all`, exactly one line, else `STOP GIT`) and takes no base input; E5 says "the merge base of the whole change, never the base of a fix round" |
| Y4 | SR5-03, S1 | MUST-FIX | `git diff` without `--ignore-submodules=none` can hide a changed gitlink | every diff uses the pack flags `--no-relative --no-ext-diff --no-textconv --no-renames --no-color --ignore-submodules=none`; test with `ignore = all` |
| Y5 | DR5-04, SR5-08 | SHOULD-FIX | the `worktree` target misses a staged change that the working file hides | `worktree` = union of the staged diff, the working-tree diff and the untracked files |
| Y6 | DR5-05, SR5-07 | SHOULD-FIX | `limit` lines do not change the result | a limit that leaves a level of a changed path, a listed file or a document unread gives `FAIL LIMIT`; a submodule at a level is information only; `limit link` names the link, never its outside target |
| Y7 | DR5-06, SR5-07 | SHOULD-FIX | E4 leaves out documents of documents; the resolution rule for relative references is only in the tool text | E4 adds "or by such a document"; E1, E3 and E5 state the resolution rule |
| Y8 | DR5-07 | SHOULD-FIX | a rule that names a folder, a glob or a non-text document has no handling; one document required twice can change the digest | the agent expands a folder or a glob to its files; non-text content is a limit (a finding); a document is given once, with its first requiring line |
| Y9 | DR5-08 | SHOULD-FIX | "never another version" conflicts with reviewing an edited rule | as a criterion, a rule is read only with `show`; as part of the change, its diff and head version are read like any changed file |
| Y10 | DR5-09, SR5-10 | SHOULD-FIX | "no other Python" conflicts with the test commands of the brief; the accepted text says "writes nothing" | "no other pack script; the test commands that the brief names stay allowed"; the accepted text says what the tool reads and that it writes nothing under the environment of Y12 |
| Y11 | DR5-10 | SHOULD-FIX | `dev-retro` dispatches `dev-reviewer` without a gather step | the agent text states it: a brief without the field in a `dev-retro` review is a stated limit, named in the report; REQ-033 records it |
| Y12 | SR5-05, S2 | SHOULD-FIX | environment influence on the Git reads (index refresh, fsmonitor, lazy fetch, location variables) | `git --no-optional-locks -c core.fsmonitor=false`; child environment `GIT_NO_LAZY_FETCH=1`, `GIT_TERMINAL_PROMPT=0`, stdin closed, a time limit; `STOP ENV` when `GIT_DIR`, `GIT_INDEX_FILE`, `GIT_OBJECT_DIRECTORY`, `GIT_WORK_TREE` or `GIT_CONFIG_PARAMETERS` is set; grafts and shallow history are limits; a test checks that the index file does not change |
| Y13 | SR5-06, S3 | SHOULD-FIX | `show` prints raw content; content can forge page and end lines | each content line starts with its line number and a tab; a split line has a continuation mark; control, DEL, C1 and format characters are escaped; the page size counts printed bytes; page and end lines carry the run digest, the file number and the blob |
| Y14 | SR5-04 | SHOULD-FIX | the tool-path check knows only the current worktree; `..` parts; another copy | the reviewer's text check also rejects `.` and `..` parts and every worktree top of `git worktree list --porcelain -z`; the tool puts the SHA-256 of its own file into the digest (another copy gives `FAIL DIGEST`) |
| Y15 | SR5-09 | SHOULD-FIX | no step makes the main agent check that a report shows a passing `check` | `dev-review` step 4: the report's project-rules line must show `result PASS`, the digest of the brief and every page read; else the review is incomplete |
| Y16 | SR5-12 | SHOULD-FIX | tests do not state a clean Git environment and miss the cases above | the clean environment of `tests/test_reviewer_acceptance.py`; cases for Y1 to Y14 |
| Y17 | DR5-11 | REQ-GAP | `STOP IN_REPO` blocks every review in a session whose pack lies in the reviewed repository (this repository with a directory install; fix-delta reviews); severity not stated | card I153-C8 (`cards-8.md`) |
| Y18 | deep, cost list | (cost) | output and calls that add no quality | delete: print the count and a digest of the changed paths, not each path; the brief carries the inputs and the digest, not the listing; the tool reads whole tree objects and compares names in Python, so pathspecs are gone (this also removes the decomposed-name gap S4 and the overlap of H3) |
| Y19 | DR5-12, DR5-13, DR5-14, SR5-11 | NIT | stale test list in Records; CB-6 text; the reference paragraph of pinned texts | fix the records; add K strings `CB-6` and `pinned` |

Residual risks, recorded, not fixed: rules added to the target branch
after the fork are not applied (the merge base judges, by decision); a
pack in a Git submodule is not caught by the common-directory test; the
absolute tool path holds the home folder, so records name the tool in its
`${CLAUDE_SKILL_DIR}` form and reports mask the account (R-REV-8);
`python3` comes from `PATH` (the tool runs with `-I`); the Bash-allowance
sentences of the agents are not pinned, only their tool lines; REQ-032
acceptance 1 (size of `dev-core`) is measured again after E4; the relayed
priority has a trace row but no REQ-033 source entry (it is a priority,
not a requirement).

## R-VER-2

The source check had new `MUST-FIX` findings in rounds 3, 4 and 5; the
method changed after round 4 (card I153-C6 (b)). Re-evaluation (R-RIG-4):

- Spec and acceptance: REQ-033 holds. Y1 to Y16 and Y18 stay inside it and
  inside cards C5 (b) and C6 (b). Y17 needs a user decision.
- Method: the round-5 MUST-FIX findings are about the inputs that still
  pass through agents and the shell (names, the target branch), not about
  the tool's walk. Revision 7 removes those inputs where it can (number
  selection, no base input, no pathspecs) and checks the rest in the text.
- With `MUST-FIX` findings open, R-VER-2 stops for the user: card
  I153-C7 (`cards-8.md`). Y17 is card I153-C8.

## Lesson candidates

- When a procedure moves into a tool, list each input of the tool with its
  name in the pack, who can get it wrong, its check before the shell, and
  its independent check; test a pair of wrong values that agree with each
  other (DR5-02, SR5-02).
