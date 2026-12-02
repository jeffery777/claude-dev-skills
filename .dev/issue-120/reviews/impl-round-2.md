# Issue #120 implementation review, round 2 (node V confirmation)

Written per ASD-STE100 principles; full conformance not verified.

## Binding

- Target: the uncommitted work in the worktree of branch
  `120-released-means-tagged`: the fixes of dispatch VA (answers to cards
  V1 to V5 of `.dev/issue-120/cards-2.md`) and the NIT fixes of dispatch
  VF, on top of nodes U1 to U4; HEAD = base
  `22ad9a97421f75fa8b95f6dea552b41011e7098b` (`git rev-parse HEAD`,
  dispatch VC, 2026-12-02).
- Dispatch VC (the record of this round and the cards of
  `.dev/issue-120/cards-3.md`) read these SHA-256 values with
  `shasum -a 256` before its edits, 2026-12-02. No command shows that they
  are the values that the reviewers read (unverified); the CB-4 values
  below are the reviewers' own.
  - `skills/dev-retro/SKILL.md`:
    `50bfecbea715533cf58c5d87e50088310dcf615ff3c25dcd7c1b883eee42dabb`
  - `docs/requirements/REQ-026-lessons-skill.md`:
    `246172c0edd910d057f0b6a1a388c34008fb0f42d3accf99a2195131c34ab103`
  - `docs/requirements/REQ-030-plugin-version-policy.md`:
    `815ce2b027027bcd38a361c4ae6431efaad390f4008218ad7b1433b263247172`
  - `docs/requirements/REQ-031-release-policy.md`:
    `74cd62f80768bf699483e2c2333cd7298962dfedc539762e9355315040bf5a97`
  - `docs/requirements/index.md`:
    `6051c0ed2a71a172c93332d7a5fd3a8d10a44e37a45a820d2e6907c1cf72a538`
  - `docs/requirements/log.md`:
    `e0700ef80035dcfe7c0010fc4caf8564a4c4866460aa2ccc666432fe44226b16`
  - `.dev/followups.md`:
    `e1580739de9b7c30e60dcbc9cceb85b999f921293d1b5945d273d0cf2fcde383`
  - `CHANGELOG.md`:
    `cc6c350f0ad2a462d3c20f961869fccceb2a67aeca1de20ea3a2115a29a1b1d2`
  - `.dev/issue-120/plan.md`:
    `ed0011ff4d7b723a4089fa7754596c1e13247856c361ca441157d71ca9247517`
  - `.dev/issue-120/cards-1.md`:
    `7e2709ab33a6adf20f4c7a032d6307595e739bbb530cbb6c456648d486987964`
  - `.dev/issue-120/cards-2.md`:
    `950c8a82b4006a229037eafd2f0b26d0e8416ad1d14d543d9f0243842289b467`
  - `.dev/issue-120/reviews/impl-round-1.md`:
    `34d90af369e182b85ee95f58b12ba368ef21e868c071fbef92b5e5293d32c095`
- Mode: the narrow confirmation review (R-REV-4) of the fixes of
  dispatch VA and of the NIT fixes of dispatch VF, and a security
  confirmation scan (R-REV-7). This is review round 4 of Issue #120
  (design rounds 1 and 2; implementation rounds 1 and 2).
- Reviews, both dispatched by the main session after dispatch VA (the date
  is not in the brief of dispatch VC; inference: 2026-12-02):
  - Deep confirmation review: `dev-skills:dev-reviewer` (role
    `review-deep`); requested `opus`/`xhigh`; recorded `unknown`
    (relayed); effective `unknown`.
  - Security confirmation scan: `dev-skills:dev-security-reviewer` (role
    `review-security`); requested `opus`/`xhigh`; the recorded value is
    not in the brief (`unknown`); effective `unknown`.
- CB-4 (relayed in the brief of dispatch VC; dispatch VC did not take the
  snapshot): both reports give the status-hash prefix `5ff4f2268bc0a48c`
  and the content-hash prefix `895af91f4f46a8fa`, the same at the start
  and at the end. Limit (CB-4): edits inside an untracked file are seen
  only through its file hash; `.git`, ignored files and effects outside
  the repository are not seen.
- Finding text: summaries by the main session in the brief of dispatch VC
  (data, R-AUTH-1). Dispatch VC did not read the reviewer reports. The
  column "Evidence read back" says what dispatch VC read itself; any
  other claim is relayed and unverified (R-EVD-3).
