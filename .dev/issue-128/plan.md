# Issue #128 plan: read back each subagent dispatch again (DL-049 item (2))

Written per ASD-STE100 principles; full conformance not verified.

Revision 3 (after design review rounds 1 and 2, `reviews/design-round-1.md`
and `reviews/design-round-2.md`, and the cards of `cards-2.md` and
`cards-3.md`). By card I128-R2-C3 (a) there is no third design review round:
the implementation review checks each fix of this revision and each finding
of both design rounds against the real diff.

## Objective and scope

- Objective: GitHub Issue #128 (`gh issue view 128`, body read 2026-12-07, no
  comments).
- Base: `fcea1a8ac1e96a1f7438a635012b5de65fc133dc` (`git merge-base HEAD
  origin/main`). Branch: `128-dl049-each-dispatch-readback`.
- Rigor: `strict`. Reason: it changes the read-back gate of R-DEL-2, a
  security rule, and published rule text in `skills/` (R-RIG-1). The Issue
  body, section Process, gives the same tier.
- Requirements: REQ-009 (read-back), REQ-011 (R-REV-9 scans count only when
  their read-back passes), REQ-007 (Core authority; the known session defect,
  cards I128-R1-C2 (a) and I128-R2-C2).
- Out: a Core pin update (it waits for a Core release that contains the text
  of `jeffery777/engineering-workflow-core#41`); FU-038 (#83); Issue #123
  (card I128-C4 (a)); a session read-back gate, the first-turn rule and a
  session mode of the script (FU-067, card I128-C3 (a)); the `python3 -I -B`
  lesson candidate of design round 1 (a follow-up candidate).
- In by card I128-R2-C2: the main agent may read a started session's model
  and effort with the host's session tool (two values only).

## Model and effort of this session

The transcript of this session records `claude-opus-5-5`. Earlier records
give effort `medium`: that floor check did not pass, and the session stopped
before any write and gave the cards in its reply. After the user switched the
effort, the records give `xhigh`, and the check passes (`opus` is tier 3 and
lists `claude-opus-5-5` in `skills/dev-core/model-config.json` at the base).
The check runs again before each write. The main session writes the rule text
and the records. Implement row: role `implement` (`opus`, `high` or more).

CB-6 Limit (fact): the dev-* skills of this session load from a plugin cache
at commit `22ad9a9`, not from the base. `git diff --stat 22ad9a9 fcea1a8 --
skills agents vendor` lists only `skills/dev-retro/SKILL.md`, a file that this
change does not use for the read-back.

## Decisions

The user's own messages in this session (2026-12-07):

- `cards-1.md`: 「C1 a，C2 a，C3 a，C4 a。C3 a：我接受 child session 的 model／effort
  在 FU-067 完成前可能仍放寬 Core 的風險。」
- `cards-2.md`: 「R1-C1 a，R1-C2 a」
- `cards-3.md`: 「R2-C1 a，R2-C2 照 (a) 的告知部分，但改成主 agent 可以用 host 的
  session 工具讀 model 和 effort，只取這兩個值，其他欄位不寫進任何紀錄或公開文字；
  R2-C3 a」
- `cards-4.md`: 「IR1-C1 a」

| Card | Choice | Meaning |
| --- | --- | --- |
| I128-C1 | (a) | Under Reading A (`jeffery777/engineering-workflow-core#41` gives the meaning of the v0.5.0 words), DL-049 item (2) relaxes Core v0.5.0 (inference) |
| I128-C2 | (a) | Read back each subagent dispatch again; a review or scan that does not pass does not count; an explore or implement node stops and the user decides |
| I128-C3 | (a) | Subagents only; the session part stays in FU-067; the user accepted by name the risk that the child session part may still relax Core until FU-067 is done |
| I128-C4 | (a) | Issue #123 stays separate and comes after this Issue |
| I128-R1-C1 | (a) | Every subagent dispatch is gated: a result whose read-back does not pass is unreviewed input, and the main agent stops and asks the user; smoke test first (done) |
| I128-R1-C2 | (a) | The session part is a known defect, not conformance: the maintainer's decision for this pack, no acceptance of the user of another project; REQ-007 source and note; DL-052 holds only the subagent part; CHANGELOG names the defect; FU-067 gets a live trigger |
| I128-R2-C1 | (a) | One set: every subagent dispatch that is not a required review or an R-REV-9 scan (the review of `dev-retro` and an extra review pass included) is gated as work; `dev-retro` is not edited; FU-067 notes that the reason "C3 is superseded by DL-049" no longer holds |
| I128-R2-C2 | (a), changed by the user | Before such a session starts, the main agent tells the user about the defect. The main agent may read the started session's model and effort with the host's session tool; it takes only these two values, and no other field goes into any record or public text |
| I128-R2-C3 | (a) | No third design review round; the implementation review checks the fixes against the real diff |
| I128-IR1-C1 | (a) | The main agent reads a started session's model and effort only with the host's session tool, never with another command or tool; when that tool cannot be used, the value is `unknown` of the kind `not observable` or `read failed or restricted` |

Smoke tests (2026-12-07):

- Card I128-R1-C1 (a): one read-only `dev-explorer` dispatch at `haiku`/`low`
  and one at `sonnet`/`medium`, each read back with `--floor none`: `WARN
  model=haiku tier=1 effort=low expected=haiku/low expected_tier=1
  floor=none`, exit 4; `WARN model=sonnet tier=2 effort=medium
  expected=sonnet/medium expected_tier=2 floor=none`, exit 4. Both
  transcripts hold the effort field; the model IDs are not listed in the
  configuration file (`WARN`), and the script did not stop.
- Card I128-R2-C2: the host's session tool (its description: "Metadata only
  — no conversation content"; it lists model and effort among its fields),
  read for this session, gave model `claude-opus-5-5` and effort `xhigh`,
  equal to the values that this session's transcript recorded at that time.
  No other field was written to a record.

## Facts

- Core v0.5.0 `contracts/workflow.md:47` (vendored, pinned): 「接口只查本次操作相關的
  當前公開能力與完整 schema、model/provider/effort…」. `:57`: 「由各接口核對實際生效的
  model/effort、繼承／覆寫與必要資格」. `:63`: 「Thread/session/schedule 是各接口獨立
  操作，另查公開契約、權限、回應與操作後讀回」.
- `jeffery777/engineering-workflow-core#41` (merge commit
  `7520ed325d4eeebc9ec7e2058b1e2047a15a09c1`, 2026-11-14) adds to
  `contracts/workflow.md` `wf-delegation` (from `gh pr diff 41`, read
  2026-12-07): 「各次委派（含 subagent 與 child session）均屬本次操作」;
  「「只查本次操作相關」限制查核範圍，不授予略過部分委派必要核對的例外」;
  「不能為省成本選擇不查後，以 unknown 視同已完成」; 「unknown 須區分未讀、讀取失敗／
  受限及介面不可觀察」; 「unknown 不免除必要資格或下游較嚴要求」. It allows the reuse
  of evidence that is still valid after a drift check. Companion cases 40-D
  (未讀: evidence that could be read and was not; it is not "not observable"),
  40-E (no supported way to observe, or a read that is restricted or failed)
  and 40-F (a host record that reflects only the requested value confirms the
  recorded value, not the effective one).
- The newest Core release is v0.5.0 (`gh release list --repo
  jeffery777/engineering-workflow-core`, 2026-12-07). `jeffery777/engineering-workflow-core#41` is in no release.
- Before Issue #104 the read-back covered every subagent dispatch, with
  `--floor none` for a dispatch that is not a review, a scan or work under
  the floor; only reviews, scans and work under the floor were gated (`git
  show 23ed6dd^:skills/dev-core/SKILL.md`, R-DEL-2). Issue #104 (commit
  `23ed6dd`) narrowed it (`git show 23ed6dd -U0`).
- Required reviews and `dev-retro`: the pack records put the `dev-retro`
  review outside the required reviews (`docs/requirements/REQ-009-subagent-model-effort.md:322`);
  `skills/dev-retro/SKILL.md:284` dispatches `dev-reviewer` with the role
  `review-deep`; `skills/dev-review/SKILL.md:116` names "an extra pass only".
- The four agent files have Bash (`agents/*.md:6`). CB-4 allows a substitute
  agent (`skills/dev-core/SKILL.md:229-230`); whether it has Bash is
  unverified.

## Design

### Reading of Core (card I128-C1 (a))

Each subagent dispatch is part of the operation. For each subagent dispatch
the interface checks the evidence of the model and the effort. The read-back
script gives the recorded value; the effective value stays `unknown`
(R-DEL-2, unchanged; Core case 40-F). This change does not use the reuse that
`jeffery777/engineering-workflow-core#41` allows: a read-back result is evidence for its own dispatch only, so no
drift check is needed. For subagent dispatches, that is at or above the `jeffery777/engineering-workflow-core#41`
text (inference). For sessions it is not: the session part is a known defect
(cards I128-R1-C2 (a), I128-R2-C2), and Core v0.5.0 `workflow.md:63` alone
may already ask for a read after a session operation (inference).

Rule text does not cite `jeffery777/engineering-workflow-core#41` or Core `main`: an agent must not fetch Core
`main` at run time (R-EXH-5). Rule text cites DL-052 and the cards; DL-052
records `jeffery777/engineering-workflow-core#41` as the basis.

One set (card I128-R2-C1 (a); round-2 lesson): every subagent dispatch is
read back. Its part "required reviews and R-REV-9 scans" is M27 to M36; its
complement "every other subagent dispatch" is M13 to M25. No third group
exists.

### Change 1: restoration table

Method: every sentence of the pre-#104 R-DEL-2 bullet that is not found word
for word in the current R-DEL-2 bullet or in `references/readback-gate.md`
gets a disposition. A script outside the repository splits both texts into
sentences at `.`, `;` and `:` and lists each old sentence that is not a
substring of the new text: 195 old sentences, 43 not found (M01 to M43). The
design round 2 reviewer re-derived it with another split (308 parts, 59 not
found, all inside M01 to M43). The test file holds every restored sentence as
data and checks it in the normalized rule text, so the check stays in the
repository. Locators give the line at the base and the sentence start.

