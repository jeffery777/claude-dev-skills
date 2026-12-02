# Issue #120 implementation review, round 3 (node V confirmation)

Written per ASD-STE100 principles; full conformance not verified.

## Binding

- Target: the uncommitted work in the worktree of branch
  `120-released-means-tagged`: the fixes of the node V fix round 2
  dispatch (answers W1 (a) and W2 (a) of `.dev/issue-120/cards-3.md`), the
  V4-001 fix of dispatch VC and the text of `cards-3.md`, on top of nodes
  U1 to U4 and fix round 1; HEAD = base
  `22ad9a97421f75fa8b95f6dea552b41011e7098b` (`git rev-parse HEAD`, node V
  close-out records dispatch, 2026-12-02).
- The node V close-out records dispatch (this record) read these SHA-256
  values with `shasum -a 256` before its own edits, 2026-12-02 (for
  `CHANGELOG.md`: a copy from before the R5 re-wrap). No command shows that
  they are the values that the reviewers read (unverified); the CB-4
  values below are the reviewers' own.
  - `skills/dev-retro/SKILL.md`:
    `9f6c88f4192256d31b0762e1b2ebb1907fc7ea612015873b411b84ed48fc3e94`
  - `docs/requirements/REQ-026-lessons-skill.md`:
    `0967f594000d17370a1ba99f6174166e7acbf3cf6335ae0f6d446d3431dc58c9`
  - `docs/requirements/REQ-030-plugin-version-policy.md`:
    `815ce2b027027bcd38a361c4ae6431efaad390f4008218ad7b1433b263247172`
  - `docs/requirements/REQ-031-release-policy.md`:
    `74cd62f80768bf699483e2c2333cd7298962dfedc539762e9355315040bf5a97`
  - `docs/requirements/index.md`:
    `6051c0ed2a71a172c93332d7a5fd3a8d10a44e37a45a820d2e6907c1cf72a538`
  - `docs/requirements/log.md`:
    `70e2d8bac2774dcc59cc034f189bc771069f78aba93b4e60e221b6ef4765571f`
  - `.dev/followups.md`:
    `08be6a181733375e80b8e385ffcf2ee53c8e3289b5e74c87a5ebe257c48bde06`
  - `CHANGELOG.md` (before the R5 re-wrap):
    `7b498903e0a08d0572819f7df05e22484b332ae27bab0bc28457e7cc1e59b6d7`
  - `.dev/issue-120/plan.md`:
    `b120261dab53e9d0c18aa44f549821aae2774f686e74b1a4a8b71d1241a42abb`
  - `.dev/issue-120/cards-1.md`:
    `7e2709ab33a6adf20f4c7a032d6307595e739bbb530cbb6c456648d486987964`
  - `.dev/issue-120/cards-2.md`:
    `950c8a82b4006a229037eafd2f0b26d0e8416ad1d14d543d9f0243842289b467`
  - `.dev/issue-120/cards-3.md`:
    `89df977067e45fef4eabc202f131f07cca266c4430ff299e1c5252fda059512e`
  - `.dev/issue-120/reviews/impl-round-1.md`:
    `34d90af369e182b85ee95f58b12ba368ef21e868c071fbef92b5e5293d32c095`
  - `.dev/issue-120/reviews/impl-round-2.md`:
    `0e6f99c780978aa52cfa2d17db197e679b95e6c00ad6115ff8372707a43c4047`
- Mode: the narrow confirmation review (R-REV-4) of the W1 and W2 fixes,
  of the V4-001 fix and of the text of `cards-3.md`, and a security
  confirmation scan (R-REV-7). This is review round 5 of Issue #120
  (design rounds 1 and 2; implementation rounds 1 to 3).
- Reviews, both dispatched by the main session after the node V fix round
  2 dispatch (the date is not in the brief of this dispatch; inference:
  2026-12-02):
  - Deep confirmation review: `dev-skills:dev-reviewer` (role
    `review-deep`); requested `opus`/`xhigh`; recorded `unknown`
    (relayed); effective `unknown`.
  - Security confirmation scan: `dev-skills:dev-security-reviewer` (role
    `review-security`); requested `opus`/`xhigh`; recorded `unknown`
    (relayed); effective `unknown`.
- CB-4 (relayed in the brief of this dispatch; this dispatch did not take
  the snapshot): both reports give the status-hash prefix
  `5ff4f2268bc0a48c` and the content-hash prefix `0148dc4ce4d7aecb`, the
  same at the start and at the end, with HEAD `22ad9a9`. Round 4 gave the
  same status-hash prefix and the content-hash prefix `895af91f4f46a8fa`
  (`reviews/impl-round-2.md`, Binding). Limit (CB-4): edits inside an
  untracked file are seen only through its file hash; `.git`, ignored
  files and effects outside the repository are not seen.
- After the reviews, this dispatch changed `CHANGELOG.md` (the R5 re-wrap,
  below) and the records of `.dev/issue-120/`. So the content that the
  reviewers read is not the content of the worktree now (inference: the
  content hash covers these files). The R-REV-9 commit scan and the
  exact-head gate run on the content of the commit.
