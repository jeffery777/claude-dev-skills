# Issue #140 design review round 1: triage

Both reviews count (read-back `PASS`, `opus` / `xhigh`, floor
`review-scan`). Order of each judgment (R-REV-4): in the threat model?
in the requirements? then the smallest fix, deletion first.

| Finding | Threat model | Requirement | Disposition | Where (plan revision 2) |
| --- | --- | --- | --- | --- |
| D140-S-01 | yes (agent error: lost count after a summary of the context) | Issue: "a wake loop must stay bounded" | fix: `<n>` source defined; when the agent cannot tell it, no more check-ins and the user is told; the count can only stop the loop | M1, M3 |
| D140-D-05 (1) | same as S-01 | same | merged with S-01 | M3 |
| D140-S-02 | yes | Issue: bounded loop | fix by record: residual risk corrected; the optional orchestrator count is a new duty, so it goes to card I140-C2 | residual risk; card C2 |
| D140-S-03 | yes (a check-in that starts no turn) | REQ-017: the user is told | fix: "or it would arm a tenth" | M1 |
| D140-S-04, D140-D-02 | yes (stated times wrong) | Issue acceptance 2 | fix: stated times as ranges; total 45 to about 54 minutes; orchestrator times count from the turn end that it sees | M2, card C1 |
| D140-D-01 | n/a (user authority) | I135-C2 (a) conditions | fix: M2 and M3 are conditions of card I140-C1 | card C1 |
| D140-D-03, D140-S-07 | yes (host change) | Core `workflow.md:93` (premise and upkeep) | fix: premise (3) in the Premise sentence and in REQ-017, upkeep on the REQ-009 re-test trigger; margin calculation in the plan; T1 of #135 cited | M2, records |
| D140-D-04 | no (card data) | R-AUTH-6 (correct facts on a card) | fix: cost corrected, orchestrator side added | M1 |
| D140-D-05 (2)-(4) | yes (agent misreading) | Issue acceptance 1 | fix: interval repeated on re-arm; "scheduled minute"; M2 rule sentences written out with the reason; no plan label | M1, M2 |
| D140-S-05 | partly (more turns the user did not start) | none for a new bound | fix by record: residual risk; DL-055 and D-036 say the turn bound grows from 3 to 9; optional one-check-in bound for the orchestrator not adopted (no requirement; would add a rule) | residual risk, records |
| D140-S-06, D140-D-06 | yes (agent edits the wrong file) | Issue acceptance 3 | fix: named files of the negative test, `third check-in` added, every unchanged pin kept, REQ-017 item test, no count in the wait line or the orchestrator message | records and tests |
| S-1 (deep) | n/a | n/a | fact for this session: the main agent read the `CronCreate` description in this session (2026-12-12) | facts |
| S-2 (deep) | no | no | no change: cost line only; not verified | none |
| S-3, S-4 (deep) | yes (host sleep; orchestrator mix-up) | none (safe stops) | record as residual risk | residual risk |
| Host-report draft line 41 stale; 「回報草稿也補上對照」 | n/a | Issue scope item 3 keeps the draft as history | no change to the draft; D-036 notes that its workaround text describes Issue #135; the second part of the maintainer's request is asked of the orchestrator session (question Q1 in `cards-1.md`) | D-036; cards Q1 |
