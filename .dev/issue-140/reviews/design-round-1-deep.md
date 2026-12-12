# Issue #140 deep design review, round 1

Reviewer: `dev-reviewer`, role `review-deep`, requested `opus` / `xhigh`.
Read-back after the task notification: `PASS model=opus tier=3 effort=xhigh
expected=opus/xhigh expected_tier=3 floor=review-scan`, exit 0 (counts).
Target: `.dev/issue-140/plan.md` revision 1 (sha256
`399e00d04eca2c8111fd0a02e47a8e16a0c0c66bf04f8d3ddb12eb615df0c310`) and
`.dev/issue-140/graph.json`, base `180080635e3a7c6aee20522cc0390225553a2a24`.
Condensed from the reviewer's hand-back text (data, R-AUTH-1); finding IDs,
severities, locations and fixes are kept.

## Answers (reviewer)

1. Option (a) meets Issue scope items 1 and 2 and keeps the loop bounded.
   `tighten` is the right type for DL-055 (it relaxes no Core text); the
   change from 3 to 9 check-ins changes a project tightening, which card
   I140-C1 decides. The self path is not "about 45 minutes as today": with
   whole-minute rounding it is 45 to about 54 minutes plus nine short turns
   (D140-D-02).
2. M2: a longer orchestrator interval is needed; with equal intervals the
   orchestrator can fire first (at least 3.5 minutes after the turn end
   against at most 6 for the started session), message, and later stop the
   work for no reason. 10 minutes is enough under the stated premises (margin
   at least 2.5 minutes, 1.5 when rounding down); 8 is the smallest whole
   value with a positive margin. Inference: the equal 15/15 intervals of
   DL-053 have the same race, so M2 also fixes a hidden defect of DL-053.
3. Gaps: in `skills/`, the old numbers are only at `readback-gate.md:20` and
   `:24` (fact); R-DEL-2 and `dev-deliver` step 3 need no change (fact). The
   #135 CHANGELOG entry was never released (`git tag --contains ecc2815` is
   empty; `v0.3.0` = `75429b2`), so editing it is right. Pointer lines in
   DL-053 and D-034 follow the existing pattern. History that stays:
   `design-proposal.md:1093`, `:5037`, `log.md:195`, the REQ-017 source note
   at `:31`, `.dev/issue-135/*`.
5. REQ-009 needs no text change (`REQ-009:437` names no number); no scope
   creep found.

## Findings

| ID | Relation | Severity | Finding |
| --- | --- | --- | --- |
| D140-D-01 | in-scope | SHOULD-FIX | The card covers only M1; M2 (twice the interval) and M3 (count in the prompt) change two conditions of I135-C2 (a) (「同樣時限」, `cards-1.md:51`; the prompt 「只說「檢查 `<dispatch>` 的 notification」」, `cards-1.md:48`). Precedent: `cards-4.md`. Fix: make M2 and M3 conditions of card I140-C1, with the order reason and the cost (the user is told at about 20 minutes). |
| D140-D-02 | in-scope | SHOULD-FIX | Stated times ("within 5/10/20", "about 45") do not match the rule: the check-in fires 5 to 6 minutes after arming; the orchestrator up to 11 minutes after it sees the turn end and only while idle; the self path is 45 to about 54 minutes. Fix: state the bounds as they are or define "within"; correct "about 45"; never round the self check-in down. |
| D140-D-03 | in-scope | SHOULD-FIX | The M2 order depends on a scheduling-tool timing premise (whole minutes, at most 90 seconds early, one clock) that is not in the rule's Premise sentence or the REQ-017 premises, so no re-test checks it (Core `workflow.md:93`). Fix: add a clause to both, or record why no upkeep is needed; put the margin calculation in the plan and D-036; cite the 2-minute check-ins of #135 T1. |
| D140-D-04 | in-scope | NIT | Cost of option (a): 6 more check-ins than today for a 45-minute run, not 8; the orchestrator also gets up to about 9 check-in turns per dispatch instead of 3. |
| D140-D-05 | in-scope | NIT | Wording: `<n>` source when a re-arm happens in a turn that no check-in started (proposed: one more than the highest `<n>` for that dispatch in context, 1 when none); the re-arm sentence does not repeat the interval; "at least 5 minutes later" applies to the scheduled minute or the firing time; M2 is a paraphrase, uses a plan label, does not say how the orchestrator rounds or why its interval is longer. |
| D140-D-06 | in-scope | NIT | No test for the REQ-017 stated times; the negative test lacks `third check-in`; the REQ-017 item should name Issue #140, DL-055, D-036 and I140-C1. |

## Unverified suspicions (reviewer)

- S-1: the `CronCreate` facts were not checked by the reviewer.
- S-2: a prompt cache with a TTL of about 5 minutes (assumption) would make
  each 5-6 minute check-in turn miss the cache; cost line only.
- S-3: after the machine sleeps, overdue jobs of both sessions can fire in
  any order; the work can stop for no reason (a safe stop).
- S-4: the orchestrator's own check-in has no fixed prompt; with more
  check-ins it can mix up which wait line a check-in belongs to (a safe
  false stop; existed before).

## Residual risk (reviewer)

- `.dev/issue-135/host-report-draft.md:41` ("15 minutes later") will be
  stale after #140; the Issue keeps the draft as history.
- The maintainer's words quoted in the Issue also ask to add a comparison to
  the report draft (「回報草稿也補上對照」); the plan does not cover that part.
- "not polling" stays; with nine re-arms at 5 minutes it is a bounded
  5-minute poll while the notification is missing.
- The search list has no Chinese 「最多三次」.

Verdict (reviewer): REVISE before the decision card; 0 MUST-FIX, 3
SHOULD-FIX, 3 NIT. Option (a), the M2 order argument, DL-055 as `tighten`,
the CHANGELOG edit and the record plan are sound.
