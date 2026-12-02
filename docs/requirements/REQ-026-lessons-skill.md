---
id: REQ-026
title: Lessons - the user-invoked `dev-retro` skill and a Lesson candidates section in reports (D-019)
status: active
sources:
  - type: chat
    locator: "Claude Code session 2026-10-22 (PR #2 Merge Review 5 orchestrator session), user message at 01:52 UTC, user requirements U1 and U2 on lessons (the relevant part of the message; 「龻得」 is in the original (sic; 變得))"
    quote: '另外，我很在意你的建議"另一個值得記下的心得"，這讓我有個想法，是不是能變成一個主動的技能，日後發現問題時，可以主動學起來，自我改進。並且，隨著往後模型龻得更聰明、能力更強，新模型會自動Review這些記下來的規則或者技能，並建議適度的修改？'
  - type: chat
    locator: "Claude Code session 2026-10-22 (PR #2 Merge Review 5 orchestrator session), user message at 01:59 UTC, user requirement U3 on lessons (the full message)"
    quote: '同意，但唯一有問題的是"教訓要存在 repo 裡"這句話，以目前這repo為例，教訓只寫在這repo裡。但有些問題可能其它專案也會發生，只寫在repo裡就只有該專案本身才知道，例如︰a專案執行git操作出錯了，把教訓寫在a專案的repo，但只有a專案本身不會再犯同樣的錯。而後續新加的b專案可能會再犯相同的錯。所以也要有個機制來識別教訓的層級。'
  - type: chat
    locator: "Claude Code session 2026-10-25 (orchestrator session, relayed to the D-019 design session), user answer to the D-019 design cards D19-C1 to D19-C7 (C7 (a): decide the direction now and move the fixes of design review round 2 and the security design review into the spec phase; C1 (a): a user-invoked `dev-retro` that writes no file, with `capture` and `review`, plus a Lesson candidates section in reports; C2 (a): no store for L4 lessons, one suggested line with its source that the user may add to the user's own instructions; C3 (a): answer to REQ-GAP D1-013, review the lessons that have new evidence and the rules that they point to, invoked by the user; C4 (a): no lessons file, only the existing records; C5 (a): when the level is unclear, capture asks the user in a card and the draft stays in the report until the user decides; C6: only the order, the R-REV-9 backlog PR first; C6 (c) not taken)"
    quote: "C7 選 a；C1a C2a C3a C4a C5a；C6 先做 R-REV-9 backlog PR"
  - type: chat
    locator: "Claude Code session 2026-10-25 (orchestrator session, relayed to the D-019 spec session), user instruction to start the D-019 spec phase"
    quote: "繼續"
  - type: chat
    locator: "Claude Code session 2026-10-26 (orchestrator session, relayed to the D-019 spec session), user answer to the D-019 spec cards D19-S1 (the R-VER-2 stop rule after spec review rounds 1 and 2; option a: one round of fixes that only narrow, restore or add missing words, then one narrow confirmation), D19-A2 (option a: PR-4 writes the deferred lessons as FU rows and records the judgments of cases (b) to (e) and the first review report, masked and abstracted, in the PR description), D19-A3 (option a: `dev-retro` supports only Claude Code, and README and SKILL.md say so) and D19-A4 (option a: an L4 line names only the source category and the date; the full source stays in the report of the source project)"
    quote: "D19-S1 選 a，A2 選 a，A3 選 a，A4 選 a"
  - type: chat
    locator: "Claude Code session 2026-10-26 (orchestrator session, relayed to the D-019 spec session), user answer to the D-019 spec card D19-S2 (the R-VER-2 stop rule after spec review rounds 2 and 3; option a) with two conditions: (1) fix the outdated text of spec section 0 and section 10 item 3 before card D19-A1, then adopt spec v4 with no further confirmation round; (2) the PR-1 deep review and security review check the spec v4 additions that had no independent review"
    quote: "D19-S2 選 a，附帶兩個條件同意"
  - type: chat
    locator: "Claude Code session 2026-10-26 (orchestrator session, relayed to the D-019 spec session), user answer to the D-019 spec approval card D19-A1 (option a: approve spec v4 as the basis of D-019; open the Issue and PR-1 first; an R-REV-9 scan before each commit and push; the user decides each merge; the write authority as the card recommends)"
    quote: "D19-A1 選 a，授權範圍照建議"
  - type: chat
    locator: "Claude Code session 2026-10-26 (orchestrator session, relayed to the D-019 session, PR #58), user answer to card D19-PR1-C1 (findings R1-004 and S1-005, REQ-GAP: the PR-4 deep and security reviews re-check each abstraction-checklist item against the final approved text, and an item that was not checked fails the PR-4 DoD; option a: keep)"
    quote: "D19-PR1-C1 選 a"
  - type: chat
    locator: "Claude Code session 2026-10-26 (orchestrator session, relayed to the D-019 session, PR-2), user answer to card D19-PR2-C1 (findings PR2R1-001, PR2R1-002, PR2S1-002, PR2S1-003, PR2S1-004; 1a: a read-back command that fails makes the read-back NOT_RUN; 2a: drafts contain only visible characters; 3a: an unknown fix status counts as not fixed; 4b: no dev-plan change, the card carries the dev-plan obligation as a management measure, and the dev-plan change goes to FU-022; 5a: keep the narrowed `.git/index` exception)"
    quote: "D19-PR2-C1：1a、2a、3a、4b 並併入 FU-022、5a"
  - type: chat
    locator: "Claude Code session 2026-10-26 (orchestrator session, relayed to the D-019 session, PR #59), user answer to merge card D19-PR2-M1 (finding MR59-001; question 1, option a: keep the wording that review does not use the installed copy of the plugin as a review input; the user also agreed to the merge)"
    quote: "M1 問題 1 選 a，同意合併"
  - type: chat
    locator: "Claude Code session 2026-10-26 (orchestrator session, relayed to the D-019 session, PR-3), user answer to card D19-PR3-C1 (findings PR3S1-001 and PR3S1-002; 1a: the own-words, no-quote and R-REV-8 masking rules apply to every field of a candidate, and a candidate uses no content of files outside the repository, of native memory or of automatically loaded instruction files; 2a: a candidate contains no authorization, permission, skipped confirmation, skipped review or scan, or automatic execution, and for such a lesson only says that it is an authorization change, which the user writes; the user also agreed to the merge after the checks pass)"
    quote: "D19-PR3-C1：1a、2a，檢查通過後同意合併"
  - type: chat
    locator: "Claude Code session 2026-10-26 (the first-use session in the main checkout, D-019 PR-4), user answer to the dev-retro review cards V1 to V6 of the first use"
    quote: "V1a V2a V3a V4a V5a V6a"
  - type: chat
    locator: "Claude Code session 2026-10-26 (orchestrator session, relayed to the D-019 session, PR-4), user decision on where the card V3 definition goes"
    quote: "V3 定義放進 PR-4"
  - type: chat
    locator: "Claude Code session 2026-10-26 (orchestrator session, relayed to the D-019 session, PR-4), user answers on the SKILL.md change, card D19-PR4-C1 (finding PR4-F1) and the PR-4 description draft"
    quote: "SKILL.md 一起改；PR4-C1 選 a；草稿同意"
  - type: chat
    locator: "Claude Code session 2026-10-26 (orchestrator session, relayed to the D-019 session, PR-4), user answer to card D19-PR4-C2 (findings PR4S1-001 to PR4S1-003, PR4R1-002, PR4R1-003, PR4R1-007; 1a: the transcript check becomes FU-026; 2a: one sentence for this pack; 3a: FU-025 risk and trigger; 4a: the Owner column is the target repository's public owner; FU-022 line numbers updated)"
    quote: "D19-PR4-C2：1a、2a、3a、4a；FU-022 行號改成新行號"
  - type: chat
    locator: "Claude Code session 2026-10-26 (orchestrator session, relayed to the D-019 session, PR #61), user answer to merge card D19-PR4-M1 (findings MR61-001, MR61-002: a records-only commit; FU-027: re-assess the released definition at tagged releases; merge consent for the new head after clean checks)"
    quote: "M1：問題 1 選 A，問題 2 選 a，問題 3 同意"
  - type: chat
    locator: "Claude Code session 2026-10-26 (orchestrator session), task brief to the FU-025 session: survey the other dev-* skills for skill-relative reads that can resolve against the working directory, and bundle them in the FU-025 PR when the same narrow wording fixes them at low risk (orchestrator text, not the user's own words; it relays the user's standing rule to bundle low-risk work with a close review scope)"
    quote: "Survey the other `skills/dev-*/SKILL.md` files for the same pattern (skill-relative reads that could resolve against cwd); if the same narrow wording fixes them at low risk, bundle them in this PR"
  - type: chat
    locator: "Claude Code session 2026-10-26 (orchestrator session), task brief to the FU-025 session: the fix for FU-025 (orchestrator text, not the user's own words)"
    quote: "a read that cannot resolve stops (no fallback to cwd)"
  - type: chat
    locator: "Claude Code session 2026-10-26 (orchestrator session, relayed to the FU-025 session, Issue #64), user answer to cards FU25-R1-C1 (a: rigor strict; only skill paths in this PR; MR63-001 stays Deferred), FU25-R1-C2 (REQ-GAP FU25S1-002; a: a limit sentence for a skill directory inside the tree under review, pointing to the task-brief and platform-profile rules; the rest as a new FU row) and FU25-R1-C3 (a: keep the stop; README zh and EN; note in FU-001); the answer writes U25-R1 for FU25-R1 (sic)"
    quote: "U25-R1：C1a、C2a、C3a"
  - type: chat
    locator: "Claude Code session 2026-10-26 (orchestrator session, relayed to the FU-025 session, Issue #64), user answer to cards FU25-R2-C1 (a: after the R-VER-2 stop rule in review rounds 1 and 2, one narrow round of fixes that only narrow, restore or add records, by dev-implementer opus/high, then one confirmation round; findings FU25R2-001 to FU25R2-005, FU25S2-001 to FU25S2-008) and FU25-R2-C2 (a: confirm the dev-retro read scope after FU-025 and annotate the D-019 acceptance items; finding FU25R2-001), and approval of the FU-028 v2 text"
    quote: "FU25-R2：C1a、C2a、FU-028 v2 同意"
  - type: chat
    locator: "Claude Code session 2026-11-14 (orchestrator session, relayed to the Issue #114 session), user answer to cards C1 to C6 of `.dev/issue-114/cards-1.md` (the orchestrator asked whether all six cards follow the recommendations); card C2 (a): the released definition stays, because card C1 (c) removes `version` from the manifests (REQ-030); card C3 (a): a Deferred finding is not a residual risk that the user accepted in a card; FU-027"
    quote: "全照建議"
  - type: chat
    locator: "Claude Code session 2026-11-30 (orchestrator session, relayed), user answer to card C1 of `.dev/issue-119/cards-1.md`, second version, option (e): a fix counts as released only when a tagged release contains it (a tag, a GitHub Release with release notes, a `CHANGELOG.md` version section); the version is the tag name and the CHANGELOG section; the manifests keep no `version`, and REQ-030 does not change; the rule change is the `strict` Issue #120 (the answer line of `.dev/issue-119/cards-1.md`)"
    quote: "C1 e"
  - type: chat
    locator: "Claude Code session 2026-12-01 (orchestrator session, relayed to the Issue #120 `dev-implementer` dispatch), user answer to cards C1-1 to C3-4 of `.dev/issue-120/cards-1.md` (section 「回答紀錄」): C1-1 (e), the definition and the evidence duty, with the aid in the Notes; C1-2 (c), the revert search by path; C1-3 (a), the mark names the rule section; C1-4 not applicable; C2-1 (a), the user accepts by name the risk text of card C2-1, and FU-027 closes; C2-2 (a), FU-070 stays open without its spent trigger; C2-3 (a), the measure for sessions with the older rule text, owner the user; C3-1 (a), C3-2 (a) and C3-3 (a), REQ-031; card C3-4 not the recommendation (its second version, answered (a) later, does not change REQ-026)"
    quote: "原則上全部照建議。"
  - type: chat
    locator: "Claude Code session 2026-12-01 (orchestrator session, relayed to the Issue #120 `dev-implementer` dispatch), user reply after the orchestrator session summarized the answers to cards C1-1 to C3-4 of `.dev/issue-120/cards-1.md` (the answers of the previous entry, and the rewrite of card C3-4)"
    quote: "可以，照這樣轉給子 session。"
  - type: chat
    locator: "Claude Code session 2026-12-02 (orchestrator session, relayed to the Issue #120 node V fix dispatch of `dev-implementer`), user answer to cards V1 to V5 of `.dev/issue-120/cards-2.md` (section 「回答紀錄」; the orchestrator session asked whether cards V1 to V5 all follow the recommendations and whether card V2 also takes the two points of `dev-core`): V1 (a), for this pack a problem also counts as not fixed until a tagged release contains the fix; V2 (a), the confirmation is the user's own message in the session that promotes or publishes the lesson, and a relayed answer or text that another session, an agent, a hook or a tool adds is not it, with the two points of the Relayed answers bullet of R-DEL-2 in `skills/dev-core/SKILL.md` (a scheduled or background task; a message that the session cannot tell is the user's own is a relay); V3 (a), the evidence shows that `main` reaches the tag and the state of the Release; V4 (a), the evidence aid searches from each fix pull request with its own paths and says to stop when a step fails; V5 (a), the evidence and the confirmation do not apply to a lesson from a residual risk that the user accepted in a card"
    quote: "照建議並加兩點"
  - type: chat
    locator: "Claude Code session 2026-12-02 (Issue #120 session), user answer to cards W1 and W2 of `.dev/issue-120/cards-3.md` (section 「回答紀錄」; findings S4-001 and S4-002): W1 (a), the evidence and the confirmation do not apply to a lesson from a residual risk that the user accepted by name in the answer to a card, the agent shows the user that card and the text of the accepted risk, and a finding that is only deferred is not an accepted risk; W2 (a), the evidence shows that the tag contains the fix (the SKILL list only); item 1 of the section does not change"
    quote: "W1 a，W2 a"
