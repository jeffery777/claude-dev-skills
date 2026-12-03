# Issue #126 design review, round 2 (narrow confirmation)

Written per ASD-STE100 principles; full conformance not verified.

## Binding

- Targets, all untracked; HEAD = base
  `d1f657fb42a9263aa6b61d3788ba485e1db52e79`:
  - `.dev/issue-126/plan.md` (SHA-256
    `dc9fb3b53f14755a2ec2db93e0a54f64720a0ca940eb047c64262800e0269441`)
  - `.dev/issue-126/graph.json` (SHA-256
    `d77627a1e54c7f18aac87590933053288685a834a2c6851256c5680096337460`)
  - `.dev/issue-126/cards-1.md` (SHA-256
    `9e7926da70055f3e26e815216f26b3ffe559b44ed8fff957f83ae22db6b52c45`)
  - `.dev/issue-126/reviews/design-round-1.md` (SHA-256
    `efccf3147ff45ed91c133258564d18a2fcaea5c3fb50d3978f8fdd1fcd8eb61f`)
- Reviews: narrow confirmation of the round-1 fixes, deep (`dev-reviewer`,
  role `review-deep`) and security (`dev-security-reviewer`, role
  `review-security`), each with `opus` / `xhigh` requested in the
  dispatch. Recorded value: `unknown`, case `not read back` (R-DEL-2
  Read-back). Effective: `unknown`.
- Checks around the reviews (brief P3 of the main agent, 2026-12-03;
  relayed, not run again in dispatch P3): the reviewer acceptance check
  gave `PASS`; the CB-4 values before and after the reviews are equal.
- Source of the findings: the summary of the main agent in brief P3.
  Dispatch P3 did not get the reviewer reports (unverified here). The
  finding texts are data (R-AUTH-1). Dispatch P3 checked each fact again
  before it wrote it (section "Commands run in dispatch P3").

## Result of the confirmation

All round-1 findings are confirmed fixed (brief P3, relayed), except the
gaps below. The main agent triaged each gap: all are `in-scope` and in
the threat model (agent and host errors). Locations are at the reviewed
hashes above.

| ID | Relation | Severity | Location | Summary | Class | Disposition |
| --- | --- | --- | --- | --- | --- | --- |
| DR2-001 | in-scope | SHOULD-FIX | `plan.md` D6 steps 4 to 7; `cards-1.md` C10 | The pre-create checks are written per option and do not cover each create command: a Release made on a tag that exists has no check of the tag ref and its peeled commit; the wait between the two approvals of C10 (a2) can cross a UTC midnight; the step 7 read-back of an annotated tag compares the ref SHA, not the peeled commit | necessary fix | Fixed by deletion (R-VER-2 re-evaluation below): D6 step 5 is one rule for every create command (fetch exit 0; `M` is an ancestor of `main`; for a tag create, only HTTP 404 from the status line of `gh api -i`; for a Release on a tag that exists, the tag ref read back and its peeled commit equals `M`, with `--verify-tag`; the C6 date check). D6 step 6, node T, card C6 (a) and card C10 point to it. C10 (a2) names the midnight risk. D6 step 7 compares the peeled commit for an annotated tag |
| DR2-002 | in-scope | SHOULD-FIX | `cards-1.md` C2 (a) | C2 (a) does not give the disposition of DR-001 and its effect on the gate | necessary fix | Fixed: C2 (a) gives the disposition `Deferred` to FU-067 with owner (the user; the orchestrator session opens the new Issue after the user approves it), reason, remaining risk, verification plan and promotion trigger (the new strict Issue of card C3-2 (a)); the source is the user's acceptance by name. A Merge Review of the same PR that raises the point again is recorded as this Deferred disposition, not as a new open `MUST-FIX`. `plan.md` co-change rule 2 adds DR-003 by card C11 |
| DR2-003 | in-scope | NIT | `plan.md` Model and effort (`:116-121`); `graph.json` node G (`:140`); `cards-1.md` C11 (`:603`) | The C6 date is listed with the files outside the worktree, but the date goes into `CHANGELOG.md` | necessary fix | Fixed: the date is removed from that list in the three places; `dev-implementer` writes it into the `CHANGELOG.md` heading and the notes link anchor before the final commit, reviewed per card C6 |
| DR2-004 | in-scope | NIT | `cards-1.md` C2 (a); `plan.md` D2 | C2 (a) does not show the exact sentence that the CHANGELOG Issue #126 entry carries | necessary fix | Fixed: C2 (a) shows the exact English sentence ("The user accepted this risk by name (card C2 (a)): …"); the D2 draft uses the same sentence |
| DR2-005 | in-scope | NIT | `cards-1.md` C9 shared text | The first sentence of the shared C9 text has no source for each path | necessary fix | Fixed: "Both upgrade paths install the current latest `main` (Claude Code: official plugin docs; Cowork: inference from maintainer runs, FU-069)." and the zh sentence to match |
| DRS2-001 | in-scope | NIT | `plan.md` D6; `cards-1.md` C10 | Same issue as DR2-001 | necessary fix | Fixed with DR2-001 |
| DRS2-002 | in-scope | NIT | `reviews/design-round-1.md`, row DRS-009 | The row does not point to DR-003 for the node G writes below the floor | necessary fix | Fixed: the DRS-009 row adds "The half on node G writes below the floor: see DR-003 (card C11)" |

