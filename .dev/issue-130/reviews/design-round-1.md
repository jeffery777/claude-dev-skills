# Issue #130 design review, round 1

Written per ASD-STE100 principles; full conformance not verified.

## Binding

- Base and HEAD: `005f3b88c7d1519a76b8a01caae92f1f45a0af2b` (branch
  `130-release-v0-3-0`).
- Targets (untracked), SHA-256 at the review:
  `.dev/issue-130/plan.md` `e116312c41d8798ceda606c644b440a969f5a079e02915bcf31224542c8d5c4d`,
  `.dev/issue-130/cards-1.md` `d074fc58cc211761f577be87d065c0a1fbab41ca9206b83a296722d04915774b`,
  `.dev/issue-130/graph.json` `b90886107ad4303b70ecf48cb57b0ff87c59561fda0f2cd6843752e3f286da47`,
  `.dev/issue-130/events.jsonl` `e65d3cf17f7a9f8b3c6a90f556a437ad4180adf9907a0968d372464f0334bd7e`
  (values from the two reports; the main agent did not hash each file
  separately before the dispatch).
- Before the reviews (main agent, same Bash command): the reviewer
  acceptance check gave `PASS` (exit 0); CB-4: HEAD `005f3b8…`, status
  hash `0772cfe1…3138`, diff hash `e3b0c442…b855` (empty diff), hash of
  the four design files together `48317659…72d2`. After both reviews: the
  same four values (CB-4 not changed).

## Dispatches and read-back (R-DEL-2, DL-052)

| Review | Agent | Requested | Read-back (copy at the base, `--config-base`, `--floor review-scan`) | Counts |
| --- | --- | --- | --- | --- |
| Deep (`review-deep`) | `dev-reviewer` | `opus` / `xhigh` | `PASS model=opus tier=3 effort=xhigh expected=opus/xhigh expected_tier=3 floor=review-scan`, exit 0 | yes |
| Security (`review-security`) | `dev-security-reviewer` | `opus` / `xhigh` | `PASS model=opus tier=3 effort=xhigh expected=opus/xhigh expected_tier=3 floor=review-scan`, exit 0 | yes |

Call form: `git --no-replace-objects cat-file blob
005f3b88c7d1519a76b8a01caae92f1f45a0af2b:skills/dev-core/scripts/model_effort_readback.py
| python3 -I - subagent --config-base
005f3b88c7d1519a76b8a01caae92f1f45a0af2b --floor review-scan …`. Each
read-back ran after the task notification of its run; the agent ID came
from the harness line of the dispatch result and equals the `<task-id>`
of the notification. Effective values: `unknown`.

## Findings and dispositions

Class (R-REV-4): necessary fix, worth improving, keep as is, or needs
human decision. Threat model: agent and host errors, program or parsing
bugs.

