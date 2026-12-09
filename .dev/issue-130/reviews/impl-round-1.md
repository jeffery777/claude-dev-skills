# Issue #130 implementation review (node R), round 1

Written per ASD-STE100 principles; full conformance not verified.

## Binding

- Base and HEAD: `005f3b88c7d1519a76b8a01caae92f1f45a0af2b` (branch
  `130-release-v0-3-0`); nothing committed.
- Target: the tracked diff `git diff HEAD -- CHANGELOG.md
  .dev/followups.md` (SHA-256 `472a7b449c810d8cf8f3ea56d37416460cf180f99bd16ab79d98cb59f8d0a998`)
  and the untracked files under `.dev/issue-130/` (SHA-256 at the review):
  `plan.md` `abe3736490967e6501d0aaeeaa0ba1241899f935689ce348889d264813635926`,
  `cards-1.md` `fa9fed81dce3222abefca9012501ca1424f3023401d9d2ad8e2168be794fe745`,
  `cards-2.md` `84567c8fee91ce6cd62e127b39caf6982f2c073098b4ad394b39cfad7b2bc112`,
  `graph.json` `abb3db4fe95df4b9c7263fe2c87acc50f7f5ec863aae938637ab7e5f432c389d`,
  `events.jsonl` `109c1e90973167bd53b82ad6cf188f6f988c86d5bbdc031810cb364d2cb51331`,
  `reviews/design-round-1.md` `c3395f00fd7449383d49a09745594bf0be73add760337e8d79af81afb2021f9e`,
  `release-notes-v0.3.0.md` `226da7c4778baa8e9788c2f64a1d4cf7996016dddc32082c91367c6bce759352`
  (`shasum -a 256`, main agent, before the dispatch).
- Before the reviews (same Bash command): reviewer acceptance check
  `PASS` (exit 0); CB-4: HEAD `005f3b8…`, status hash `3b83c1ad…baf1`,
  diff hash `472a7b44…a998`, hash of the `.dev/issue-130/` file list with
  hashes `bd566599…c5d6`. After both reviews: the same four values.

## Dispatches and read-back (R-DEL-2, DL-052)

| Review | Agent | Requested | Read-back (copy at the base, `--config-base`, `--floor review-scan`) | Counts |
| --- | --- | --- | --- | --- |
| Deep (`review-deep`) | `dev-reviewer` | `opus` / `xhigh` | `PASS model=opus tier=3 effort=xhigh expected=opus/xhigh expected_tier=3 floor=review-scan`, exit 0 | yes |
| Security Diff Scan (`review-security`) | `dev-security-reviewer` | `opus` / `xhigh` | `PASS model=opus tier=3 effort=xhigh expected=opus/xhigh expected_tier=3 floor=review-scan`, exit 0 | yes |

Each read-back ran after the task notification of its run; the agent ID
came from the harness line of the dispatch result and equals the
`<task-id>` of the notification. Effective values: `unknown`.

## Results

- Deep review: no `MUST-FIX` or `SHOULD-FIX`; three `NIT`s. It confirms
  that the lead equals the card texts (its own `diff`: `IDENTICAL`), the
  Issue #128 entries and the `[0.2.0]` and `[0.1.0]` sections are
  unchanged, the quotes match the records, the FU-067 note is append-only,
  D6 values and command fields are valid, and the round-1 design fixes
  are in place (R-REV-4). It ran `verify_core.py`, `check_core_coverage.py`,
  `check_pack.py` (OK), `python3 -m unittest discover -s tests` (431
  tests, OK, 3 skipped) and `graph.py validate` (`ok`); it did not run
  `claude plugin validate`.
- Security Diff Scan: `PASS` with one `NIT`. No private data found by the
  R-REV-9 `awk` check and its extra checks (a scan never claims that it
  found every secret). DRS-001 to DRS-007 confirmed fixed.

## Findings and dispositions