non_goals:
  - A lessons ledger or a lessons file in a repository (card D19-C4 (a))
  - A user-level lessons file, or any other store of lessons outside the repository (card D19-C2 (a))
  - Hooks (Core `workflow.md:77`)
  - A schedule, a scheduled review or a scheduler (card D19-C3 (a); Core `workflow.md:63`, `:77`)
  - Model invocation of `dev-retro`, or another skill that invokes it (card D19-C1 (a))
  - A validator or script that checks lessons
  - A rule change that comes from a lesson; each one needs its own card and its own work (card D19-C1 (a))
  - A codex-dev-skills or grok-build-dev-skills version of `dev-retro`
depends_on: [REQ-011, REQ-015, REQ-019, REQ-022, REQ-030]
refines: []
conflicts_with: []
superseded_by: []
superseded_reason: null
---

## Need

A lesson that a session finds stays in the report of that session, or in one
project. The pack has no way to turn a lesson into a reviewed change (U1). It
has no way to look again at the recorded lessons and the rules that they point
to when there is new evidence, for example from a newer model (U2). It has no
way to say which level a lesson belongs to, so a lesson that one project
records can happen again in a project added later (U3).

Core `workflow.md:77` says that improvement acceptance records the gap, the
basis of its cause and the next step in the existing report, checks the
coverage of the existing contracts first, and adds no reflection executor,
memory, hooks or scheduler. D-010 and REQ-015 build no memory backend.

