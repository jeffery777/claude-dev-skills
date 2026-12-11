# Shared design review round 1: triage (Issues #134 and #135)

Written per ASD-STE100 principles; full conformance not verified.

Reports: the security report (DR-S-01 to DR-S-12) and the deep report
(DR-D-01 to DR-D-11); both were removed by card I135-IR1-C1 (b), and this
triage keeps each finding ID, severity and disposition. Both
reviews count (read-back `PASS` at `opus`/`xhigh`, `floor=review-scan`;
`.dev/issue-135/plan.md`, section "Shared design review round 1").

Order of judgment (R-REV-4): threat model, then requirement, then fix. Every
finding below is in the threat model (agent or host errors, program or
config-parsing bugs); none is deliberate runtime tampering. "Fix in rev. 2"
means: the main agent fixes it in revision 2 of the plan after the cards are
answered, because the fix depends on the answer or on the same text; no card
is needed for the finding itself. The fixes of revision 2 get a narrow
independent confirmation before implementation (R-REV-4).

## Issue #134

| Finding | Severity | Class | Disposition |
| --- | --- | --- | --- |
| DR-S-01, DR-D-01 | MUST-FIX | necessary fix | Fix in rev. 2: D1 takes `B0`, `M0` and `H0` from the record of the complete Merge Review of `H0` that this session dispatched and read back; it checks current base = `B0`, `merge-base(B,H1)` = `merge-base(B,H0)` = `M0`, and no merge commit in `H0..H1`; "base" as `dev-gate` step 1 binds it; the session that dispatches the new review runs D1 itself |
| DR-S-02, DR-D-03 | MUST-FIX / SHOULD-FIX | necessary fix; numbers by card I134-C2 | Fix in rev. 2: count removed and added lines per hunk and in total; insertion point rule `s-1 <= N <= e`; byte bounds |
| DR-S-03, DR-D-02 | MUST-FIX | necessary fix | Fix in rev. 2: `diff-tree -r --raw -z --no-renames --ignore-submodules=none`, modes `100644` on both sides only; hunks with `--no-color --no-ext-diff --no-textconv --no-relative --ignore-submodules=none --src-prefix=a/ --dst-prefix=b/ -U0` and a pinned `--diff-algorithm`; run from the top of the worktree; `--numstat` counts equal the parsed hunks, `-` fails; one test per config case |
| DR-S-04 | SHOULD-FIX | necessary fix | Fix in rev. 2: the reviewer checks the IDs against the `H0` report and the gate binding, regenerates the diff and re-runs D1 itself (read-only); a mismatch gives form `full` |
| DR-S-05 | SHOULD-FIX | necessary fix; chaining by card I134-C4 | Fix in rev. 2: the review of `H0` is the complete Merge Review of `H0` in this session; the new review uses the Merge Review mode and floor (deep, tier 3, `xhigh`) |
| DR-S-06, DR-D-04 | SHOULD-FIX | necessary fix | Fix in rev. 2: form `fix-delta` runs the completeness checks of `dev-review` step 2 at `H1` and on each commit of `H0..H1`; the #134 plan gets its own completeness-check section |
| DR-S-07 | SHOULD-FIX | needs human decision | Card I134-C1 |
| DR-S-08 | SHOULD-FIX | necessary fix; (d) by card I134-C5 | Fix in rev. 2: base literal rule, empty output = FAIL, time limit, no run by path inside the repository |
| DR-S-09 | NIT | necessary fix | Fix in rev. 2 (both plans): `git push --no-recurse-submodules 'origin' <full ID>:refs/heads/<branch>` with dry-run and push scan |
| DR-D-05 | NIT | necessary fix | Fix in rev. 2: Out line as DR-D-05 proposes (R-REV-9 allows no reuse; the reuse of R-REV-7 at `skills/dev-core/SKILL.md:135` stays) |
| DR-D-06 | REQ-GAP | needs human decision | Card I134-C3 |
| DR-D-07 | REQ-GAP | needs human decision | Card I134-C4 |
| Residual items of both reports for #134 (ranges file location, findings of the security review and scans of `H0`, the "because" inference mark, the reviewer widening the scope when a dependent part is found, bilingual decision record) | below threshold | worth improving | Fix in rev. 2 |

## Issue #135

| Finding | Severity | Class | Disposition |
| --- | --- | --- | --- |
| DR-D-08 | MUST-FIX | needs human decision | Card I135-C2 (mechanism and stated time) |
| DR-S-10 | MUST-FIX | needs human decision | Card I135-C4 (when Issue #135 closes) |
| DR-D-09 | SHOULD-FIX | necessary fix | Fix in rev. 2: owner, verifiable premise with a source or an "unverified" mark, upkeep of the premise (re-test on a host change, as REQ-009 does), stop and handover to the user when the owner never sees the wait; what the orchestrator may copy from the session tool; placement where the merging session reads it (`readback-gate.md`) |
| DR-D-10 | REQ-GAP | needs human decision | Card I135-C3 |
| DR-S-11 | NIT | necessary fix | Fix in rev. 2: acceptance 2 adds "a change of the evidence of the end changes DL-042 and needs the user's decision (card I135-C1)" |
| DR-S-12 | SCOPE-CREEP | worth improving (delete) | Fix in rev. 2: the wait line names the dispatch description only; the wait line and any session link never go into a committed or posted record or a saved headless output |
| DR-D-04 (#135 part) | SHOULD-FIX | necessary fix | Fix in rev. 2: co-change rule 2 for the CHANGELOG quote; search list with IDs first (`DL-042`, `DL-052`, `REQ-009`, `REQ-017`) |
| DR-D-11 | NIT | necessary fix | Fix in rev. 2: remove "node V" or add the node, by card I135-C4 |
| Residual items for #135 (delete M1 step 1 or name a tool; headless run: read-back `unknown` and the run ends with its facts; a distinctive literal instead of `waiting for`; the orchestrator reads the child state only with the host session tool; "resume" already means a subagent resume; `workflow.md:57` not `:55`; host facts from the system prompt marked as unverified for the orchestrator's host; M3 notes: the hand-back is subagent text, FU-055, an end record would need fields the script does not read) | below threshold | worth improving | Fix in rev. 2; card I135-C1 states the M3 notes |
| Card I135-C5 (host report, Issue item 4) | — | user decision by the Issue | Card I135-C5 |

## Host tools found (R-CAP-1 Discover, for card I135-C2)

Fact (tool descriptions loaded in this session with ToolSearch, 2026-12-11):
`Monitor` streams the stdout lines of a script as notifications and
expires after at most 30 minutes; `CronCreate` enqueues a prompt at a time,
the job is session-only, and its description says "Jobs only fire while the
REPL is idle"; `Bash` with `run_in_background` re-invokes the session when
the command exits. Unverified: whether any of these starts a turn in a
desktop child session when the task notification of a subagent did not; a
background `Bash` end and a `Monitor` event are host notifications of the same
kind as a task notification (inference), so they can have the same defect.
