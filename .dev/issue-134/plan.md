# Issue #134 plan: reuse inside the complete review of a head that only fixes findings

Written per ASD-STE100 principles; full conformance not verified.

Revision 5; revision 3 came after the shared design review round 1 with Issue #135, the
answers to `cards-1.md`, and the narrow confirmations of revision 2:
`.dev/issue-135/reviews/design-round-2-confirm-security.md` (NC-S-01 to
NC-S-04) and `design-round-2-confirm-deep.md` (NC-D-01 to NC-D-11). The
triage of round 1 is `.dev/issue-135/reviews/design-round-1-triage.md`; the
triage of the confirmations is `design-round-2-triage.md` in the same folder.
Revision 3 was written after both confirmations had handed back; revision 2
was changed while the deep confirmation still ran (NC-S fixes), which that
review reports, so its findings bind revision 2.

Revision 4 fixes the findings of the round-3 narrow confirmations
(`reviews/design-round-3-confirm-security.md` R3-S-01 to R3-S-03,
`reviews/design-round-3-confirm-deep.md` R3-D-01 to R3-D-03) and the residual
items that `reviews/design-round-3-triage.md` marks `fix`. Round 4 ran by
card I134-R3-C1 (a) (`cards-2.md`). Revision 5 fixes the findings of the
round-4 narrow confirmations (`reviews/design-round-4-confirm-security.md`
R4-S-01 to R4-S-03, `reviews/design-round-4-confirm-deep.md` R4-D-01 to
R4-D-05) and the residual items that `reviews/design-round-4-triage.md`
marks for revision 5; by card I134-R4-C1 (a) (`cards-3.md`) no design round
5 runs, and the implementation review checks these fixes.

## Objective and scope

- Objective: GitHub Issue #134 (`gh issue view 134`, body read 2026-12-11,
  no comments).
- Base: re-read after Issue #135 is merged (`git fetch`, then `git
  merge-base HEAD origin/main`); at revision 2 it is
  `7e94bdbc251830db3481fe539c655a8f73a53ced`. Branch `134-fix-delta-review`,
  created from the full base ID after a dry-run and the push scan
  (`push-scan.md`): `git push --no-recurse-submodules 'origin' <full base
  ID>:refs/heads/134-fix-delta-review` (DR-S-09).
- Rigor: `strict`. Reason: it changes published review and gate rules in
  `skills/` and adds a script that decides a review form (R-RIG-1). The
  Issue body, section Process, gives the same tier.
- Requirements: REQ-012 item 4 (quote in
  `docs/requirements/REQ-012-review-convergence.md`: 「完整 Merge Review
  可以重用未受影響部分的證據，但要寫明理由與覆蓋範圍。」), narrowed by card
  I134-C3 (a); REQ-007 (Core authority); REQ-011 (R-REV-9 scans stay).
- Out (ISS-RF3-01, ISS-RF3-02, DR-D-05): skipping or narrowing the complete
  review of a head; skipping an R-REV-9 scan or a read-back; replacing the
  independent reviewer; skipping or narrowing a required Security Diff Scan.
  This Issue adds no reuse inside an R-REV-9 scan (R-REV-9 allows none) or a
  required Security Diff Scan; the reuse that R-REV-7 already allows after a
  change (`skills/dev-core/SKILL.md:135`) stays as it is. Any reuse inside an
  R-REV-9 scan relaxes Core where it cuts a scan, and otherwise the pack
  tightening DL-010 (the user's decision; not this Issue). The skill-path run
  form for other projects is a follow-up Issue, opened at implementation
after its text scan, with row FU-071 that points to it (card I134-C5 (a'),
R3-D-02).

## Decisions

The user's words 「全照建議」 (2026-12-11, relayed by the orchestrator
session; `cards-1.md`, section 回答): I134-C1 (a), C2 (a), C3 (a), C4 (d),
C5 (a').

| Card | Choice | Meaning |
| --- | --- | --- |
| I134-C1 | (a) | Allowlist: only `.dev/<objective-id>/` of this PR, `.md` files, not `cards-*.md`, not under `reviews/` |
| I134-C2 | (a) | Per hunk removed ≤ 5 and added ≤ 5 lines; in total ≤ 20 lines and ≤ 4 KiB; any changed line > 400 bytes fails |
| I134-C3 | (a) | Apart from E2, partial reuse of evidence only through form `fix-delta` with `FIX_DELTA PASS` |
| I134-C4 | (d) | The caps apply to the cumulative diff from the last `full` head `F`; consecutive `fix-delta` rounds until the caps are exceeded |
| I134-C5 | (a') | Only in the pack's own repository now; a follow-up Issue for the skill-path run form, and row FU-071 that points to it |

## Model and effort of this session

Same record as `.dev/issue-135/plan.md`, section "Model and effort of this
session": turn 1 at `medium` (effort deviation; no write, no dispatch), later
turns that write at `high` (fact: transcript records); the check runs again
before each write.

## Facts

- Core `exact-head-and-evidence.md#exact-transition`: every changed head
  completes a new complete base-to-head Merge Review; an old exact-head
  verdict is not reused.
