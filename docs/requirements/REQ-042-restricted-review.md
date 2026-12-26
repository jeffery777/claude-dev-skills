---
id: REQ-042
title: "Review a fresh clone with a restricted CLI (Issue #177)"
status: active
sources:
  - type: chat
    locator: "Owner, 2026-12-26, Issue #177 implementation request"
    quote: "將 #177 從可行性評估延伸到正式實作，以全新 clone 無須執行 accept 即可完成正式審查為目標。"
  - type: chat
    locator: "Owner, 2026-12-26, answers to the three design choices below"
    quote: "同意三項建議"
  - type: issue
    locator: "GitHub Issue #177, implementation scope"
    quote: "第一階段只實作及隔離測試，結果不可採計。"
non_goals:
  - A permission increase, an agent accepting for a user or a change to Core
  - A claim that the native Desktop subagent or the whole host is isolated
depends_on: [REQ-036, REQ-040, REQ-041]
refines: []
conflicts_with: []
superseded_by: []
superseded_reason: null
---

## Owner choices

The owner chose all three recommendations. Treat one restricted ticket as a
review dispatch. Limit the existing reader to identity, sidechain, model
and effort checks of that child. Let the trusted program collect rules,
completeness evidence and push Git views for independent assessment.
Switch to setup version 6 once, after the modes are ready. The actual
setup decision still needs the candidate. No change to v5 in this slice.

## First slice

Only isolated synthetic exercises. No production dispatch, publication
scan, receipt or gate credit. The runner and reader must be in a trusted
external copy. Automated tests use fixtures. Get direct confirmation of
the purpose, number of live trials and model and effort read-back before
a live exercise. It uses the signed-in local CLI account, which can differ
from the parent account. Do not sign in or change permissions. The CLI
keeps its own local history. Never copy that history into a report.

- Bind an independently specified integration commit, unique merge base,
  clean head, current staged and work state, brief, approved pack and
  dispatch. Rebuild the rule inventory, compare the main gather digest,
  check all pages and show every rule. Follow citations. Require the
  complete diff and plan checks. Make the bound text trees searchable.
- Check the actual init and each event. Require a fresh named top-level
  child, only Read, Grep and Glob, no MCP or added roots, exact mandatory
  reads, completion, matching model and effort and unchanged inputs.
  Disclose failed lookups. Stop on a request outside the packet or
  if a mandatory part remains unread at completion.
  Exercise the normal and security role separately. Reject lost coverage,
  compaction, permission or identity mismatch and interrupted streams.
- The initial mandatory text limit is 233300 bytes (controlled Opus
  exercise, 2026-12-26). This is a measured case, not a model limit.
  Binary or linked content, active instruction files in ancestors,
  managed hook events and reviewer-run tests are outside this exercise.
  The maintainer repeats isolation controls on a CLI version change,
  records host, version and limits, and stops affected use on failure.
  SIGKILL or SIGHUP may leave a temporary packet and a running child.
  An unrestricted control is a separate maintenance test only.
- Require one real parent with a native ID, reduced-environment login,
  complete mid-size input and model and effort read-back before the next
  slice. Test Desktop and CLI separately. A missing ID always stops.

## Final acceptance

Use a fresh clone without an acceptance record through design, work,
fix, merge and security reviews, applicable Security Diff Scans and
all publication scans. Reject omitted, stale, mismatched and incomplete
verification at the actual gate. Retain unresolved findings. No silent
fallback. A Bash reviewer still needs the user's applicable acceptance.
Report untested hosts and obtain an owner scope decision before closing
with a blocked host. Source for these cases is Issue #177 and REQ-040.
