# Issue #132 implementation review, rounds 1 to 3

Rebuilt 2026-12-09 from the hand-back reports in this session's
transcript. The finding texts are the main agent's summary (data,
R-AUTH-1). Each round had two dispatches in one message, at `opus`/`xhigh`,
in the background: `dev-reviewer` (deep, the complete base-to-head staged
diff) and `dev-security-reviewer` (Security Diff Scan of the same diff and
the R-REV-9 commit scan of the staged diff, identity and message). Each
dispatch was read back after its task notification (`<task-id>` equal to
the harness ID) with the base blob of the script, `--floor review-scan`;
every read-back gave `PASS model=opus tier=3 effort=xhigh expected=opus/xhigh expected_tier=3 floor=review-scan`, exit 0.

## Round 1: staged tree `c6999545785407a783e14db60188cbf0c46bd058`

Deep: PASS with findings. Security: (A) PASS with findings, (B) PASS.

| ID | Severity | Finding | Disposition |
| --- | --- | --- | --- |
| IR132-01 | NIT | FU-046 note named a "Next step" column that does not exist | Fixed: removed |
| IR132-02 | NIT | FU-046 note gave a per-surface trigger rule while listing one-surface re-tests as open | Fixed: the note says only that this re-test's versions are the comparison point; later results added to the open list (REQ-009 too) |
| IR132-03 | NIT | "the app's own version display" attributed to the Issue #77 group | Fixed: Issue #79 slice A group |
| S-01 | (doubt) | "the parent prompt asked only for the one dispatch" vs six desktop dispatches | Fixed: one per headless run, six in the desktop test session |
| SDS132-01 | NIT | "an agent does not read it" was ambiguous | Fixed: "does not read `/status`" |
| SDS132-02 | NIT | FU-046 note generalized card C1 | Fixed with IR132-02 |

## Round 2: staged tree `71ab3f8eb853bf9d77e7753c3103d1ea67e5050e`

Deep: no MUST-FIX or SHOULD-FIX. Security: (A) PASS, (B) PASS.

| ID | Severity | Finding | Disposition |
| --- | --- | --- | --- |
| IR2-132-01 | REQ-GAP | FU-047 and FU-060 triggers held, no note | Card I132-C4 (a): notes added |
| IR2-132-02 | NIT | the R-DEL-2 paraphrase omitted "model and effort" | Fixed |
| SDS2-132-01 | NIT | Trigger item labelled only card C2 | Fixed: cards C1 and C2 |

## Round 3: staged tree `998b9e3136b07d88c0a8d0a5e1fb38d84552f107` = commit `433b09d`

Deep: no MUST-FIX, SHOULD-FIX or NIT. Security: (A) PASS, (B) PASS, no
finding.

| ID | Severity | Finding | Disposition |
| --- | --- | --- | --- |
| IR3-132-01 | REQ-GAP | FU-056 (and FU-045) triggers held, no note | Round-3 card (a): not in `433b09d`; added later by MR133-02 |
| IR3-132-02 | REQ-GAP | no CHANGELOG `[Unreleased]` entry | Round-3 card (a): not in `433b09d`; added later by MR133-02 |

`scripts/check_pack.py` passed after each round; `scripts/validate.sh`
passed on round 1.

## Merge-side re-review (2026-12-09): merge `35ae959` and staged tree `e0af1064f9f6722cb6039fa3b16aead2d0b676fc`

`dev-reviewer` (deep, narrow), requested `opus`/`xhigh`, in the
background; read back after its task notification: `PASS model=opus tier=3 effort=xhigh expected=opus/xhigh expected_tier=3 floor=review-scan`, exit 0.
Verdict: PASS with 2 NITs. The merge adds no content of its own; the card
quotes match the user's words in the transcript; the re-test numbers match
the tool output.

| ID | Severity | Finding | Disposition |
| --- | --- | --- | --- |
| RR133-01 | NIT | the CHANGELOG change was not traced to REQ-018 in the plan and the graph | Fixed: REQ-018 in the plan, the graph objective and node `M` |
| RR133-02 | NIT | `scans.md` said the later scans "are in" the PR body before the body was updated | Fixed: "go in" |
| (residual) | – | plan: the model and effort source, the source of the `validate.sh` claim, the `unknown` read-back of the `claude-code-guide` lookup, the direct graph writes not in Deviations | Fixed in `plan.md` |
| RR2-133-01 | NIT | narrow confirmation of the fixes above (staged tree `2601b2ee1766a108a001e6a9f2defbf3c94b9460`; `dev-reviewer`, `opus`/`xhigh`, read back `PASS … floor=review-scan`, exit 0): the plan said the runs were at `xhigh`, but the runner scripts and the 2.1.332 round started at `medium` | Fixed: the plan lists them in the `medium` records |
| (doubt) | – | same confirmation: the `claude-code-guide` lookup's `unknown` kind `no expected values` does not fit its definition (the dispatch tool has the parameters) | Fixed: the plan says it was dispatched without values and lists it in Deviations |
| (residual) | – | REQ-009 (commit `433b09d`) says the maintainer confirmed the headless round on the updated version; `cards-1.md` calls that reading an inference | Not changed: outside MR133-01/02 |
