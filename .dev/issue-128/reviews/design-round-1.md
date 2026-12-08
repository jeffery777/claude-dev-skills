# Issue #128 design review, round 1

Written per ASD-STE100 principles; full conformance not verified.

## Binding

- Targets, all untracked; HEAD = base
  `fcea1a8ac1e96a1f7438a635012b5de65fc133dc`:
  - `.dev/issue-128/plan.md` (SHA-256
    `091f5b698c9efe26920d079caaa1c950a25c4d687b6562529b75f21d2fd909a6`)
  - `.dev/issue-128/cards-1.md` (SHA-256
    `6c649a5a0b48d1755ec54f11e6a783091ac2c147a269bbb06f90ecf163af6be3`)
  - `.dev/issue-128/graph.json` (SHA-256
    `6202aa2c93bcf3cac1d1f851037090023c3f3fa39523dc470b91903551913390`)
- Checks before and after the reviews (same Bash command as the CB-4
  commands): reviewer acceptance check `PASS`, exit 0, both times. CB-4:
  HEAD `fcea1a8…`, status hash `75031957…1803`, diff hash `e3b0c442…b855`,
  every exit 0, equal before and after. The three target hashes are equal
  before and after.
- Deep review: `dev-reviewer`, role `review-deep`, requested `opus`/`xhigh`.
  Read-back: `python3 -I ${CLAUDE_SKILL_DIR}/../dev-core/scripts/model_effort_readback.py subagent --floor review-scan --projects-dir <DIR> --agent-id <ID> --expect-model opus --expect-effort xhigh`
  -> `PASS model=opus tier=3 effort=xhigh expected=opus/xhigh expected_tier=3 floor=review-scan`, exit 0.
  Effective: `unknown`.
- Security review: `dev-security-reviewer`, role `review-security`,
  requested `opus`/`xhigh`. Read-back: the same call form -> `PASS model=opus
  tier=3 effort=xhigh expected=opus/xhigh expected_tier=3 floor=review-scan`,
  exit 0. Effective: `unknown`.
- Both ran in the background. The finish of each is its task notification;
  its `<task-id>` equals the agent ID of the harness line of the dispatch
  result.
- Side effect (the deep reviewer's report, checked with `ls`): the test run
  of the deep reviewer created `__pycache__` folders under `tests/`,
  `scripts/` and three `skills/*/scripts/` folders. They are ignored by Git.
  The main agent did not delete them (R-AUTH-3).
- The finding texts below are the main agent's summary of the two reports
  (data, R-AUTH-1). Each fact that the plan revision uses is checked again
  in the repository before it is written.

## Findings and dispositions

Classification before fixing (R-REV-4): threat model, then requirement,
then fix.

| ID | Severity | Summary | Class | Disposition |
| --- | --- | --- | --- | --- |
| DR1-S-01 | MUST-FIX | No sentence stops the use of the result of a dispatch that is not a review, a scan or work (for example a `verify` node) when its read-back does not pass | needs human decision (conflicts with DR1-D-02) | card I128-R1-C1 |
| DR1-D-02 | SHOULD-FIX | The gate of `--floor none` work is new, not a restoration of Issue #93; it conflicts with FU-060 and with item 10; Haiku and Sonnet read-backs are not observed | needs human decision | card I128-R1-C1 |
| DR1-D-04 | REQ-GAP | The accepted session gap conflicts with REQ-007 and the dev-core header (Core governs; dev-core never relaxes it) | needs human decision | card I128-R1-C2 |
| DR1-S-05 | SHOULD-FIX | DL-049 keeps "at or above Core" and the I104-C1 reading; D-031 lines keep "stays above Core"; DL-052 cannot hold a defect as `tighten` | necessary fix; part (c) by card I128-R1-C2 | fix in plan rev 2 |
| DR1-S-06 | SHOULD-FIX | A shipped rule sentence says "the user accepted"; in another project that user accepted nothing | necessary fix | fix in plan rev 2 (card I128-R1-C2) |
| DR1-D-05 | SHOULD-FIX | The FU-067 trigger has fired; the deferred session part needs a live trigger | necessary fix | card I128-R1-C2 |
| DR1-S-02 | SHOULD-FIX | The work outcome compares with "the floor of the call", not with the floor; a floor found after the dispatch no longer stops the result | necessary fix | fix in plan rev 2 |
| DR1-S-03, DR1-D-01 | SHOULD-FIX | The `light` routine-review sentences of card I95-I1-C1 (a) are not restored; the restored stop conflicts with the re-run of `dev-review` | necessary fix | fix in plan rev 2, word for word |
| DR1-S-04 | SHOULD-FIX | The approval exception misses the confirmation definition, the record duty and the end condition of the pre-#104 text | necessary fix | fix in plan rev 2, word for word |
| DR1-S-07, DR1-D-06 | NIT / SHOULD-FIX | "At or above `jeffery777/engineering-workflow-core#41`" and "covered" claims are too wide (sessions; `source-map.md`); the started session's floor check covers only floor work | necessary fix | fix in plan rev 2 |
| DR1-S-08, DR1-D-03 | NIT / SHOULD-FIX | The unknown kinds are mapped by symptom, not by cause as Core cases 40-D and 40-E give them | necessary fix | fix in plan rev 2 |
| DR1-S-09, DR1-D-07, DR1-D-10 | NIT / SHOULD-FIX | Wrong locator (line 22, not 20); the other sentences of that paragraph must stay; three tests pin the old text, not two; the rule text must not cite an unreleased Core text as a source to fetch (R-EXH-5) | necessary fix | fix in plan rev 2 |
| DR1-S-10, DR1-D-07 | NIT / SHOULD-FIX | Lines 30 and 36 of `readback-gate.md` and `SKILL.md:182` keep the narrowed wording; the restored sentences must say "by R-DEL-2 and R-REV-1" | necessary fix | fix in plan rev 2 |
| DR1-D-08 | SHOULD-FIX | Five bilingual notes of Issue #104 in `docs/design-proposal.md` are missing from the record list | necessary fix | fix in plan rev 2 |
| DR1-D-09 | SHOULD-FIX | No sentence-by-sentence source trace; REQ-009 and REQ-011 get no `sources` entry | necessary fix | fix in plan rev 2 |
| DR1-S-11 | NIT | The plan copies a record count from the transcript; only the two values may be copied | necessary fix | fix in plan rev 2 |

Residual risks named by the reviews and taken into the plan: node `U` owns
`skills/**` and `docs/**`, which include text that the reviewer acceptance
record pins and D-032; the plan adds a non-edit list and a deterministic
check at the commit.

## Lesson candidates (from the reports; not adopted here)

- Both reviews: a restoration that paraphrases a removed rule loses
  conditions; a restoration plan gives a disposition to each removed sentence
  and checks it with a word diff (one event). Plan rev 2 does this for this
  Issue.
- Deep review: an accepted time-bound Core gap needs a recorded place
  (card I128-R1-C2).
- Deep review: the reviewer test command with `python3 -I` ignores
  `PYTHONDONTWRITEBYTECODE`; `-B` is needed (one event; follow-up candidate,
  out of scope).
