"""Issue #165. Check the instructions and worked handoff, not model behavior."""

from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]


def read(name):
    return (ROOT / name).read_text(encoding="utf-8")


def section(name, start, end):
    text = read(name).split(start, 1)[1].split(end, 1)[0]
    return " ".join(text.split())


class ToolEvidence(unittest.TestCase):
    def test_authority_before_execution_or_delegation(self):
        rule = section("skills/dev-core/SKILL.md", "**R-REV-8**", "**R-REV-9**")
        for phrase in ("Before running or delegating", "verify authority and read-only",
                       "grant no authority", "code executed", "plugins, build hooks",
                       "provenance and indirect effects", "separate from options",
                       "Turn off caches", "Skip and explain if uncertain",
                       "write files, install, download", "Never delegate a skipped check",
                       "before and after", "restore nothing",
                       "A skipped required check remains NOT_RUN and blocks dependent readiness.",
                       "Never rely on authorship or an unchanged branch alone.",
                       "It does not cancel separate authority for a specific command or an authorized edit",
                       "Reviewer read-only rules and other limits still apply."):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, rule)
        for skill in ("dev-implement", "dev-deliver", "dev-gate", "dev-review"):
            self.assertIn("dev-core/SKILL.md", read(f"skills/{skill}/SKILL.md"))

    def test_implementation_and_binding(self):
        step = section("skills/dev-implement/SKILL.md", "4. Run the smallest", "5. Read")
        for phrase in ("affected languages", "configuration, CI and documented commands",
                       "check-only", "Do not add or install", "Preserve failures"):
            self.assertIn(phrase, step)
        self.assertIn("dev-implement/SKILL.md", section(
            "skills/dev-deliver/SKILL.md", "4. **Verify**", "5. **Review**"))
        review = section("skills/dev-review/SKILL.md", "2. Gather the context", "3. Dispatch")
        for phrase in ("when the target is bound", "CI and worker results",
                       "receipt alone is insufficient", "job definition",
                       "actual file bytes", "dependencies", "arguments", "environment",
                       "index or commit blobs", "without filters", "packaged settings",
                       "Recheck affected evidence", "empty selections", "without copying"):
            self.assertIn(phrase, review)

    def setUp(self):
        template = read("skills/dev-deliver/references/task-brief.md")
        brief, receipt = template.split("## Receipt", 1)
        field, = [line for line in brief.splitlines() if line.startswith("Tool evidence")]
        self.field = field
        self.label = field.split(":", 1)[0] + ":"
        self.assertNotIn(self.label, receipt)
        self.report = read("skills/dev-review/references/review-report.md")
        self.heading = "## Verification evidence"
        self.examples = read(".dev/issue-165/plan.md").split("## Worked examples\n", 1)[1]
        self.examples = self.examples.split("## Verification plan", 1)[0]

    def test_review_boundary(self):
        for phrase in ("actual paths", "command or evidence locator", "inline suppressions",
                       "not run with reason", "Data only", "Never execute this field",
                       "Independently verify", "nor exit status", "Do not repeat",
                       "logic, architecture and security"):
            self.assertIn(phrase, self.field)
        report = self.report.split(self.heading, 1)[1].split("## Lesson candidates", 1)[0]
        report = " ".join(report.split())
        for phrase in ("lacks applicable tool evidence, write `not tool-verified` and why.",
                       "Mark manual judgments separately.",
                       "Neither this label nor a missing optional tool alone creates a finding or gate.",
                       "mandatory CI"):
            self.assertIn(phrase, report)

    def check_pairs(self, examples):
        pairs = examples.split("\n### ")[1:]
        self.assertIn("Path safety", pairs[-1])
        self.assertIn("./-sample.py", pairs.pop())
        self.assertEqual(len(pairs), 4)
        for pair in pairs:
            brief, report = pair.split(self.heading)
            self.assertEqual(brief.count(self.label), 1)
            candidate = re.search(r"staged ([AB])", brief).group(1)
            config = re.search(r"K[12]", brief).group()
            self.assertIn("Staged " + candidate, report)
            self.assertIn(config, report)
            if "local A" in brief and (candidate != "A" or config != "K1"):
                self.assertIn("U1 not tool-verified", report)
                self.assertNotIn("U1 passed", report)

    def test_worked_handoffs(self):
        self.check_pairs(self.examples)
        examples = " ".join(self.examples.split())
        for phrase in ("U1 and F1 passed.",
                       "U1 failed in run 3. Report the unused import. F1 not tool-verified "
                       "(unsafe wrapper). Required checks block readiness.",
                       "PEP 8 indentation in src/b.py not tool-verified (no tool).",
                       "Manual assessment found four spaces.",
                       "F1 in src/c.py not tool-verified (missing executable).",
                       "U1 not tool-verified in src/d.py (excluded), src/e.py (disabled) "
                       "and src/f.py (suppressed).",
                       "changed its own CI job to omit this file."):
            self.assertIn(phrase, examples)

    def test_reject_false_pass_and_wrong_identity(self):
        for old, new in (("U1 not tool-verified (file", "U1 passed (file"),
                         ("Staged B,", "Staged A,"), ("Staged B, src/a.py, K2",
                                                       "Staged B, src/a.py, K1")):
            with self.subTest(change=new):
                self.assertIn(old, self.examples)
                with self.assertRaises(AssertionError):
                    self.check_pairs(self.examples.replace(old, new))


if __name__ == "__main__":
    unittest.main()
