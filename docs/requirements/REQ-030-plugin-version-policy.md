---
id: REQ-030
title: Plugin version policy - no version in the manifests; a tag marks a reviewed snapshot (Issue #114)
status: active
sources:
  - type: chat
    locator: "Claude Code session 2026-11-14 (orchestrator session, relayed to the Issue #114 session), user answer to cards C1 to C6 of `.dev/issue-114/cards-1.md` (the orchestrator asked whether all six cards follow the recommendations: C1 c, C2 a, C3 a, C4 a, C5 a, C6 a); card C1 (c): both manifests drop `version`, the answer becomes this requirement, no Cowork re-test in Issue #114, FU-069 records a check after the release; it answers the REQ-GAP findings DR-D-02 and DR-S-06 of `.dev/issue-114/reviews/design-round-1.md`"
    quote: "全照建議"
  - type: external
    locator: "https://code.claude.com/docs/en/plugins/host-marketplace.md, section \"Release a new version\" (read 2026-11-14)"
    quote: "Omit `version`: users track your commits instead. Leave `version` out of both `plugin.json` and the marketplace entry."
  - type: chat
    locator: "Claude Code session 2026-11-14 (orchestrator session, relayed to the Issue #114 session), user answer to card C7 of `.dev/issue-114/cards-2.md` (option (a): `scripts/check_pack.py` fails when a manifest has `version`, with tests; answers the REQ-GAP findings IRU2-D-02 and IRU2-S-01 of `.dev/issue-114/reviews/impl-u2-round-1.md`)"
    quote: "C7 a"
  - type: chat
    locator: "Claude Code session 2026-11-19 (Issue #119 session), user answer to cards D1 and D2 of `.dev/issue-119/cards-1.md`; card D2 (b): until FU-069 item 5 closes, the README tells a Cowork user to uninstall `dev-skills` and install it again after every Check for Updates; it answers the REQ-GAP finding S1-003 of the Issue #119 Security Diff Scan (`.dev/issue-119/plan.md`)"
    quote: "D1 a，D2 b"
  - type: chat
    locator: "Claude Code session 2026-11-30 (Issue #122 session), user answer to card C1 of `.dev/issue-122/cards-1.md` (option (a)): FU-069 item 5 is closed by the 2026-11-30 SHA-to-SHA result, and the card D2 (b) Acceptance line becomes a standing requirement without the condition \"until FU-069 item 5 closes\"; the Need names the Cowork result"
    quote: "C1 a"
  - type: chat
    locator: "Claude Code session 2026-11-30 (Issue #122 session), user answer to card C2 of `.dev/issue-122/cards-1.md`, option (a): the Acceptance line of card C1 (a) gets back the order and \"every\" of card D2 (b) (\"after every Check for Updates\"); it answers the REQ-GAP finding R1-005 of review round 1 (`.dev/issue-122/plan.md`, Review record)"
    quote: "C2 a"
  - type: chat
    locator: "Claude Code session 2026-12-01 (orchestrator session, relayed to the Issue #120 session), user answer to card C3-4 (second version) of `.dev/issue-120/cards-1.md`, option (a): the Need loses the half sentence \", and its GitHub Release carries the matching section of `CHANGELOG.md`\", and REQ-031 Acceptance item 4 holds the release notes; the user agrees to this change against \"REQ-030 does not change\" in the Issue #120 Decision; `version` and the manifests do not change (the original message was not read in the implementer dispatch, unverified)"
    quote: "C3-4 a"
non_goals:
  - A stable release channel (card C1 (c), risk line).
  - Pin instructions in the README; the `#ref` syntax of `claude plugin marketplace add` is not tested here (card C1 (c), recommendation; finding DR-S-06).
  - A Cowork re-test in Issue #114 (card C1 (c)).
depends_on: [REQ-001]
refines: [REQ-018]
conflicts_with: []
superseded_by: []
superseded_reason: null
---

## Need

The plugin manifests set no `version`, so an install follows the commits of
`main`, and every reviewed merge reaches a user at that user's next update
(Claude Code: official docs; Cowork: only after an uninstall and an
install, FU-069 item 5).
A tag (for example `v0.1.0`) marks a reviewed snapshot.

## Acceptance

- `.claude-plugin/plugin.json` and the plugin entry of
  `.claude-plugin/marketplace.json` have no `version` key.
- `scripts/check_pack.py` fails when `.claude-plugin/plugin.json` or the
  plugin entry of `.claude-plugin/marketplace.json` has a `version` key
  (card C7 (a)); `test_manifest_key_outside_the_allowlist_fails` in
  `tests/test_core_checks.py` covers both.
- `consumer.version` in `vendor/engineering-workflow-core.lock.json` names
  the commit SHA as the version.
- The README (zh and EN) says what an install follows and that a tag is a
  reviewed snapshot.
- The README (zh and EN) tells a Cowork user, after every Check for
  Updates, to uninstall `dev-skills` and install it again from the same
  marketplace, as the known way to get a new commit in Cowork, and that
  Check for Updates does not switch an installed plugin (FU-069 item 5, the
  results of 2026-11-18 and 2026-11-30; card D2 (b) of
  `.dev/issue-119/cards-1.md`, cards C1 (a) and C2 (a) of
  `.dev/issue-122/cards-1.md`).
- FU-069 has the check after the release: in Cowork, Check for updates, then
  record the loaded commit.

## Notes

- Official docs (read 2026-11-14): without `version`, a relative-path plugin
  in a Git-hosted marketplace has the version "The commit SHA of the
  installed directory" (`https://code.claude.com/docs/en/plugins/loading.md`).
  The Cowork plugin guide (`https://claude.com/docs/cowork/guide/plugins.md`)
  names "Check for updates" and "Sync automatically" and does not say how
  Cowork compares versions.
- Before Issue #114, both manifests set `0.1.0`; the known installs held
  `0.1.0` at commit `e37a990` (Issue #114 plan, Facts).
- Consequence (inference): updates replace the installed copy more often,
  so a user who edits their copy of `skills/dev-core/model-config.json` can
  lose the edit more often (`docs/design-proposal.md`, D-029, "Residual
  risks and limits", item 9, says that an update can replace an edited
  configuration file).
- The `dev-retro` "released" definition (REQ-026) depends on this
  requirement (Issue #114 card C2 (a)).

Related: [[REQ-001]], [[REQ-018]], [[REQ-026]], [[REQ-031]]
