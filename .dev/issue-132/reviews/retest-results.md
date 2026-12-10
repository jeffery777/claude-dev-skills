# Issue #132 re-test results (2026-12-08)

Rebuilt 2026-12-09 from the session's tool results and the shared note of
the orchestrator group. Only the model and effort fields of the test
transcripts were read; the exit codes and reply words come from the exit
status and stdout of the runs. No IDs or paths.

## Headless, Claude Code 2.1.339 (`claude --version`)

| Run | Requested | Agent file | Parent records (model/effort: count) | Subagent read-back (`subagent --floor none`) | `check` |
| --- | --- | --- | --- | --- | --- |
| level low | opus/low | – | claude-opus-5-5/low: 1 | – | – |
| level medium | opus/medium | – | claude-opus-5-5/medium: 1 | – | – |
| level high | opus/high | – | claude-opus-5-5/high: 1 | – | – |
| level xhigh | opus/xhigh | – | claude-opus-5-5/xhigh: 1 | – | – |
| level max | opus/max | – | claude-opus-5-5/max: 2 | – | – |
| dev-implementer, model only | opus/– | opus/high | claude-sonnet-5-5/medium: 2 | PASS model=opus effort=high expected=opus/high | listed, records=2 |
| dev-implementer, neither | –/– | opus/high | claude-sonnet-5-5/medium: 3 | PASS opus/high | listed, records=1 |
| dev-implementer, opus+high | opus/high | opus/high | claude-sonnet-5-5/medium: 3 | PASS opus/high | listed, records=2 |
| dev-explorer, opus+high | opus/high | haiku/low | claude-sonnet-5-5/medium: 2 | PASS opus/high | listed, records=1 |
| dev-reviewer, opus+xhigh | opus/xhigh | opus/high | claude-sonnet-5-5/medium: 2 | PASS opus/xhigh | listed, records=2 |
| dev-security-reviewer, opus+xhigh | opus/xhigh | opus/xhigh | claude-sonnet-5-5/medium: 3 | PASS opus/xhigh | listed, records=2 |

Every run exited 0; the level runs replied OK and the dispatch runs
replied DONE. The 2.1.332 round (same day, before the update) gave the
same parent values and six `PASS` lines with the same values.

## Desktop app, Claude Code 2.1.335 (`/status`, read by the user)

Parent: 16 assistant records, all `claude-sonnet-5-5`/`medium`; the host's
session tool showed `claude-sonnet-5-5`, effort `medium`.

| Step | Requested | Agent file | Subagent read-back | `check` |
| --- | --- | --- | --- | --- |
| 1 dev-implementer, opus+high | opus/high | opus/high | PASS opus/high | listed, records=1 |
| 2 dev-implementer, model only | opus/– | opus/high | PASS opus/high | listed, records=1 |
| 3 dev-implementer, neither | –/– | opus/high | PASS opus/high | listed, records=1 |
| 4 dev-security-reviewer, opus+xhigh | opus/xhigh | opus/xhigh | PASS opus/xhigh | listed, records=2 |
| 5 dev-explorer, opus+high | opus/high | haiku/low | PASS opus/high | listed, records=1 |
| 6 dev-reviewer, opus+xhigh | opus/xhigh | opus/high | PASS opus/xhigh | listed, records=2 |

The step-to-ID map comes from the test session's report (data); steps 1
to 3 expect the same values, so a swap among them changes no result. The
test session reported that the host ran each dispatch in the background
without a background parameter, and it waited for each notification (not
verified further).

## Limits

`PASS` means not below the expected values; the line shows the lowest
record. Recorded is not effective (`unknown`). The raw output is lost (the
scratchpad was empty on 2026-12-09); no one re-ran the results.