| ID | Relation | Severity | Summary | Class | Disposition |
| --- | --- | --- | --- | --- | --- |
| IR-003 / IS-001 | in-scope | NIT | Notes said "New tests cover the read-back of each dispatch"; `tests/test_each_dispatch_readback.py` compares rule text only (its docstring) | necessary fix (public text) | Fixed: zh 「新增測試，檢查每次 dispatch 讀回的規則文字」, EN "New tests check the rule text of the read-back of each dispatch" |
| IR-001 | in-scope | NIT | `plan.md` said the lead is "the lead of card C3" and quoted an old item 4 sentence; items 2 to 5 come from card R1-C1 (a) | necessary fix | Fixed: D2 and "Card answers" say "as card R1-C1 (a) changes items 2 to 5"; the old quote is removed |
| IR-002 | in-scope | NIT | Card R1-C1 gave as basis for "not tested in this pack" that the Issue #128 smoke test read back only subagents; `.dev/issue-128/plan.md:73-84` also lists one read of the session tool for that session itself | keep as is (public text) / necessary fix (record) | Correction recorded here, the answered card is not edited: Issue #128 read the host's session tool once, for its own session (`.dev/issue-128/plan.md:80-84`); no read of a session that the main agent started is tested. So the public text "this read is not tested in this pack" (a read of a started session) stays true |

Residual risks of the reviews and what was done:

| ID | Source | Item | Disposition |
| --- | --- | --- | --- |
| RR-1 | security | D6 step 3 asked the scan report to name each SHA-256 but not to compare it | Fixed: each value must equal the SHA-256 of that file, or the scan does not count |
| RR-2 | security | D6 step 6 forbade a list of flags (a blacklist), without `--discussion-category`, short flags or asset files | Fixed: "Run only this form, with no other option or argument" with examples |
| RR-3 | security | D6 did not say what a blocking finding of a scan that counts does | Fixed: it stops the work before step 4; the fix needs a new PR (step 9) |
| RR-4 / R-A | security, deep | D6 step 7 did not say how the `body` hash is made; `--jq .body` adds a line break | Fixed: hash the UTF-8 bytes of the JSON string. Checked on `v0.2.0` (2026-12-08): JSON string `d762e88c…fb28` equals the notes blob at `fcea1a8` (`d762e88c…fb28`); `--jq .body` gives `276b8b97…46fb` |
| RR-5 | security | A local tag `v0.3.0` before the create is not checked (inference: effect on `gh release create` not verified) | Fixed: D6 step 5 checks that `git rev-parse -q --verify refs/tags/v0.3.0` prints nothing |
| — | deep | D6 step 3 did not ask for `<M>` as a literal (an empty variable reads the index copy) | Fixed: "with `<M>` written as the full 40-hex literal" |
| RR-6 | security | The SHA-256 of `cards-1.md` changed after the design review (`d074fc58…` to `fa9fed81…`) | Keep as is: the only change after the design review is the line reference `deltas.md:5` to `deltas.md:4-5` (design round 1, RR-6). The earlier file was untracked and has no copy, so this statement is the main agent's own record (unverified by a reviewer) |
| RR-7 | security | zh 「只取這兩個值」 can be read as "reads only two values" | Keep as is: it is the user's wording of card I128-R2-C2, and the next sentence limits what goes into records; EN "copies only these two values" is the `CHANGELOG.md` text |
| RR-8 | security | `plan.md` node T said "D6 steps 2 to 10", `graph.json` "1 to 10" | Fixed: `plan.md` says "D6 steps 1 to 10" |
| — | deep | Lead item 5 says "reads", R-DEL-2 says "may read" | Keep as is: the lead is the text of card R1-C1 (a); the notes say "When the main agent reads" |
| — | deep | The SEC129-01 note does not point to the Verification plan cell | Keep as is: the note says "for the design card of this row"; the content is complete |
| — | deep | "The README does not change" in the notes has no line in the section | Keep as is: true (`git diff --stat v0.2.0 005f3b8` has no README; this change has none) |

## Narrow confirmation (R-REV-4)

The fixes above change public text (the notes) and the handover (D6).
The narrow independent confirmation of the fix diff ran before the
commit:

- Target: the fix diff between the files of the review and the files
  after the fixes (SHA-256 `46251444…0d64a`). The reviewer applied it in
  reverse in memory and got the review hashes of the notes and
  `plan.md`, so the fix diff is the full change after the review. The
  tracked diff did not change (`472a7b44…a998`).