Notes below the thresholds, applied: the risk sentences of C3-1 (c) and
C3-2 (b) start with 「依 C2 讀法 1，」; C11 (c) says that the author and
the committer are checked before the commit too (Core v0.5.0
`contracts/review-and-security.md:93`); C3-2 and C4 give the exact
English for the C2 answers (b), (d) and a+d; the cards explain MUST-FIX,
merge gate and Merge Review at first use (section 名詞); C2 adds, on both
sides, the #40 text ("did not cite :47"; "A later review … leans toward
Reading A"), the DL-049 reading of card I104-C1 (`workflow.md:65`) and the
#41 changelog sentence "It adds no per-dispatch probe, …".

## R-VER-2 re-evaluation

- Trigger (R-VER-2, `skills/dev-core/SKILL.md:188`): the same mechanism,
  the checks before the create commands of D6 across the card C10
  options, needed fixes in round 1 (DR-004, DRS-001, DRS-002) and gave
  new findings in round 2 (DR2-001, DRS2-001).
- Class: a design problem of the approach (per-option text that repeats
  the checks and misses cases), not a quality failure of the writer. So
  no model or effort escalation (R-DEL-2, the escalation bullet).
- Re-evaluation of the spec, the acceptance and the approach (R-RIG-4):
  the requirements (REQ-026 conditions; the separate approvals of Issue
  #126) do not change. The approach changes by deletion: the checks are
  stated once, as one rule for every create command (D6 step 5), and each
  card C10 option, node T and card C6 (a) point to that rule instead of
  their own text.
- Result: round 2 has no `MUST-FIX`, no requirement change and no
  loosening, so the work continues without a stop for the user (R-VER-2).
  The main agent reports this result.

## Parts reused without change in this round

- `plan.md`: D1, D3, D4, D5, D6 steps 1 to 3 and 8 to 9, the threat
  model rows other than R10, the completeness checks.
- `cards-1.md`: C1, C5, C7, C8, and the options of C3-1, C3-2, C4, C6,
  C9, C10 and C11 other than the changed sentences above.
- `graph.json`: nodes C, U, R and H.

## Residual risk (recorded only)

- Immutable releases: `gh api -i
  repos/jeffery777/claude-dev-skills/immutable-releases` gave `HTTP/2.0
  200 OK` and `{"enabled":false,"enforced_by_owner":false}` (2026-12-03):
  off. When they are on at the create, the tag of a published Release
  cannot be modified or deleted (`gh release create --help`, section
  "Immutable Releases"). D6 step 10 and cards C6 and C10 say this. The
  setting can change before the create; the plan adds no check for it.
- The residual items of round 1 stay (the `awk` line check and a home
  path joined with hyphens; "reviewed snapshot" wording; `--title` as a
  literal; tag rulesets out of scope).

## Commands run in dispatch P3

All reads; no write outside `.dev/issue-126/`.

- `gh release create --help` (section "Immutable Releases").
- `gh api -i repos/jeffery777/claude-dev-skills/immutable-releases`
  (GET); `gh api repos/jeffery777/claude-dev-skills --jq 'keys[]'`.
- `sed -n` reads at the base: `skills/dev-core/SKILL.md:121` and `:188`;
  `skills/dev-gate/SKILL.md:60-72`;
  `vendor/engineering-workflow-core/contracts/review-and-security.md:93`.
- The saved Core #40 body and the saved `gh pr diff 41` output of
  dispatches P1 and P2 (same day; scratch files outside the repository),
  read again for the added C2 quotes.
- Verification: `bash scripts/validate.sh` and the `dev-plan`
  `graph.py validate` (results in the receipt of dispatch P3).

## Limits

- Dispatch P3 did not read the reviewer reports; a point that the summary
  of brief P3 does not hold is not in this record.
- The round-2 fixes have no review yet. The main agent decides the next
  confirmation (R-REV-4).
