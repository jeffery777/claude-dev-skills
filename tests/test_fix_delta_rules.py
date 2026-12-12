"""Issue #134 (DL-054, D-035): the rule text of the Merge Review forms `full` and `fix-delta`.

Rule sentences are compared with whitespace normalized (ISS-RF3-03; `.dev/issue-134/plan.md`, section Tests)."""

import os
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def read(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as fh:
        return " ".join(fh.read().split())


CORE = ("skills", "dev-core", "SKILL.md")
GATE = ("skills", "dev-gate", "SKILL.md")
FORMS = ("skills", "dev-gate", "references", "fix-delta-review.md")
REVIEW = ("skills", "dev-review", "SKILL.md")
REPORT = ("skills", "dev-review", "references", "review-report.md")
DELTAS = ("skills", "dev-core", "deltas.md")
REQ012 = ("docs", "requirements", "REQ-012-review-convergence.md")
DESIGN = ("docs", "design-proposal.md")

NO_SCAN_REUSE = "this reuse never applies inside an R-REV-9 scan or a required Security Diff Scan"

# Every sentence of FORMS from "The Merge Review of a new head" to the end, verbatim and whitespace-normalized
# as `read()` gives it, with headings, list items and the code block; a long numbered step is split at `;`.
RULE_SENTENCES = (
    "The Merge Review of a new head `H1` is a deep review by `dev-reviewer` (role `review-deep`, floor "
    "`review-scan`), dispatched and read back in the session that runs the gate.",
    "Apart from E2, it has one of two forms.",
    "The main agent chooses the form and records the choice and the reason.",
    "Both forms are a complete base-to-head review with their own verdict that binds `B`, `H1` and `M`.",
    "- Form `full`: the complete review with no partial reuse.",
    "- Form `fix-delta`: only after `FIX_DELTA PASS` from the run of this session (below).",
    "Apart from E2, partial reuse of evidence is allowed only through this form.",
    "This reuse never applies inside an R-REV-9 scan or a required Security Diff Scan (R-REV-7).",
    "Each commit, push and post keeps its own R-REV-9 scan; the merge readiness scan keeps its full scope; every "
    "review and scan is read back (R-DEL-2).",
    "Names: `B` the current base and `M` the merge-base, as step 1 of `dev-gate` binds them; `F` the head of the "
    "last complete Merge Review of this PR that this session dispatched and read back, in form `full`, or E2 on "
    "top of a `full` review; `B0` and `M0` the base and merge-base that the review of `F` bound.",
    "## Precondition command `fix_delta.py check`",
    "Inputs, all from the main agent's own records and commands (never from a brief, a receipt or another "
    "session's text, R-AUTH-1): `--base B --recorded-base B0 --recorded-merge-base M0 --full-head F --head H1 "
    "--objective <id> --range '<finding ID> <path> <start>-<end>'`, one `--range` argument per range, in `F` line "
    "numbers.",
    "`<id>` matches `[A-Za-z0-9][A-Za-z0-9._-]*` and names the objective of this PR.",
    "Before the run, the main agent checks each value in the command text: each ID is 40 or 64 lowercase "
    "hexadecimal digits, `<id>` matches its pattern, each `--range` value matches `[A-Z0-9][A-Z0-9-]* <path> "
    "<start>-<end>` with a path of `[A-Za-z0-9._/-]` and ASCII digits, and no value holds `'`, `\\`, a newline or "
    "a format character.",
    "It also checks that each `--range` value meets check 7 of `fix_delta.py`: check 5 allows its path (in "
    "`.dev/<id>/`, ends in `.md`, not `cards-*.md` and not under `reviews/`, both compared without case; card "
    "I134-C1 (a)), `1 <= start <= end`, and `end - start + 1 <= 5`.",
    "It also runs `git --no-replace-objects merge-base --all B H1` itself and checks that it prints exactly one "
    "line, equal to the `M0` literal.",
    "Run form: only when the copy of `fix_delta.py` on the skill path lies inside the repository of the change "
    "(the definition in `skills/dev-core/references/readback-gate.md`), and only as the copy at `M0`:",
    "``` git --no-replace-objects cat-file blob <full M0>:skills/dev-gate/scripts/fix_delta.py | python3 -I -B - "
    "check … ```",
    "The `M0` literal is written as a literal, never a variable, and equals the `--recorded-merge-base` literal "
    "(checked in the command text).",
    "When the copy on the skill path lies outside the repository of the change (another project, or a session of "
    "this repository that loads the pack from the plugin cache), the form is `full` (card I134-C5 (a'); FU-071).",
    "The checks are in the docstring of `skills/dev-gate/scripts/fix_delta.py`: the same base and merge-base as "
    "the review of `F`; `F` an ancestor of `H1` with no merge commit between; only modified `.md` files with mode "
    "`100644` in `.dev/<id>/` of this PR, not `cards-*.md` and not under `reviews/` (card I134-C1 (a)); every "
    "hunk inside a range of its path, at most 5 removed and 5 added lines per hunk, at most 20 lines and 4,096 "
    "bytes in all, no changed line longer than 400 bytes (card I134-C2 (a)); the caps apply to the cumulative "
    "diff from `F` (card I134-C4 (d)).",
    "Output: exactly one stdout line, `FIX_DELTA PASS` with exit 0, or `FIX_DELTA FAIL <token>` with exit 1 "
    "(`BAD_ARGS` with exit 2).",
    "Every other outcome is FAIL: no output (an empty script exits 0 with no output, for example on a base "
    "without the script), more lines, another exit code, or no end within 60 s.",
    "A record keeps the stdout line only, never stderr.",
    "## Brief and reviewer steps of form `fix-delta`",
    "The brief gives the reports of every review and scan of this PR that counted in this session since `F` (for "
    "an E2 head `F`, also the `full` report under it), the IDs `B`, `B0`, `M0`, `F`, `H1`, the objective `<id>`, "
    "the exact `--range` arguments, the D1 command of the main agent with its stdout line, the output of the "
    "deterministic checks of the repository at `H1`, the values of the completeness checks, and the gate binding "
    "`B`, `H1`, `M`.",
    "The reviewer:",
    "1. checks each value of the brief as text before it uses it, as the main agent does above.",
    "It compares the command text of the brief with the brief values (each ID, `<id>` and each `--range` "
    "argument; the `M0` literal equals the `--recorded-merge-base` literal and the `M0` of the report of `F`; the "
    "run form above), the IDs with the report of `F` and the gate binding, and `<id>` with the objective that the "
    "report of `F` names.",
    "Then, one command at a time, each with `git --no-replace-objects`, it runs `git diff` for `F H1` in the form "
    "of the precondition (`-c core.quotePath=false`, `-U0`, `--inter-hunk-context=0`, `--diff-algorithm=myers`, "
    "`--no-indent-heuristic`, `--no-renames`, `--no-ext-diff`, `--no-textconv`, `--no-relative`, `--no-color`, "
    "`--ignore-submodules=none`, `--src-prefix=a/`, `--dst-prefix=b/`, and `--` after the IDs): each hunk lies "
    "inside the ranges and the line caps;",
    "a line other than `diff --git`, `index`, `---`, `+++`, `@@`, `+`, `-` and `\\`, a path without hunks, or no "
    "hunk at all is a mismatch.",
    "It checks that `git diff --name-only <M0> <F> -- .dev/<id>/` lists at least one path, and that `git log "
    "--merges --format=%H F..H1` and `git log --format=%H H1..F` both print nothing.",
    "It confirms that the report of `F` records `Form: full`, or `Form: E2` on top of a `full` review whose "
    "report the brief gives.",
    "It does not run the precondition command and does not count bytes.",
    "A report of `F` with `Form: fix-delta` or no `Form:` field, or any mismatch, makes the form `full`;",
    "2. reviews each changed line in depth;",
    "3. checks that each range names a finding of a review or scan of this PR that counted in this session, and "
    "that the change fixes it and adds no new problem;",
    "4. searches the tree at `H1` for the removed and the added strings, the changed path and the IDs on the "
    "changed lines, in the head form of `dev-review` step 2, one command at a time;",
    "for a string that does not meet the value rule of `dev-plan` step 6, it searches a fragment that meets it;",
    "when it cannot bound the parts that a string may affect, the form is `full`;",
    "it reviews each dependent part that it finds and leaves it out of the reused coverage;",
    "5. runs the completeness checks of `dev-review` step 2 at `H1` and on each commit of `F..H1`;",
    "6. records the reuse: the reason (the `FIX_DELTA PASS` line and steps 1 to 5), the coverage (every path and "
    "line outside the ranges and the parts of step 4, bound to the tree of `F`), and the open findings of every "
    "review and scan of this PR that counted in this session since `F`;",
    "a part that such a finding names is reviewed in depth and is not reused;",
    "7. checks that the other R-CAP-3 conditions of the reused evidence still match (assumptions, policy, stage, "
    "environment, freshness);",
    "8. gives its own verdict that binds `B`, `H1` and `M`.",
    "A changed line that changes a requirement, a DoD, an acceptance or a card answer makes every part that "
    "depends on it not reusable; when the reviewer cannot bound those parts, the form is `full`.",
    "## Record",
    "Every Merge Review record has the field `Form: full | E2 | fix-delta` "
    "(`dev-review/references/review-report.md`).",
    "A Merge Review that reuses evidence by E2 records `Form: E2` and names the form of the review under it.",
    "A `fix-delta` record also gives the precondition result (the stdout line), the chosen form, the reason and "
    "the coverage of the reused evidence.",
    "## When the form is `full`",
    "A failed precondition, a failed command, a review of `F` that did not count by R-DEL-2, a review of `F` from "
    "another session, or a script outside the repository of the change gives form `full`.",
    "An agent's own judgment is never an exemption.",
    "## Chaining",
    "`F` stays the head of the last `full` review (or E2 on top of `full`).",
    "Each later head is checked against `F`, so the caps apply to the cumulative change, and the reused evidence "
    "always comes from the review of `F`.",
    "The main agent maps findings of later reviews to ranges in `F` line numbers; a wrong mapping fails the "
    "precondition or step 3.",
)


class RuleText(unittest.TestCase):
    def test_no_general_partial_reuse_sentence(self):
        """R-1: neither R-EXH-3 nor `dev-gate` keeps "other partial reuse follows R-CAP-3"."""
        self.assertNotIn("Other partial reuse follows the R-CAP-3 sentence above", read(*CORE))
        self.assertNotIn("partial reuse follows R-CAP-3 above", read(*GATE))
        self.assertIn("Other partial reuse is allowed only through form `fix-delta` of `dev-gate`, after "
                      "`FIX_DELTA PASS`", read(*CORE))
        self.assertIn("partial reuse is allowed only through form `fix-delta` (step 3)", read(*GATE))

    def test_core_reuse_only_in_two_cases(self):
        self.assertIn("may reuse its evidence, only in the two cases below, when the review records the reason "
                      "and the coverage (R-CAP-3)", read(*CORE))

    def test_no_reuse_inside_scans(self):
        for path in (CORE, GATE):
            with self.subTest(path[-1]):
                self.assertIn(NO_SCAN_REUSE, read(*path))
        self.assertIn("This reuse never applies inside an R-REV-9 scan or a required Security Diff Scan (R-REV-7).",
                      read(*FORMS))

    def test_gate_step_3_points_to_e2_and_fix_delta(self):
        """S-8: the general reuse sentence of `dev-gate` step 3 points to E2 and `fix-delta`."""
        text = read(*GATE)
        self.assertIn("it reuses evidence of an earlier review only as E2 (step 2) or in form `fix-delta`", text)
        self.assertIn("`references/fix-delta-review.md`", text)
        self.assertNotIn("parts that are provably unaffected by every change since an earlier review may reuse its "
                         "evidence when the review records the reason and the coverage (R-EXH-3)", text)

    def test_failed_precondition_gives_full(self):
        self.assertIn("a failed precondition gives form `full`", read(*GATE))
        self.assertIn("a failed precondition gives form `full`", read(*CORE))
        self.assertIn("A failed precondition, a failed command, a review of `F` that did not count by R-DEL-2, a "
                      "review of `F` from another session, or a script outside the repository of the change gives "
                      "form `full`. An agent's own judgment is never an exemption.", read(*FORMS))

    def test_outside_repository_gives_full(self):
        self.assertIn("When the copy on the skill path lies outside the repository of the change (another project, "
                      "or a session of this repository that loads the pack from the plugin cache), the form is "
                      "`full` (card I134-C5 (a'); FU-071).", read(*FORMS))

    def test_run_form_and_output(self):
        text = read(*FORMS)
        self.assertIn("git --no-replace-objects cat-file blob <full M0>:skills/dev-gate/scripts/fix_delta.py | "
                      "python3 -I -B - check …", text)
        self.assertIn("Every other outcome is FAIL: no output (an empty script exits 0 with no output, for example "
                      "on a base without the script)", text)
        self.assertIn("A record keeps the stdout line only, never stderr.", text)

    def test_record_fields(self):
        """Acceptance 1: precondition result, chosen form, reason and coverage; R4-D-03: `Form:` field."""
        self.assertIn("Every Merge Review record has the field `Form: full | E2 | fix-delta`", read(*FORMS))
        self.assertIn("gives the precondition result (the stdout line), the chosen form, the reason and the "
                      "coverage of the reused evidence", read(*FORMS))
        self.assertIn("- Form (every Merge Review record; `dev-gate` step 3): full | E2 | fix-delta", read(*REPORT))

    def test_e2_is_never_form_full(self):
        """Issue #134: `full` has no partial reuse; an E2 review records `Form: E2` and the form under it, so the
        cumulative caps of card I134-C4 (d) hold. REQ-022 acceptance 2: these references cite no R-EXH-3."""
        forms = read(*FORMS)
        self.assertIn("- Form `full`: the complete review with no partial reuse.", forms)
        self.assertNotIn("no partial reuse other than E2", forms)
        self.assertIn("A Merge Review that reuses evidence by E2 records `Form: E2` and names the form of the review "
                      "under it.", forms)
        self.assertIn("full | E2 | fix-delta; `full`: no partial reuse; `E2`: also the form of the review under it; "
                      "for `fix-delta`, also the precondition result", read(*REPORT))
        self.assertNotIn("R-EXH-3", forms)
        with open(os.path.join(ROOT, *REPORT), encoding="utf-8") as fh:
            form_field = next(line for line in fh if line.startswith("- Form (every Merge Review record;"))
        self.assertNotIn("R-EXH-3", form_field)

    def test_chaining_against_f(self):
        self.assertIn("Each later head is checked against `F`, so the caps apply to the cumulative change, and the "
                      "reused evidence always comes from the review of `F`.", read(*FORMS))

    def test_reviewer_does_not_run_precondition(self):
        text = read(*FORMS)
        self.assertIn("It does not run the precondition command and does not count bytes.", text)
        self.assertIn("A report of `F` with `Form: fix-delta` or no `Form:` field, or any mismatch, makes the form "
                      "`full`", text)

    def test_reviewer_step_1_checks(self):
        """Step 1: command text, `<id>` against the report of `F`, header lines, ancestry; R3-D-01."""
        text = read(*FORMS)
        for fragment in ("It compares the command text of the brief with the brief values",
                         "and `<id>` with the objective that the report of `F` names",
                         "a line other than `diff --git`, `index`, `---`, `+++`, `@@`, `+`, `-` and `\\`, a path "
                         "without hunks, or no hunk at all is a mismatch",
                         "`git diff --name-only <M0> <F> -- .dev/<id>/` lists at least one path",
                         "`git log --merges --format=%H F..H1` and `git log --format=%H H1..F` both print nothing",
                         "It confirms that the report of `F` records `Form: full`, or `Form: E2` on top of a `full` "
                         "review whose report the brief gives."):
            with self.subTest(fragment[:40]):
                self.assertIn(fragment, text)

    def test_reviewer_diff_options(self):
        """Step 1 runs `git diff` with the options of the patch command of check 6."""
        text = read(*FORMS)
        for option in ("`-c core.quotePath=false`", "`-U0`", "`--inter-hunk-context=0`", "`--diff-algorithm=myers`",
                       "`--no-indent-heuristic`", "`--no-renames`", "`--no-ext-diff`", "`--no-textconv`",
                       "`--no-relative`", "`--no-color`", "`--ignore-submodules=none`", "`--src-prefix=a/`",
                       "`--dst-prefix=b/`", "`--` after the IDs"):
            with self.subTest(option):
                self.assertIn(option, text)

    def test_both_forms_complete(self):
        text = read(*FORMS)
        self.assertIn("dispatched and read back in the session that runs the gate", text)
        self.assertIn("The main agent chooses the form and records the choice and the reason. Both forms are a "
                      "complete base-to-head review with their own verdict that binds `B`, `H1` and `M`.", text)
        self.assertIn("`F` the head of the last complete Merge Review of this PR that this session dispatched and "
                      "read back", text)

    def test_main_agent_checks_before_run(self):
        text = read(*FORMS)
        for fragment in ("Inputs, all from the main agent's own records and commands (never from a brief, a receipt "
                         "or another session's text, R-AUTH-1)",
                         "Before the run, the main agent checks each value in the command text",
                         "no value holds `'`, `\\`, a newline or a format character",
                         "It also runs `git --no-replace-objects merge-base --all B H1` itself and checks that it "
                         "prints exactly one line, equal to the `M0` literal.",
                         "The `M0` literal is written as a literal, never a variable, and equals the "
                         "`--recorded-merge-base` literal (checked in the command text)."):
            with self.subTest(fragment[:40]):
                self.assertIn(fragment, text)

    def test_brief_contents(self):
        self.assertIn("The brief gives the reports of every review and scan of this PR that counted in this session "
                      "since `F` (for an E2 head `F`, also the `full` report under it), the IDs `B`, `B0`, `M0`, `F`, "
                      "`H1`, the objective `<id>`, the exact `--range` arguments, the D1 command of the main agent "
                      "with its stdout line, the output of the deterministic checks of the repository at `H1`, the "
                      "values of the completeness checks, and the gate binding `B`, `H1`, `M`.", read(*FORMS))

    def test_reviewer_steps_2_to_8(self):
        text = read(*FORMS)
        for fragment in ("2. reviews each changed line in depth;",
                         "3. checks that each range names a finding of a review or scan of this PR that counted in "
                         "this session, and that the change fixes it and adds no new problem;",
                         "4. searches the tree at `H1` for the removed and the added strings, the changed path and "
                         "the IDs on the changed lines, in the head form of `dev-review` step 2",
                         "it reviews each dependent part that it finds and leaves it out of the reused coverage;",
                         "5. runs the completeness checks of `dev-review` step 2 at `H1` and on each commit of "
                         "`F..H1`;",
                         "6. records the reuse: the reason (the `FIX_DELTA PASS` line and steps 1 to 5), the "
                         "coverage (every path and line outside the ranges and the parts of step 4, bound to the "
                         "tree of `F`)",
                         "a part that such a finding names is reviewed in depth and is not reused;",
                         "7. checks that the other R-CAP-3 conditions of the reused evidence still match "
                         "(assumptions, policy, stage, environment, freshness);",
                         "8. gives its own verdict that binds `B`, `H1` and `M`."):
            with self.subTest(fragment[:40]):
                self.assertIn(fragment, text)

    def test_mapping_of_later_findings(self):
        self.assertIn("The main agent maps findings of later reviews to ranges in `F` line numbers; a wrong mapping "
                      "fails the precondition or step 3.", read(*FORMS))

    def test_fallback_of_step_4_and_dependents(self):
        text = read(*FORMS)
        self.assertIn("when it cannot bound the parts that a string may affect, the form is `full`", text)
        self.assertIn("A changed line that changes a requirement, a DoD, an acceptance or a card answer makes every "
                      "part that depends on it not reusable; when the reviewer cannot bound those parts, the form "
                      "is `full`.", text)

    def test_every_rule_sentence(self):
        """Node U DoD (`.dev/issue-134/graph.json`): each rule sentence has a test; a new sentence fails too."""
        text = read(*FORMS)
        for sentence in RULE_SENTENCES:
            with self.subTest(sentence[:40]):
                self.assertIn(sentence, text)
        self.assertEqual(text[text.index("The Merge Review of a new head"):], " ".join(RULE_SENTENCES))

    def test_review_step_6_points_to_gate(self):
        self.assertIn("For the complete review of a new head, `dev-gate` step 3 gives the forms `full` and "
                      "`fix-delta`.", read(*REVIEW))

    def test_records(self):
        self.assertIn("| DL-054 | R-EXH-3 | tighten | Issue #134.", read(*DELTAS))
        self.assertIn("other partial reuse follows R-CAP-3 (since Issue #134, only through form `fix-delta`: "
                      "DL-054)", read(*DELTAS))
        self.assertIn("Issue #134 (D-035, DL-054) narrows item 4 (card I134-C3 (a))", read(*REQ012))
        self.assertIn('quote: "I134-R3-C1 a"', read(*REQ012))
        design = read(*DESIGN)
        self.assertIn("### D-035 修正型新 head 的完整審查", design)
        self.assertIn("### D-035 The complete review of a fix-only head", design)
        self.assertIn("(`historical`: superseded by D-035,", design)
        self.assertIn("（`historical`：由 D-035 取代", design)


if __name__ == "__main__":
    unittest.main()
