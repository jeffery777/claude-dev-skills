---
id: REQ-031
title: Releases of this pack - when a release is worth a tag, and an advisory release assessment (Issue #120)
status: active
sources:
  - type: chat
    locator: "Claude Code session 2026-11-19 (Issue #119 session), user message as card C1, second version, of `.dev/issue-119/cards-1.md` quotes it (section 「C1 第二版」, item 「為什麼有第二版」); the original message was not read here (unverified)"
    quote: "所以正常的release必須要滿足發行版本的價值"
  - type: chat
    locator: "Claude Code session 2026-11-30 (orchestrator session, relayed), user answer to card C1 of `.dev/issue-119/cards-1.md`, second version, option (e): a fix counts as released only when a tagged release contains it; the version is the tag name and the CHANGELOG section; the manifests keep no `version`, and REQ-030 does not change; the criterion for when a release is worth a tag goes into the same Issue (Issue #120) (the answer line of `.dev/issue-119/cards-1.md`)"
    quote: "C1 e"
  - type: chat
    locator: "Claude Code session 2026-12-01 (orchestrator session, relayed to the Issue #120 `dev-implementer` dispatches), user wish for an advisory release assessment by a subagent (relayed; unverified in the implementer dispatches; `.dev/issue-120/plan.md`, section \"Relayed instructions\")"
    quote: "我希望Orchestrator可以（派子代理）幫我評估是否值得發行版本，並給我建議。因為這些其實都有方法論的"
  - type: chat
    locator: "Claude Code session 2026-12-01 (orchestrator session, relayed to the Issue #120 `dev-implementer` dispatch), user answer to cards C1-1 to C3-4 of `.dev/issue-120/cards-1.md` (section 「回答紀錄」): card C3-1 (a), a new requirement of this repository, not a pack rule; card C3-2 (a), a judgment with the classes of the changes as inputs, not a threshold; card C3-3 (a), no version-number rule; the three cards show Acceptance items 1 to 3 below word for word"
    quote: "原則上全部照建議。"
  - type: chat
    locator: "Claude Code session 2026-12-01 (orchestrator session, relayed to the Issue #120 `dev-implementer` dispatch), user answer about card C3-4 (first version) of `.dev/issue-120/cards-1.md`: not the recommendation; the release notes are a summary for users and managers of the changes since the previous version, not a copy of the CHANGELOG; card C3-4 (second version) asks how this goes into the requirements; its answer (a) is the last entry"
    quote: "原則上發行說明一定要寫（因為不能要求主管或用戶自己去看每個commit或MR/PR的change log），所以發行說明可以是和上一版之間所有chagelog或者Issus的重點總結，要說明新增了哪些功能、修正了哪些bug或者文件。但不是把所有的changelog再抄一遍，對嗎？"
  - type: chat
    locator: "Claude Code session 2026-12-01 (orchestrator session, relayed to the Issue #120 `dev-implementer` dispatch), user reply after the orchestrator session summarized the answers to cards C1-1 to C3-4 of `.dev/issue-120/cards-1.md` (the answers of the two previous entries, and the rewrite of card C3-4)"
    quote: "可以，照這樣轉給子 session。"
  - type: chat
    locator: "Claude Code session 2026-12-01 (orchestrator session, relayed to the Issue #120 session), user answer to card C3-4 (second version) of `.dev/issue-120/cards-1.md`, option (a): Acceptance item 4 on the release notes, word for word from the card; the REQ-030 Need half sentence about the GitHub Release is deleted; the `CHANGELOG.md` header sentence changes; no agent addition of the card is excluded (the original message was not read in the implementer dispatch, unverified)"
    quote: "C3-4 a"
non_goals:
  - A `version` in the manifests, and a release channel for installs (REQ-030; Issue #120, Out of scope; card C1 option (f) of `.dev/issue-119/cards-1.md` was not chosen)
  - A pack rule that binds the projects that use the pack (card C3-1 (a))
  - A fixed threshold for a release (card C3-2 (a))
  - A version-number rule for `0.y.z` (card C3-3 (a))
  - Automatic or scheduled releases; the assessment is advice, and the user decides each release (the 2026-12-01 wish; Acceptance item 3)
  - A release script or validator (no source asks for one; R-RIG-3)
depends_on: [REQ-018, REQ-026, REQ-030]
refines: []
conflicts_with: []
superseded_by: []
superseded_reason: null
---

## Need

The user wants each release of this pack to carry the value of a
published version. The user also wants the main agent of the orchestrator
session to have a subagent assess whether a release is worth it, and to
give the user a recommendation; the user decides (the 2026-11-19 words and
the 2026-12-01 wish in `sources`). REQ-026 holds the definition of a
tagged release (card C1 (e) of `.dev/issue-119/cards-1.md`). This
requirement gives the inputs of the judgment "worth a tag", the content
of the advisory assessment and the content of the release notes (cards
C3-1 (a), C3-2 (a), C3-3 (a) and C3-4 (a) of `.dev/issue-120/cards-1.md`).
It applies only to the releases of this repository.

## Acceptance

1. A tagged release of this pack is a tagged release as REQ-026 defines
   it. Its version is the tag name and the matching `CHANGELOG.md`
   section; the manifests keep no `version` (REQ-030).
2. Whether a release is worth a tag is a judgment, not a threshold. Its
   inputs are the changes since the newest tag, each in one class: a
   security fix; a change of behavior or rule text (`skills/`,
   `agents/`, `scripts/`, `.claude-plugin/`, `vendor/`); a change of
   user-facing text (`README.md`, `LICENSE`); a change of records or
   checks only (`.dev/`, `docs/`, `tests/`, `.github/`, `.gitignore`,
   `CHANGELOG.md`). A merged security fix that no tagged release contains
   weighs most, because `dev-retro` holds the lessons of a security
   problem of this pack until a tagged release contains the fix
   (REQ-026).
3. Before a release, the main agent of the orchestrator session may
   dispatch a read-only subagent to assess whether a release is worth a
   tag now and which version. That main agent chooses the subagent, its
   model and its effort by R-DEL-2 (for example the role `review-deep`).
   The assessment lists each change since the newest tag with its class,
   each merged security fix that no tagged release contains, the `strict`
   work that is not done, whether the CHANGELOG `[Unreleased]` section
   lists every change, and the CI result. It recommends whether to release
   now and which version, with the reason for each. The assessment is
   advice; the user decides each release (the tag and the Release are
   external writes, R-AUTH-2; release work is `strict`, R-RIG-1).
4. The GitHub Release of each tag has release notes for users and their
   managers. The notes summarize the changes since the previous tag: what
   was added, what changed, which bugs and security problems were fixed,
   and which documents changed. They give the upgrade steps (for example,
   in Cowork: Check for Updates, then uninstall `dev-skills` and install
   it again) and the known limits, and they link to the matching section
   of `CHANGELOG.md`. The notes do not copy every entry of that section;
   the `CHANGELOG.md` section keeps the detailed entry of each change
   (REQ-018).

## Notes

- Item 4 comes from card C3-4 (second version) (a) of
  `.dev/issue-120/cards-1.md`. From the user's words in `sources`: the
  notes are always written; their readers are users and managers; they
  summarize the changes since the previous version; they say what was
  added, which bugs were fixed and which documents changed; they do not
  copy the CHANGELOG. Agent additions, which the user approved with (a)
  and of which the user excluded none: the security problems that were
  fixed, the upgrade steps, the known limits, the link to the
  `CHANGELOG.md` section, and that the section keeps the detailed entries.
  REQ-030 Need no longer says that the GitHub Release carries the matching
  section of `CHANGELOG.md` (card C3-4 (a)). The `CHANGELOG.md` header
  says that the notes of `v0.1.0`, which was released before item 4, are
  its whole section.
- The class list and the weight of item 2 and the content list of item 3
  are agent additions (the source trace of `.dev/issue-120/plan.md`); the
  user approved them with cards C3-1 (a), C3-2 (a) and C3-3 (a). The class
  list names every top-level tracked entry of the repository at commit
  `22ad9a97421f75fa8b95f6dea552b41011e7098b` (`git ls-tree --name-only
  HEAD`): it has `vendor/` and no `hooks/`, which does not exist.
- Item 3 writes the user's word "Orchestrator" as "the main agent of the
  orchestrator session".
- No version-number rule (card C3-3 (a)): the assessment recommends a
  version with its reason, and the user decides. The project uses Semantic
  Versioning (`CHANGELOG.md:5`).

Related: [[REQ-018]], [[REQ-026]], [[REQ-030]]