- Before the dispatch (same Bash command): reviewer acceptance check
  `PASS` (exit 0); CB-4: HEAD `005f3b8…`, status hash `d05979bd…ad4b`,
  diff hash `472a7b44…a998`, hash of the `.dev/issue-130/` file list
  with hashes `d7ae5ede…e46a`. After the confirmation: the same four
  values.
- Dispatch: `dev-security-reviewer`, requested `opus` / `xhigh`.
  Read-back (copy at the base, `--config-base`, `--floor review-scan`),
  after the task notification: `PASS model=opus tier=3 effort=xhigh
  expected=opus/xhigh expected_tier=3 floor=review-scan`, exit 0. Counts:
  yes.
- Result: IR-001 to IR-003, RR-1 to RR-5, RR-8 and the literal-`<M>` fix
  are `CONFIRMED`. The kept items RR-6, RR-7 and the three kept items of
  the deep review are reasonable. No private data found (the R-REV-9
  `awk` check and extra checks; a scan never claims that it found every
  secret). New findings: five `NIT`s.

| ID | Relation | Severity | Summary | Class | Disposition |
| --- | --- | --- | --- | --- | --- |
| NC-001 | in-scope | NIT | D6 step 3 said that the notes fix "needs a new PR (step 9)"; step 9 is the date fix PR | necessary fix (handover) | Fixed: step 3 gives the rule itself: `M`, the reviewed head, the notes SHA-256, every scan and the approvals bind to the new PR and its merge commit |
| NC-002 | in-scope | NIT | The IR-002 summary cited `.dev/issue-128/plan.md:75-84`; that bullet starts at `:73` | necessary fix (record) | Fixed: `:73-84` |
| NC-003 | in-scope | NIT | D6 step 5 said "RR-4 of round 1"; this Issue now has two round-1 records | necessary fix (handover) | Fixed: "RR-4 of design round 1" |
| NC-004 | in-scope | NIT | This section pointed to a "next section" that did not exist | necessary fix (record) | Fixed: this section holds the result |
| NC-005 | in-scope | NIT | D6 step 3: "whose SHA-256" can refer to the literal `<M>` | necessary fix (handover) | Fixed: the literal is in parentheses, and the notes SHA-256 is a separate clause |

The NC fixes change only `plan.md` (D6 steps 3 and 5, and the review
record) and this record. Their narrow confirmation (R-REV-4) is part of
the dispatch of the R-REV-9 commit scan of node G. Its result is in the
gate record of node G, outside the repository (R-REV-9: a scan record
never goes into the commit that it covers).

The first commit scan dispatch of node G (read back `PASS`) confirmed
NC-001 to NC-005 and gave three `NIT`s on the node G records in
`plan.md`. They are fixed before the next commit scan, which also
confirms them:

| ID | Relation | Severity | Summary | Class | Disposition |
| --- | --- | --- | --- | --- | --- |
| NC2-001 | in-scope | NIT | The completeness-check results gave totals for groups of files; `dev-plan` step 6 asks for one row per file with hits | necessary fix (record) | Fixed: one row per file |
| NC2-002 | in-scope | NIT | Rows with the reason "still true" had the disposition `historical`; the K7 reason did not fit each file; the K1 reason for `.dev/followups.md` named only the Status cell | necessary fix (record) | Fixed: these rows are `noted`, with a reason per file kind; the K1 reason no longer limits the DL-049 text to the Status cell |
| NC2-003 | in-scope | NIT | The plan status said that the completeness checks were still to run | necessary fix (record) | Fixed: the status says that they ran |

## Lesson candidates

- When a later card changes text that an earlier card chose word for
  word, search the plan for each "card Cn" and "word for word" claim
  (IR-001).
- A card that cites "the smoke test did only X" cites the original smoke
  test list, not a summary row (IR-002).
- A release-body hash read-back names its method: `gh --jq .body` adds a
  line break (RR-4; a residual risk of Issue #126 that came back).
- A public line about tests that compare rule text says "check the rule
  text", not "cover the behavior" (IS-001).
- When one Issue has a design record and an implementation record of
  the same round number, a cross-reference names the kind of record
  (NC-003).
- A handover step that uses the rule of another step writes the rule
  itself, not only the step number (NC-001).