| ID | Relation | Severity | Summary | Class | Disposition |
| --- | --- | --- | --- | --- | --- |
| DRS-001 | in-scope | MUST-FIX | D6 step 3: the R-REV-9 text scan of the Release text was not a read-back dispatch; under DL-052 a scan that is not read back counts as no scan | necessary fix | Fixed: `plan.md` D6 step 3 names the `dev-security-reviewer` dispatch at `opus` / `xhigh`, the read-back with `--floor review-scan` and `--config-base` at the bound base, and a stop before step 4; node T DoD |
| DRS-002 | in-scope | SHOULD-FIX | D6 by reference to Issue #126 plus a short form: card numbers differ, guards lost, no review sees the assembled text | necessary fix | Fixed with DR-001: D6 is written in full in `plan.md`; the merge card quotes it word for word |
| DR-001 | in-scope | SHOULD-FIX | Same mechanism as DRS-002 (card numbers C6/C10 of #126, lost sentences of steps 4, 5, 8 and 10) | necessary fix | Fixed: D6 in full with the #130 card numbers, no #126 finding IDs, immutable releases read 2026-12-08; node R reviews it |
| DR-002 | in-scope | SHOULD-FIX | The guard against an early close of Issue #130 covered only the PR body, not the squash text or `closingIssuesReferences` | necessary fix | Fixed: D6 step 0 (squash text, `closingIssuesReferences` empty, no linked branch) and step 2 (Issue `OPEN` after the merge); node H DoD; the branch-link fact read 2026-12-08 (`gh issue develop --list 130`: no branch) |
| DR-003 | in-scope | SHOULD-FIX | No search list (K strings) or co-change rule 2 records in the plan | necessary fix | Fixed: `plan.md` section "Completeness checks" with K1 to K8 and the records |
| DR-004 / DRS-004 | in-scope | NIT | The D4 SEC129-01 note said the privacy rule "covers it"; the gate record says the rule is still to come | necessary fix | Fixed by deletion of the last clause |
| DR-005 | in-scope | NIT | C3 (a) item 3, second sentence: not true for installs older than Issue #104, and not in the Issue list | needs human decision | Card R1-C1 (`cards-2.md`): the chosen lead text is word for word |
| DRS-003 | in-scope | SHOULD-FIX | C3 (a) item 4 gives the session nonconformance only "under the reading of #41"; the pinned Core v0.5.0 `workflow.md:63` may already ask for it (MR129-01); the user's acceptance has no such condition | needs human decision | Card R1-C1 |
| DRS-005 | in-scope | NIT | "Requested and not effective" said only for the session tool; a subagent read-back also gives only the recorded value | needs human decision (lead) / necessary fix (notes) | Lead: card R1-C1. Notes: `plan.md` D5 item 2 says "the model and effort that the host records" |
| DRS-006 | in-scope | NIT | The release acceptance does not say that it is not an acceptance by users of other projects | needs human decision (lead) / necessary fix (notes) | Lead: card R1-C1. Notes: `plan.md` D5 item 7 |
| DRS-007 | in-scope | NIT | The floor-check config read was recorded with a short base ID | necessary fix | Fixed: the read ran again in the rule form with the full ID (same result: `opus` tier 3, `claude-opus-5-5`); `plan.md` section "Model and effort" |
| DR-006 | in-scope | NIT | `22ad9a97421f..005f3b8` does not contain Issue #122 | necessary fix | Fixed by deletion of "#122" in `plan.md` |
| DR-007 | in-scope | NIT | The list of Issue #128 project records missed `.dev/followups.md` (FU-055, FU-060, FU-067 notes and the new FU-067 trigger) | necessary fix | Fixed: `plan.md` Facts, D2 entry draft, D5 item 4 |
| DR-008 | unrelated | MUST-FIX (class only) | The started-session part of R-DEL-2 may not conform to Core (on `main` before this change) | keep as is | Accepted residual risk, not a design change: owner FU-067 (maintainer); trigger: the FU-067 triggers; source: card C2 (a), the user's own words in this session, 2026-12-08: 「C2 a：我接受 v0.3.0 在 FU-067 完成前發布：已啟動 session 的 model／effort 沒有讀回 gate，可能仍放寬 pin 住的 Core v0.5.0。」; disclosed in the `[0.3.0]` lead item 4 and the notes |

Residual risks and limits of the deep review:

- RR-1 (item 5 of the C3 (a) lead cites only the gate record, a review
  summary): card R1-C1 gives the rule source (R-DEL-2).
- RR-2 (inference): the each-dispatch read-back of DL-052 is not verified
  in Cowork: card R1-C1 adds one sentence to lead item 2.
- RR-3 (`M` is local only after the fetch): fixed, D6 now fetches in
  step 1 and reads `M` in step 2.
- RR-4 (no check for a draft Release of the same tag): fixed, D6 step 5
  lists the Release tag names.
- RR-5 (no DoD row for REQ-031 item 2): fixed, `plan.md` DoD.
- RR-6 (two line numbers): fixed, `cards-1.md` (`deltas.md:4-5`) and
  `plan.md` (`model-effort-readback.md:522-523`).
- RR-7: the cards came before the design review, so a change of the C3
  text needs a card (R1-C1).

Residual risks of the security review that stay (recorded only):
immutable releases can be switched on before the create; the title file
has no hash binding (the read-back compares the Release name with the
title file); the R-REV-9 `awk` check does not match a home path joined
with hyphens; "reviewed snapshot" can be read as a review by a person;
GitHub notifications and feeds keep a published text (inference); the
time-bound fact "#41 is in no Core release" is fixed instead: D6 step 5
checks that `v0.5.0` is still the newest Core release right before the
create.

## Confirmation of the fixes

No separate confirmation round: node R (deep review and Security Diff
Scan of the committed diff, `plan.md` D6 included) checks these fixes
before any commit (R-REV-4).

## Lesson candidates

- A handover written as "the steps of an earlier objective with these
  values" keeps that objective's card numbers and its rule state (here
  DL-049). Each release plan writes its handover in full, and the reviews
  check it against the rules at its own base (DR-001, DRS-001, DRS-002).
- A rewrite of a gate-record disposition ("…, with the privacy rule for
  X") as "X covers it" inverts it; quote the disposition or keep its
  pointing words (DR-004).
- A Git range `A..B` does not contain `A` (DR-006).
- Public release text should not give a narrower basis for a known
  nonconformance than the maintainer's acceptance and the change records
  give (DRS-003).
