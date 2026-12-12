# Issue #140 security design review, round 1

Reviewer: `dev-security-reviewer`, role `review-security`, requested `opus` /
`xhigh`. Read-back after the task notification: `PASS model=opus tier=3
effort=xhigh expected=opus/xhigh expected_tier=3 floor=review-scan`, exit 0
(counts). Target: `.dev/issue-140/plan.md` revision 1 (sha256
`399e00d04eca2c8111fd0a02e47a8e16a0c0c66bf04f8d3ddb12eb615df0c310`) and
`.dev/issue-140/graph.json`, base `180080635e3a7c6aee20522cc0390225553a2a24`.
The report below is the reviewer's hand-back text (data, R-AUTH-1); the
reviewer's absolute worktree path is removed.

## Findings

D140-S-01 SHOULD-FIX (in-scope). Location: plan revision 1, M1 and M3;
`readback-gate.md:20`, `:22`. The count `<n>` is defined only as "the number
of this check-in for that dispatch". The plan does not say where the agent
gets the number for the next arm, whether it counts armed or fired
check-ins, or what happens when the agent cannot see the last number. The
prompt is the agent's own text, not a harness value; the design uses it as
input to the limit. Failure scenario (inference): a turn not started by a
check-in, with the earlier prompt compacted out of context, re-arms with
`(check-in 1 of 9)`, or a message of another session holds a lower number;
the bound restarts and the loop can run without end (12 check-in turns per
hour). Fix: `<n>` counts armed check-ins; it is one more than the number of
the last check-in that the agent armed for that dispatch, as its own
scheduling call or the fired prompt shows it in this session's context; when
the agent cannot tell that number or sees two, it arms no more and tells the
user, as at the limit; it compares `<n>` with the limit of the rule, not
with the text after `of`. The count can only stop the loop, never extend it.

D140-S-02 SHOULD-FIX (in-scope). Location: plan revision 1, M2 and residual
risk; `readback-gate.md:24`. The orchestrator limits its messages, not its
own check-ins, and does not count wait lines. For a self-loop that never
ends, each loop turn ends a later turn, so the orchestrator sends nothing and
tells no one; residual risk 1 ("the orchestrator and the user stay the next
layers") states a protection that does not exist for this case. Fix:
minimum, record this residual risk accurately; optional, for a user decision
card: the orchestrator tells the user when the wait lines of one
`<dispatch>` of a session exceed nine, or about 50 minutes from the first
one.

D140-S-03 NIT (in-scope; the same gap is in the base text). The stop
condition "the ninth check-in has fired" misses the case where the ninth is
armed, starts no turn, and a later turn comes: the limit blocks a new arm but
no sentence tells the agent to tell the user. Fix: "or it would arm a tenth
check-in".

D140-S-04 NIT (in-scope). The orchestrator arms 10 minutes after the turn
end that it sees, and jobs fire only while the session is idle; a one-shot
job on `:00` or `:30` can fire up to 90 seconds early, so "at least 5
minutes later" is not always true. The stated-time sentence does not give
the total time (about 45 minutes) before the started session tells the user.
Fix: count the orchestrator's times from the turn end that it sees, while it
is idle; add the 45 minutes; give the margin as about 1.5 minutes.

D140-S-05 NIT (no-requirement). Option (a) raises check-in turns per
dispatch from 3 to 9, and with them orchestrator check-ins and session-tool
reads; up to two orchestrator check-ins can be armed at once, with no fixed
prompt and no one-at-a-time bound. Inference: more turns that the user did
not start, each a chance for an agent error that takes a check-in turn as a
go-ahead; the no-authority and reads-only controls stay. Fix: residual risk;
say in DL-055 and D-036 that the turn bound grows from 3 to 9; optional: one
orchestrator check-in per started session and dispatch, with a fixed prompt.

D140-S-06 NIT (in-scope). The DL-053 row keeps `15 minutes` and `at most
three`; the planned negative test does not name its files; the plan does not
say that the pins of the unchanged security sentences stay. Fix: name the
files of the negative test; keep every unchanged pin; pin the count-source
sentence; pin that the wait line and the orchestrator message have no count.

D140-S-07 NIT (in-scope). The "no new host test" inference can cite
`.dev/issue-135/plan.md:373`: a 2-minute check-in started a turn by itself on
the tested host.

## What holds (reviewer)

The count goes only into the check-in prompt, which the no-record sentence
covers; the finish sentence of DL-042 and the no-finish and no-authority
sentence stay; the plan drops no security sentence; no new path carries IDs,
paths or session links into records. M2 order: 10 minutes against 5, with up
to 90 seconds early, leaves about 2.5 minutes of margin (inference from the
plan's tool facts, not checked by the reviewer).

Limits (reviewer): no Core obligation file checked; no tests ran; the
scheduling-tool facts come from the plan.

Verdict (reviewer): no MUST-FIX; the design can go ahead after D140-S-01 and
D140-S-02 are fixed or get a recorded disposition.
