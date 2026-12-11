# Host report draft (Issue #135, card I135-C5 (a))

Draft only. The user chooses the channel: (a1) `/feedback` by the user, or (a2) a public issue in `anthropics/claude-code` that the orchestrator posts after the user approves the final text and after an R-REV-9 text scan. This draft holds no session ID, agent ID, path, account or time of day.

## Title

A background subagent's task notification sometimes starts no turn when it arrives right after the turn ended

## Environment

- Claude Code desktop app (Code tab); the parent is a session started from another session.
- Host version: the user fills it in from `/status` before sending (an agent does not read it).

## Steps

1. In a session, dispatch a subagent with the Agent tool and `run_in_background: true`.
2. The subagent ends and sends its hand-back report. The report arrives as a message and starts a turn of the parent session.
3. The parent ends that turn while it waits for the task notification of the run (it treats only the task notification as the end of the run).
4. The task notification arrives a fraction of a second to a few seconds later.

## Expected

The task notification starts a new turn of the parent session, as task notifications usually do.

## Actual

No new turn starts. The session stays idle until another message arrives (from the user or from another session). The next turn then has the task notification in its context.

## Frequency (facts from the maintainer's sessions)

- About three times in one child session and four times in another, during merge flows; the longest stall was about three hours.
- Once in a design session of the same project.
- In the parent (orchestrator) session, task notifications have started turns so far.

## Impact

Work that waits for the notification stalls with no visible error until someone notices.

## Workaround in use

Before the turn ends, the session schedules one one-shot prompt 15 minutes later that tells it to check for the notification, and the first line of its last message names what it waits for, so the session that started it can send one message.
