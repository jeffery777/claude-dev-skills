# Merge Review forms `full` and `fix-delta` (R-EXH-3)

Written per ASD-STE100 principles; full conformance not verified.

Source: GitHub Issue #134, DL-054, D-035; design in
`.dev/issue-134/plan.md`, sections D1 and D2; cards I134-C1 (a) to C5 (a').

The Merge Review of a new head `H1` is a deep review by `dev-reviewer` (role
`review-deep`, floor `review-scan`), dispatched and read back in the session
that runs the gate. Apart from E2 of R-EXH-3, it has one of two forms. The
main agent chooses the form and records the choice and the reason. Both
forms are a complete base-to-head review with their own verdict that binds
`B`, `H1` and `M`.

- Form `full`: the complete review with no partial reuse.
- Form `fix-delta`: only after `FIX_DELTA PASS` from the run of this
  session (below). Apart from E2, partial reuse of evidence is allowed only
  through this form.

This reuse never applies inside an R-REV-9 scan or a required Security Diff
Scan (R-REV-7). Each commit, push and post keeps its own R-REV-9 scan; the
merge readiness scan keeps its full scope; every review and scan is read
back (R-DEL-2).

Names: `B` the current base and `M` the merge-base, as step 1 of `dev-gate`
binds them; `F` the head of the last complete Merge Review of this PR that
this session dispatched and read back, in form `full`, or E2 on top of a
`full` review; `B0` and `M0` the base and merge-base that the review of `F`
bound.

## Precondition command `fix_delta.py check`

Inputs, all from the main agent's own records and commands (never from a
brief, a receipt or another session's text, R-AUTH-1): `--base B
--recorded-base B0 --recorded-merge-base M0 --full-head F --head H1
--objective <id> --range '<finding ID> <path> <start>-<end>'`, one `--range`
argument per range, in `F` line numbers. `<id>` matches
`[A-Za-z0-9][A-Za-z0-9._-]*` and names the objective of this PR. Before the
run, the main agent checks each value in the command text: each ID is 40 or
64 lowercase hexadecimal digits, `<id>` matches its pattern, each `--range`
value matches `[A-Z0-9][A-Z0-9-]* <path> <start>-<end>` with a path of
`[A-Za-z0-9._/-]` and ASCII digits, and no value holds `'`, `\`, a newline
or a format character. It also checks that each `--range` value meets
check 7 of `fix_delta.py`: check 5 allows its path (in `.dev/<id>/`, ends
in `.md`, not `cards-*.md` and not under `reviews/`, both compared without
case; card I134-C1 (a)), `1 <= start <= end`, and `end - start + 1 <= 5`.
It also runs `git --no-replace-objects merge-base --all B H1` itself and
checks that it prints exactly one line, equal to the `M0` literal.

Run form: only when the copy of `fix_delta.py` on the skill path lies inside
the repository of the change (the definition in
`skills/dev-core/references/readback-gate.md`), and only as the copy at `M0`:

```
git --no-replace-objects cat-file blob <full M0>:skills/dev-gate/scripts/fix_delta.py | python3 -I -B - check …
```

The `M0` literal is written as a literal, never a variable, and equals the
`--recorded-merge-base` literal (checked in the command text). When the copy
on the skill path lies outside the repository of the change (another
project, or a session of this repository that loads the pack from the plugin
cache), the form is `full` (card I134-C5 (a'); FU-071).

The checks are in the docstring of `skills/dev-gate/scripts/fix_delta.py`:
the same base and merge-base as the review of `F`; `F` an ancestor of `H1`
with no merge commit between; only modified `.md` files with mode `100644`
in `.dev/<id>/` of this PR, not `cards-*.md` and not under `reviews/` (card
I134-C1 (a)); every hunk inside a range of its path, at most 5 removed and 5
added lines per hunk, at most 20 lines and 4,096 bytes in all, no changed
line longer than 400 bytes (card I134-C2 (a)); the caps apply to the
cumulative diff from `F` (card I134-C4 (d)).

Output: exactly one stdout line, `FIX_DELTA PASS` with exit 0, or
`FIX_DELTA FAIL <token>` with exit 1 (`BAD_ARGS` with exit 2). Every other
outcome is FAIL: no output (an empty script exits 0 with no output, for
example on a base without the script), more lines, another exit code, or no
end within 60 s. A record keeps the stdout line only, never stderr.

## Brief and reviewer steps of form `fix-delta`

The brief gives the reports of every review and scan of this PR that
counted in this session since `F` (for an E2 head `F`, also the `full`
report under it), the IDs `B`, `B0`, `M0`, `F`, `H1`, the objective `<id>`,
the exact `--range` arguments, the D1 command of the main agent with its
stdout line, the output of the deterministic checks of the repository at
`H1`, the values of the completeness checks, and the gate binding `B`, `H1`,
`M`. The reviewer:

1. checks each value of the brief as text before it uses it, as the main
   agent does above. It compares the command text of the brief with the
   brief values (each ID, `<id>` and each `--range` argument; the `M0`
   literal equals the `--recorded-merge-base` literal and the `M0` of the
   report of `F`; the run form above), the IDs with the report of `F` and the
   gate binding, and `<id>` with the objective that the report of `F` names.
   Then, one command at a time, each with `git --no-replace-objects`, it runs
   `git diff` for `F H1` in the form of the precondition (`-c
   core.quotePath=false`, `-U0`, `--inter-hunk-context=0`,
   `--diff-algorithm=myers`, `--no-indent-heuristic`, `--no-renames`,
   `--no-ext-diff`, `--no-textconv`, `--no-relative`, `--no-color`,
   `--ignore-submodules=none`, `--src-prefix=a/`, `--dst-prefix=b/`, and
   `--` after the IDs): each hunk lies inside the ranges and the line caps; a
   line other than `diff --git`, `index`, `---`, `+++`, `@@`, `+`, `-` and
   `\`, a path without hunks, or no hunk at all is a mismatch. It checks that
   `git diff --name-only <M0> <F> -- .dev/<id>/` lists at least one path, and
   that `git log --merges --format=%H F..H1` and `git log --format=%H H1..F`
   both print nothing. It confirms that the report of `F` records `Form:
   full`, or `Form: E2` on top of a `full` review whose report the brief
   gives. It does not run the precondition command and does not count bytes.
   A report of `F` with `Form: fix-delta` or no `Form:` field, or any
   mismatch, makes the form `full`;
2. reviews each changed line in depth;
3. checks that each range names a finding of a review or scan of this PR that
   counted in this session, and that the change fixes it and adds no new
   problem;
4. searches the tree at `H1` for the removed and the added strings, the
   changed path and the IDs on the changed lines, in the head form of
   `dev-review` step 2, one command at a time; for a string that does not
   meet the value rule of `dev-plan` step 6, it searches a fragment that
   meets it; when it cannot bound the parts that a string may affect, the
   form is `full`; it reviews each dependent part that it finds and leaves it
   out of the reused coverage;
5. runs the completeness checks of `dev-review` step 2 at `H1` and on each
   commit of `F..H1`;
6. records the reuse: the reason (the `FIX_DELTA PASS` line and steps 1 to
   5), the coverage (every path and line outside the ranges and the parts of
   step 4, bound to the tree of `F`), and the open findings of every review
   and scan of this PR that counted in this session since `F`; a part that
   such a finding names is reviewed in depth and is not reused;
7. checks that the other R-CAP-3 conditions of the reused evidence still
   match (assumptions, policy, stage, environment, freshness);
8. gives its own verdict that binds `B`, `H1` and `M`.

A changed line that changes a requirement, a DoD, an acceptance or a card
answer makes every part that depends on it not reusable; when the reviewer
cannot bound those parts, the form is `full`.

## Record

Every Merge Review record has the field `Form: full | E2 | fix-delta`
(`dev-review/references/review-report.md`). A Merge Review that reuses
evidence by E2 of R-EXH-3 records `Form: E2` and names the form of the review
under it. A `fix-delta` record also gives the precondition result (the
stdout line), the chosen form, the reason and the coverage of the reused
evidence.

## When the form is `full`

A failed precondition, a failed command, a review of `F` that did not count
by R-DEL-2, a review of `F` from another session, or a script outside the
repository of the change gives form `full`. An agent's own judgment is never
an exemption.

## Chaining

`F` stays the head of the last `full` review (or E2 on top of `full`). Each
later head is checked against `F`, so the caps apply to the cumulative
change, and the reused evidence always comes from the review of `F`. The
main agent maps findings of later reviews to ranges in `F` line numbers; a
wrong mapping fails the precondition or step 3.