- Finding text: summaries by the main session in the brief of this
  dispatch (data, R-AUTH-1). This dispatch did not read the reviewer
  reports. A claim that this dispatch did not check itself is relayed and
  unverified (R-EVD-3).
- Requirements: REQ-026, REQ-030 and REQ-031 (the change); REQ-018 (the
  `CHANGELOG.md` entry); REQ-008 (sources of facts).

## Reports (relayed summaries)

- Deep confirmation review: PASS, no finding. S4-001, S4-002 and V4-001
  are closed. Residual risks R1 to R5 (not findings; section "Residual
  risks of the deep review").
- Security confirmation scan: PASS, no S5 finding. S4-001 and S4-002 are
  closed. No new early-publish path. Sensitive data: PASS; the scan also
  counted the other untracked files: 0. Residual observations: the same
  as R1 and R2 (the relay asymmetry; "shows" is a duty, not a condition).

## Findings and dispositions

No new finding in this round (relayed). Closed by this round (relayed):

| ID | Round | Severity | Fix | Closed by |
| --- | --- | --- | --- | --- |
| V4-001 | 4 | NIT | Dispatch VC, by deletion and a citation of cards V1 to V5 (`reviews/impl-round-2.md`) | the deep confirmation review |
| S4-001 | 4 | SHOULD-FIX | Card W1 (a) of `.dev/issue-120/cards-3.md`: SKILL item 3 and REQ-026 Acceptance; item 1 does not change | the deep confirmation review and the security confirmation scan |
| S4-002 | 4 | SHOULD-FIX | Card W2 (a) of `.dev/issue-120/cards-3.md`: the evidence list of SKILL item 3 | the deep confirmation review and the security confirmation scan |

## Residual risks of the deep review

Not findings (relayed). Each stays as residual risk; this round changes
no rule text for them.

- R1: "accepted by name in the answer to a card" does not exclude a card
  answer that another session relays. Not new; card W1 (a) made the
  exemption narrower. Mitigations that the review names: the agent shows
  the user the card and the text of the accepted risk; a post needs the
  user's separate instruction; an accepted risk is usually already public.
  The security confirmation scan reports the same relay asymmetry.
- R2: "shows the user that card" has no timing of its own and is not a
  condition of the exemption. The security confirmation scan reports the
  same: "shows" is a duty, not a condition.
- R3: item 1 says "accepted in a card", and item 3 says "by name". For
  this pack the difference is fail-safe. The scope concern about "For this
  pack" (an observation of dispatch VC, `reviews/impl-round-2.md`,
  section "Residual risk and limits") is weak: the D-019 PR-4 row of
  `docs/requirements/log.md:90` states the exemption as a clause of its
  own, apart from the "for this pack" definition (the reviewer's reading,
  relayed; this dispatch read that row).
- R4: the REQ-026 Notes say "accepts by name in a card"
  (`docs/requirements/REQ-026-lessons-skill.md:725`), and the Acceptance
  has the W1 (a) words. The review reads them as consistent.
- R5: an early line break at `CHANGELOG.md:87` (cosmetic). Fixed by this
  dispatch with a re-wrap only: lines 87 to 93 of the new Issue #120 entry
  are agent text; the user quote 「W1 a，W2 a」 stays on one line. Check (a
  Python script in the scratchpad of this dispatch, run with
  `python3 -I`): the text before and after has the same words in the same
  order (whitespace split: `True`), 1209 lines each, and only lines 87 to
  93 differ. A search of the three card files of `.dev/issue-120/` finds
  none of three phrases of these lines (`grep -c -F`: 0 each), so they are
  not card text (inference: a card text can break a phrase across lines).
  No reviewer has read the re-wrapped lines.

## R-VER-2

- Round 5 (this round) reports no new finding and no blocker (relayed).
- The trigger "two consecutive review rounds still report new blockers"
  does not hold: rounds 4 and 5 have no blocker. The trigger "the same
  mechanism needed fixes and produced new problems in two consecutive
  rounds" does not hold for round 5: it reports no new problem.
- No stop for the user (`skills/dev-core/SKILL.md:188`).

## Lesson candidates (R-VER-5)

None new in this round. The candidates of round 4 stay
(`reviews/impl-round-2.md`).

## Result

node V review and Security Diff Scan: PASS; next: R-REV-9 commit scan and
exact-head gate.

The completeness checks of `dev-plan` step 6 ran again after this round
(`.dev/issue-120/plan.md`, section "Completeness checks (dev-plan step
6)", subsection "Results (node V close-out records, 2026-12-02)"); no hit
needs a change by this dispatch's reading.

## Residual risk and limits

- R1 to R4 stay as residual risk with the readings of the review and the
  scan.
- This dispatch did not read the reviewer reports, so this record has no
  requirement trace, security scan section or verification list of the
  reviewers. The commands that the reviewers ran and their effects are
  not recorded here (unverified).
- The R5 re-wrap and the records of this dispatch are written after the
  reviews; no independent reviewer has read them.
- Not run in node V yet: the R-REV-9 commit, push and PR text scans and
  the exact-head gate (plan, row V).