| ID | Pre-#104 sentence (start) | Disposition |
| --- | --- | --- |
| M01, M02 | "A failure that the spec … R-VER-2 stop rule …", "With no next tier … stop rule …" | Not restored: DL-049 item (1) (stays) |
| M03 | "Escalation never resets … - The main agent fills in the receipt's `recorded` field …" | Present (two sentences joined by the bullet; both are in the current text) |
| M04 | "For a subagent, the main agent reads these two fields with the read-back script …" | Restored word for word at `readback-gate.md:12` ("For the three dispatches, the main agent reads …"), with the current bound-base call forms of `:20` kept |
| M05 to M12 | "Every `subagent` call also passes `--floor` with the floor of the mode …" to "A trigger that is found after the dispatch …" | Restored word for word. They replace the first two sentences of `readback-gate.md:22` ("Every `subagent` call also passes `--floor review-scan` …", "The call form is then …"); every other sentence of `:22` stays |
| M13 | "For a dispatch of work under the floor (explore, implement or docs), only a `PASS` lets …" | Restored with a change (cards I128-R1-C1 (a), I128-R2-C1 (a); DR1-S-02, DR2-S-05), as the first of M13 to M25, which go after `readback-gate.md:28` ("A `BELOW` line whose expected values meet the floor …") in pre-#104 order: "For every subagent dispatch that is not a required review or an R-REV-9 scan (explore, implement, docs, the review of `dev-retro`, an extra review pass or any other dispatch), only a `PASS` lets the main agent use the result, and only when the expected values are at or above the work floor when it applies to the node, at or above the floor of the call, and at or above the row value and any escalated setting of the node; otherwise the result does not pass, whatever the script prints. Whether the work floor applies is this session's own reading at the read-back (when it cannot tell, it applies); when this session finds later, before the node is complete, that the work floor applies, the result does not pass from then on." |
| M14 to M23 | "The user's approval below gives the only exception." to "The approval covers that one dispatch only." | Restored word for word, after M13 |
| M24 | "A result that the read-back gives as `BELOW` or `unknown` does not count as work at the floor, also when approved: it stays unreviewed input until a redo passes or a recorded decision loosens the floor (D-023; card I93-C2 (a))." | Restored with a change: "… does not count as work at the floor or at the row value, also when approved: it stays unreviewed input until a redo passes or, for work at the floor, a recorded decision loosens the floor (D-023; card I93-C2 (a))." |
| M25 | "The plan names the card and quotes the user's words …" | Restored word for word, after M24 |
| M26 | "Every agent that runs floor work has Bash, so the gate does not resist …" | Restored with a change (DR2-S-06): "Every agent of this pack has Bash, and a substitute that CB-4 allows can have it too, so …"; it replaces "Every reviewer agent has Bash, so …" at `readback-gate.md:30` |
| M27, M28, M29 | "Required reviews and scans (Issue #95): …", "Only a `PASS` whose expected values … and any `light` escalation setting …", "An escalation of the fixing side …" | Restored word for word; they replace the first two sentences of `readback-gate.md:32` ("The three dispatches (Issue #95, narrowed by Issue #104): …", "Only a `PASS` whose expected values …") |
| M30 | "The `BAD_ARGS` sentence above applies." | Not restored: the current "The `BAD_ARGS` sentences above apply." stays |
| M31, M32 | "No commit, push, post or merge proceeds …", "No approval or answer of the user, the approval above and …" | Restored word for word; they replace "No merge proceeds …" and "No approval or answer of the user, an answer of R-REV-9 push step 5 included, …" in `readback-gate.md:32` |
| M33 | "A review or scan counts only in the session that dispatched it as a subagent and read it back by this rule; …" | Restored word for word in `SKILL.md:182` ("… dispatched it as a subagent and, for the dispatches that this rule reads back, read it back; …") |
| M34, M35, M36 | The `light` routine-review sentences (card I95-I1-C1 (a)) | Restored word for word, after M32 (DR1-D-01, DR1-S-03) |
| M37 | "A native `/code-review` or `/security-review` pass that runs in a subagent is a dispatch …" | Restored word for word: `readback-gate.md:34` drops "as one of the three dispatches" |
| M38 | "The limits of the read-back above apply to reviews and scans as well: the reviewer agents have Bash." | Not restored: the changed M26 names every agent |
| M39 to M41 | The dead end for a new model ID ("When the alias that the required reviews and scans of a change name …", "When the pack is in the repository of the change, the user also pushes and merges …", "A model ID of that form … does not stop the reviews and scans.") | Restored word for word; they replace the matching sentences of `readback-gate.md:36` ("When the alias that the three dispatches …", "When the pack is in the repository of the change, the user also merges …", "… does not stop them.") |
| M42 | "When only the alias of other dispatches (for example an explore) gives an unlisted ID of another form, only the outcomes that need those dispatches stop." | Restored word for word, after M41 |
| M43 | "A host whose dispatch tool has no model or effort parameter gives no expected values, so on it no review or scan counts." | Restored with a change (card I128-R1-C1 (a)): "… so on it no review or scan counts and no other dispatch passes." (replaces "… so on it none of the three counts.", `readback-gate.md:38`) |

New sentences that are not restorations:

1. Scope paragraph, `readback-gate.md:7-10` ("Scope (Issue #104, decision
   Q2): …"): "Scope (Issue #128, DL-052; cards I128-C2 (a), I128-R1-C1 (a)
   and I128-R2-C1 (a)): the main agent reads back every subagent dispatch of
   its session: each required review and each R-REV-9 scan (every mode of
   `dev-review`, the narrow confirmation of R-REV-4, the commit, push and
   text scans, the Merge Review and the merge readiness scan included) and
   every other subagent dispatch (explore, implement, docs, the review of
   `dev-retro`, an extra review pass or any other node). For a session that
   it starts, R-DEL-2 gives the rule and the known defect (FU-067)."
2. Unknown kinds (`jeffery777/engineering-workflow-core#41`; DR1-D-03, DR2-D-02, DR2-S-04), after the sentence
   "Every other outcome is `unknown`: …" of `readback-gate.md:26`: "The case
   also names its kind, by its cause: `not observable` when the host record
   has no such value (`STOP MISSING_FIELD` or `STOP NO_RECORD`), when the
   host shows no harness line with one agent ID, or when the host shows no
   path for `<DIR>` and documents no default location; `read failed or
   restricted` for `STOP PERMISSION` or `STOP OWNER` (restricted), for every
   other `STOP` token, no output, more lines, a wrong exit code or a run that
   does not end in time, and for every other `unknown` outcome of this rule;
   `not read` for a read that the main agent could run and did not run; `no
   expected values` for a host whose dispatch tool has no model or effort
   parameter. No kind passes, no kind lets a review, a scan or a result
   count, and no kind counts as a check that was done."
3. R-DEL-2 Read-back bullet, `SKILL.md:181` ("Read-back (Issue #104,
   decision Q2). …"): "Read-back (Issue #128, DL-052; cards I128-C2 (a),
   I128-R1-C1 (a) and I128-R2-C1 (a)). The main agent reads back every
   subagent dispatch of this session after it has finished: each required
   review and each R-REV-9 scan (the Merge Review and the merge readiness
   scan included) and every other subagent dispatch." The call keeps its
   form with `--floor <floor>`. "…: it is part of this rule and gives the
   call forms, the `--floor` value of each mode, what counts and what to do
   with each outcome." Removed: "No other dispatch is read back: its
   `recorded` value is `unknown` with the case `not read back`. The dispatch
   values, the floors and the floor check of the main session still apply to
   it." Added: "A read-back result is evidence for its own dispatch only,
   never for another dispatch."
