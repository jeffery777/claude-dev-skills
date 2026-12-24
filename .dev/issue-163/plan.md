# Issue #163 — PR evidence trial

Strict. Base acd485e1. REQ-040. Codex owns the implementation and Claude
coordinates independent deep and security reviews including the diff scan.

Replay PR #173 without a live merge. Use the same historical revisions,
a disposable home, synthetic reviewers and simulated platform responses.
Check omitted verification, successful checks, wrong role, session, target
and dispatch, retry, resume, late findings and failed checks. Test real
host pairing separately. Run the repository checks on the candidate.

The first candidate could lose a finding, revive a failed ticket and drop
a required security review. Retest these cases. Do not publish test receipts
as real review evidence or change the user's acceptance record.

## Single-PR evidence, 2026-12-23

At tree 62c2f760 the controlled replay of PR #173 ran 23 cases against
the actual base 0c41df0e and head ee2969e4. The platform responses, user
record and reviewer events were fixtures. With the other inputs unchanged,
`decide` returned exit 1 and "missing review verification" when verification
was omitted. The complete three-role case passed. A new session with three
clean results could not clear the old blocking finding. Both independent
reviews still found defects. In particular, a target change could hide
findings and allow a ticket to count after the change was reversed.

Host checks on the earlier pairing implementation used two synthetic
dispatches per host. Both pairs matched and both swaps failed on each
host. Each host rejected the other session. These checks used metadata
and did not count as reviews.

- Desktop Code: native Bash supplied the session variable. Dispatch,
  completion and file identity matched. A resumed file grew before
  completion. File growth alone cannot prove completion.
- CLI 2.1.339: the external test passed the native stream session ID to
  the probe. Both native agent IDs matched. Automatic Bash propagation
  is BLOCKED. The host denied the read-only variable test in dontAsk mode.
  A zero CLI exit did not make the denied tool call a pass.

The next tests exercise drift before report validation, an incomplete scan,
severity spelling, platform checks and the output fields. No installation,
live merge, change to tool permissions or new acceptance took place.

## Result line and compatibility, 2026-12-23

Free text produced both false passes and false stops. The gate now reads
one structured result supplied by the reviewer. The main agent compares
it with the report. A discrepancy in prose alone is invisible to the
script. A malformed result remains in the finding history for disposition.
An unsuccessful check gives no credit.

The controlled PR #173 replay passed all 32 workflow cases with script
SHA-256 4cc93029098203883d2e7a8d580cdb839866a46c2dd380667e512557755cb5e9
and test module 01e7de1956b041f689065f6b1c02349da3bc2967682ffabe93acc85f0193848e.
The complete three-role case passed and omitted verification blocked.
Unknown levels, missing or duplicate result lines, incomplete scans and
drift did not count. A new session retained earlier findings.

The owner accepted delivery limited to verified hosts. CLI automatic ID
testing remains BLOCKED for a later test. With no ID, the new PR entry
stopped before dispatch and did not overwrite a pending case. The original
session could finish. The nine pre-existing scripts were unchanged from
acd485e1. Across seven existing modules, 320 tests passed with the outer
session variable absent, including the socket test on a compatible host.
These tests cover script behavior, not all interactive use.

## Scope and design record

The strict tier applies because the gate uses private persistent state to
decide whether a required review counts. Sources are the owner decisions
in REQ-040. The search covered the Core review, authorization and evidence
contracts, R-DEL-2, CB-4, R-REV-1 through R-REV-9, the report template,
the acceptance and read-back scripts, platform checks, FU-055 and the
existing tests for those paths. See graph.json for the work split.

The script binds a dispatch and checks its evidence before use. The state
keeps prior findings visible after restart. A session-only list would lose
them. A hook would require a host configuration change. The gate reports
tickets without reports because only the dispatcher can tell a cancelled
task from a result that was never submitted.

## Index search before commit

Counts exclude this objective folder. The final controlled replay is recorded with the PR. The earlier script and test digests above identify the result-line trial only.

| Key | String | File | Hits | Disposition | Reason |
| --- | --- | --- | --- | --- | --- |
| K1 | `REQ-040` | `.dev/followups.md` | 2 | changed | Trace the requirement and the PR scope. |
| K1 | `REQ-040` | `CHANGELOG.md` | 1 | changed | Trace the requirement and the PR scope. |
| K1 | `REQ-040` | `docs/requirements/REQ-040-review-evidence.md` | 1 | changed | Trace the requirement and the PR scope. |
| K1 | `REQ-040` | `docs/requirements/index.md` | 1 | changed | Trace the requirement and the PR scope. |
| K1 | `REQ-040` | `docs/requirements/log.md` | 2 | changed | Trace the requirement and the PR scope. |
| K2 | `FU-075` | `.dev/followups.md` | 1 | changed | Track the CLI test. |
| K2 | `FU-075` | `docs/requirements/REQ-040-review-evidence.md` | 1 | changed | Track the CLI test. |
| K3 | `merge_gate.py` | `README.md` | 2 | changed | Use the PR gate script. |
| K3 | `merge_gate.py` | `skills/dev-gate/SKILL.md` | 1 | changed | Use the PR gate script. |
| K3 | `merge_gate.py` | `tests/test_merge_gate.py` | 4 | changed | Use the PR gate script. |
| K4 | `GATE-RESULT` | `skills/dev-gate/SKILL.md` | 1 | changed | Use the structured result. |
| K4 | `GATE-RESULT` | `skills/dev-gate/scripts/merge_gate.py` | 4 | changed | Use the structured result. |
| K4 | `GATE-RESULT` | `tests/test_merge_gate.py` | 5 | changed | Use the structured result. |
| K5 | `tickets_without_report` | `skills/dev-gate/scripts/merge_gate.py` | 1 | changed | Count only reports for matching tickets. |
| K5 | `tickets_without_report` | `tests/test_merge_gate.py` | 2 | changed | Count only reports for matching tickets. |
