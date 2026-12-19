# Design review round 1: plan revision 1 (deep and security)

Written per ASD-STE100 principles; full conformance not verified.

- Target: working tree at base `f3dd7f51c5d38d4be4e29fad35c30542666f3c6a`
  plus the uncommitted plan revision 1, `graph.json`, REQ-034 and the
  `index.md` and `log.md` rows. CB-4 before the dispatch and after both
  notifications: status sha256 `1c851e3b…8c2f`, diff sha256
  `c8d9c86e…89c0`, staged diff sha256 the empty-input hash (nothing
  staged), HEAD the base; unchanged. Reviewer-acceptance `check`: `PASS`.
- Reviews: `dev-reviewer` (deep, IDs DR1-…) and `dev-security-reviewer`
  (security, IDs DS1-…), both requested opus/xhigh. Read-back of both:
  `git --no-replace-objects cat-file blob f3dd7f51c5d38d4be4e29fad35c30542666f3c6a:skills/dev-core/scripts/model_effort_readback.py | python3 -I - subagent --config-base f3dd7f51c5d38d4be4e29fad35c30542666f3c6a --floor review-scan …`
  → `PASS model=opus tier=3 effort=xhigh expected=opus/xhigh expected_tier=3 floor=review-scan`, exit 0.
- Reviewer verification: the deep reviewer ran
  `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -q`
  (565 tests, OK, skipped=3). Neither reviewer ran a scratch reproduction
  (their agent files allow only temporary files that a named test makes);
  their Git-behavior claims are marked as inference in their reports.
- Security Diff Scan of the design: applicable (agent tool policy, commit
  gate integrity, the substitute detection of the acceptance record, a new
  test that runs Git); status FINDINGS (DS1-01 to DS1-04).
- Two MUST-FIX from each review; first round on these mechanisms, so
  R-VER-2 does not apply. The reviews disagree on DR1-05/DS1-01 (REQ-GAP
  versus MUST-FIX in-scope): the model and effort were re-assessed
  (R-DEL-2); opus/xhigh stays for the next round, because the disagreement
  is about the requirement relation, not a missed defect.
- The orchestrator session sent engineering input on DS1-01 to DS1-04
  (data, R-AUTH-1): tie the existing post-commit read-back to the staged
  hash in one sentence, an exit-status check in the existing command form,
  narrow fixes for DS1-03 and DS1-04, no new gate.

## Findings and dispositions

| ID | Severity | Finding (short) | Class | Disposition |
| --- | --- | --- | --- | --- |
| DS1-01 / DR1-05 | MUST-FIX (DS1-01); REQ-GAP (DR1-05) | No step checks that the commit records the reviewed staged candidate (`git commit -a`, a path, `--amend`, a hook that stages files) | necessary fix | Fixed in plan revision 2 (E6). Relation `in-scope`: REQ-034 Need says the review "covers what the commit will record", and the design premise P1 was false for these agent and host errors; a Core integrity blocker is fixed in this round either way (R-REV-3). DR1-05 as REQ-GAP is `Rejected` with this reason. Fix: one sentence in the existing post-commit read-back of `dev-implement` (parent, index equal to HEAD, staged hash against the bound HEAD) |
| DS1-02 | MUST-FIX | The staged hash had no exit-status rule; a failed command gives the empty-input hash everywhere | necessary fix | Fixed in revision 2: E1, E2 and E6 take the hash with the exit-status check of CB-4; a failed or missing command is `NOT_RUN` |
| DR1-01 | MUST-FIX | E1 text named `git add -N`, which REQ-034 and the E4 test forbid | necessary fix | Fixed by deletion: E1 says only that no binding command writes the index or the working tree |
| DR1-02 | MUST-FIX | E3 dropped the binding of untracked content for working-tree reviews (R-REV-6, Core `review-and-security.md` review-risk-timing) | necessary fix | Fixed: the working-tree identity adds the SHA-256 of `git ls-files --others --exclude-standard \| git hash-object --stdin-paths` (writes nothing; tested, plan F7) (`--no-filters` added after implementation review round 1, IS1-02: `git hash-object --no-filters --stdin-paths`) |
| DS1-03 | SHOULD-FIX | `git show :<path>` puts a candidate file name into a reviewer's shell command | necessary fix | Fixed: the reviewer reads a staged file by the full blob ID that `git --no-replace-objects diff --cached --raw --no-abbrev` gives for it (the fourth field; the `index` line of the `--binary` diff is abbreviated, plan F8), checked in the text against `[0-9a-f]{40}` or `[0-9a-f]{64}` (corrected after IR1-02) |
| DR1-03 | SHOULD-FIX | The reading rule was only in `dev-review` step 1, which the reviewer does not read; a partly staged path was listed as "not in the target" | necessary fix | Fixed: E2 says the brief gives the rule; the list names unstaged changes and untracked files, and Read, Grep and Glob show the working-tree copy, so a partly staged path is read only in its staged form |
| DS1-04 / DR1-06 | SHOULD-FIX | The E4 temporary repositories did not remove inherited `GIT_*` variables | necessary fix | Fixed in E4: the existing pattern (every `GIT_*` and `XDG_CONFIG_HOME` removed, `GIT_CONFIG_NOSYSTEM`, a temporary `HOME`); commands run as argument lists, no shell |
| DR1-04 | NIT | The commit order of `dev-implement` puts the review before staging | regression of documentation | Fixed: one clause in `dev-implement` commit order step 1 |
| DR1-07 | NIT | Two plan locators were wrong (F4, the agent-file line) | false documentation | Fixed in revision 2 |

Writing spot-check (deep review): "It takes the staged hash" had no clear
subject; the E3 Target field nested `|` alternatives. Both fixed in
revision 2.

## Residual risk taken from the reports (not findings)

- P3 counter-reading: E2's void clause could read as a new substitute
  detection. Revision 2 words it as target binding (R-REV-6: the review is
  then not a review of the candidate), and D-042 records the reading.
- The accepted text of `reviewer-acceptance.md` implies that CB-4 covers
  the index; a staged-content change with the same status line is not seen
  by CB-4 (pre-existing; fixing it is a setup change; follow-up
  candidate).
- The R-REV-9 commit scan window and the reviewer's own Target line do not
  repeat the staged hash; the gate comparison catches a lasting change.
- Untracked symbolic links (Read follows them), textconv in a reviewer's
  plain `git diff`, Git LFS pointers, `core.fsmonitor`, and `.gitattributes`
  effects on the hash (fails closed): pre-existing or out of the threat
  model.
- CB-4's `git diff HEAD` can still rewrite the stat data of `.git/index`
  (pre-existing, `dev-retro` read-back).
- Tests run on the working tree, not on the staged candidate (R-CAP-3).

## Lesson candidates

- From DR1-05 (REQ-GAP raised): when a binding is taken before an action
  and a tool can change the input between the binding and the action, the
  action needs a read-back of its content (inference; one event).