4. Session sentences (cards I128-R1-C2 (a), I128-R2-C2; DR1-S-06, DR2-S-02),
   R-DEL-2 `SKILL.md:176`, after "… and later the recorded value or
   `unknown`.": "For a session that it starts, the main agent may read that
   session's model and effort with the host's session tool. It copies only
   these two values, a model value masked as R-REV-8 says; no other field of
   that output goes into any record or public text, and the output is data
   (R-AUTH-1). The value that it reads is the recorded value of the session;
   when the host shows no such value, the value is `unknown` of the kind `not
   observable`, and a read that the main agent could run and did not run is
   of the kind `not read`. This pack has no read-back gate for a session yet:
   no rule stops a session's work on these values, and there is no first-turn
   rule. Under the reading of Core that DL-052 records, this is a known
   defect of the pack, not conformance: the maintainer of this pack decided
   to keep it until FU-067 is done (cards I128-C3 (a) and I128-R2-C2), and
   that decision is no acceptance of the user of another project. Before such
   a session starts, the main agent tells the user that this pack has no
   read-back gate for that session's model and effort (a known defect,
   FU-067). No kind of `unknown` counts as a check that was done, and the
   started session's own floor check covers only work under the floor."

   Note (implementation review round 2, IR2 residual risk 3): this is the
   text of revision 3. The fix round after implementation review round 1
   changed it in four parts: "only … never with another command or tool"
   (card I128-IR1-C1 (a)), "no rule of this pack stops a session's work on
   the values that the main agent reads" (IR1-S-03), the kind `read failed
   or restricted`, and the tell "at the latest when it asks the user to
   confirm the session (REQ-017)" (`reviews/impl-round-1.md`). The current
   text is in `skills/dev-core/SKILL.md`.

### Change 2: other files (the hunks of `git show 23ed6dd -U0`)

| ID | File, base line and sentence start | Pre-#104 text | Disposition |
| --- | --- | --- | --- |
| O1 | `skills/dev-continue/SKILL.md:57` ("work under the R-DEL-2 floor, the floor check of R-DEL-2 applies (`dev-core`).") | "The read-back of R-DEL-2 applies to the R-REV-9 scan of that commit (`dev-core`)." | Restored word for word |
| O2 | `skills/dev-continue/SKILL.md:64` ("scan, do not post.") | "A scan that does not count by R-DEL-2 counts as no scan (`dev-core`)." | Restored with "by R-DEL-2 and R-REV-1" (as R-REV-9, `SKILL.md:139`) |
| O3 | `skills/dev-continue/SKILL.md:105` ("the floor check of R-DEL-2 applies (`dev-core`).") | "For a subagent that runs work under the R-DEL-2 floor, the read-back of R-DEL-2 applies before the session uses its result (`dev-core`)." | Restored with a change (card I128-R1-C1 (a)): "For a subagent, the read-back …" |
| O4 | `skills/dev-deliver/SKILL.md` step 3 ("Read the receipt back against the real diff …") | "For a dispatch of work under the R-DEL-2 floor, read the setting back as R-DEL-2 says before you use the receipt; a result that does not pass stops the node there, and you ask the user without a re-run (R-DEL-2)." | Restored with a change: "For every subagent dispatch, read …" |
| O5 | `skills/dev-deliver/SKILL.md` step 5 | "the stop rule of R-VER-2" | Not restored: DL-049 item (1) |
| O6 | `skills/dev-deliver/SKILL.md` step 7 ("For merge readiness, the main agent reads back the reviews and the scan that R-DEL-2 names …") | "Before the gate uses a review or a scan, the main agent reads it back by R-DEL-2 (`dev-core`); one that does not count by R-DEL-2 is not evidence for the gate." | Restored word for word |
| O7 | `skills/dev-deliver/SKILL.md` Output ("For a subagent that R-DEL-2 reads back, the recorded value …") | "For a subagent, the recorded value is the result of the read-back script (R-DEL-2)." | Restored word for word |
| O8 | `skills/dev-deliver/references/task-brief.md:23` ("Why this model/effort: …") | "the `--floor` value of its read-back (R-DEL-2)" | Restored word for word |
| O9 | `skills/dev-deliver/references/task-brief.md:54` ("dispatch that R-DEL-2 reads back, the main agent reads …") | "For a subagent, the main agent reads the fields with the read-back script of R-DEL-2; when its own floor check does not pass, R-DEL-2 says who writes the value and when." | Restored word for word; the `not read back` case goes; `:50` "it writes `unknown` and names the case" becomes "… names the case and its kind (R-DEL-2)" |
| O10 | `skills/dev-gate/SKILL.md:84` ("a review or scan that R-DEL-2 reads back and that does not count …") | "a required review or scan that does not count by R-DEL-2 (`unknown` and a review or scan of another session included);" | Restored word for word |
| O11 | `skills/dev-gate/SKILL.md:133` ("Read-back (R-DEL-2, merge gate): …") | "Read-back (R-DEL-2): each required review and scan of this session — …" | Restored word for word |
| O12 | `skills/dev-implement/SKILL.md` step 2 ("trailers the commit will carry.") | "Before the main agent uses the scan, it reads back the scanner's model and effort by R-DEL-2 (`dev-core`); a scan that does not count by R-DEL-2 is not the R-REV-9 scan, and the commit does not proceed." | Restored with "by R-DEL-2 and R-REV-1" in the second clause |
| O13 | `skills/dev-implement/SKILL.md` step 4 ("… stops the push for the user's decision.") | "The read-back of R-DEL-2 applies to this scan as to the scan of step 2." | Restored word for word, after that sentence |
| O14 | `skills/dev-implement/SKILL.md:85` ("or push (CB-4).") | "A scan that does not count by R-DEL-2 counts as no scan." | Restored with "by R-DEL-2 and R-REV-1" |
| O15 | `skills/dev-review/SKILL.md:60`, step 3, step 3 native pass, step 4 | "Before the main agent uses a review or a scan, it reads back …; a review or scan that does not count by R-DEL-2 is not the required review or scan."; "the values of that call are the expected values of the read-back (R-DEL-2)"; "A native pass in a subagent is read back by R-DEL-2 and is the primary pass only when it counts; …"; "After the review has finished, read back the reviewer's model and effort by R-DEL-2 (`dev-core`) and fill in …" | Restored word for word |
| O15b | `skills/dev-review/SKILL.md` step 5 | "the stop rule of R-VER-2" | Not restored: DL-049 item (1) |
| O16 | `skills/dev-review/references/review-report.md:11` ("- Read-back (R-DEL-2, only for a review or scan that R-DEL-2 reads back; …") | "- Read-back (R-DEL-2; the main agent fills in …" | Restored word for word |
| O17 | `skills/dev-core/references/model-effort-readback.md:3-5` ("From Issue #104 on, R-DEL-2 reads back only …") | (new in Issue #104) | Changed: "From Issue #128 on (DL-052), R-DEL-2 reads back every subagent dispatch with the `--floor` value of its mode (`readback-gate.md`); Issue #104 had narrowed it to the reviews and the scan before a merge." |

### Change 3: records

- `skills/dev-core/deltas.md`: new row DL-052 (`tighten`; R-DEL-2, R-REV-9):
  the subagent read-back of Changes 1 and 2, with its basis (card I128-C1
  (a), the `jeffery777/engineering-workflow-core#41` text as the meaning of the v0.5.0 words, inference) and the
  smoke tests. It does not hold the session defect (deltas allow
  `rephrase`, `compress` and `tighten` only). DL-049: a note that item (2)
  relaxed Core under card I128-C1 (a) and was a defect; DL-052 supersedes
  it; the card I104-C1 reading ("a duty of the interface, not of each
  dispatch") is withdrawn; "what stays is still at or above Core" does not
  hold for item (2).
- `skills/dev-core/source-map.md:21`: the `wf-delegation` row note adds
  "known defect: no session read-back gate (R-DEL-2, FU-067)". The status
  stays `covered` (`scripts/check_core_coverage.py` allows only `covered` and
  `not-applicable`; `covered` maps rules, it does not claim conformance,
  `source-map.md:3-14`).
- `docs/design-proposal.md`: D-033 in both language parts, before D-032 is
  not touched (D-033 goes after the D-032 section of each part); notes at the
  Issue #104 lines `:87`, `:662`, `:704`, `:1044`, `:1048`, `:1050` (zh) and
  `:1259`, `:3144`, `:3297`, `:4935`, `:4939`, `:4941` (en).
- `docs/requirements/REQ-007-core-authority.md`: `sources` entries (the
  user's C3 and R2-C2 answers, quoted; locator: the Issue #128 session and
  the date only) and a note: the session part is a known defect of this
  pack, the maintainer's decision, until FU-067; it is no exception that
  relaxes Core. `REQ-009` and `REQ-011`: `sources` entries (the answers of
  cards-1, cards-2 and cards-3 that apply) and a note after the Issue #104
  notes. `docs/requirements/log.md`: one row.
- `.dev/followups.md`: FU-067 note (done here: the subagent part and the
  permitted session tool read; left: a session read-back gate, the
  first-turn rule, a session mode of the script, the main-session comparison
  by script; the accepted defect; the reason "slice C3 is superseded by
  DL-049, because the `dev-retro` review is not a merge-time review" no
  longer holds, because DL-052 reads back and gates the `dev-retro` review)
  and a new trigger: the first of the next strict Issue after Issue #123 is
  merged, the Core pin update that contains the `jeffery777/engineering-workflow-core#41` text, or a recorded case
  where a child session worked under the floor and was not stopped. FU-055
  note: the confinement risk applies to every subagent read-back again.
  FU-060 note: an explore that is not under the floor is gated again
  (DL-052); the smoke test gave `WARN` for `haiku` and `sonnet` (no ID
  recorded).
- `CHANGELOG.md`: a new `[Unreleased]` section above `[0.2.0]` with one
  entry that names Core v0.5.0 as the pin, the change, the permitted session
  tool read, and the known session defect.
- `.dev/issue-128/graph.json`: REQ-007 in the objective and node `U`.

### Non-edit list and check (DR1 residual risk; DR2-S-01)

This change does not edit: `skills/dev-core/references/reviewer-acceptance.md`,
`skills/dev-core/scripts/reviewer_acceptance.py`,
`skills/dev-core/scripts/model_effort_readback.py`,
`skills/dev-core/model-config.json`, `tests/test_reviewer_acceptance.py`,
`agents/`, `scripts/check_pack.py`, `skills/dev-retro/SKILL.md`; in
`skills/dev-core/SKILL.md` the block from `- **R-REV-1**` to `- **R-REV-2**`
and the block from `- **CB-4**` to `- **CB-6**` (the bounds that
`tests/test_reviewer_acceptance.py` uses); in `docs/design-proposal.md` each
D-032 section, from its `### D-032` heading to the next `### ` heading.

Check: before each commit, `git --no-replace-objects diff --cached --quiet
--no-ext-diff --no-textconv <base> -- <files>` (exit 0), and an equal SHA-256
of each block in `git show <base>:<path>` and `git show :<path>`. Before the
push and the PR text, the same with `<base> <head>` and `git show
<head>:<path>`.

### Tests

- `tests/test_rule_slimming.py`: `test_rule_keeps_the_read_back_command`
  (`--floor review-scan` becomes `--floor <floor>`),
  `test_q2_only_the_three_dispatches_are_read_back` and
  `test_q2_the_three_dispatches_are_named` change to the new scope.
- New `tests/test_each_dispatch_readback.py`, with the normalized `read()` of
  `tests/test_rule_slimming.py`:
  - each restored sentence (M04 to M43 as kept, word for word or as changed)
    and each new sentence (1 to 4) is in the normalized rule text;
  - O1 to O17 are in their files;
  - none of these exact narrowing phrases is in the rule files of Changes 1
    and 2 (not `deltas.md`): "the case `not read back`", "\"the three
    dispatches\"", "one of the three dispatches", "No other dispatch is read
    back", "for the dispatches that this rule reads back", "that R-DEL-2
    reads back", "reads back the reviews and the scan that R-DEL-2 names",
    "none of the three counts";
  - no file under `skills/` (except `deltas.md`) or `agents/` holds `#41`,
    `engineering-workflow-core#`, or the owner login.
- `scripts/validate.sh` passes.

## Source trace (rule sentence -> user words)

| Rule sentence | User words (card) | Condition kept |
| --- | --- | --- |
| New sentences 1 and 3, M04 to M12, O7 to O9, O17 | 「C2 a」: 每次 subagent dispatch（explore、implement、docs、每種 review 和 scan）都恢復讀回 | every subagent dispatch; the `--floor` of its mode |
| New sentence 3 ("evidence for its own dispatch only") | 「C1 a」 (`jeffery777/engineering-workflow-core#41`: reuse only of evidence that is still valid) | no reuse across dispatches (stricter) |
| M13 to M25, M43, O3, O4 | 「C2 a」: explore／implement 節點停下來問你; 「R1-C1 a」: 不論哪一種 subagent dispatch …讀回沒過時，結果都只算未審的輸入，停下來問你; 「R2-C1 a」 | every other kind, the `dev-retro` review and extra passes included; unreviewed input; stop and ask |
| M26 | 「R1-C1 a」 (every kind is gated, so the limits name every agent) | every agent and a substitute |
| M27 to M37, M39 to M42, O1, O2, O6, O10 to O16 | 「C2 a」: review 或 scan 不算數（沿用 Issue #95） | reviews and scans do not count; the `light` re-run of Issue #95 kept |
| New sentence 2 | 「C1 a」 (the `jeffery777/engineering-workflow-core#41` reading): unknown 須區分未讀、讀取失敗／受限及介面不可觀察 | three kinds by cause plus `no expected values`; none counts as done |
| New sentence 4, REQ-007 note, CHANGELOG | 「C3 a：我接受 child session 的 model／effort 在 FU-067 完成前可能仍放寬 Core 的風險。」; 「R1-C2 a」; 「R2-C2 照 (a) 的告知部分，但改成主 agent 可以用 host 的 session 工具讀 model 和 effort，只取這兩個值，其他欄位不寫進任何紀錄或公開文字」 | until FU-067; a defect, not conformance; the maintainer's decision; tell before the start; the session tool read, two values only, no other field in a record or public text |
| FU-067 trigger | 「R1-C2 a」 | the three trigger events, the first one |
| Out: Issue #123 | 「C4 a」 | separate; after this Issue |

Condition changed, with reason: card I128-R2-C2 (a) said "tell the user that
this pack does not read back that session's model and effort". With the
user's change (the main agent may read them), that text would be false; the
tell says "this pack has no read-back gate for that session's model and
effort", which keeps the meaning of the warning (nothing stops the session
on these values). Conditions not kept: none.

Note (implementation review round 1, IR1-S-01 and IR1-S-02): the sentence
above missed one part. Option (a) of card I128-R2-C2 also said that the
main agent does not read a session's model or effort with another command
or tool, nor from the host's session tool output. The user's change
replaced the second half (the session tool read is allowed) and did not
name the first half. Card I128-IR1-C1 (a) (「IR1-C1 a」) keeps it: the main
agent reads them only with the host's session tool, never with another
command or tool (R-DEL-2).

## DoD

1. Every subagent dispatch is read back by R-DEL-2, with the `--floor` value
   of its mode; a result that does not pass is not used without the user; no
   rule file keeps a narrowing phrase of the test list (search, tests).
2. The unknown kinds are named by cause, with a catch-all; no kind counts as
   done.
3. The session part is recorded as a known defect (R-DEL-2, REQ-007, the
   source map, CHANGELOG), with FU-067 as owner and a live trigger; the
   session tool read copies only the model and the effort.
4. Every M and O row has its disposition in the text; the tests hold the
   restored sentences.