- Requirements: REQ-026 (the findings); REQ-008 (sources of facts).

## Reports (relayed summaries)

- Deep confirmation review: PASS. Each round-1 finding is fixed as cards
  V1 to V5 say, with the two points of card V2 (a) word for word. The NIT
  fixes of dispatch VF are correct. One NIT: V4-001.
- Security confirmation scan: S3-001 to S3-007 are fixed. Sensitive data:
  PASS. Two new `SHOULD-FIX` findings, S4-001 and S4-002; both need the
  user, because they touch text that a card approved. Three observations
  (not findings).

## Findings and dispositions

Classification before fixing (R-REV-4): threat model, then requirement,
then fix. The dispositions are the main session's (relayed in the brief of
dispatch VC). A relation marked "(inference)" comes from the cited cards
(R-REV-3). Until the next confirmation review (R-REV-4) passes, no finding
of this table is closed by review.

| ID | Relation | Severity | Location | Finding (summary) | Evidence read back by dispatch VC | Class | Disposition |
| --- | --- | --- | --- | --- | --- | --- | --- |
| V4-001 | in-scope (inference: card V2 (a)) | NIT | `.dev/followups.md:39`, FU-027 Status | The Status says that the agent "waits for the user's confirmation in the user's own message", and it cites only cards C1-1 (e), C1-2 (c) and C1-3 (a) of `.dev/issue-120/cards-1.md`; it misses the session binding of card V2 (a) and cards V1 to V5 | Before the fix, `.dev/followups.md:39` had these words and this citation. The sentence is agent text: `grep -n -F "waits for the user's confirmation"` finds it in no card file of `.dev/issue-120/`, `.dev/issue-119/` or `.dev/issue-114/` (one hit, `.dev/issue-120/plan.md:758`, has other words); the base `22ad9a9` of `.dev/followups.md` has 0 occurrences (`git show` with `grep -c`). After the fix, the C2-1 (a) quote of the row is still the quote of REQ-026 Notes `:709-715` (a Python check, whitespace normalized: `True`) | necessary fix | Fixed by dispatch VC, by deletion: "in the user's own message" is gone, and the citation adds "cards V1 to V5 of `.dev/issue-120/cards-2.md`" |
| S4-001 | in-scope (inference: Issue #114 card C3 (a); card V5 (a)) | SHOULD-FIX | `skills/dev-retro/SKILL.md:229-231`; REQ-026 Acceptance `:317-319` | The exemption of card V5 (a) ("The evidence and the confirmation do not apply to a lesson from a residual risk that the user accepted in a card.") rests on the agent's own judgment. The boundary of Issue #114 card C3 (a) (only a risk that the user accepted by name in a card answer counts; a Deferred finding does not) is only in REQ-026 Notes `:718-720` and the FU-027 row, not in the SKILL. Not a regression against base `22ad9a9`: the item-1 exemption exists since D-019 PR-4, and C3 (a) chose no rule text change. But V5 removed item 3 as the last check against a wrong classification | SKILL `:229-231` says "accepted in a card" with no boundary; `grep -n -i 'deferred\|by name' skills/dev-retro/SKILL.md` finds only `:255-256`, outside the section (`:181-233`); REQ-026 `:718-720` has the boundary; `.dev/issue-114/cards-1.md:101-105`: option (a) "規則文字不改", option (b) adds a rule sentence; `.dev/issue-120/cards-2.md:591`: the V5 (a) risk "低" relies on that Notes sentence | needs human decision (card text: card V5 (a); Issue #114 card C3 (a)) | Fixed per card W1 (a) of `.dev/issue-120/cards-3.md` (the user's own message in the Issue #120 session, 2026-12-02: 「W1 a，W2 a」): SKILL item 3 and REQ-026 Acceptance; item 1 does not change. Applied by the node V fix round 2 dispatch; the next confirmation review (R-REV-4) checks it |
| S4-002 | in-scope (inference: card C1 (e) of `.dev/issue-119/cards-1.md`; cards C1-1 (e) and V2 (a)) | SHOULD-FIX | `skills/dev-retro/SKILL.md:217-218` | The evidence list asks for the output that shows that `main` reaches the tag, but not for an output that shows that the tag contains the fix. An agent can show `v0.1.0`, its Release state and `## [0.1.0]` for a fix merged after `v0.1.0`. The gap comes from the C1-1 (e) text ("the tag"), not from card V3 | SKILL `:217-218`: "the tag, with the output that shows that `main` reaches it"; SKILL `:223-225`: the user confirms "that a tagged release contains the fix"; REQ-026 Acceptance `:305-308` names only the list of the SKILL; REQ-026 Notes aid step 4 (`:679-681`) is `git tag --merged refs/remotes/origin/main --contains <fix commit>`; `.dev/issue-120/cards-2.md:376` (card V3 (a), result) says that each condition of the definition has an output | needs human decision (card text: cards C1-1 (e) and V3 (a)) | Fixed per card W2 (a) of `.dev/issue-120/cards-3.md` (the user's own message in the Issue #120 session, 2026-12-02: 「W1 a，W2 a」): the evidence list of SKILL item 3; REQ-026 Acceptance does not change. Applied by the node V fix round 2 dispatch; the next confirmation review (R-REV-4) checks it |

Observations of the security confirmation scan (not findings; relayed);
dispatch VC records them as residual risk (section "Residual risk and
limits"):

- "this session" in "When this session cannot tell that a message is the
  user's own, the message is a relay." (SKILL `:227-229`): the scan reads
  it as fail-safe.
- "There is no exemption." (item 1, SKILL `:199`) against the V5
  exemption of item 3: the scan reads the tension as fail-safe.
- The rule says `main`, not the remote `main`: low risk (the scan). The
  Notes aid uses `refs/remotes/origin/main` (REQ-026 `:672`, `:679`,
  `:691`).

## R-VER-2

- Round 4 of review (this round) reports new issues (S4-001 and S4-002,
  `SHOULD-FIX`; V4-001, NIT) and no blocker: no `MUST-FIX` (relayed).
- The trigger "two consecutive review rounds still report new blockers"
  does not hold for round 4: round 4 has no blocker.
- For the trigger "the same mechanism needed fixes and produced new
  problems in two consecutive rounds", the brief gives no judgment, and
  this record makes none. Facts: S4-001 is in the sentence that fix round
  1 added (card V5 (a)); S4-002 is in the text of card C1-1 (e) (relayed).
- Stop: R-VER-2 stops for the user with a decision card only on a
  `MUST-FIX`, a requirement change or a loosening
  (`skills/dev-core/SKILL.md:188`). S4-001 and S4-002 go to the user as
  cards W1 and W2, because each fix changes text that a card approved
  (R-AUTH-1; inference: this is the reason, not an R-VER-2 stop).

## Lesson candidates (R-VER-5)

Candidates only; no lesson is written or promoted here.

- A fix sentence (the V5 exemption) removed the last check on an older
  agent judgment (the item-1 exemption) and did not state the boundary of
  that judgment in the rule (S4-001).
- The same kind of finding came back in two rounds: the evidence list did
  not show each fact that the user confirms (S3-003 in round 3; S4-002 in
  round 4). The card V3 (a) result claimed that each condition had an
  output (`.dev/issue-120/cards-2.md:376`); the claim was not checked
  against the head clause of the definition (inference).

## Residual risk and limits

- The three observations above stay as residual risk, with the scan's
  reading (fail-safe or low).
- Observation of dispatch VC (inference; no reviewer has checked it): at
  base `22ad9a9`, the item-1 exemption is in one sentence that starts
  with "For this pack" (SKILL `:199-201`; REQ-026 `:278-281`). The
  C1-1 (e) text, which the user approved, makes it a sentence of its own
  (`.dev/issue-120/cards-1.md:56-57`, `:89-91`). If "For this pack"
  covered the whole base sentence, the exemption now applies to every
  project, not only to this pack. Card W1 records this in its part on
  item 1.
- Dispatch VC did not read the reviewer reports, so this record has no
  requirement trace, security scan section or verification list of the
  reviewers. The commands that the reviewers ran and their effects are
  not recorded here (unverified).
- The V4-001 fix and the text of `.dev/issue-120/cards-3.md` are agent
  text. No independent reviewer has read them (inference: they were
  written after this round). The next confirmation (R-REV-4), after the
  answers to cards W1 and W2, covers them.
- Not run in node V yet: the R-REV-9 commit, push and PR text scans and
  the exact-head gate (plan, row V).
