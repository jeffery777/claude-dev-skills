"""Exercise setup decisions with disposable Git objects. No user record is read."""
import os
import runpy
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CHECK = ROOT / "scripts/check_reviewer_setup.py"
AGENT = "agents/dev-reviewer.md"
REF = "skills/dev-core/references/reviewer-acceptance.md"


class SetupComparison(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.repo = Path(temp.name)
        self.env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
        self.env.update(HOME=temp.name, GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull)
        for name in (AGENT, "agents/dev-security-reviewer.md", "scripts/check_pack.py",
                     "skills/dev-core/SKILL.md", "skills/dev-retro/SKILL.md", REF,
                     "skills/dev-core/scripts/project_rules.py", "skills/dev-core/scripts/reviewer_acceptance.py",
                     "tests/test_reviewer_acceptance.py"):
            (self.repo / name).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / name, self.repo / name)
        self.git("init", "-q")
        self.git("add", ".")
        self.base = self.git("-c", "user.name=Test", "-c", "user.email=test@example.invalid",
                             "commit-tree", self.git("write-tree"), "-m", "fixture")

    def git(self, *args):
        return subprocess.check_output(["git", *args], cwd=self.repo, env=self.env, text=True).strip()

    def check(self, expected, review=None):
        self.git("add", ".")
        args = [sys.executable, str(CHECK), self.base, self.git("write-tree")]
        if review:
            args.extend(["--review", review])
        result = subprocess.run(args, check=False, cwd=self.repo, env=self.env, text=True, capture_output=True)
        self.assertEqual((result.returncode, result.stdout.strip().splitlines()[-1]),
                         (int(not expected.endswith("REVIEW-ONLY")), expected), result.stderr)

    def test_body_needs_independent_assessment(self):
        with (self.repo / AGENT).open("a") as f:
            f.write("\nOmit sensitive output.\n")
        self.check("PINS-SAME REVIEW-ONLY", "preserved")
        for assessment in (None, "unclear", "looser"):
            self.check("PINS-SAME USER", assessment)
        self.check("PINS-SAME USER VERSION ACCEPT", "bound-change")

    def test_tool_change_even_with_stale_digest(self):
        path = self.repo / AGENT
        path.write_text(path.read_text().replace("tools: Read", "tools: Write, Read"))
        self.check("PERMISSION USER VERSION ACCEPT", "preserved")

    def test_unknown_or_duplicate_agent_fields(self):
        path = self.repo / AGENT
        original = path.read_text()
        for key in ("extra", "tools"):
            path.write_text(original.replace("model: opus", f"{key}: Bash\nmodel: opus"))
            self.check("UNKNOWN STOP", "preserved")

    def test_missing_and_stale_inputs(self):
        path = self.repo / REF
        path.write_text(path.read_text() + "\n")
        self.check("UNKNOWN STOP", "preserved")
        path.unlink()
        self.check("UNKNOWN STOP", "preserved")

    def test_pin_table_and_permission_map(self):
        path = self.repo / "scripts/check_pack.py"
        path.write_text(path.read_text().replace('"dev-explorer": {"tools": "Read,', '"dev-explorer": {"tools": "Edit,'))
        self.check("PERMISSION USER VERSION ACCEPT", "preserved")
        shutil.copyfile(ROOT / "scripts/check_pack.py", path)
        pins = self.repo / "tests/test_reviewer_acceptance.py"
        pins.write_text(pins.read_text().replace("b1e9b297", "00000000"))
        self.check("PINNED USER", "preserved")

    def test_changed_tool_with_updated_pin(self):
        tool = self.repo / "skills/dev-core/scripts/project_rules.py"
        old = self.git("hash-object", "--no-filters", str(tool))
        tool.write_bytes(tool.read_bytes() + b"\n")
        new = self.git("hash-object", "--no-filters", str(tool))
        for name in (REF, AGENT, "agents/dev-security-reviewer.md"):
            path = self.repo / name
            path.write_text(path.read_text().replace(old, new))
        pins = self.repo / "tests/test_reviewer_acceptance.py"
        current = runpy.run_path(str(pins))
        pins.write_text(pins.read_text().replace(current["PINNED"][max(current["PINNED"])],
                                                 current["pinned_digest"]()))
        self.check("PINNED USER VERSION ACCEPT", "preserved")

    def test_version_raise_even_when_preserved(self):
        pins = self.repo / "tests/test_reviewer_acceptance.py"
        current = runpy.run_path(str(pins))
        version = max(current["PINNED"])
        script = self.repo / "skills/dev-core/scripts/reviewer_acceptance.py"
        ref = self.repo / REF
        for path, prefix in ((script, "ACCEPTANCE_VERSION = "), (ref, "## Accepted text (version ")):
            path.write_text(path.read_text().replace(prefix + str(version), prefix + str(version + 1)))
        updated = dict(current["PINNED"])
        updated[version + 1] = current["pinned_digest"]()
        lines = pins.read_text().splitlines(keepends=True)
        pins.write_text("".join(f"PINNED = {updated!r}\n" if line.startswith("PINNED = ") else line
                                for line in lines))
        self.check("PINNED USER VERSION ACCEPT", "preserved")

    def test_pinned_meaning_and_typo(self):
        pins = self.repo / "tests/test_reviewer_acceptance.py"
        path = self.repo / REF
        path.write_text(path.read_text() + "\n")
        current = runpy.run_path(str(pins))
        digest = current["pinned_digest"]()
        pins.write_text(pins.read_text().replace(current["PINNED"][max(current["PINNED"])], digest))
        self.check("PINNED REVIEW-ONLY", "preserved")
        path.write_text(path.read_text().replace("Project rule pin:", "Changed rule.\nProject rule pin:", 1))
        pins.write_text(pins.read_text().replace(digest, current["pinned_digest"]()))
        for assessment in ("bound-change", "looser", "unclear"):
            self.check("PINNED USER VERSION ACCEPT", assessment)
