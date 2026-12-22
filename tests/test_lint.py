"""Offline acceptance checks for Issue #166."""

import hashlib
import io
import os
from pathlib import Path
import subprocess
import sys
import tarfile
import tempfile
import textwrap
import unittest

ROOT = Path(__file__).resolve().parents[1]
LINT = ROOT / "scripts/lint.py"


def executable(path, body):
    path.write_text("#!/bin/sh\n" + body + "\n")
    path.chmod(0o700)


class Lint(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.py = self.root / "a file.py"
        self.sh = self.root / "-test.sh"
        self.py.write_text("x = 1\n")
        self.sh.write_text('#!/bin/sh\necho "$1"\n')
        (self.root / "vendor").mkdir()
        (self.root / "vendor/x.py").write_text("print(undefined)\n")
        self.env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
        for args in (["init", "-q"], ["add", "."]):
            subprocess.run(["git", *args], cwd=self.root, env=self.env, check=True, capture_output=True)

    def lint(self, **env):
        return subprocess.run([sys.executable, "-I", "-B", LINT], cwd=self.root,
                              env={**self.env, **env}, capture_output=True, text=True)

    def test_missing_and_wrong_versions(self):
        for tool in ("ruff", "shellcheck"):
            with self.subTest(tool=tool):
                other = "shellcheck" if tool == "ruff" else "ruff"
                executable(self.root / other, 'echo "ruff 0.17.8"')
                target = self.root / tool
                target.unlink(missing_ok=True)
                for wrong in (False, True):
                    if wrong:
                        executable(target, "echo wrong")
                    result = self.lint(PATH=str(self.root))
                    self.assertEqual(result.returncode, 2)
                    self.assertIn("INCOMPLETE", result.stderr)
                    self.assertIn(tool, result.stderr)

    def test_working_files(self):
        (self.root / "untracked.py").write_text("print(undefined)\n")
        output = self.root / "output"
        env = dict(RUFF_OUTPUT_FILE=str(output), SHELLCHECK_OPTS="--version", GIT_DIR="bad")
        originals = (self.py.read_bytes(), self.sh.read_bytes())
        result = self.lint(**env)
        self.assertEqual(originals, (self.py.read_bytes(), self.sh.read_bytes()))
        if "INCOMPLETE - tool unavailable:" in result.stderr and not os.getenv("GITHUB_ACTIONS"):
            self.skipTest(result.stderr)
        self.assertEqual(result.returncode, 0, result.stderr + result.stdout)
        self.assertFalse(output.exists())
        for path, bad, rule in ((self.py, "import os\nprint(undefined)\n", "F821"),
                                (self.sh, "#!/bin/sh\necho $1\n", "SC2086")):
            original = path.read_bytes()
            path.write_text(bad)
            result = self.lint(**env)
            self.assertEqual(result.returncode, 1, result.stderr)
            self.assertIn(rule, result.stdout + result.stderr)
            self.assertEqual(path.read_bytes(), bad.encode())
            path.write_bytes(original)
        self.py.unlink()
        self.py.mkdir()
        (self.py / "inner.py").write_text("x = 1\n")
        self.assertEqual(self.lint().returncode, 2)


class Downloads(unittest.TestCase):
    def test_both_hashes_before_extraction(self):
        workflow = (ROOT / ".github/workflows/ci.yml").read_text()
        step = workflow.split("- name: Verify and extract linters\n", 1)[1].split("      - name:", 1)[0]
        script = textwrap.dedent(step.split("run: |\n", 1)[1])
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            executable(root / "curl", 'while [ "$1" != --output ]; do shift || exit 1; done\ncp "$FIXTURES/$2" "$2"')
            env = dict(os.environ, FIXTURES=tmp, PATH=tmp + os.pathsep + os.environ["PATH"])
            pins = {}
            for tool, folder in (("ruff", "ruff-x86_64-unknown-linux-gnu"), ("shellcheck", "shellcheck-v0.12.0")):
                archive = root / (tool + ".tar.gz")
                with tarfile.open(archive, "w:gz") as tar:
                    info = tarfile.TarInfo(folder + "/" + tool)
                    info.size = 2
                    tar.addfile(info, io.BytesIO(b"ok"))
                pins[tool.upper() + "_SHA256"] = hashlib.sha256(archive.read_bytes()).hexdigest()
            for key in [None, *pins]:
                for value in ([""] if not key else ["", "0" * 64]):
                    with self.subTest(key=key, value=value), tempfile.TemporaryDirectory() as runner:
                        settings = dict(env, **pins, RUNNER_TEMP=runner)
                        if key:
                            settings[key] = value
                        result = subprocess.run(["bash", "-c", script], cwd=runner, env=settings,
                                                capture_output=True, text=True)
                        self.assertEqual(result.returncode == 0, key is None, result.stderr)
                        for tool in ("ruff", "shellcheck"):
                            binary = Path(runner) / "linters" / tool
                            if key:
                                self.assertFalse(binary.exists())
                            else:
                                self.assertEqual(binary.read_bytes(), b"ok")