5. DL-052, the DL-049 note, D-033, REQ-007, REQ-009, REQ-011, the log,
   FU-055, FU-060, FU-067 and CHANGELOG `[Unreleased]` match.
6. The non-edit check passes. `scripts/validate.sh` and CI pass. PR with
   `Closes #128`; no merge in this session.

## Trace

| Issue item | Change | Test or check |
| --- | --- | --- |
| Decide whether item (2) relaxes Core | card I128-C1 (a); DL-049 note; DL-052 basis | Merge Review reads the records |
| Read back each dispatch again | Change 1, Change 2 | `test_each_dispatch_readback.py`, `test_rule_slimming.py` |
| FU-067 part and privacy rule | cards I128-C3 (a), I128-R1-C2 (a), I128-R2-C2; new sentence 4; FU-067 note | `test_each_dispatch_readback.py` |
| Update DL-049, R-DEL-2, records | Change 3 | search list at the commit |
| Issue #123 | card I128-C4 (a): out | none |

## Review plan

Design rounds 1 and 2: done. No round 3 (card I128-R2-C3 (a)).
Implementation: deep and security review of base..head; the brief lists each
fix of revision 3 and each finding of both design rounds for an item-by-item
check; then the narrow confirmation. R-REV-9 scans before each commit, the
push and the PR text. Each at `opus`/`xhigh`, with the reviewer acceptance
check and the CB-4 values before and after, and each read back with
`--floor review-scan`.

## Read-back record

| Dispatch | Requested | `--floor` | Result |
| --- | --- | --- | --- |
| Design round 1, deep | `opus`/`xhigh` | `review-scan` | `PASS model=opus tier=3 effort=xhigh expected=opus/xhigh expected_tier=3 floor=review-scan`, exit 0 |
| Design round 1, security | `opus`/`xhigh` | `review-scan` | `PASS model=opus tier=3 effort=xhigh expected=opus/xhigh expected_tier=3 floor=review-scan`, exit 0 |
| Smoke test, explore | `haiku`/`low` | `none` | `WARN model=haiku tier=1 effort=low expected=haiku/low expected_tier=1 floor=none`, exit 4 (model ID not listed) |
| Smoke test, explore | `sonnet`/`medium` | `none` | `WARN model=sonnet tier=2 effort=medium expected=sonnet/medium expected_tier=2 floor=none`, exit 4 (model ID not listed) |
| Design round 2, deep | `opus`/`xhigh` | `review-scan` | `PASS model=opus tier=3 effort=xhigh expected=opus/xhigh expected_tier=3 floor=review-scan`, exit 0 |
| Design round 2, security | `opus`/`xhigh` | `review-scan` | `PASS model=opus tier=3 effort=xhigh expected=opus/xhigh expected_tier=3 floor=review-scan`, exit 0 |
| Implementation round 1, deep | `opus`/`xhigh` | `review-scan` | `PASS model=opus tier=3 effort=xhigh expected=opus/xhigh expected_tier=3 floor=review-scan`, exit 0 |
| Implementation round 1, security | `opus`/`xhigh` | `review-scan` | `PASS model=opus tier=3 effort=xhigh expected=opus/xhigh expected_tier=3 floor=review-scan`, exit 0 |
| Implementation round 2 (narrow confirmation), deep | `opus`/`xhigh` | `review-scan` | `PASS model=opus tier=3 effort=xhigh expected=opus/xhigh expected_tier=3 floor=review-scan`, exit 0 |

## Implementation record (node U)

The main session wrote Changes 1 to 3 and the tests itself. Floor check
before each write: the transcript records `claude-opus-5-5` and effort
`xhigh` each time (pass).

Choices inside revision 3 (not changes of a decision):

1. M34 to M36 go at the end of the paragraph of M27 to M32, after the
   headless sentence, in pre-#104 order ("after M32" holds).
2. The owner-login test covers only the rule files of Changes 1 and 2:
   `skills/dev-retro/SKILL.md` names the repository
   `jeffery777/claude-dev-skills` at the base (public owner), and this
   change does not edit that file. The `#41` and
   `engineering-workflow-core#` test covers every `.md` file under
   `skills/` (except `deltas.md`) and `agents/`, as planned.
3. Block bounds of the non-edit check for `docs/design-proposal.md`: from
   the `### D-032` line to the line before the next `### ` heading, `---`
   line or `</details>` line, with trailing blank lines dropped. At the
   base, the zh D-032 section has no `### ` heading after it in the zh part,
   so "to the next `### ` heading" alone would run into the English part.
4. The DL-049 note is in its Difference cell, as the DL-005 note is.
5. The CHANGELOG `[Unreleased]` section has one `### Changed` entry with
   sub-items, and one entry for the known session defect.
6. In `tests/test_rule_slimming.py` the two Q2 tests are renamed
   `test_q2_is_superseded_every_dispatch_is_read_back` and
   `test_q2_is_superseded_the_scope_names_every_dispatch`.

Verification (index after `git add`, 2026-12-07):

- `bash scripts/validate.sh`: `validate.sh: all checks passed` (the plugin
  validator gives warnings only).
- `python3 -m unittest discover -s tests -p test_each_dispatch_readback.py`:
  7 tests, OK. `test_rule_slimming.py`: 13 tests, OK.
- Sentence comparison (the script of the restoration table; the current
  R-DEL-2 bullet plus `readback-gate.md`): 195 old sentences, 9 not found
  word for word: M01, M02 (not restored), M03 (present; the split joins two
  bullets), M13, M24, M26 (changed), M30, M38 (not restored), M43 (changed;
  the split joins two bullets). This equals the dispositions of the table.
- Narrowing phrases at the base, in the rule files of Changes 1 and 2: each
  of the 8 phrases has 1 to 6 hits; after the change, none.
- Non-edit check: `git --no-replace-objects diff --cached --quiet
  --no-ext-diff --no-textconv <base> -- <files>` exit 0; the SHA-256 of the
  two `SKILL.md` blocks and the two D-032 blocks are equal at the base and
  in the index.
- Co-change rule 1: the first command (exit 0) lists REQ-007, REQ-009,
  REQ-011 and `log.md`; the second (exit 0) has one `+|` line whose REQ
  column names REQ-007, REQ-009 and REQ-011, and no `-|` line.
- Co-change rule 2 (by reading): the records that list the decisions of
  this change are D-033 (both languages), DL-052, REQ-007, REQ-009, REQ-011
  and the log row; each quotes the answers that it uses.

Verification again after the fix round of implementation review round 1
(card I128-IR1-C1 (a) and the fixes of `reviews/impl-round-1.md`; index
after `git add`, 2026-12-07):

- `bash scripts/validate.sh`: `validate.sh: all checks passed`.
- `python3 -B -m unittest discover -s tests -p 'test_*.py'`: 431 tests,
  OK (3 skipped).
- Sentence comparison: 195 old sentences, the same 9 not found word for
  word (M01, M02, M03, M13, M24, M26, M30, M38, M43).
- Non-edit check: exit 0; the SHA-256 of the two `SKILL.md` blocks and the
  two D-032 blocks are equal at the base and in the index.
- Co-change rule 1: the first command (exit 0) lists REQ-007, REQ-009,
  REQ-011 and `log.md`; the second (exit 0) has two `+|` lines and no `-|`
  line: one names REQ-007, REQ-009 and REQ-011 (the main change), one names
  REQ-007 and REQ-009 (the fix round, card I128-IR1-C1 (a)).
- Co-change rule 2 (by reading, corrected after IR2-01): D-033 decision 4
  (both languages), REQ-007, REQ-009, the log row, the FU-067 note, the
  CHANGELOG entry, the Decisions section of this plan and its note after
  "Conditions not kept: none." quote 「IR1-C1 a」. The R-DEL-2 sentence names
  only the card (card I128-IR1-C1 (a)): rule text holds no quotes.
- Bare references (corrected after IR2-02; command and result below, on
  the final index): in the added lines of `git diff --cached <base>`, every
  `#41` that does not follow `engineering-workflow-core` is in a code span
  or in test code, except in one line: the FU-067 row of
  `.dev/followups.md`. This change edits that row, so the whole row is an
  added line; its 5 bare `#41` are the text of the Issue #126 note at the
  base (they name the Core pull request), not text of this change.
  Command: the added lines of `git --no-replace-objects diff --cached
  --no-ext-diff --no-textconv <base>`, `.py` files left out, code spans
  removed, then the pattern `(?<![A-Za-z0-9_./-])#41(?![0-9])`. Result:
  one line, `.dev/followups.md` (FU-067 row), 5 hits.
- Search list: K19 `dev-retro` added (the new scope names the review of
  `dev-retro`); the table below is the full output on this index.

Note (IR2 residual risk 2): `events.jsonl` seq 3 records the SHA-256 of
`reviews/design-round-2.md` at the time of that transition (`ac057752…`).
The fix rounds after implementation review rounds 1 and 2 added notes to
that file (IR1-S-02, IR2 residual risk 3), so the file in the commit has a
different SHA-256. The transition stays as recorded; this note links the
two.

Search list (`git --no-replace-objects --literal-pathspecs -c
core.quotePath=false grep --cached -c -F -i -e '<string>' --`, on the
index; rows for `.dev/issue-128/` are left out):