- Core `workflow.md#wf-capability` item 4: evidence reuse first checks
  content (uncommitted diff included), revision, scope, assumptions, policy,
  stage, environment and freshness, and re-checks the affected part on drift;
  a PASS does not replace the complete exact-head review.
- R-EXH-3 (`skills/dev-core/SKILL.md:157`) allows, inside the complete
  review, reuse for parts provably unaffected by every change since an
  earlier review, with reason and coverage recorded; it names one
  deterministic case (identities or messages only, Issue #68 E2) and says
  "Other partial reuse follows the R-CAP-3 sentence above".
- Issue #134 body, Problem: PR #133 kept one-word record findings as NITs
  without a new head. That it did so because a new head costs a full round
  is an inference from how the Issue puts the two facts side by side.
- `.dev/followups.md` has 62 lines longer than 1,000 characters (count from
  the security design review, `design-round-1-security.md`, DR-S-02, a
  report removed by card I135-IR1-C1 (b) whose finding stays in
  `.dev/issue-135/reviews/design-round-1-triage.md`; unverified by this
  session).

## Design

Names: `B` the current base and `M` the merge-base, as `dev-gate` step 1
binds them; `F` the head of the last complete Merge Review of this PR that
this session dispatched and read back, in form `full` or E2 on top of a
`full` review; `B0` and `M0` the base and merge-base that the review of `F`
bound; `H1` the new head.

### D1 Precondition command `fix_delta.py check`

`skills/dev-gate/scripts/fix_delta.py`, standard library only. Inputs, all
from the main agent's own records and commands (never from a brief, a
receipt or another session's text, R-AUTH-1): `--base B --recorded-base B0
--recorded-merge-base M0 --full-head F --head H1 --objective <id> --range
'<finding ID> <path> <start>-<end>'` (one `--range` argument per range; no
ranges file). `<id>` matches `[A-Za-z0-9][A-Za-z0-9._-]*` and names the objective
of this PR (NC-S-03). Before the run, the main agent checks each value in the
command text: the IDs as in check 1, `<id>` by its pattern, each `--range`
value by check 7, and no `'`, `\`, newline or format character in any value
(D-1). It also runs `git --no-replace-objects merge-base --all B H1` itself and checks that it
prints exactly one line and that the line equals the `M0` literal (R-2, S-2).

Checks, each with `git --no-replace-objects`, run from the top of the
worktree (`git rev-parse --show-toplevel`):

1. Every ID is a lowercase hexadecimal literal of 40 or 64 digits and names a
   commit; `B` equals `B0`.
2. `git merge-base --all B F` and `git merge-base --all B H1` each print
   exactly one line, and it equals `M0` (S-2).
3. `F` is an ancestor of `H1`, `F` is not `H1`, and `git rev-list --merges
   F..H1` is empty.
4. `git diff-tree -r --raw -z --no-renames --ignore-submodules=none F H1`:
   every entry has status `M` and modes `100644` on both sides (no add,
   delete, type or mode change, symlink or gitlink).
5. Every path starts with `.dev/<id>/`, ends with `.md`, uses only
   `[A-Za-z0-9._/-]`, has no component `reviews` and no file name that
   matches `cards-*.md`, both compared without case (card I134-C1); and
   `git diff-tree -r --name-only M0 F -- .dev/<id>/` lists at least one path,
   so the folder belongs to this PR (NC-S-03).
6. Hunks from `git -c core.quotePath=false diff --no-color --no-ext-diff
   --no-textconv --no-relative --ignore-submodules=none --src-prefix=a/
   --dst-prefix=b/ --diff-algorithm=myers --no-indent-heuristic
   --inter-hunk-context=0 --no-renames -U0 F H1 --`, and counts from `git -c
   core.quotePath=false diff --numstat -z --no-color --no-ext-diff
   --no-textconv --no-relative --ignore-submodules=none --diff-algorithm=myers
   --no-indent-heuristic --no-renames F H1 --` (without `-U0`, which implies
   `--patch`; output that holds anything other than numstat records fails;
   R3-S-02), both run with `GIT_DIFF_OPTS` unset; the set of paths of check 4,
   the set of paths with at least one hunk and the set of numstat paths are
   equal; identical trees (no hunk) fail; a hunk has only `-`, `+` and
   `\` lines, and its `b` and `d` equal the counted lines (a context line
   fails); a hunk header may carry function-context text after its second
   `@@`; for each file the counts equal `--numstat`, and a binary entry
   (`-`) fails (NC-S-02).
7. Ranges: each `--range` value is `<finding ID> <path> <start>-<end>`, in
   `F` line numbers; ID `[A-Z0-9][A-Z0-9-]*`; `<start>` and `<end>` use
   only the ASCII digits `[0-9]`; path as in check 5; `1 <=
   start <= end` and `end - start + 1 <= 5`.
8. Each hunk `-a,b +c,d`: when `b > 0`, `[a, a+b-1]` lies inside one range of
   its path; when `b = 0` (an insertion after line `a`), `s - 1 <= a <= e` for
   one range `[s, e]` of its path. Each hunk has `b <= 5` and `d <= 5`. All
   hunks together: `sum(b + d) <= 20`, and the bytes of all removed and added
   lines `<= 4096`; any removed or added line longer than 400 bytes fails
   (card I134-C2). A line counts as its content in bytes as git prints them
   (read as bytes, never decoded; a CR counts as one byte), without the `+`
   or `-` prefix and without the newline (S-6; round-4 residual item).

Output: exactly one line on stdout: `FIX_DELTA PASS` with exit 0, or
`FIX_DELTA FAIL <token>` with exit 1 (`FIX_DELTA FAIL BAD_ARGS` with exit 2;
the argument parser has no help option and accepts no abbreviation). A token names a
check, never content, a range value or a line of text. The
script catches every exception and prints only that line; a record keeps the
stdout line only, never stderr (R-4). Every other
outcome (no output, more lines, another exit code, a run that does not end in
60 s) is FAIL.

Run form (DR-S-08): only when the copy of `fix_delta.py` on the skill path
lies inside the repository of the change (the definition in
`skills/dev-core/references/readback-gate.md`, the paragraph on the copy
at the bound base), and only as the copy at `M0`:
`git --no-replace-objects cat-file blob <full M0>:skills/dev-gate/scripts/fix_delta.py | python3 -I -B - check …`,
with the `M0` literal written as a literal (never a variable) and equal to
the `--recorded-merge-base` literal, checked in the command text. Without
`pipefail`, an empty script exits 0 with no output: that is FAIL. The script
gives `FIX_DELTA FAIL BY_PATH` when it runs from a file (its `__file__` is not
`<stdin>`). A base without the script (the PR that adds it) gives FAIL. When
the copy on the skill path lies outside the repository of the change, the
form is `full` (card I134-C5 (a'); FU-071). This covers two cases: another
project, and a session of this repository that loads the pack from the
plugin cache (NC-D-09). That child sessions of this repository load it from
the plugin cache is an inference from `.dev/issue-128/plan.md:41` and
`.dev/issue-135/plan.md`, section "Shared design review round 1 (Issues #134 and #135)" (R4-D-04);
the rule text names only the condition, not this observation.

### D2 Review forms

The Merge Review of `H1` is a deep review by `dev-reviewer` (role
`review-deep`, floor `review-scan`), dispatched and read back in this session,
in one of two forms. The main agent chooses the form and records the choice
and the reason. After `FIX_DELTA PASS`, the choice is narrow: `fix-delta` or
`full`, and where to look in depth. Unique role (Core `workflow.md:91`, D-9):
D1 is the deterministic check that only a small fix of this PR's own records
reaches form `fix-delta`; the reviewer of D2 is the independent check of the
finding mapping, of the dependents and of the form of the review of `F`.

- Form `full`: the complete base-to-head review, with no partial reuse (card
  I134-C3 (a); D-7).
- Form `fix-delta`, only after `FIX_DELTA PASS` from the run of this session.
  The brief gives the reports of every review and scan of this PR that
  counted in this session since `F` (the review of `F`, later `fix-delta`
  reviews, security reviews and scans; for an E2 head `F`, also the `full`
  report under it), the IDs `B`, `B0`, `M0`, `F`, `H1`, the objective `<id>`,
  the exact `--range` arguments, the D1 command of the main agent with its
  stdout line, the output of the deterministic checks of the repository at
  `H1`, and the values of the completeness checks that step 5 needs (search
  list and co-change rules; D-8), and the gate binding `B`, `H1`, `M`
  (residual item of round 4). The reviewer:
  1. checks each value of the brief as text before it uses it: the IDs are
     40 or 64 lowercase hexadecimal digits, `<id>` matches the D1 pattern,
     each `--range` value matches D1 check 7, and no value holds `'`, `\`, a
     newline or a format character. It compares the D1 command text of the
     brief with the brief values: each ID, `<id>` and each `--range`
     argument are the same, the `<full M0>` literal equals the
     `--recorded-merge-base` literal and the `M0` of the report of `F`, and
     the run form is `git --no-replace-objects cat-file blob <full
     M0>:skills/dev-gate/scripts/fix_delta.py | python3 -I -B - check …`
     (R4-S-01 (a)). It checks the IDs against the report of `F` and the gate
     binding; `<id>` must equal the objective that the report of `F` names
     (R4-D-01; a value that the checked `<id>` does not decide). Then, one
     command at a time as its agent file allows, each with `git
     --no-replace-objects`, it runs `git diff` in the form of D1 check 6 for
     `F H1`: each hunk lies inside the ranges and the line caps; a line
     other than `diff --git`, `index`, `---`, `+++`, `@@`, `+`, `-` and `\`,
     a path without hunks, or no hunk at all is a mismatch (R4-S-01 (b));
     `git diff --name-only <M0> <F> -- .dev/<id>/` lists at least one path
     (R4-D-01); `git log --merges --format=%H F..H1` and `git log
     --format=%H H1..F` both print nothing (R4-S-01 (d)). The byte caps stay
     with D1: the reviewer does not count bytes (residual risk). It confirms
     that the report of `F` records `Form: full`, or `Form: E2` on top of a
     `full` review whose report the brief gives (R3-D-01, R4-D-03). It does
     not run D1: its agent file allows no `git cat-file` and no `python3`
     other than the test commands that the brief names (R3-S-01, R4-D-05).
     A report of `F` that records `Form: fix-delta` or no `Form:` field, or
     any mismatch, makes the review form `full` (R4-S-02);
  2. reviews each changed line in depth;
  3. checks that each range names a finding of a review or scan of this PR
     that counted in this session (the review of `F`, a later `fix-delta`
     review, a security review or a scan), and that the change fixes it and
     adds no new problem;
  4. searches the tree at `H1` for the removed and the added strings, the
     changed path and the IDs on the changed lines, in the head form of
     `dev-review` step 2 (`git --no-replace-objects --literal-pathspecs -c
     core.quotePath=false grep -c -F -i -e '<string>' '<H1>' --`), one command
     at a time; for a string that does not meet the value rule of `dev-plan`
     step 6 it searches a fragment of that string that meets the rule; when it
     cannot bound the parts that such a string may affect, the form is
     `full` (R4-D-02, as S-9); it reviews each dependent part that it finds and leaves it
     out of the reused coverage;
  5. runs the completeness checks of `dev-review` step 2 at `H1` and on each
     commit of `F..H1`;
  6. records the reuse: reason (the `FIX_DELTA PASS` line and steps 1 to 5),
     coverage (every path and line outside the ranges and the parts of step
     4, bound to the tree of `F`), and the open findings of every review and
     scan of this PR that counted in this session since `F` (the review of
     `F` included); a part that such a finding names is reviewed in depth and is
     not reused (NC-S-04);
  7. checks that the other R-CAP-3 conditions of the reused evidence still
     match (assumptions, policy, stage, environment, freshness), as the E2
     sentence of R-EXH-3 asks;
  8. gives its own verdict that binds `B`, `H1` and `M`.

A changed line that changes a requirement, a DoD, an acceptance or a card
answer makes every part that depends on it not reusable; when the reviewer
cannot bound those parts, the form is `full` (S-9).

A failed precondition, a failed command, a review of `F` that did not count by
R-DEL-2, or a review of `F` from another session gives form `full`. An
agent's own judgment is never an exemption. Apart from E2, no other partial
reuse of evidence is allowed (card I134-C3 (a)).

Chaining (card I134-C4 (d)): `F` stays the head of the last `full` (or E2 on
`full`) review; each later head is checked against `F`, so the caps apply to
the cumulative change, and the reused evidence always comes from the review
of `F`. The ranges are in `F` line numbers; the main agent of the session
that runs D1 maps findings of later reviews to them (D-3), and a wrong mapping fails D1 or step 3.

Unchanged: each commit, push and post keeps its own R-REV-9 scan; the merge
readiness scan keeps its full scope (`dev-gate`, merge readiness row;
R-REV-9; R3-S-03); a required Security Diff Scan keeps its rule; every
review and scan is read back.

### D3 Where the text goes

- `skills/dev-core/SKILL.md` R-EXH-3: the sentence "Other partial reuse
  follows the R-CAP-3 sentence above" becomes: other partial reuse only
  through form `fix-delta` of `dev-gate` after `FIX_DELTA PASS`.
- `skills/dev-gate/SKILL.md`, step on Merge Review reuse (the sentence
  "other partial reuse follows R-CAP-3 above" at `:56-57` and the text at
  `:61-64` change with R-EXH-3; R-1; also the text of DL-013 at
  `skills/dev-core/deltas.md:36` as a note, the acceptance of REQ-012 at
  `:76-78` and `skills/dev-core/source-map.md:38`): D1 (inputs, run
  form, output), the two forms, the record fields, chaining, and the
  sentence that this reuse never applies inside an R-REV-9 scan or a
  required Security Diff Scan.
- `skills/dev-review/SKILL.md` step 6: one sentence that points to `dev-gate`
  for the complete review of a new head.
- `skills/dev-review/references/review-report.md`: every Merge Review record
  has the field `Form: full | E2 | fix-delta` (R4-D-03); `dev-gate` names
  it in the record fields of acceptance 1.
- `skills/dev-core/deltas.md`: new row (next free number), type `tighten`:
  partial reuse other than E2 now needs the deterministic precondition. The
  row and the CHANGELOG say that, by cards I134-C3 (a) and C5 (a'), sessions
  where the script is not available (other projects, a plugin-cache load)
  keep only E2 and form `full`; in practice they ran `full` before too
  (inference).
- Decision record: in both languages where `docs/design-proposal.md` keeps
  both (REQ-005; checked at implementation). D-013 item 4 (zh
  `docs/design-proposal.md:370`, en `:1841-1846`) gets a pointer to the new
  record, as D-021 did (`:2424-2426`, zh `:501`); D-021 item 2 (en
  `:2372-2373`, zh `:493`) is marked `historical`, superseded by the new
  record (R3-D-03).
- `docs/requirements/REQ-012-review-convergence.md`: source entry (relay
  quote) and the narrowed item 4; `docs/requirements/log.md` row; decision
  record in `docs/design-proposal.md` section 7; `CHANGELOG.md`.
- A follow-up Issue for the skill-path run form of `fix_delta.py` in other
  projects (card I134-C5 (a') option (b)), opened at implementation after its
  R-REV-9 text scan, and `.dev/followups.md` row FU-071 that points to it
  (R3-D-02).
- Core feedback (Issue item 6): no part needs a Core change (inference: D1
  and D2 apply `wf-capability` item 4 and narrow the reuse); no feedback item.

### Savings (inference, for the user's expectation)

The Merge Review of a fix-only head becomes shorter (fewer lines in depth).
The commit, push and merge-readiness scans and a required Security Diff Scan
do not change, so the round keeps the same dispatches. The saving is in
review time and tokens of one dispatch, not in the number of dispatches.
Form `fix-delta` is not available when the target branch moved after `F`
(`B` not equal to `B0`); with frequent parallel merges this can be common
(inference; D-10).

## Tests

`tests/test_fix_delta.py` with temporary repositories: PASS for an in-range
change in `.dev/<id>/plan.md`, and for two fix commits whose cumulative diff
from `F` is within the caps; FAIL for `B` not equal to `B0`, a moved
merge-base, a merge commit in `F..H1`, a rebase (`F` not an ancestor), an
added, deleted or renamed file, a mode-only change, a symlink, a gitlink, a
path outside `.dev/<id>/`, `cards-1.md`, a path under `reviews/`, a hunk
outside a range, an insertion outside the insertion rule, a hunk above 5
removed or 5 added lines, a total above 20 lines or 4,096 bytes, a line above
400 bytes, a cumulative diff above the caps, a binary change, a short ID, a
bad ranges line, a run by path (`BY_PATH`), and the configuration cases
`diff.relative` from a subdirectory, `diff.external`, a textconv driver,
`color.diff=always`, `diff.noprefix`, `diff.ignoreSubmodules`,
`GIT_DIFF_OPTS=-u3`, `diff.interHunkContext`, a removed line whose content
starts with `-- `, an insertion at line 0, a file without a final newline, an
objective folder that `M0..F` does not touch, and `Cards-1.md`. Also (S-7,
D-6): `F` equal to `H1`; a 40-digit ID that is not a commit; a bad `<id>`; a
path with a character outside the set; `Reviews/`; a range of 6 lines, start
0, start above end; an internal exception (one FAIL line); a parser error,
`-h` and an abbreviated option (`BAD_ARGS`, exit 2); `merge-base --all` with
two lines; `GIT_EXTERNAL_DIFF`; `diff.srcPrefix`, `diff.dstPrefix` and
`diff.mnemonicPrefix`; an added line whose content starts with `++ `; a hunk
header without counts (`@@ -a +c @@`); numstat output with extra records;
lines of 400 and 401 bytes and totals of 4,096 and 4,097 bytes; identical
trees; a hunk header with function-context text after its second `@@`
(PASS when the rest holds); numstat output followed by a patch; a range with
a non-ASCII digit. Rule-text tests
(ISS-RF3-03): the `dev-gate` text says that the reuse never applies inside an
R-REV-9 scan or a required Security Diff Scan, that a failed precondition
gives form `full`, and neither R-EXH-3 nor `dev-gate` keeps the general
"other partial reuse" sentence (R-1); the general reuse sentence of
`dev-gate` step 3 points to E2 and `fix-delta` (S-8); sessions where the
script is outside the repository of the change get form `full`; the record
fields of acceptance 1; chaining against `F`; the reviewer does not run D1;
empty D1 output is FAIL; the `Form:` field of every Merge Review record
(R4-D-03); the reviewer's checks of step 1 (D1 command text, `<id>` against
the report of `F`, header lines, ancestry); the fallback of step 4 and of
S-9 to form `full`; R3-D-01 (`Form: full` or E2 on `full` for `F`).

Completeness checks (dev-plan step 6, Issue #101; DR-D-04): search list (IDs
first) `R-EXH-3`, `DL-013`, `REQ-012`, `D-013`, `D-021`, the new DL and D
IDs, `Issue #68, E2`, `Issue #68，E2`, `FU-071`, then `partial reuse`,
`Other partial reuse`, `reuse follows the existing R-CAP-3`, `fix-delta`,
`provably unaffected`, `其他部分重用`, `未受之後任何變更影響` (R3-D-03); co-change rule 1
(the REQ-012 change adds a log row); co-change rule 2 (the quote
「全照建議」 with the card list goes into the CHANGELOG quote list, the
REQ-012 source entry, the decision record, the deltas row, the log row and
the FU-071 row; NC-D-11).

## Acceptance (Issue, with ISS-RF3-03)

- A new head that meets the precondition: the complete review reuses
  recorded evidence for the unaffected parts; its record states the
  precondition result, the chosen form, the reason and the coverage.
- A head that fails the precondition gets form `full`.
- No path skips or narrows the complete review of a head; no path skips,
  narrows or reuses evidence inside an R-REV-9 scan; no path skips or
  narrows a required Security Diff Scan; no path skips a read-back or goes
  below a floor.
- `scripts/validate.sh` passes; the precondition command has tests.

## Issue body corrections (before implementation, R-REV-9 text scan)

- ISS-RF3-01, ISS-RF3-02, DR-D-05: the Out line as in section Objective.
- ISS-RF3-03: the acceptance bullet as above.
- A section "Decisions" with the card answers, and scope item 1 with the
  caps, the allowlist and the cumulative rule.

## Residual risk

- The ranges and the finding mapping come from the main agent; D1 checks only
  their form and size, and the reviewer checks the mapping (D2 step 3).
- A five-line change in a plan can change a recorded decision; D2 steps 2 and
  4 review those lines in depth, and a changed criterion makes its
  dependents not reusable (S-9).
- `F` is the main agent's own record; git cannot show which review was
  `full`. The reviewer confirms the form in the report of `F` (D2 step 1,
  R3-D-01).
- Accepted (round 3 triage): `BY_PATH` does not stop a script fed through
  stdin from another copy (the command-text check is the guard, as for
  `IN_REPO`); a bug fixed later stays in the `M0` copy of an older branch;
  a wrong value in the threat model fails closed; E2 on top of a
  `fix-delta` head has no content risk.
- Round 4 trade-off (R3-S-01, R4-S-01, R4-D-01): the reviewer no longer
  runs D1. Its second layer still checks the values and the run form of the
  D1 command text, the paths, the hunks and line caps, the header lines,
  merge commits, ancestry, the objective folder against the report of `F`,
  and the form of `F`. It does not count bytes (D1 alone checks the 400 and
  4,096 byte caps) and does not check modes apart from the header lines.
- The reviewer cannot unset `GIT_DIFF_OPTS`; a set value gives context
  lines, which are a mismatch (fails closed). A PR that also changes a
  sibling objective's `.dev/` folder can pass check 5 for that folder only
  when the report of `F` names that objective.

## Implementation (2026-12-12)

- Base: Issue #135 merged (PR #136, squash); `git fetch`, then `origin/main` and the merge-base are `ecc28152fe2cc695a4a4e9f27eeab651e4eafb4b`. Branch `134-fix-delta-review` pushed as a new ref at that commit after the push scan (CLEAN; NIT SCAN134A-01: the source was the branch ref, checked equal to the base right before the push). Record numbers: DL-054 and D-035 (the next free numbers after DL-053 and D-034 of Issue #135; orchestrator session note).
- Issue #134 body v3 posted after two text scans (v2: NITs SCAN134B-01 to -03, fixed in v3; v3: CLEAN). Follow-up Issue #138 opened after its text scan (card I134-C5 (a'); NITs SCAN134C-01, -02 fixed in a body edit that the commit scan covers); row FU-071 points to it.
- Model and effort: this session `high` (fact: transcript record of its own effort, read before each write). `skills/dev-gate/scripts/fix_delta.py` and `tests/test_fix_delta.py` by `dev-implementer`, requested opus/high (role `implement`); read back after its task notification: `PASS model=opus tier=3 effort=high expected=opus/high expected_tier=3 floor=work`, exit 0.
- Integration of the receipt (R-REV-2): the main agent read the script against D1. It removed one guard that the plan does not ask for (a single-value option given twice gave `BAD_ARGS`; R-RIG-3; fix by deletion). Without it, `argparse` keeps the last value of a repeated option (inference from the Python documentation, not run). The rule text does not say that each option other than `--range` appears once: the main agent's command-text check covers the format of each value, and the reviewer's step 1 compares the command text with the brief values. A repeated `--head` or `--full-head` with a different last value is therefore found only when the reviewer compares every occurrence; then the byte caps and the mode check, which only the script runs, do not cover that head. This needs two agent errors together and is a residual risk. The tokens are in the docstring of the script; range coverage fails as `OUTSIDE`. Check 8 tests the per-hunk caps before the range coverage (both are FAIL; the implementer's note). `python3 -m unittest tests.test_fix_delta`: 37 tests OK after the removal.
- Rule text: D2 and the record fields are in `skills/dev-gate/references/fix-delta-review.md`; `dev-gate` steps 2 and 3, R-EXH-3, `dev-review` step 6 and `review-report.md` point to it or name the forms. Rule-text tests: `tests/test_fix_delta_rules.py` (22 tests; `test_every_rule_sentence` holds every sentence of the reference file from its first rule sentence to the end and checks that the file holds exactly these sentences, so a removed, changed or added sentence fails).
- Records: DL-054 (`tighten`), the DL-013 row and `source-map.md` row of R-EXH-3 name it; D-035 in zh and en; D-013 item 4 points to D-035; the "other partial reuse" sentence of D-021 item 2 is marked `historical` (zh and en); REQ-012 acceptance item and three source entries; one `docs/requirements/log.md` row; CHANGELOG; FU-071.
- Completeness checks of this commit (`dev-plan` step 6; `git --no-replace-objects --literal-pathspecs -c core.quotePath=false grep --cached -c -F -i -e '<string>' -- .` on the staged tree, each exit 0; counts before this record was added):
  - IDs: `R-EXH-3` 49 files, `DL-013` 12, `REQ-012` 40, `D-013` 35, `D-021` 10, `DL-054` 10, `D-035` 8, `Issue #68, E2` 7, `Issue #68，E2` 4, `FU-071` 10; the new IDs appear in every record that names them (rule text, deltas, source map, design record zh and en, REQ-012, log, CHANGELOG, FU-071, tests).
  - `Other partial reuse` and `follows R-CAP-3`: outside the `.dev/` records of this Issue and of older Issues, the old general sentence stays only in the DL-013 row (now with the DL-054 note), `docs/requirements/log.md` (history row of 2026-10-28), the CHANGELOG line of this Issue and the tests; the new narrowed sentence is in R-EXH-3, the `source-map.md` row and DL-054; R-EXH-3 and `dev-gate` no longer keep the general sentence (wording corrected after SCAN134D-05).
  - `reuse follows the existing R-CAP-3`: D-021 item 2 (en, marked `historical`) and REQ-012 (the E2 item, now "narrowed by Issue #134, below").
  - `provably unaffected`: R-EXH-3 (now "only in the two cases below"), R-REV-7 at `skills/dev-core/SKILL.md:135` (the reuse after a change that R-REV-7 allows; unchanged by design), D-013 item 4 (points to D-035), REQ-012 acceptance, the DL-013 and source-map rows, old records.
  - `其他部分重用`: D-021 item 2 (zh, marked `historical`); `未受之後任何變更影響`: D-013 item 4 (zh, points to D-035).
  - Co-change rule 1: REQ-012 changed; one new `docs/requirements/log.md` row names it. Co-change rule 2: the quote 「全照建議」 with the card list is in the CHANGELOG, the REQ-012 source entry, D-035 (zh and en), DL-054, the log row and FU-071.
  - `bash scripts/validate.sh`: exit 0, `Ran 491 tests`, `OK (skipped=3)`, `validate.sh: all checks passed` (run before the last REQ-012 wording change; re-run on the final index below).
  - Final run on the index after the REQ-012 wording change: `bash scripts/validate.sh` exit 0, `Ran 491 tests`, `OK (skipped=3)`, `validate.sh: all checks passed` (this plan record was appended after the run; `.dev/` files are not tested).
- Line numbers in sections Facts, D1 and D3 of this plan and in `cards-1.md` refer to `7e94bdbc251830db3481fe539c655a8f73a53ced`, the base of revisions 2 to 5; after Issue #135 merged they moved (SCAN134D-01). The rule text names no line numbers.
- Commit scan of the first commit: FINDINGS, NITs SCAN134D-01 to -05 only (references and fact marks in records), all fixed before the commit; read back `PASS model=opus tier=3 effort=xhigh`, exit 0, after its task notification.
- Validation after the SCAN134D fixes: `bash scripts/validate.sh` exit 0, `Ran 491 tests`, `OK (skipped=3)`, `validate.sh: all checks passed`.
- Completeness checks of the second commit (staged tree, same command form, each exit 0, files; counts before this record was added): `in the form of the precondition` 1 (the reference file only), `ignore-submodules=none` 25, `core.quotePath=false` 26, `single-value option` 1 (this plan); co-change rule 1: no file under `docs/requirements/` changed. Validation: `bash scripts/validate.sh` exit 0, `Ran 497 tests`, `OK (skipped=3)`, `validate.sh: all checks passed`.
- Third commit: the main agent's command-text check of each `--range` value now names check 7 of the script (path allowlist of check 5, `1 <= start <= end`, `end - start + 1 <= 5`), as D1 and D2 step 1 ask; reviewer step 1 keeps "as the main agent does above". Written by `dev-implementer`, requested opus/xhigh (one escalation step of R-DEL-2 for the fixing side after a fix round that did not solve its problem; the main session is at `high`); read back after its task notification: `PASS model=opus tier=3 effort=xhigh expected=opus/xhigh expected_tier=3 floor=work`, exit 0. The main agent checked the new sentence against `path_ok` and `parse_ranges` of the script, and checked that `test_every_rule_sentence` fails for a removed, a changed and an added sentence (patched `read`, no file change).
- Completeness checks of the third commit (working tree, each exit 0, files; counts before this record was added): `check 7 of` 3 (the reference file, the test file and the plan line above), `test_every_rule_sentence` 2 (the test file and this plan), `RULE_SENTENCES` 1; co-change rule 1: no file under `docs/requirements/` changed. Validation: `bash scripts/validate.sh` exit 0, `Ran 498 tests`, `OK (skipped=3)`, `validate.sh: all checks passed`.
- Fourth commit: form `full` now means the complete review with no partial reuse; a Merge Review that reuses evidence by E2 records `Form: E2` and names the form of the review under it (reference `## Record`, `review-report.md` field meanings), and the first sentence on the forms starts "Apart from E2 of R-EXH-3", so an E2 review cannot be recorded as `full` and then taken as `F` (card I134-C4 (d)). The script docstring now says that the first git call runs from the caller's directory. Written by `dev-implementer`, requested opus/xhigh (the escalated setting of node U is kept, R-DEL-2); read back after its task notification: `PASS model=opus tier=3 effort=xhigh expected=opus/xhigh expected_tier=3 floor=work`, exit 0. The main agent read the word diff and searched the records for other definitions of form `full` (the strings "other than E2" and "full" followed by a backtick); the search for "other than E2" missed the D2 definition, whose phrase is split across a line break (corrected in the fifth commit).
- Completeness checks of the fourth commit (working tree, each exit 0, files; counts before this record was added; the plan line above counts): "records `Form: E2`" 3 (the reference file, the test file and this plan), `no partial reuse` 4 (the reference file, `review-report.md`, the test file and this plan), `test_e2_is_never_form_full` 1 (the test file); co-change rule 1: no file under `docs/requirements/` changed. Validation: `bash scripts/validate.sh` exit 0, `Ran 499 tests`, `OK (skipped=3)`, `validate.sh: all checks passed`.
- Fifth commit: the citations of R-EXH-3 leave the references given to a reviewer (REQ-022 acceptance item 2, `docs/requirements/REQ-022-single-source-rules.md:61-64`): the `E2` meaning of the `Form` field of `review-report.md` now reads "`E2`: also the form of the review under it"; in `fix-delta-review.md` the heading loses "(R-EXH-3)", the first sentence on the forms starts "Apart from E2, it has", and the `## Record` sentence reads "reuses evidence by E2 records `Form: E2`". D2 of this plan now defines form `full` "with no partial reuse" (the phrase "other than E2" deleted), and the fourth-commit record above now says that its search missed that definition instead of a claim that was false (R-EVD-3). `tests/test_fix_delta_rules.py` follows the new text, and `test_e2_is_never_form_full` checks that the `Form` field of `review-report.md` and the whole of `fix-delta-review.md` hold no "R-EXH-3". The rule text changes only delete words (card I134-IR4-C1 (b): 「(b) 刪掉所有 ID」, relayed by the orchestrator session on 2026-12-12; the card is kept outside the PR branch, R-EXH-3). Written by `dev-implementer`, requested opus/xhigh (the escalated setting of node U is kept, R-DEL-2); read back after its task notification: `PASS model=opus tier=3 effort=xhigh expected=opus/xhigh expected_tier=3 floor=work`, exit 0. The main agent read the word diff: only deletions in the two references and in D2, the corrected clause of the fourth-commit record, this record and the test changes.
- Completeness checks of the fifth commit (working tree, `grep -c -F`, each file listed, exit 0 or 1 for no hit): over the files given to a reviewer (`skills/dev-review/references/review-report.md`, `skills/dev-gate/references/fix-delta-review.md`, `skills/dev-deliver/references/task-brief.md`, `agents/*.md`): `R-EXH-3` 0, `R-EXH-4` 0, `R-VER-2` 1 (`review-report.md` line 91, on main before this change; a follow-up Issue handles it). Co-change rule 1: no file under `docs/requirements/` changed. Validation: `bash scripts/validate.sh` exit 0, `Ran 499 tests`, `OK (skipped=3)`, `validate.sh: all checks passed`.
- Sixth commit: the answer 「(b) 刪掉所有 ID」 to card I134-IR4-C1 (relayed by the orchestrator session on 2026-12-12) is now quoted in `CHANGELOG.md` and D-035 (zh and en) with its effect, and in the source of DL-054 (co-change rule 2); the fifth-commit record above marks the quote as relayed (R-EVD-3). The REQ-012 source entry, the log row and the FU-071 row of the list above do not get it: the answer changes no requirement and not FU-071 (Issue #142 for line 91 is not in that list), and the fifth commit changed no file under `docs/requirements/` (co-change rule 1 does not apply). Written by `dev-implementer`, requested opus/xhigh (the escalated setting of node U is kept, R-DEL-2); read back after its task notification: `PASS model=opus tier=3 effort=xhigh expected=opus/xhigh expected_tier=3 floor=work`, exit 0. The main agent read the word diff: only the added quote and its effect, and the relayed mark.
- Completeness checks of the sixth commit (working tree, `git grep -n -F`, exit 0 with a hit, 1 with no hit): `IR4-C1` in `.dev/issue-134/plan.md` (fifth- and sixth-commit records), `CHANGELOG.md`, `docs/design-proposal.md` (zh and en D-035) and `skills/dev-core/deltas.md` (DL-054), counts before this record was added; over the files given to a reviewer, `R-EXH-3` 0, `R-EXH-4` 0, `R-VER-2` 1 (`review-report.md` line 91, Issue #142). Validation: `bash scripts/validate.sh` exit 0, `Ran 499 tests`, `OK (skipped=3)`, `validate.sh: all checks passed`.