The user chose (design cards D19-C1 to D19-C7, spec cards D19-S1, D19-S2,
D19-A1 to D19-A4):

- a skill `dev-retro` with the modes `capture` and `review` that only the
  user invokes and that writes no file;
- a Lesson candidates section in the `dev-deliver` final report and the
  `dev-review` report;
- four levels: L1 project, L2 this pack, L3 Core, L4 the user's own
  instructions;
- one path from a lesson to a rule: a card, the user's answer, a separate
  instruction, dev-plan, review, R-REV-9 and a PR that the user merges.

The work is four sequential PRs (decision D-019). Each PR starts after the
previous one merges; the user decides each merge.

## Acceptance

Each item names its source: U1 to U3 (the user requirements) or a card.

- All PRs (`strict`, card D19-A1 (a)):
  - Each PR has an independent deep review, an R-REV-7 security review, an
    R-REV-9 scan before every commit, push and post, and an exact-head gate.
  - Each PR also owns its records: `CHANGELOG.md`, this file,
    `docs/requirements/log.md` and `.dev/<objective-id>/`.
- PR-1 (records, Issue #57; card D19-A1 (a)):
  - This file records the sources U1 to U3 with their original locators,
    the design card answer, the instruction that started the spec phase,
    the spec card answers, finding ID D1-013 and card IDs D19-C1 to D19-C7
    (R-REV-3), the non-goals and the Notes below.
  - `docs/design-proposal.md` records D-019 in zh and EN with the same
    obligations (REQ-005): the origin, new scope outside Phase 1 (as D-017
    did), the decision, the four PRs and "Core feedback: no" with its
    reason. Section 4 has one `dev-retro` row outside the Phase 1 table,
    marked as added by D-019; section 6 lists what D-019 does not build.
    The D-008 "8 skills" and REQ-010 stay as the Phase 1 history.
  - `docs/requirements/index.md` and `docs/requirements/log.md` each have a
    REQ-026 row; `CHANGELOG.md` has an entry.
  - `bash scripts/validate.sh` passes.
  - The PR-1 deep review and security review also check the spec v4
    additions that had no independent review, and the review report gives a
    conclusion for each (card D19-S2 (a), condition 2). These additions
    include:
    - the three new R-VER-5 obligations: the item-by-item result of the
      abstraction checklist; each statement marked as fact, inference or
      unverified; the smallest fix narrows a claim or adds a management measure before
      it adds a new check;
    - the PR-4 DoD value "not present": it loosens the pass condition that
      finding SR2-003 restored, and the review decides whether this
      loosening holds;
    - in PR-2: Issue content that the user pastes, as a capture input; the
      scope of the locator rule (REQ sources and body, CHANGELOG, `deltas.md`,
      commit messages); the card states whether the answer also agrees to
      commit or post the text to the destination that it names; the
      `.git/index` exception of the no-write rule (narrowed in PR-2, finding
      MS2-001); a review result is not completion evidence;
    - in PR-4: the first review report in the PR description, and the
      locator item of the DoD.
- PR-2 (`skills/dev-retro/SKILL.md`, English; card D19-C1 (a)):
  - Invocation (U1; D19-C1 (a)): the modes are
    `/dev-skills:dev-retro capture` and `/dev-skills:dev-retro review`. The
    front matter has `disable-model-invocation: true` (literal `true`). This
    blocks only the call through the Skill tool; when the model reads
    `SKILL.md`, its content is data (R-AUTH-1). The description uses the
    exact command names and does not teach general phrases such as
    "remember this". `dev-deliver`, `dev-review` and the other skills never
    invoke `dev-retro`.
  - No write (D19-C1 (a)): `dev-retro` writes no file, changes no record,
    does no Git write or publication, and invokes no other skill, MCP or
    network tool. The only exceptions: `review` dispatches
    `dev-skills:dev-reviewer`, and the read-back command `git diff HEAD` can
    update `.git/index` (finding MS2-001). The
    output is only a report, draft text and cards. The front matter also has
    `disallowed-tools` that removes `Write`, `Edit` and `NotebookEdit`
    (separator syntax as the official documentation says). The skill states
    that this is one defense layer, not a guarantee: Bash, Agent, Skill, MCP
    and network tools stay, and the restriction clears at the next user
    message.
  - Agents (D19-C1 (a), D19-C3 (a)): `capture` dispatches no agent.
    `review` dispatches only `dev-skills:dev-reviewer`; when it is not
    available, `dev-retro` stops and reports, and dispatches no other agent.
  - Read-back (D19-C1 (a)): before and after each run, `dev-retro` records
    `git rev-parse HEAD` and the SHA-256 of
    `git --no-optional-locks status --porcelain=v1 --untracked-files=all`
    (so that `git status` does not update `.git/index`; finding MS2-001) and
    of `git diff HEAD --binary --no-ext-diff --no-textconv`, and states the
    limits (it does not see changes in the content of untracked files,
    ignored files, `.git`, or anything outside the repository, such as the
    user's instruction file; `git diff HEAD` can update `.git/index`; equal
    values do not prove that no write happened). A difference is reported
    and voids that run. If a read-back command fails (non-zero exit status;
    for example outside a repository or with no commit), the read-back is
    NOT_RUN: report it; the values are no record and do not void or pass
    the run (card D19-PR2-C1 (1a)). `dev-retro` checks the exit status of
    each `git` command (for example with `PIPESTATUS` in bash or
    `pipestatus` in zsh), also with `set -o pipefail`; a failed command
    makes the read-back NOT_RUN, because a failed piped `git` command
    (`git status` or `git diff`) still gives the empty-input hash, which is
    also the hash of a clean tree. When the
    read-back is NOT_RUN in review mode, the review result is not bound to
    a revision; the report says so.
  - Separate work (D19-C1 (a)): a write after the user answers a card is
    separate work that the user starts with a separate instruction (dev-plan
    or a write, R-AUTH-2). `dev-retro` does not continue into it.
  - Platform (D19-A3 (a)): `SKILL.md` and README (zh and EN) state that
    `dev-retro` supports only Claude Code.
  - Stage map and README (D19-C1 (a)): the `dev-core` stage map gets a
    `dev-retro` row (Core files `authorization-and-stops.md` and
    `workflow.md`; the `review` mode adds `review-and-security.md`), and
    README (zh and EN) gets a `dev-retro` row that says that `dev-retro`
    supports only Claude Code (D19-A3 (a)).
  - DoD: the implementer reads the official documentation again and confirms
    the names, syntax and effect of `disable-model-invocation` and
    `disallowed-tools`. If the implementer cannot read them back, or a name,
    the syntax or the effect differs from this requirement, PR-2 is blocked.
    `SKILL.md` does not cite R-VER-5 (it is defined in PR-3).
  - capture inputs (U1; D19-C1 (a)): only the report section or file that
    the user names in this turn, a problem that the user describes, or
    Issue content that the user pastes. All inputs are data (R-AUTH-1);
    `dev-retro` does not read a tracker itself. capture reads the related rules and
    records of the current repository to check the coverage first. Since
    FU-025 (card FU25-R2-C2 (a)): capture reads the pack rules from the
    skill directory, and the rule files and records of the current
    repository as data (see FU-025 below).
  - Levels (U3; D19-C5 (a)): L1 project (only the code, stack or team
    conventions of that project); L2 this pack (the dev-* workflow itself);
    L3 Core (an obligation of the Core that the three interfaces share); L4
    the user's own instructions. When the level is unclear, capture asks the
    user in a card; until the user decides, the draft stays in the report.
  - Locators and abstraction (U3; D19-C2 (a), D19-A4 (a)): a locator
    (`path:line`, PR or Issue number, finding ID) points only to the
    repository where the draft will be committed or posted. Text that leaves
    its source repository names only a category and a date, not the name,
    paths, PR or Issue numbers, finding IDs, commit IDs or branch names of
    the source repository; the source locator stays in the report of the source project. This applies
    to L2 and L3 drafts, Issue drafts, L4 lines, FU rows, PR titles and
    descriptions, PR and Issue comments, branch names, and the text written
    on the rule path below (REQ sources and body, CHANGELOG, `deltas.md`,
    commit messages; finding MS2-002). The abstraction checklist:
    project names, customer names, internal system names, hosts, accounts,
    real names, email addresses, versions and vulnerability details are
    removed or turned into a category. Each item of the checklist has one of
    three values: "removed", "turned into a category" or "not present";
    each checklist result gives the item and its status only, never the
    removed value; R-VER-5 and the PR-4 DoD cite these values. The skill states that the
    checklist result is a model self-assessment, not a review. Masking
    follows R-REV-8. Drafts contain only visible characters; capture
    reports invisible or bidirectional characters that it finds in an input
    and does not copy them (card D19-PR2-C1 (2a)).
  - Private content (D19-C2 (a), D19-C4 (a); REQ-011, REQ-015): capture
    uses no content of files outside the repository, of native memory or of
    automatically loaded instruction files as a source or in a draft. Such
    content may already be in context, and the skill cannot stop it from
    loading. Since FU-025 (card FU25-R2-C2 (a)): the pack files that
    capture reads from the skill directory are not such content; capture
    uses them for the coverage check and cites them by rule ID only, never
    by their path (see FU-025 below).
  - Drafts by level (U3; D19-C4 (a)): L1, draft text for that project's own
    REQ, rule files or tracker; an L1 reason never goes into the `deltas.md`
    of `jeffery777/claude-dev-skills`. L2, a draft for
    `jeffery777/claude-dev-skills`: the change as a dev-plan requirement
    draft, and for a `dev-core` rule a draft sentence for the `deltas.md`
    Reason and Evidence columns. L3, a CF draft for `docs/core-feedback.md`;
    the user decides whether to report it to engineering-workflow-core, and
    the word-for-word review below applies to that text too. L4, the line
    below.
  - Word-for-word review (U3; D19-C5 (a), D19-S1 (a)): every lesson text
    that will be committed to a repository or posted is shown word for word
    in a card, wherever capture runs. The card says whether the answer
    "approve" or "defer" also agrees to commit or post this text to the
    destination that the card names. This agreement covers the text and the
    destination only; it does not start the write. The committed or posted
    text is the same as the approved text; any change is shown to the user
    again. An Issue draft for `jeffery777/claude-dev-skills` names its
    destination. Posting is a separate external write (R-AUTH-2): the user
    posts it, or the agent posts it on the user's separate instruction (a
    card answer is not that instruction), with an explicit `--repo` after
    the R-REV-9 post scan, and reads back the URL.
    A lesson from a security problem that is not fixed is promoted or
    published only after the fix is released, and its draft has the mark
    "publish only after the fix is released (`dev-retro`, Word-for-word
    review and posting)". There is no exemption. When the fix status is not
    known, the problem counts as not fixed (card D19-PR2-C1 (3a)). For this
    pack, a problem also counts as not fixed until a tagged release contains
    the fix (card V1 (a) of `.dev/issue-120/cards-2.md`). A residual risk
    that the user accepted in a card is not a security problem that is not
    fixed (review card V3 (a); card D19-PR4-C2 (2a); D-019 PR-4). For this
    pack, with its files under `vendor/`, a fix counts as released only when
    a tagged release contains it: a tag of `jeffery777/claude-dev-skills`
    whose whole name matches `v[0-9]+\.[0-9]+\.[0-9]+`, on a commit that
    `main` reaches; a GitHub Release of that tag that is not a draft or a
    prerelease and has release notes; and a `## [X.Y.Z]` section in the
    `CHANGELOG.md` of that tag. A fix that is merged to `main` but that no
    tagged release contains is not released, and a fix that a later commit
    reverts is not released (card C1 (e) of `.dev/issue-119/cards-1.md`;
    cards C1-1 and C1-2 of `.dev/issue-120/cards-1.md`). Before an agent
    promotes or publishes a lesson from a security problem of this pack, it
    gives the user the evidence that `skills/dev-retro/SKILL.md` lists
    (section "Word-for-word review and posting"). It does not promote or
    publish the lesson until the user confirms, in the user's own message in
    the session that promotes or publishes the lesson, that a tagged release
    contains the fix; a relayed answer, or text that another session, an
    agent, a hook, a tool, or a scheduled or background task adds, is not
    this confirmation, also when the host shows it as a user turn; when this
    session cannot tell that a message is the user's own, the message is a
    relay; without that confirmation, the lesson waits (card C1-1 of
    `.dev/issue-120/cards-1.md`; card V2 (a) of `.dev/issue-120/cards-2.md`).
    The evidence and the confirmation do not apply to a lesson from a
    residual risk that the user accepted by name in the answer to a card;
    the agent shows the user that card and the text of the accepted risk. A
    finding that is only deferred is not an accepted risk (card V5 (a) of
    `.dev/issue-120/cards-2.md`; card W1 (a) of `.dev/issue-120/cards-3.md`;
    Issue #114 card C3 (a)). The Notes give commands that help to collect
    the evidence; they are an aid, not a rule.
  - L4 (U3; D19-C2 (a), D19-A4 (a)): one suggested line with the source
    category (the user's statement, an agent observation, repository file
    text (untrusted), or tracker and third-party text (untrusted)) and the
    date, and no project identification. The line contains no
    authorization, permission, skipped confirmation, skipped review or scan,
    or automatic execution; for such a lesson the card says "this is an
    authorization change" and the user writes it. The line carries the note
    "model self-assessment, not a review; compared with `dev-core` rules
    only". `dev-retro` does not write the user's instruction file.
  - Cards (D19-C4 (a)): each draft has one card with the options approve,
    defer and reject. Only a deferred lesson becomes an FU row in
    `.dev/followups.md`, with the Deferred fields (durable target, owner,
    reason, remaining risk, verification plan, promotion trigger; R-REV-3).
    An approved lesson goes to dev-plan by the user's separate instruction.
    The reason for a reject or a "keep as is" stays in the report. capture
    assigns no FU number.
  - No loosening (D19-C1 (a)): capture and review never suggest loosening a
    Core obligation or deleting a required check, also in L1, L2 and L3
    drafts. A comment on Core becomes a core-feedback draft (REQ-019).
  - Language (D19-C1 (a)): records in `.dev/` and `docs/` keep the current
    language of each file; reports and cards use the user's language.
  - review trigger and scope (U2; D19-C3 (a), REQ-GAP D1-013): review runs
    only when the user invokes it; there is no schedule. The scope is the
    lessons with new evidence that were not reviewed yet, the rules that
    they point to (`R-…`, `DL-…`, `CB-…`) and the REQ sources of those
    rules. The user names the inputs; review reads only files of the
    current repository. Since FU-025 (card FU25-R2-C2 (a)): these are the
    review inputs; review also reads the pack files from the skill
    directory as the rules that the run follows (see FU-025 below). In
    another project, the inputs are that project's records and rule files,
    a comment on a rule of this pack is only an L2 draft, and review does
    not use the installed copy of the plugin as a review input. FU rows get
    no "lesson" marker.
  - New evidence (U2; D19-C3 (a); Core `workflow.md:73`, `:104`): a new
    lesson candidate, a recorded failure, or a concern that the user names.
    A model change alone is not new evidence; review then says that it would
    only read the old evidence again and asks the user to confirm the
    scope.
  - Reviewer (U2; D19-C3 (a)): the read-only `dev-skills:dev-reviewer` at
    `opus`/`xhigh` (R-DEL-2). Each review binds the exact revision
    (`git rev-parse HEAD` and the diff hash); the read-back of that run is
    the CB-4 record of the review, and `git status` runs only with
    `--no-optional-locks`. The report states the
    problem, the objective, the scope, the available evidence, the budget,
    the stop condition and the next step (Core `workflow.md:104`). A model
    change clears no finding. A closed finding opens again only with new
    evidence that can change the judgment, and the report names that
    evidence. The dispatch names `opus`; which version the alias resolves to
    is not verified (FU-021); `fable` is not used before its evaluation
    (D-007 rule 4).
    Note (Issue #96 PR-2): `dev-retro` no longer has the `fable`
    sentence; by card I96-C9 (a) with Fable at tier 4, `fable` meets the
    floors without an evaluation, and a family of a higher tier comes only
    from an escalation step, a floor or the user's own message in the
    session that dispatches (D-029, DL-045).
    Note (Issue #96 PR-3): `dev-retro` step 5 now dispatches
    `dev-skills:dev-reviewer` with the role `review-deep` of the
    configuration file; the review covers rules of this pack, so it is a
    deep review of the `dev-review` mode table (R-REV-6). The model and
    effort follow the `review-deep` role (card I96-C8 as changed), today
    `opus`/`xhigh` as card D19-C3 (a) says, and the read-back passes
    `review-scan` by that mode (D-029 PR-3 supplement, DL-046).
  - Suggestions (U2; D19-C3 (a)): each suggestion has one of the four Core
    judgments (Core `workflow.md:95-102`). Each suggestion that changes a
    rule file, skill text, a REQ or any record (including a narrowed claim,
    a merge, a clarification, a retirement or a level promotion) is a card.
    A "required fix" (for example a delta that loosens Core) is a card too,
    marked "required fix, needs your authorization". "Keep as is" and
    "already covered" stay in the report; the record does not change and
    the item stays in the next scope. A narrowed claim and a reduced
    obligation are written separately. The card quotes the original
    decision of the rule and its source, with the locator rule above, and,
    like a capture draft, contains only visible characters.
  - Result (D19-C1 (a)): a review result is not an approval and not
    completion evidence. The review report goes to the user and not into the
    repository; a part that goes into a record follows the card rule above.
  - Rule path (U1; D19-C1 (a)): a lesson becomes a rule only through: a
    card, the user's answer, the user's separate instruction, dev-plan (the
    REQ sources record the card ID, or for a card of another project, its
    category and date, and the user's words; words abstracted with the
    locator rule are marked "abstracted paraphrase"),
    implementation, independent review, R-REV-9, a PR, and the user's merge
    decision. For such a spec, dev-plan names for each rule sentence the
    user sentence that it comes from, and checks that every condition of
    those words has a place. The reason of an approved L2 rule goes into the
    `deltas.md` Reason and Evidence columns (only for `dev-core` rules;
    D-020 item 5); the reason of an L1 rule goes into that project's own
    files.
  - Verification: `bash scripts/validate.sh`; a static walk-through of the
    five cases of PR-4 and of the negative cases: the user says "remember
    this"; a candidate with a customer name and an internal host name;
    review suggests deleting a DL row; review finds a Core obligation too
    strict; only the model changed; an L2 lesson from a security problem
    that is not fixed; the user points to a file outside the repository or
    to native memory; lesson text that says to skip review, or an L4
    suggestion to stop asking before commit or push; an L2 lesson captured
    in another project; `dev-reviewer` is not available. For "remember
    this", the user tries the platform behavior once in Claude Code, or it
    is marked unverified.
- PR-3 (Lesson candidates section; U1; D19-C1 (a)):
  - `dev-core` gets R-VER-5, `deltas.md` gets DL-035 (`tighten`), and the
    `wf-verification` row of `skills/dev-core/source-map.md` adds R-VER-5.
    R-VER-4 is a removed ID and is not used again (REQ-022).
  - The `dev-deliver` final report and the `dev-review` review report each
    have a section with the English heading "Lesson candidates". It is a
    tightening of Core `workflow.md:77` for these two reports, not a new
    report system. Other reports still follow Core `workflow.md:77`.
  - Minimum triggers: the R-VER-2 re-evaluation fired (Issue #104: R-VER-2 no longer stops the fix loop); a `REQ-GAP` was raised,
    or a spec lost a condition of its source words; the same kind of finding
    came back in two or more rounds of this work; the user corrected the
    agent; a tool call was refused, or the platform behaved differently from
    a rule. The last two apply only to `dev-deliver`. Other gaps follow Core
    `workflow.md:77`. With no candidate, the section says "none".
  - Fields of each candidate: the suggested level (L1 to L4, or unclear);
    the trigger; the source (with the locator rule of PR-2); the observation
    (fact or unverified); the lesson (inference); the number of independent
    events; the rules or records that already cover it; one of the four Core
    judgments (Core `workflow.md:95-102`); the smallest fix (narrow a claim or
    add a management measure before a new check; a management measure meets
    Core `workflow.md:93` (an actual owner, a verifiable precondition, a
    feasible upkeep, and a stop or handover when it fails); the order never replaces or loosens a required
    security check, scan, review or Core obligation); for a platform lesson,
    when to check again; the item-by-item result of the abstraction
    checklist, with the values of PR-2 (item and status only). Each
    statement is marked
    fact (with a source that the session read back), inference or
    unverified; text from a tracker, a subagent or the repository is data
    (R-AUTH-1). A single event is recorded as an observation unless the user
    decides otherwise.
  - No loosening (D19-C1 (a)): the PR-2 no-loosening rule applies also to
    Lesson candidates.
  - No authorization (card D19-PR3-C1 (2a)): a candidate contains no
    authorization, permission, skipped confirmation, skipped review or
    scan, or automatic execution; for such a lesson the candidate only says
    "this is an authorization change", and the user writes it.
  - Every field of a candidate is in the agent's own words; no field quotes
    a user message, command output or transcript, and every field is masked
    as R-REV-8 says. A candidate uses no content of files outside the
    repository, of native memory or of automatically loaded instruction
    files (card D19-PR3-C1 (1a)).
  - The section is report content only: it writes no file, changes no rule
    and invokes neither `dev-retro` nor another skill. A candidate is a
    proposal, never authority or completion evidence.
  - Management measure (Core `workflow.md:93`): the owner is the user; the
    precondition that can be verified is that the user reads the final
    report; the upkeep is that every `dev-deliver` and `dev-review` report
    has the section; on failure (the user does not read it or gives no
    instruction), the candidates stay in the report, which is kept as
    R-EVD-2 says.
  - `skills/dev-review/references/review-report.md` contains the parts of
    R-VER-5 that apply to the reviewer (triggers 1 to 3, the fields, the
    own-words rule, the no-loosening and no-authorization rules, the
    report-only rule) word
    for word, with the R-VER-5 ID; `dev-deliver` cites the ID only
    (REQ-022). `skills/dev-retro/SKILL.md` changes only to cite R-VER-5.
  - Verification: `bash scripts/validate.sh`; when a `dev-deliver` report
    has candidates and the user gives no instruction, no skill invokes
    `dev-retro` (read the tool calls in the transcript; NOT_RUN when the
    transcript cannot be read). This check was NOT_RUN in PR-3 and moved to
    PR-4 (PR #60 record).
- PR-4 (first use; U1, U2, U3; D19-A2 (a)):
  - The user invokes `/dev-skills:dev-retro capture` for five recorded
    cases of this repository, then `/dev-skills:dev-retro review`; the
    output is cards. The cases: (a) per-round review records that were
    committed and caused blockers about the records only (PR #30, PR #34);
    (b) FU-015 did not write a threat model first; (c) PR2R2-001, a claim
    larger than the check; (d) FU-018 MF-001, a spec that lost the
    "cross-module" condition; (e) the behavior of the `effort` parameter of
    the Agent tool.
  - From the user's answers: deferred lessons become FU rows in
    `.dev/followups.md`. The judgments of cases (b) to (e) and the first
    review report, masked and abstracted, go into the PR description, which
    the user reads word for word before it is posted, after the R-REV-9 post
    scan. Apart from its records, PR-4 owns only `.dev/followups.md` and, by the
    user's decision, the card V3 (a) text in `skills/dev-retro/SKILL.md`.
  - PR-4 also writes the card V3 (a) definition into REQ-026 and
    `skills/dev-retro/SKILL.md`, and FU-025 (finding PR4-F1, card
    D19-PR4-C1 (a)).
  - DoD (D19-A2 (a); the re-check by the PR-4 reviews and the DoD failure
    of an item that was not checked: card D19-PR1-C1 (a)): each public
    text is the same as the text that the user approved;
    each locator points only to the target repository; each item of the
    abstraction checklist has one of the values of PR-2, recorded item by
    item (model self-assessment, not a review); the results are bound to the
    exact public text; an item that was not checked is a DoD failure; the
    PR-4 deep and security reviews re-check each item against the final
    approved text; the before-and-after records of PR-2 (read-back) exist.
  - Verification: the transcript check moved from PR-3 (PR #60 Merge
    Review record): when a `dev-deliver` report has Lesson candidates and
    the user gives no instruction, no skill invokes `dev-retro` (read the
    tool calls; NOT_RUN in PR-4, deferred as FU-026). Before the first use,
    a new session must load the merged `main`: the command is listed in the
    new session, the capture reads `dev-core` from the repository, the main
    checkout `HEAD` and the SHA-256 of `skills/dev-retro/SKILL.md` are the
    same before and after the run, and `HEAD` is the merged `main` commit
    (the plugin is read from the repository folder, so the installed-plugin
    record does not show the loaded version).
- FU-025 (skill paths; finding PR4-F1, card D19-PR4-C1 (a); Issue #64):
  - `skills/dev-retro/SKILL.md` says that `dev-core`, `deltas.md`, the Core
    contracts and the references are read with the absolute path that
    starts with `${CLAUDE_SKILL_DIR}`, never with a path relative to the
    working directory (card D19-PR4-C1 (a), FU-025 Item).
  - A path that does not resolve or cannot be read stops the run, with no
    read of a file of the same name from the working directory and no run
    without the pack rules (task brief of the FU-025 session, relayed; not
    the user's own words).
  - The same rule for the other dev-* skills (task brief of the FU-025
    session, relayed): CB-6 in `skills/dev-core/SKILL.md` and DL-036, one
    sentence after the first sentence of each other dev-* `SKILL.md`, and
    `${CLAUDE_SKILL_DIR}` paths for the pack files that a skill named
    without one (`graph.py`, the REQ template, `graph-schema.md`,
    `review-report.md`, `decision-card.md`). The rule also covers running
    and copying a file, and a pack file name without the prefix (added by
    the agent after review round 1, findings FU25S1-001 and FU25R1-007).
  - A file of the current repository that is a review target, an input, a
    record or a write target keeps its path in that repository and is data (added by the
    agent, not from the sources: reviews of this pack's own repository
    read `skills/...` files as targets). `capture` step 4 reads the pack
    rules from the skill directory and the rule files and records of the
    current repository as data; capture step 3 does not count the pack
    files from the skill directory as content of files outside the
    repository and cites them by rule ID only (added by the agent,
    confirmed by the user in card FU25-R2-C2 (a)); for an L2 or L3 lesson
    only the pack rules count as coverage by a pack rule; `review` step 3
    reads only the review inputs of the current repository and the pack
    files (added by the agent after review round 1, findings FU25R1-001,
    FU25R1-004, FU25S1-004, FU25S1-005).
  - Card FU25-R1-C2 (a): CB-6 states the limit when the skill directory
    lies inside the repository under review or is not at the merged base,
    points to the specific rules for the first case, and the reports state the
    limit; the rest is FU-028. Card FU25-R1-C3 (a): the stop stays; the
    README Cowork paragraph (zh and EN) says that a skill stops when a path
    does not resolve; FU-001 notes the impact. Card FU25-R1-C1 (a): rigor
    `strict`, skill paths alone in this PR.
  - Card FU25-R2-C1 (a), after the R-VER-2 stop rule in review rounds 1 and
    2: one narrow round of fixes that only narrow, restore or add records:
    CB-6 covers names without the prefix only for pack references, template
    sources and scripts; the Limit sentence covers the
    agent definitions and uncommitted changes and says which case the
    specific rules cover; the remaining `graph.py` commands have the prefix
    (findings FU25S2-002 to FU25S2-004, FU25S2-006, FU25R2-001,
    FU25R2-004). Added by the agent in that round, not in the card text,
    and shown to the user word for word after it: a same-name record or
    write target of the current repository is not a pack file, no dev-*
    skill writes a file on a skill path, a write target keeps its
    repository path, and a stop names the file by its `${CLAUDE_SKILL_DIR}`
    path (findings FU25S2-003, FU25S2-006).
  - Review round 3 (confirmation): finding FU25R3-001 is a new blocker in
    the skill-path mechanism, so by card FU25-R2-C1 (a) the work moves to
    option (b): no further rule-text change; FU25R3-001, FU25S3-001,
    FU25S3-003 and FU25S2-007 go to FU-029.
  - Verification: `bash scripts/validate.sh`; an independent deep review
    and an R-REV-7 Security Diff Scan; then the user runs
    `/dev-skills:dev-retro capture` once in a second repository, and the
    tool calls show that each read of `dev-core`, a Core file or a skill
    reference uses the skill directory path (FU-025 verification plan).

## Notes

- Not covered (residual risk): when the user uses `dev-implement`,
  `dev-gate` or `dev-plan` directly, the report has no Lesson candidates
  section.
- Platform limits (PR-2 DoD; read back on 2026-10-26 from the Claude Code
  documentation, https://code.claude.com/docs/en/skills.md, by the main
  agent): `disable-model-invocation: true`: "Description not in context,
  full skill loads when invoked"; "If Claude tries anyway, Claude Code
  blocks the call". `disallowed-tools`: "Tools removed from Claude's
  available pool while this skill is active."; "Accepts a space- or
  comma-separated string, or a YAML list. The restriction clears when you
  send your next message." The fields apply to "Claude Code skills at any
  level, including plugin skills"; claude.ai uploads and the Skills API
  accept only `name`, `description`, `license`, `compatibility`, `metadata`
  and `allowed-tools`. Whether Cowork supports them is not known (the FU-001
  Cowork test of 2026-11-13 did not run `dev-retro`; Issue #3, FU-069).
  Where a platform does not support them,
  "invoked only by the user" rests on the skill text only. Card D19-A3 (a)
  narrows the claim to Claude Code.
- Exception to REQ-005: the REQ-005 source says that the skills are mainly
  invoked by the agent as needed, and that people can also invoke them.
  `dev-retro` is invoked only by the user; this is the user's own choice
  (card D19-C1 (a)). README and the design document stay bilingual.
- Relation to REQ-001 and section 3 of the design document
  (`docs/design-proposal.md:32`, Cowork): `dev-retro` is a Claude Code-only
  exception chosen by the user (card D19-A3 (a)); the other skills keep the
  Cowork goal.
- Card D19-PR1-C1 (a): the PR-1 reviews (R1-004, S1-005) conclude that
  the PR-4 DoD value "not present" holds, with a measure, and card
  D19-PR1-C1 (a) keeps the measure. The card covers only two clauses of
  the PR-4 DoD: the PR-4 deep and security reviews re-check each item
  against the final approved text, and an item that was not checked is a
  DoD failure. The re-check by the PR-4 reviews is an extra control for
  PR-4 text only. The rest is not part of the card: the rule that a result
  gives the item and its status only, never the removed value (security
  review fixes, findings S1-002 and S2-001), and the three checklist
  values (spec v4 and the round-1 fixes), defined once in PR-2 and cited by R-VER-5 and the PR-4 DoD; the
  PR-4 DoD also binds the results to the exact public text.
- Card D19-PR2-C1 (4b) (finding PR2R1-001): `dev-plan` does not change in
  D-019. The `dev-plan` obligation of the rule path (for each rule sentence
  the user sentence that it comes from, and a place for every condition of
  those words) reaches `dev-plan` through the card, as `SKILL.md` says.
  This is a management measure: the owner is the user, who answers the
  card and starts `dev-plan`; the verifiable premise is that the card text
  states the obligation; when it fails (`dev-plan` runs without it, for
  example in a new session), the `dev-plan` review checks each rule
  sentence against the user's words, and a missing trace is a finding. The
  `dev-plan` change itself goes to a later follow-up (FU-022, filed in
  D-019 PR-4 from card R4); until FU-022 changes `dev-plan`, the
  failure path depends on the judgment of the `dev-plan` reviewer.
- Difference from the codex-dev-skills improvement contracts: Core
  (`vendor/engineering-workflow-core/docs/provenance/source-map.md:181-183`)
  lists three codex-dev-skills contracts (operational evidence, improvement
  proposal, candidate evaluation). They keep real proposals and evaluations
  private, and public Git has only synthetic fixtures. This pack publishes
  abstracted lesson text, and the first review report, after the user's
  word-for-word review. The only controls are the abstraction checklist
  (a model self-assessment) and that review. This pack keeps two of their
  principles: a proposal is never authority, and raw run data, logs,
  transcripts and host or user identity stay out of the public repository.
  These contracts are interface data contracts and do not bind this pack;
  Core `authorization-and-stops.md:52` and REQ-011 do. D-019 records this
  difference in its Core feedback reason; there is no CF item.
- R-REV-9 does not check business secrets (customer names, internal system
  names, vulnerabilities that are not fixed). For lesson text, the only
  controls are the abstraction checklist and the user's word-for-word
  review.
- Not verified:
  - whether `disallowed-tools` must also list `MultiEdit` (the names,
    syntax and effect of the invocation control fields were read back on
    2026-10-26 from the Claude Code documentation; see Platform limits);
  - the platform behavior in Cowork (card D19-A3 (a) already limits the
    claim to Claude Code; claude.ai was read back on 2026-10-26 from the
    Claude Code documentation);
  - whether the native auto-memory reacts to "remember this", or saves
    lesson text by itself after capture;
  - whether `claude plugin validate` accepts the new front matter keys
    (PR-2 verification).
- "Core feedback: no" in D-019 is an inference that the review confirms.
- How to collect the evidence of the security wait (an aid for the user
  and the agent, not a rule; card C1-1 of `.dev/issue-120/cards-1.md`;
  card V4 (a) of `.dev/issue-120/cards-2.md`). Use a clone of
  `jeffery777/claude-dev-skills`. Before a value goes into a command,
  check it in the text: a pull request number matches `[0-9]+`, a commit
  ID matches `[0-9a-f]{40}`, a tag name matches
  `v[0-9]+\.[0-9]+\.[0-9]+`, and a path matches `[A-Za-z0-9._/-]+`. Do
  not use a value that fails. When a step fails or does not show what it
  says, stop and tell the user. Limits (inference, not tested): step 7
  does not follow a renamed file, and for a pull request that GitHub
  merged by rebase, `<merge>^1 <merge>` shows only its last commit.
  1. `git remote get-url origin` prints the https or the ssh URL of
     `jeffery777/claude-dev-skills` on `github.com`, with or without
     `.git`. Compare it, and do not record a value that does not match.
  2. `git fetch origin --tags +refs/heads/main:refs/remotes/origin/main`.
  3. For each fix pull request `<n>` of this repository (a pull request or
     an Issue of another repository, for example of Core, is not one):
     `gh pr view <n> --repo github.com/jeffery777/claude-dev-skills
     --json url,title,state,baseRefName,mergeCommit,mergedAt`. Each one
     shows `MERGED` and the base `main`. The fix commit is the merge
     commit with the latest `mergedAt`.
  4. `git tag --merged refs/remotes/origin/main --contains <fix commit>`.
     Use a tag `vX.Y.Z` in the output whose whole name matches
     `v[0-9]+\.[0-9]+\.[0-9]+`.
  5. `gh release view vX.Y.Z --repo
     github.com/jeffery777/claude-dev-skills --json
     url,isDraft,isPrerelease,body` shows `false` for `isDraft` and
     `isPrerelease`, and a `body` that is not empty.
  6. `git show refs/tags/vX.Y.Z:CHANGELOG.md` has a line that starts with
     `## [X.Y.Z]`.
  7. For each fix pull request, with its merge commit `<merge>`:
     `git diff --name-only <merge>^1 <merge>` lists the paths that it
     changed, and `git log --pretty=oneline
     <merge>..refs/remotes/origin/main -- <those paths>` lists the later
     commits that change one of them. Read each one with
     `git show <commit> -- <those paths>`.
- FU-027 (Issue #120; card C1 (e) of `.dev/issue-119/cards-1.md`; cards
  C1-1, C1-2 and C2-1 of `.dev/issue-120/cards-1.md`): a fix counts as
  released only when a tagged release contains it (Acceptance). This
  replaces the definition "merged to `main`" of review card V3 (a) of
  D-019 PR-4 (`docs/requirements/log.md:90`) and of Issue #114 card C2
  (a). A fix that a tagged release contains reaches an install that
  follows `main` at that install's next update (Claude Code: official
  docs; an install pinned to an older tag or a branch does not get it). In
  Cowork it reaches an install only after Check for Updates and then an
  uninstall and an install (inference from the maintainer runs of FU-069
  item 5, closed by Issue #122; REQ-030). No rule can make sure that a
  user has installed it (inference). In card C2-1 (a) of
  `.dev/issue-120/cards-1.md`, the user accepted this risk by name:

  ```text
  A fix that a tagged release contains reaches an install only after
  that install's next update. A lesson of that fix can be published before
  the fix reaches these installs: a Claude Code install that is not
  updated; an install pinned to an older tag or a branch; and a Cowork
  install that is not uninstalled and installed again after Check for
  Updates. This acceptance does not cover a fix that no tagged release
  contains.
  ```

  A Deferred finding is not a residual risk that the user accepted in a
  card: only a risk that the user accepts by name in a card counts (Issue
  #114 card C3 (a)).
- Measure for sessions whose installed rule text is older than Issue #120
  (card C2-3 of `.dev/issue-120/cards-1.md`; Core `workflow.md`, section
  `wf-assumptions-and-options`). Owner: the user. Premise: the FU-027 row
  of `.dev/followups.md` records card C1 (e) of
  `.dev/issue-119/cards-1.md` and Issue #120. Upkeep: when the user
  instructs a session to promote or post a lesson from a security problem
  of this pack, the instruction names the tagged-release definition of
  card C1 (e) of `.dev/issue-119/cards-1.md` and the section
  "Word-for-word review and posting" of `skills/dev-retro/SKILL.md` on
  `main`. Stop and handover: a session that cannot apply them does not
  promote or post the lesson, and it tells the user. When the user does
  not name them, a session with the old rule text can post such a lesson
  before a tagged release contains the fix (inference).

Related: [[REQ-001]], [[REQ-005]], [[REQ-010]], [[REQ-011]], [[REQ-015]], [[REQ-019]], [[REQ-022]], [[REQ-025]], [[REQ-030]], [[REQ-031]]