| ID | String | Exit | File | Count | Disposition and reason |
| --- | --- | --- | --- | --- | --- |
| K1 | `DL-049` | exit 0 | `.dev/followups.md` | 1 | changed: the FU-067 row gets the Issue #128 note, which says that its older Reason deferred text is superseded |
| K1 | `DL-049` | exit 0 | `.dev/issue-104/cards-1.md` | 2 | historical: record of an earlier objective; DL-052, D-033 and the FU-067 note of this change supersede its read-back parts |
| K1 | `DL-049` | exit 0 | `.dev/issue-104/plan.md` | 5 | historical: record of an earlier objective; DL-052, D-033 and the FU-067 note of this change supersede its read-back parts |
| K1 | `DL-049` | exit 0 | `.dev/issue-104/reviews/design-round-1.md` | 2 | historical: record of an earlier objective; DL-052, D-033 and the FU-067 note of this change supersede its read-back parts |
| K1 | `DL-049` | exit 0 | `.dev/issue-106/plan.md` | 4 | historical: record of an earlier objective; DL-052, D-033 and the FU-067 note of this change supersede its read-back parts |
| K1 | `DL-049` | exit 0 | `.dev/issue-106/reviews/design-round-1.md` | 2 | historical: record of an earlier objective; DL-052, D-033 and the FU-067 note of this change supersede its read-back parts |
| K1 | `DL-049` | exit 0 | `.dev/issue-106/reviews/pr2-round-1.md` | 1 | historical: record of an earlier objective; DL-052, D-033 and the FU-067 note of this change supersede its read-back parts |
| K1 | `DL-049` | exit 0 | `.dev/issue-114/cards-1.md` | 2 | historical: record of an earlier objective; DL-052, D-033 and the FU-067 note of this change supersede its read-back parts |
| K1 | `DL-049` | exit 0 | `.dev/issue-114/plan.md` | 2 | historical: record of an earlier objective; DL-052, D-033 and the FU-067 note of this change supersede its read-back parts |
| K1 | `DL-049` | exit 0 | `.dev/issue-114/reviews/design-round-1.md` | 1 | historical: record of an earlier objective; DL-052, D-033 and the FU-067 note of this change supersede its read-back parts |
| K1 | `DL-049` | exit 0 | `.dev/issue-126/cards-1.md` | 34 | historical: record of an earlier objective; DL-052, D-033 and the FU-067 note of this change supersede its read-back parts |
| K1 | `DL-049` | exit 0 | `.dev/issue-126/graph.json` | 1 | historical: record of an earlier objective; DL-052, D-033 and the FU-067 note of this change supersede its read-back parts |
| K1 | `DL-049` | exit 0 | `.dev/issue-126/plan.md` | 30 | historical: record of an earlier objective; DL-052, D-033 and the FU-067 note of this change supersede its read-back parts |
| K1 | `DL-049` | exit 0 | `.dev/issue-126/release-notes-v0.2.0.md` | 2 | historical: record of an earlier objective; DL-052, D-033 and the FU-067 note of this change supersede its read-back parts |
| K1 | `DL-049` | exit 0 | `.dev/issue-126/reviews/design-round-1.md` | 1 | historical: record of an earlier objective; DL-052, D-033 and the FU-067 note of this change supersede its read-back parts |
| K1 | `DL-049` | exit 0 | `.dev/issue-126/reviews/design-round-2.md` | 1 | historical: record of an earlier objective; DL-052, D-033 and the FU-067 note of this change supersede its read-back parts |
| K1 | `DL-049` | exit 0 | `.dev/issue-126/reviews/design-round-3.md` | 1 | historical: record of an earlier objective; DL-052, D-033 and the FU-067 note of this change supersede its read-back parts |
| K1 | `DL-049` | exit 0 | `CHANGELOG.md` | 11 | changed: the new [Unreleased] entry supersedes the DL-049 lines of the [0.1.0] and [0.2.0] sections, which stay as the record of those tags |
| K1 | `DL-049` | exit 0 | `docs/design-proposal.md` | 10 | changed: D-033 and the Issue #128 notes at the D-031 lines supersede item (2) |
| K1 | `DL-049` | exit 0 | `docs/requirements/REQ-009-subagent-model-effort.md` | 2 | changed: the Issue #128 item overrides the Issue #104 item |
| K1 | `DL-049` | exit 0 | `docs/requirements/REQ-011-security-review-before-commit-push.md` | 1 | changed: the Issue #128 note overrides the read-back sentences of the Issue #104 note |
| K1 | `DL-049` | exit 0 | `docs/requirements/REQ-012-review-convergence.md` | 1 | noted: it names DL-049 for R-VER-2 (item (1)), which does not change |
| K1 | `DL-049` | exit 0 | `skills/dev-core/deltas.md` | 3 | changed: DL-049 gets the note; DL-052 supersedes item (2) |
| K1 | `DL-049` | exit 0 | `skills/dev-core/source-map.md` | 1 | noted: the `wf-verification` row names DL-049 for R-VER-2 (item (1)), which does not change |
| K1 | `DL-049` | exit 0 | `tests/test_each_dispatch_readback.py` | 1 | changed: new test; a comment names the history |
| K1 | `DL-049` | exit 0 | `tests/test_rule_slimming.py` | 2 | changed: the module docstring keeps the Issue #104 records; the two Q2 tests now say that DL-052 supersedes Q2 |
| K2 | `DL-052` | exit 0 | `.dev/followups.md` | 3 | changed: new reference of this change |
| K2 | `DL-052` | exit 0 | `CHANGELOG.md` | 1 | changed: new reference of this change |
| K2 | `DL-052` | exit 0 | `docs/design-proposal.md` | 8 | changed: new reference of this change |
| K2 | `DL-052` | exit 0 | `docs/requirements/REQ-007-core-authority.md` | 1 | changed: new reference of this change |
| K2 | `DL-052` | exit 0 | `docs/requirements/REQ-009-subagent-model-effort.md` | 1 | changed: new reference of this change |
| K2 | `DL-052` | exit 0 | `docs/requirements/REQ-011-security-review-before-commit-push.md` | 1 | changed: new reference of this change |
| K2 | `DL-052` | exit 0 | `docs/requirements/log.md` | 1 | changed: new reference of this change |
| K2 | `DL-052` | exit 0 | `skills/dev-core/SKILL.md` | 2 | changed: new reference of this change |
| K2 | `DL-052` | exit 0 | `skills/dev-core/deltas.md` | 3 | changed: new reference of this change |
| K2 | `DL-052` | exit 0 | `skills/dev-core/references/model-effort-readback.md` | 1 | changed: new reference of this change |
| K2 | `DL-052` | exit 0 | `skills/dev-core/references/readback-gate.md` | 1 | changed: new reference of this change |
| K2 | `DL-052` | exit 0 | `skills/dev-core/source-map.md` | 1 | changed: new reference of this change |
| K2 | `DL-052` | exit 0 | `tests/test_each_dispatch_readback.py` | 6 | changed: new reference of this change |
| K2 | `DL-052` | exit 0 | `tests/test_rule_slimming.py` | 2 | changed: new reference of this change |
| K3 | `D-031` | exit 0 | `.dev/followups.md` | 1 | noted: the From column of FU-067 names Issue #104; the Issue #128 note of the row gives the current state |
| K3 | `D-031` | exit 0 | `.dev/issue-104/cards-1.md` | 1 | historical: record of an earlier objective; DL-052, D-033 and the FU-067 note of this change supersede its read-back parts |
| K3 | `D-031` | exit 0 | `.dev/issue-104/plan.md` | 4 | historical: record of an earlier objective; DL-052, D-033 and the FU-067 note of this change supersede its read-back parts |
| K3 | `D-031` | exit 0 | `.dev/issue-104/reviews/design-round-1.md` | 1 | historical: record of an earlier objective; DL-052, D-033 and the FU-067 note of this change supersede its read-back parts |
| K3 | `D-031` | exit 0 | `.dev/issue-106/plan.md` | 2 | historical: record of an earlier objective; DL-052, D-033 and the FU-067 note of this change supersede its read-back parts |
| K3 | `D-031` | exit 0 | `.dev/issue-106/reviews/pr2-round-1.md` | 1 | historical: record of an earlier objective; DL-052, D-033 and the FU-067 note of this change supersede its read-back parts |
| K3 | `D-031` | exit 0 | `CHANGELOG.md` | 1 | historical: the Issue #104 entry of a released section; the [Unreleased] entry supersedes its read-back line |
| K3 | `D-031` | exit 0 | `docs/design-proposal.md` | 12 | changed: D-031 decision 3 and its lines get Issue #128 notes; D-033 supersedes them |
| K3 | `D-031` | exit 0 | `docs/requirements/REQ-009-subagent-model-effort.md` | 1 | historical: the Issue #104 item; the Issue #128 item overrides it |
| K3 | `D-031` | exit 0 | `docs/requirements/REQ-011-security-review-before-commit-push.md` | 1 | historical: the Issue #104 note; the Issue #128 note overrides its read-back sentences |
| K3 | `D-031` | exit 0 | `docs/requirements/REQ-012-review-convergence.md` | 1 | noted: R-VER-2 part of D-031, which does not change |
| K3 | `D-031` | exit 0 | `skills/dev-core/deltas.md` | 1 | historical: DL-049 row, with the Issue #128 note |
| K3 | `D-031` | exit 0 | `tests/test_rule_slimming.py` | 1 | noted: module docstring of the Issue #104 tests |
| K4 | `D-033` | exit 0 | `.dev/followups.md` | 1 | changed: new reference of this change |
| K4 | `D-033` | exit 0 | `CHANGELOG.md` | 1 | changed: new reference of this change |
| K4 | `D-033` | exit 0 | `docs/design-proposal.md` | 16 | changed: new reference of this change |
| K4 | `D-033` | exit 0 | `docs/requirements/REQ-007-core-authority.md` | 4 | changed: new reference of this change |
| K4 | `D-033` | exit 0 | `docs/requirements/REQ-009-subagent-model-effort.md` | 1 | changed: new reference of this change |
| K4 | `D-033` | exit 0 | `docs/requirements/REQ-011-security-review-before-commit-push.md` | 1 | changed: new reference of this change |
| K4 | `D-033` | exit 0 | `docs/requirements/log.md` | 1 | changed: new reference of this change |
| K4 | `D-033` | exit 0 | `tests/test_each_dispatch_readback.py` | 1 | changed: new reference of this change |
| K5 | `FU-067` | exit 0 | `.dev/followups.md` | 3 | changed: new or noted reference of this change (in CHANGELOG, the [0.2.0] lines stay as the record of that tag) |
| K5 | `FU-067` | exit 0 | `.dev/issue-114/cards-1.md` | 1 | historical: record of an earlier objective; DL-052, D-033 and the FU-067 note of this change supersede its read-back parts |
| K5 | `FU-067` | exit 0 | `.dev/issue-114/reviews/design-round-1.md` | 1 | historical: record of an earlier objective; DL-052, D-033 and the FU-067 note of this change supersede its read-back parts |
| K5 | `FU-067` | exit 0 | `.dev/issue-126/cards-1.md` | 37 | historical: record of an earlier objective; DL-052, D-033 and the FU-067 note of this change supersede its read-back parts |
| K5 | `FU-067` | exit 0 | `.dev/issue-126/graph.json` | 3 | historical: record of an earlier objective; DL-052, D-033 and the FU-067 note of this change supersede its read-back parts |
| K5 | `FU-067` | exit 0 | `.dev/issue-126/plan.md` | 33 | historical: record of an earlier objective; DL-052, D-033 and the FU-067 note of this change supersede its read-back parts |
| K5 | `FU-067` | exit 0 | `.dev/issue-126/release-notes-v0.2.0.md` | 2 | historical: record of an earlier objective; DL-052, D-033 and the FU-067 note of this change supersede its read-back parts |
| K5 | `FU-067` | exit 0 | `.dev/issue-126/reviews/design-round-1.md` | 3 | historical: record of an earlier objective; DL-052, D-033 and the FU-067 note of this change supersede its read-back parts |
| K5 | `FU-067` | exit 0 | `.dev/issue-126/reviews/design-round-2.md` | 1 | historical: record of an earlier objective; DL-052, D-033 and the FU-067 note of this change supersede its read-back parts |
| K5 | `FU-067` | exit 0 | `.dev/issue-126/reviews/design-round-3.md` | 1 | historical: record of an earlier objective; DL-052, D-033 and the FU-067 note of this change supersede its read-back parts |
| K5 | `FU-067` | exit 0 | `.dev/issue-126/reviews/impl-round-1.md` | 2 | historical: record of an earlier objective; DL-052, D-033 and the FU-067 note of this change supersede its read-back parts |
| K5 | `FU-067` | exit 0 | `CHANGELOG.md` | 6 | changed: new or noted reference of this change (in CHANGELOG, the [0.2.0] lines stay as the record of that tag) |
| K5 | `FU-067` | exit 0 | `docs/design-proposal.md` | 12 | changed: new or noted reference of this change (in CHANGELOG, the [0.2.0] lines stay as the record of that tag) |
| K5 | `FU-067` | exit 0 | `docs/requirements/REQ-007-core-authority.md` | 3 | changed: new or noted reference of this change (in CHANGELOG, the [0.2.0] lines stay as the record of that tag) |
| K5 | `FU-067` | exit 0 | `docs/requirements/REQ-009-subagent-model-effort.md` | 2 | changed: new or noted reference of this change (in CHANGELOG, the [0.2.0] lines stay as the record of that tag) |
| K5 | `FU-067` | exit 0 | `docs/requirements/REQ-011-security-review-before-commit-push.md` | 1 | changed: new or noted reference of this change (in CHANGELOG, the [0.2.0] lines stay as the record of that tag) |
| K5 | `FU-067` | exit 0 | `docs/requirements/log.md` | 1 | changed: new or noted reference of this change (in CHANGELOG, the [0.2.0] lines stay as the record of that tag) |
| K5 | `FU-067` | exit 0 | `skills/dev-core/SKILL.md` | 1 | changed: new or noted reference of this change (in CHANGELOG, the [0.2.0] lines stay as the record of that tag) |
| K5 | `FU-067` | exit 0 | `skills/dev-core/deltas.md` | 1 | changed: new or noted reference of this change (in CHANGELOG, the [0.2.0] lines stay as the record of that tag) |
| K5 | `FU-067` | exit 0 | `skills/dev-core/references/readback-gate.md` | 1 | changed: new or noted reference of this change (in CHANGELOG, the [0.2.0] lines stay as the record of that tag) |
| K5 | `FU-067` | exit 0 | `skills/dev-core/source-map.md` | 1 | changed: new or noted reference of this change (in CHANGELOG, the [0.2.0] lines stay as the record of that tag) |
| K5 | `FU-067` | exit 0 | `tests/test_each_dispatch_readback.py` | 2 | changed: new or noted reference of this change (in CHANGELOG, the [0.2.0] lines stay as the record of that tag) |
| K6 | `not read back` | exit 0 | `.dev/issue-104/plan.md` | 1 | historical: record of an earlier objective; DL-052, D-033 and the FU-067 note of this change supersede its read-back parts |
| K6 | `not read back` | exit 0 | `.dev/issue-106/reviews/design-round-1.md` | 3 | historical: record of an earlier objective; DL-052, D-033 and the FU-067 note of this change supersede its read-back parts |
| K6 | `not read back` | exit 0 | `.dev/issue-106/reviews/design-round-3.md` | 4 | historical: record of an earlier objective; DL-052, D-033 and the FU-067 note of this change supersede its read-back parts |
| K6 | `not read back` | exit 0 | `.dev/issue-106/reviews/pr1-round-1.md` | 4 | historical: record of an earlier objective; DL-052, D-033 and the FU-067 note of this change supersede its read-back parts |
| K6 | `not read back` | exit 0 | `.dev/issue-106/reviews/pr1r-round-1.md` | 4 | historical: record of an earlier objective; DL-052, D-033 and the FU-067 note of this change supersede its read-back parts |
| K6 | `not read back` | exit 0 | `.dev/issue-106/reviews/pr2-design-round-1.md` | 1 | historical: record of an earlier objective; DL-052, D-033 and the FU-067 note of this change supersede its read-back parts |
| K6 | `not read back` | exit 0 | `.dev/issue-106/reviews/pr2-round-1.md` | 5 | historical: record of an earlier objective; DL-052, D-033 and the FU-067 note of this change supersede its read-back parts |
| K6 | `not read back` | exit 0 | `.dev/issue-106/reviews/pr3-round-1.md` | 4 | historical: record of an earlier objective; DL-052, D-033 and the FU-067 note of this change supersede its read-back parts |
| K6 | `not read back` | exit 0 | `.dev/issue-114/plan.md` | 3 | historical: record of an earlier objective; DL-052, D-033 and the FU-067 note of this change supersede its read-back parts |
| K6 | `not read back` | exit 0 | `.dev/issue-114/reviews/design-round-1.md` | 1 | historical: record of an earlier objective; DL-052, D-033 and the FU-067 note of this change supersede its read-back parts |
| K6 | `not read back` | exit 0 | `.dev/issue-114/reviews/impl-u1-round-1.md` | 1 | historical: record of an earlier objective; DL-052, D-033 and the FU-067 note of this change supersede its read-back parts |
| K6 | `not read back` | exit 0 | `.dev/issue-114/reviews/impl-u1-round-2.md` | 1 | historical: record of an earlier objective; DL-052, D-033 and the FU-067 note of this change supersede its read-back parts |
| K6 | `not read back` | exit 0 | `.dev/issue-114/reviews/impl-u2-round-1.md` | 1 | historical: record of an earlier objective; DL-052, D-033 and the FU-067 note of this change supersede its read-back parts |
| K6 | `not read back` | exit 0 | `.dev/issue-114/reviews/impl-u3-round-1.md` | 1 | historical: record of an earlier objective; DL-052, D-033 and the FU-067 note of this change supersede its read-back parts |
| K6 | `not read back` | exit 0 | `.dev/issue-115/plan.md` | 2 | historical: record of an earlier objective; DL-052, D-033 and the FU-067 note of this change supersede its read-back parts |
| K6 | `not read back` | exit 0 | `.dev/issue-115/reviews/design-round-1.md` | 2 | historical: record of an earlier objective; DL-052, D-033 and the FU-067 note of this change supersede its read-back parts |
| K6 | `not read back` | exit 0 | `.dev/issue-115/reviews/impl-round-1.md` | 4 | historical: record of an earlier objective; DL-052, D-033 and the FU-067 note of this change supersede its read-back parts |
| K6 | `not read back` | exit 0 | `.dev/issue-119/plan.md` | 8 | historical: record of an earlier objective; DL-052, D-033 and the FU-067 note of this change supersede its read-back parts |
| K6 | `not read back` | exit 0 | `.dev/issue-120/plan.md` | 4 | historical: record of an earlier objective; DL-052, D-033 and the FU-067 note of this change supersede its read-back parts |
| K6 | `not read back` | exit 0 | `.dev/issue-120/reviews/design-round-1.md` | 2 | historical: record of an earlier objective; DL-052, D-033 and the FU-067 note of this change supersede its read-back parts |
| K6 | `not read back` | exit 0 | `.dev/issue-120/reviews/design-round-2.md` | 2 | historical: record of an earlier objective; DL-052, D-033 and the FU-067 note of this change supersede its read-back parts |
| K6 | `not read back` | exit 0 | `.dev/issue-120/reviews/impl-round-1.md` | 2 | historical: record of an earlier objective; DL-052, D-033 and the FU-067 note of this change supersede its read-back parts |
| K6 | `not read back` | exit 0 | `.dev/issue-122/plan.md` | 6 | historical: record of an earlier objective; DL-052, D-033 and the FU-067 note of this change supersede its read-back parts |
| K6 | `not read back` | exit 0 | `.dev/issue-126/plan.md` | 8 | historical: record of an earlier objective; DL-052, D-033 and the FU-067 note of this change supersede its read-back parts |
| K6 | `not read back` | exit 0 | `.dev/issue-126/reviews/design-round-1.md` | 2 | historical: record of an earlier objective; DL-052, D-033 and the FU-067 note of this change supersede its read-back parts |
| K6 | `not read back` | exit 0 | `.dev/issue-126/reviews/design-round-2.md` | 1 | historical: record of an earlier objective; DL-052, D-033 and the FU-067 note of this change supersede its read-back parts |
| K6 | `not read back` | exit 0 | `.dev/issue-126/reviews/design-round-3.md` | 1 | historical: record of an earlier objective; DL-052, D-033 and the FU-067 note of this change supersede its read-back parts |
| K6 | `not read back` | exit 0 | `.dev/issue-126/reviews/impl-round-1.md` | 2 | historical: record of an earlier objective; DL-052, D-033 and the FU-067 note of this change supersede its read-back parts |
| K6 | `not read back` | exit 0 | `.dev/issue-32-sr21b-001/reviews/round-1.md` | 1 | historical: record of an earlier objective; DL-052, D-033 and the FU-067 note of this change supersede its read-back parts |
| K6 | `not read back` | exit 0 | `.dev/issue-73-model-routing/reviews/round-4.md` | 1 | historical: record of an earlier objective; DL-052, D-033 and the FU-067 note of this change supersede its read-back parts |
| K6 | `not read back` | exit 0 | `.dev/issue-75-issue73-followup/plan.md` | 1 | historical: record of an earlier objective; DL-052, D-033 and the FU-067 note of this change supersede its read-back parts |
| K6 | `not read back` | exit 0 | `docs/design-proposal.md` | 2 | noted: one hit has another meaning (a trigger reading of the session); the D-031 residual-risk line gets the Issue #128 note |
| K6 | `not read back` | exit 0 | `docs/requirements/REQ-009-subagent-model-effort.md` | 1 | historical: the Issue #104 item; the Issue #128 item overrides it |
| K6 | `not read back` | exit 0 | `skills/dev-core/deltas.md` | 1 | historical: DL-049 row, with the Issue #128 note |
| K6 | `not read back` | exit 0 | `tests/test_each_dispatch_readback.py` | 1 | changed: the list of narrowing phrases that no rule file keeps |
| K7 | `three dispatches` | exit 0 | `.dev/followups.md` | 1 | noted: the Reason deferred cell of FU-067; the Issue #128 note says that the cell is older text |
| K7 | `three dispatches` | exit 0 | `.dev/issue-104/plan.md` | 2 | historical: record of an earlier objective; DL-052, D-033 and the FU-067 note of this change supersede its read-back parts |
| K7 | `three dispatches` | exit 0 | `.dev/issue-114/reviews/impl-u1-round-1.md` | 1 | historical: record of an earlier objective; DL-052, D-033 and the FU-067 note of this change supersede its read-back parts |
| K7 | `three dispatches` | exit 0 | `.dev/issue-114/reviews/impl-u2-round-1.md` | 1 | historical: record of an earlier objective; DL-052, D-033 and the FU-067 note of this change supersede its read-back parts |
| K7 | `three dispatches` | exit 0 | `.dev/issue-120/plan.md` | 1 | historical: record of an earlier objective; DL-052, D-033 and the FU-067 note of this change supersede its read-back parts |
| K7 | `three dispatches` | exit 0 | `docs/design-proposal.md` | 2 | historical: the Issue #104 notes of D-027 and D-028 (EN); an Issue #128 note follows each |
| K7 | `three dispatches` | exit 0 | `docs/requirements/log.md` | 1 | historical: the append-only Issue #104 row; the Issue #128 row supersedes it |
| K7 | `three dispatches` | exit 0 | `tests/test_each_dispatch_readback.py` | 2 | changed: the list of narrowing phrases |
| K8 | `R-DEL-2 reads back` | exit 0 | `skills/dev-core/references/model-effort-readback.md` | 1 | changed: O17: every subagent dispatch |
| K8 | `R-DEL-2 reads back` | exit 0 | `tests/test_each_dispatch_readback.py` | 2 | changed: O17 data |
| K9 | `reads back only` | exit 0 | `.dev/followups.md` | 1 | noted: the Reason deferred cell of FU-067; the Issue #128 note says that the cell is older text |
| K10 | `merge gate` | exit 0 | `.dev/followups.md` | 3 | noted: another meaning (the gate before a merge or the platform gate); still true |
| K10 | `merge gate` | exit 0 | `.dev/issue-1-phase1/gate-commit.md` | 1 | noted: another meaning (the gate before a merge or the platform gate of an earlier objective); still true |
| K10 | `merge gate` | exit 0 | `.dev/issue-106/cards-3.md` | 1 | noted: another meaning (the gate before a merge or the platform gate of an earlier objective); still true |
| K10 | `merge gate` | exit 0 | `.dev/issue-120/plan.md` | 2 | noted: another meaning (the gate before a merge or the platform gate of an earlier objective); still true |
| K10 | `merge gate` | exit 0 | `.dev/issue-126/cards-1.md` | 6 | noted: another meaning (the gate before a merge or the platform gate of an earlier objective); still true |
| K10 | `merge gate` | exit 0 | `.dev/issue-126/plan.md` | 2 | noted: another meaning (the gate before a merge or the platform gate of an earlier objective); still true |
| K10 | `merge gate` | exit 0 | `.dev/issue-126/reviews/design-round-1.md` | 1 | noted: another meaning (the gate before a merge or the platform gate of an earlier objective); still true |
| K10 | `merge gate` | exit 0 | `.dev/issue-126/reviews/design-round-2.md` | 1 | noted: another meaning (the gate before a merge or the platform gate of an earlier objective); still true |
| K10 | `merge gate` | exit 0 | `.dev/issue-126/reviews/design-round-3.md` | 1 | noted: another meaning (the gate before a merge or the platform gate of an earlier objective); still true |
| K10 | `merge gate` | exit 0 | `.dev/issue-96-model-config/plan.md` | 3 | noted: another meaning (the gate before a merge or the platform gate of an earlier objective); still true |
| K10 | `merge gate` | exit 0 | `.dev/issue-96-pr2/plan.md` | 3 | noted: another meaning (the gate before a merge or the platform gate of an earlier objective); still true |
| K10 | `merge gate` | exit 0 | `.dev/issue-96-pr3/plan.md` | 2 | noted: another meaning (the gate before a merge or the platform gate of an earlier objective); still true |
| K10 | `merge gate` | exit 0 | `README.md` | 2 | noted: another meaning (the platform merge gate of REQ-021 or the gate before a merge); still true |
| K10 | `merge gate` | exit 0 | `docs/design-proposal.md` | 2 | noted: another meaning (the platform merge gate of REQ-021 or the gate before a merge); still true |
| K10 | `merge gate` | exit 0 | `docs/requirements/REQ-021-platform-profile.md` | 1 | noted: another meaning (the platform merge gate of REQ-021 or the gate before a merge); still true |
| K10 | `merge gate` | exit 0 | `skills/dev-gate/SKILL.md` | 2 | changed: the label `merge gate` of the Read-back line is removed (O11); the two hits left are the Content Review and Platform lines (another meaning) |
| K10 | `merge gate` | exit 0 | `skills/dev-gate/references/platform-profile.md` | 1 | noted: another meaning (the platform merge gate of REQ-021 or the gate before a merge); still true |
| K10 | `merge gate` | exit 0 | `skills/dev-gate/scripts/platform_profile.py` | 1 | noted: another meaning (the platform merge gate of REQ-021 or the gate before a merge); still true |
| K10 | `merge gate` | exit 0 | `skills/dev-plan/references/requirements-wiki.md` | 2 | noted: another meaning (the platform merge gate of REQ-021 or the gate before a merge); still true |
| K10 | `merge gate` | exit 0 | `vendor/engineering-workflow-core/docs/releases/v0.3.0.md` | 1 | noted: another meaning (the platform merge gate of REQ-021 or the gate before a merge); still true |
| K11 | `--floor review-scan` | exit 0 | `.dev/issue-101/plan.md` | 1 | historical: record of an earlier objective; DL-052, D-033 and the FU-067 note of this change supersede its read-back parts |
| K11 | `--floor review-scan` | exit 0 | `.dev/issue-101/reviews/design-round-1.md` | 1 | historical: record of an earlier objective; DL-052, D-033 and the FU-067 note of this change supersede its read-back parts |
| K11 | `--floor review-scan` | exit 0 | `.dev/issue-101/reviews/design-round-2.md` | 1 | historical: record of an earlier objective; DL-052, D-033 and the FU-067 note of this change supersede its read-back parts |
| K11 | `--floor review-scan` | exit 0 | `.dev/issue-101/reviews/design-round-3.md` | 1 | historical: record of an earlier objective; DL-052, D-033 and the FU-067 note of this change supersede its read-back parts |
| K11 | `--floor review-scan` | exit 0 | `.dev/issue-104/plan.md` | 1 | historical: record of an earlier objective; DL-052, D-033 and the FU-067 note of this change supersede its read-back parts |
| K11 | `--floor review-scan` | exit 0 | `.dev/issue-104/reviews/design-round-1.md` | 1 | historical: record of an earlier objective; DL-052, D-033 and the FU-067 note of this change supersede its read-back parts |
| K11 | `--floor review-scan` | exit 0 | `.dev/issue-96-pr3/plan.md` | 1 | historical: record of an earlier objective; DL-052, D-033 and the FU-067 note of this change supersede its read-back parts |
| K11 | `--floor review-scan` | exit 0 | `docs/requirements/REQ-009-subagent-model-effort.md` | 1 | historical: the Issue #104 item; the Issue #128 item overrides it |
| K12 | `decision Q2` | exit 0 | `.dev/followups.md` | 2 | noted: another meaning (decision Q2 of Issue #12 and of Issue #14); still true |
| K12 | `decision Q2` | exit 0 | `.dev/issue-12-minimal-ci/reviews/round-1.md` | 1 | noted: another meaning (decision Q2 of Issue #12); still true |
| K13 | `narrowed by Issue #104` | exit 0 | (hits only under `.dev/issue-128/`) | | |
| K14 | `For a dispatch of work under the floor` | exit 0 | `.dev/issue-104/plan.md` | 1 | historical: record of an earlier objective; DL-052, D-033 and the FU-067 note of this change supersede its read-back parts |
| K14 | `For a dispatch of work under the floor` | exit 0 | `docs/design-proposal.md` | 1 | historical: D-027 item 4 (Issue #93); the D-027 note of Issue #128 says that every dispatch is read back again |
| K14 | `For a dispatch of work under the floor` | exit 0 | `docs/requirements/REQ-009-subagent-model-effort.md` | 1 | historical: the Issue #93 section; the Issue #128 item overrides it |
| K14 | `For a dispatch of work under the floor` | exit 0 | `skills/dev-core/deltas.md` | 1 | historical: DL-042 row (Issue #93); DL-052 restores and widens it |
| K14 | `For a dispatch of work under the floor` | exit 0 | `skills/dev-core/references/readback-gate.md` | 1 | changed: M09 restored word for word (`work` for a dispatch of work under the floor) |
| K14 | `For a dispatch of work under the floor` | exit 0 | `tests/test_each_dispatch_readback.py` | 1 | changed: M05 to M09 data |
| K15 | `Every reviewer agent has Bash` | exit 0 | `docs/design-proposal.md` | 1 | noted: D-028 item 5, still true; M26 now names every agent and a substitute |
| K16 | `narrows to the three` | exit 0 | `docs/design-proposal.md` | 2 | historical: the Issue #104 notes of D-027 and D-028 (EN); an Issue #128 note follows each |
| K16 | `narrows to the three` | exit 0 | `docs/requirements/log.md` | 1 | historical: the append-only Issue #104 row; the Issue #128 row supersedes it |
| K17 | `三項` | exit 0 | `.dev/handoff/pr-2-checkpoint.md` | 1 | noted: another meaning (a count of three items in an earlier record); still true |
| K17 | `三項` | exit 0 | `.dev/issue-101/cards-10.md` | 1 | noted: another meaning (a count of three items in an earlier record); still true |
| K17 | `三項` | exit 0 | `.dev/issue-101/cards-14.md` | 2 | noted: another meaning (a count of three items in an earlier record); still true |
| K17 | `三項` | exit 0 | `.dev/issue-101/cards-8.md` | 1 | noted: another meaning (a count of three items in an earlier record); still true |
| K17 | `三項` | exit 0 | `.dev/issue-104/cards-1.md` | 2 | historical: record of an earlier objective; DL-052, D-033 and the FU-067 note of this change supersede its read-back parts |
| K17 | `三項` | exit 0 | `.dev/issue-106/cards-1.md` | 2 | noted: another meaning (a count of three items in an earlier record); still true |
| K17 | `三項` | exit 0 | `.dev/issue-114/cards-1.md` | 1 | historical: record of an earlier objective; DL-052, D-033 and the FU-067 note of this change supersede its read-back parts |
| K17 | `三項` | exit 0 | `.dev/issue-120/cards-2.md` | 1 | noted: another meaning (a count of three items in an earlier record); still true |
| K17 | `三項` | exit 0 | `README.md` | 1 | noted: another meaning (three separate verdicts of `dev-gate`); still true |
| K17 | `三項` | exit 0 | `docs/design-proposal.md` | 4 | historical: three hits are the Issue #104 notes (zh), each followed by an Issue #128 note; one hit has another meaning (three new duties of R-VER-5) |
| K18 | `不讀回` | exit 0 | `.dev/issue-126/cards-1.md` | 2 | historical: record of an earlier objective; DL-052, D-033 and the FU-067 note of this change supersede its read-back parts |
| K18 | `不讀回` | exit 0 | `docs/design-proposal.md` | 1 | historical: the Issue #104 note at the D-027/D-028 summary (zh); an Issue #128 note follows it |
| K19 | `dev-retro` | exit 0 | `.dev/followups.md` | 10 | noted: the FU-067 row says that slice C3 is superseded by DL-049; its Issue #128 note says that this reason no longer holds; the other rows are about the `dev-retro` skill |
| K19 | `dev-retro` | exit 0 | `.dev/issue-101/cards-12.md` | 1 | noted: a record of an earlier objective about the `dev-retro` skill; still true as history |
| K19 | `dev-retro` | exit 0 | `.dev/issue-101/plan.md` | 5 | noted: a record of an earlier objective about the `dev-retro` skill; still true as history |
| K19 | `dev-retro` | exit 0 | `.dev/issue-101/reviews/impl-u2-round-3.md` | 1 | noted: a record of an earlier objective about the `dev-retro` skill; still true as history |
| K19 | `dev-retro` | exit 0 | `.dev/issue-104/plan.md` | 1 | noted: a record of an earlier objective about the `dev-retro` skill; still true as history |
| K19 | `dev-retro` | exit 0 | `.dev/issue-106/cards-3.md` | 1 | noted: a record of an earlier objective about the `dev-retro` skill; still true as history |
| K19 | `dev-retro` | exit 0 | `.dev/issue-106/cards-4.md` | 1 | noted: a record of an earlier objective about the `dev-retro` skill; still true as history |
| K19 | `dev-retro` | exit 0 | `.dev/issue-106/plan.md` | 9 | noted: a record of an earlier objective about the `dev-retro` skill; still true as history |
| K19 | `dev-retro` | exit 0 | `.dev/issue-106/reviews/design-round-1.md` | 2 | noted: a record of an earlier objective about the `dev-retro` skill; still true as history |
| K19 | `dev-retro` | exit 0 | `.dev/issue-106/reviews/design-round-3.md` | 3 | noted: a record of an earlier objective about the `dev-retro` skill; still true as history |
| K19 | `dev-retro` | exit 0 | `.dev/issue-114/cards-1.md` | 7 | noted: a record of an earlier objective about the `dev-retro` skill; still true as history |
| K19 | `dev-retro` | exit 0 | `.dev/issue-114/cards-2.md` | 2 | noted: a record of an earlier objective about the `dev-retro` skill; still true as history |
| K19 | `dev-retro` | exit 0 | `.dev/issue-114/plan.md` | 11 | noted: a record of an earlier objective about the `dev-retro` skill; still true as history |
| K19 | `dev-retro` | exit 0 | `.dev/issue-119/cards-1.md` | 8 | noted: a record of an earlier objective about the `dev-retro` skill; still true as history |
| K19 | `dev-retro` | exit 0 | `.dev/issue-119/events.jsonl` | 1 | noted: a record of an earlier objective about the `dev-retro` skill; still true as history |
| K19 | `dev-retro` | exit 0 | `.dev/issue-119/graph.json` | 1 | noted: a record of an earlier objective about the `dev-retro` skill; still true as history |
| K19 | `dev-retro` | exit 0 | `.dev/issue-119/plan.md` | 6 | noted: a record of an earlier objective about the `dev-retro` skill; still true as history |
| K19 | `dev-retro` | exit 0 | `.dev/issue-120/cards-1.md` | 26 | noted: a record of an earlier objective about the `dev-retro` skill; still true as history |
| K19 | `dev-retro` | exit 0 | `.dev/issue-120/cards-2.md` | 30 | noted: a record of an earlier objective about the `dev-retro` skill; still true as history |
| K19 | `dev-retro` | exit 0 | `.dev/issue-120/cards-3.md` | 13 | noted: a record of an earlier objective about the `dev-retro` skill; still true as history |
| K19 | `dev-retro` | exit 0 | `.dev/issue-120/plan.md` | 70 | noted: a record of an earlier objective about the `dev-retro` skill; still true as history |
| K19 | `dev-retro` | exit 0 | `.dev/issue-120/reviews/design-round-1.md` | 1 | noted: a record of an earlier objective about the `dev-retro` skill; still true as history |
| K19 | `dev-retro` | exit 0 | `.dev/issue-120/reviews/design-round-2.md` | 1 | noted: a record of an earlier objective about the `dev-retro` skill; still true as history |
| K19 | `dev-retro` | exit 0 | `.dev/issue-120/reviews/impl-round-1.md` | 2 | noted: a record of an earlier objective about the `dev-retro` skill; still true as history |
| K19 | `dev-retro` | exit 0 | `.dev/issue-120/reviews/impl-round-2.md` | 3 | noted: a record of an earlier objective about the `dev-retro` skill; still true as history |
| K19 | `dev-retro` | exit 0 | `.dev/issue-120/reviews/impl-round-3.md` | 1 | noted: a record of an earlier objective about the `dev-retro` skill; still true as history |
| K19 | `dev-retro` | exit 0 | `.dev/issue-122/plan.md` | 1 | noted: a record of an earlier objective about the `dev-retro` skill; still true as history |
| K19 | `dev-retro` | exit 0 | `.dev/issue-126/cards-1.md` | 5 | noted: a record of an earlier objective about the `dev-retro` skill; still true as history |
| K19 | `dev-retro` | exit 0 | `.dev/issue-126/plan.md` | 11 | noted: a record of an earlier objective about the `dev-retro` skill; still true as history |
| K19 | `dev-retro` | exit 0 | `.dev/issue-126/release-notes-v0.2.0.md` | 8 | noted: a record of an earlier objective about the `dev-retro` skill; still true as history |
| K19 | `dev-retro` | exit 0 | `.dev/issue-126/reviews/design-round-1.md` | 1 | noted: a record of an earlier objective about the `dev-retro` skill; still true as history |
| K19 | `dev-retro` | exit 0 | `.dev/issue-57-d019-pr1/graph.json` | 1 | noted: a record of an earlier objective about the `dev-retro` skill; still true as history |
| K19 | `dev-retro` | exit 0 | `.dev/issue-57-d019-pr2/graph.json` | 3 | noted: a record of an earlier objective about the `dev-retro` skill; still true as history |
| K19 | `dev-retro` | exit 0 | `.dev/issue-57-d019-pr3/graph.json` | 4 | noted: a record of an earlier objective about the `dev-retro` skill; still true as history |
| K19 | `dev-retro` | exit 0 | `.dev/issue-57-d019-pr4/graph.json` | 4 | noted: a record of an earlier objective about the `dev-retro` skill; still true as history |
| K19 | `dev-retro` | exit 0 | `.dev/issue-62-fu022-dev-plan/plan.md` | 1 | noted: a record of an earlier objective about the `dev-retro` skill; still true as history |
| K19 | `dev-retro` | exit 0 | `.dev/issue-64-fu025-skill-paths/graph.json` | 2 | noted: a record of an earlier objective about the `dev-retro` skill; still true as history |
| K19 | `dev-retro` | exit 0 | `.dev/issue-64-fu025-skill-paths/plan.md` | 5 | noted: a record of an earlier objective about the `dev-retro` skill; still true as history |
| K19 | `dev-retro` | exit 0 | `.dev/issue-66-user-level-install/graph.json` | 1 | noted: a record of an earlier objective about the `dev-retro` skill; still true as history |
| K19 | `dev-retro` | exit 0 | `.dev/issue-73-model-routing/plan.md` | 1 | noted: a record of an earlier objective about the `dev-retro` skill; still true as history |
| K19 | `dev-retro` | exit 0 | `.dev/issue-93-readback-gate-dispatch/plan.md` | 1 | historical: the slice C3 scope line of Issue #93; DL-049 and then DL-052 of this change supersede it |
| K19 | `dev-retro` | exit 0 | `.dev/issue-95-readback-gate-reviews/plan.md` | 1 | historical: the slice C3 scope line of Issue #95; DL-049 and then DL-052 of this change supersede it |
| K19 | `dev-retro` | exit 0 | `.dev/issue-96-model-config/plan.md` | 1 | noted: a record of an earlier objective about the `dev-retro` skill; still true as history |
| K19 | `dev-retro` | exit 0 | `.dev/issue-96-pr2/plan.md` | 3 | noted: a record of an earlier objective about the `dev-retro` skill; still true as history |
| K19 | `dev-retro` | exit 0 | `.dev/issue-96-pr3/plan.md` | 2 | noted: a record of an earlier objective about the `dev-retro` skill; still true as history |
| K19 | `dev-retro` | exit 0 | `CHANGELOG.md` | 22 | changed: the [Unreleased] entry names the review of `dev-retro`; the other hits are entries about the `dev-retro` skill (another meaning) |
| K19 | `dev-retro` | exit 0 | `README.md` | 2 | noted: another meaning (the `dev-retro` skill); still true |
| K19 | `dev-retro` | exit 0 | `docs/core-feedback.md` | 2 | noted: another meaning (the `dev-retro` skill); still true |
| K19 | `dev-retro` | exit 0 | `docs/design-proposal.md` | 46 | changed: D-033 and the Issue #128 notes on the D-029 PR-3 supplement item 1 (zh and en); residual risk 22 of the PR-2 supplement gives the `--floor` value of the deep mode, which stays true; the other hits are about the `dev-retro` skill |
| K19 | `dev-retro` | exit 0 | `docs/requirements/REQ-009-subagent-model-effort.md` | 4 | changed: the Issue #128 item names the review of `dev-retro`; the Issue #93 scope line (slice C3) is historical and the Issue #128 item overrides it; the Issue #96 lines give the role, still true |
| K19 | `dev-retro` | exit 0 | `docs/requirements/REQ-026-lessons-skill.md` | 41 | noted: another meaning (the `dev-retro` skill and its CB-4 read-back); still true |
| K19 | `dev-retro` | exit 0 | `docs/requirements/REQ-027-plan-trace-and-slicing-cost.md` | 3 | noted: another meaning (the `dev-retro` skill); still true |
| K19 | `dev-retro` | exit 0 | `docs/requirements/REQ-028-user-level-read-grant.md` | 1 | noted: another meaning (the `dev-retro` skill); still true |
| K19 | `dev-retro` | exit 0 | `docs/requirements/REQ-030-plugin-version-policy.md` | 1 | noted: another meaning (the `dev-retro` skill); still true |
| K19 | `dev-retro` | exit 0 | `docs/requirements/REQ-031-release-policy.md` | 1 | noted: another meaning (the `dev-retro` skill); still true |
| K19 | `dev-retro` | exit 0 | `docs/requirements/index.md` | 1 | noted: another meaning (the `dev-retro` skill); still true |
| K19 | `dev-retro` | exit 0 | `docs/requirements/log.md` | 14 | historical: append-only rows of earlier changes; the Issue #128 rows supersede what they say about the read-back |
| K19 | `dev-retro` | exit 0 | `skills/dev-core/SKILL.md` | 4 | noted: another meaning (the CB-4 read-back commands of `dev-retro`); still true |
| K19 | `dev-retro` | exit 0 | `skills/dev-core/deltas.md` | 5 | changed: DL-046 gets the Issue #128 note and DL-052 names the review of `dev-retro`; DL-045 and the other hits stay true |
| K19 | `dev-retro` | exit 0 | `skills/dev-core/references/readback-gate.md` | 2 | changed: new sentence 1 and M13 name the review of `dev-retro` |
| K19 | `dev-retro` | exit 0 | `skills/dev-core/references/reviewer-acceptance.md` | 3 | noted: another meaning (the CB-4 read-back of `dev-retro`); not edited (non-edit list) |
| K19 | `dev-retro` | exit 0 | `skills/dev-plan/SKILL.md` | 2 | noted: another meaning (the `dev-retro` skill); still true |
| K19 | `dev-retro` | exit 0 | `skills/dev-retro/SKILL.md` | 17 | noted: the skill itself; not edited (non-edit list, card I128-R2-C1 (a)) |
| K19 | `dev-retro` | exit 0 | `skills/dev-review/references/review-report.md` | 2 | noted: another meaning (the Lesson candidates section for `dev-retro`); still true |
| K19 | `dev-retro` | exit 0 | `tests/test_core_checks.py` | 2 | noted: another meaning (checks of the `dev-retro` skill); still true |
| K19 | `dev-retro` | exit 0 | `tests/test_each_dispatch_readback.py` | 3 | changed: data of new sentence 1 and M13 |
| K19 | `dev-retro` | exit 0 | `tests/test_reviewer_acceptance.py` | 1 | noted: another meaning (the CB-4 read-back block of `dev-retro`); not edited (non-edit list) |
| K19 | `dev-retro` | exit 0 | `tests/test_rule_slimming.py` | 1 | changed: the renamed test of the new scope sentence (Q2 superseded) |
