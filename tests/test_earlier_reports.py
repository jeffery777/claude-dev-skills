"""REQ-037. Use an external script and independent Git objects in disposable repositories."""
import ast
import hashlib
import os
from pathlib import Path
import runpy
import subprocess
import sys
import tempfile
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "skills/dev-review/scripts/earlier_reports.py"
REL = ".dev/example/reviews/r.md"
DATA = "標題\r\n\tcode\n\n```\nFacts given: example\n".encode()


class EarlierReports(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        self.repo = self.root / "one"
        self.repo.mkdir()
        self.env = dict(PATH="/usr/bin:/bin", LC_ALL="C", TMPDIR=tempfile.gettempdir())
        self.git("init", "-q", "--object-format=sha1")
        self.file = self.repo / REL
        self.file.parent.mkdir(parents=True)
        self.file.write_bytes(DATA)

    def git(self, *args):
        env = dict(self.env, HOME=str(self.root), GIT_CONFIG_GLOBAL=os.devnull,
                   GIT_CONFIG_NOSYSTEM="1", GIT_ALLOW_PROTOCOL="")
        return subprocess.check_output(
            ["git", "-c", "user.name=Example", "-c", "user.email=test@example.invalid",
             "-c", "core.autocrlf=false", *args], cwd=self.repo, env=env).decode().strip()

    def call(self, *flags, mode="worktree", path=REL, cwd=None, entry=SCRIPT,
             extra=None, failure=False, ordinal="1"):
        result = subprocess.run(
            [sys.executable, "-I", "-S", "-B", str(entry), mode, "--objective=example",
             "--ordinal=" + ordinal, "--path=" + path, *flags], cwd=cwd or self.repo,
            capture_output=True, env=dict(self.env, **(extra or {})), timeout=30)
        self.assertEqual(result.stderr, b"")
        out = result.stdout.decode()
        self.assertEqual(result.returncode, int(failure), out)
        if failure:
            self.assertRegex(out, r"\Anot-read (missing|refused|mismatch|unavailable|too-large)\n\Z")
        return out

    def reject(self, *flags, **kwargs):
        return self.call(*flags, failure=True, **kwargs)

    def commit(self):
        self.git("add", "--", ".dev")
        self.git("commit", "-qm", "fixture")
        return self.git("rev-parse", "HEAD")

    def test_worktree(self):
        oid = self.git("hash-object", "--no-filters", REL)
        digest = hashlib.sha256(os.fsencode(self.repo) + b"\0" + REL.encode()).hexdigest()
        line = f"bound worktree 1 {oid} {len(DATA)} {digest}\n"
        self.assertEqual(self.call(), line)
        expected = ["--expect-blob=" + oid, "--expect-digest=" + digest]
        path = "--brief-path=" + str(self.file)
        self.assertEqual(self.call(path, *expected), line)
        self.reject(path)
        self.reject(*expected)
        self.reject(path, *expected, "--brief-blob=" + oid)
        self.reject(path + "x", *expected)
        for invalid in (["--brief-path=" + REL, *expected],
                        [path, "--expect-blob=" + oid.upper(), expected[1]],
                        [path, expected[0], "--expect-digest=" + "a"*40]):
            self.assertEqual(self.reject(*invalid), "not-read refused\n")
        self.reject(path, "--expect-blob=" + "0"*40, expected[1])
        self.reject(path, expected[0], "--expect-digest=" + "0"*64)
        self.commit()
        other = self.root / "two"
        self.git("worktree", "add", "-q", "--detach", str(other))
        self.assertEqual((other / REL).read_bytes(), DATA)
        draft = "--brief-path=" + str(other / REL)
        self.reject(path, *expected, cwd=other)
        self.reject(draft, *expected, cwd=other)
        (other / REL).write_text("other")
        self.reject(draft, *expected, cwd=other)
        self.file.write_bytes(DATA.replace(b"code", b"edit"))
        self.assertEqual(self.reject(path, *expected), "not-read mismatch\n")

    def test_args(self):
        for ordinal in ("0", "01", "a", " ", "１"):
            self.reject(ordinal=ordinal)
        self.assertEqual(self.reject(path=REL.replace("r.md", ".Git/a.md")), "not-read refused\n")
        for arg in ("--ord=2", "--ordinal=1", "--", "--help", "input", "--expect-blob=abc"):
            self.reject(arg)
        for path in ("../r.md", "/" + REL, REL + "/.", REL.replace("/r", "//r"),
                     REL.replace("/r", "/./r"), REL.replace("/r", "/../r"),
                     REL.replace("example", "other"), REL + "\n", REL + "?", REL + "/.Git/r.md"):
            self.reject(path=path)
        for key in ("GIT_DIR", "GIT_CONFIG_COUNT", "GIT_CONFIG_NEW", "GIT_WORK_TREE"):
            self.reject(extra={key: "0"})
        self.assertEqual(self.call(extra={"GIT_PAGER": "ignored"}), self.call())

    def test_location(self):
        self.reject(cwd=self.file.parent)
        self.commit()
        other = self.root / "sibling"
        self.git("worktree", "add", "-q", "--detach", str(other))
        for root in (self.repo, other, self.repo / ".git"):
            entry = root / "helper.py"
            entry.write_bytes(SCRIPT.read_bytes())
            self.reject(entry=entry)
        other.rename(self.root / "moved")
        self.assertEqual(self.reject(), "not-read unavailable\n")

    def test_external_common_directory(self):
        common = self.root / "separate"
        common.mkdir()
        # Git can list a separate Git dir as a worktree. Isolate the common-dir
        # condition with an explicit worktree list that excludes it.
        helper = runpy.run_path(str(SCRIPT))
        check = helper["check_location"]
        check(SCRIPT, common, [self.repo])
        with self.assertRaisesRegex(helper["Refusal"], "refused"):
            check(common / "helper.py", common, [self.repo])

    def test_case_alias(self):
        alias = self.root / "ONE"
        if not alias.exists():
            self.skipTest("case-sensitive filesystem")
        self.assertTrue(alias.samefile(self.repo))
        entry = alias / "helper.py"
        entry.write_bytes(SCRIPT.read_bytes())
        self.assertEqual(self.reject(entry=entry), "not-read refused\n")

    def test_file_types(self):
        for ext in (".ipynb", ".pdf", ".png"):
            (self.repo / (REL + ext)).write_bytes(DATA)
            self.reject(path=REL + ext)
        folder = self.file.parent
        (folder / "link.md").symlink_to(self.file)
        (folder / "dir").symlink_to(folder)
        os.mkfifo(folder / "pipe.md")
        (folder / "tree.md").mkdir()
        for name in ("link.md", "dir/r.md", "pipe.md", "tree.md", "missing.md"):
            self.reject(path=REL.replace("r.md", name))
        (folder / ".git").mkdir()
        self.reject()

    def test_top_grammar(self):
        self.call()
        self.repo.rename(self.root / "bad top")
        self.assertEqual(self.reject(cwd=self.root / "bad top"), "not-read refused\n")

    def test_gitlink(self):
        oid = self.commit()
        self.git("update-index", "--add", "--cacheinfo", "160000," + oid + ",.dev/example/reviews/sub")
        leaf = REL.replace("r.md", "sub/r.md")
        (self.repo / leaf).parent.mkdir()
        (self.repo / leaf).write_bytes(DATA)
        self.reject(path=leaf)
        alias = leaf.replace("sub", "SUB")
        if (self.repo / alias).exists():
            self.assertEqual(self.reject(path=alias), "not-read refused\n")
        self.git("commit", "-qm", "gitlink")
        self.reject("--commit=" + self.git("rev-parse", "HEAD"), mode="commit", path=leaf)

    def test_case_variant_gitlink_root(self):
        oid = self.commit()
        self.git("update-index", "--add", "--cacheinfo", "160000," + oid + ",.DEV/example/reviews/sub")
        leaf = REL.replace("r.md", "sub/r.md")
        (self.repo / leaf).parent.mkdir()
        (self.repo / leaf).write_bytes(DATA)
        self.assertEqual(self.reject(path=leaf), "not-read refused\n")

    def test_commit(self):
        folder = self.file.parent
        (folder / "link.md").symlink_to("r.md")
        (folder / "dir").symlink_to(".")
        (folder / "large.md").write_bytes(b"x"*16901)
        (folder / "tree.md").mkdir()
        (folder / "tree.md/a").write_text("text")
        self.file.chmod(0o755)
        rev = self.commit()
        oid = self.git("rev-parse", rev + ":" + REL)
        self.file.write_text("later")
        base = "--commit=" + rev
        flags = ["--brief-commit=" + rev, "--brief-blob=" + oid]
        expected = f"bound commit 1 {oid} {len(DATA)} {rev}\n"
        self.assertEqual(self.call(base, mode="commit"), expected)
        self.assertEqual(self.call(base, *flags, mode="commit"), expected)
        self.assertEqual(self.reject(base, "--brief-commit=" + "A"*40, flags[1], mode="commit"),
                         "not-read refused\n")
        self.reject(base, flags[0], mode="commit")
        self.reject(base, flags[0], "--brief-blob=" + rev, mode="commit")
        self.reject(base, "--brief-commit=" + oid, flags[1], mode="commit")
        for bad in (oid, "HEAD", rev[:12], rev.upper(), "0"*64):
            self.reject("--commit=" + bad, mode="commit")
        self.assertEqual(self.reject(base, mode="commit", path=REL.replace("r.md", "large.md")),
                         "not-read too-large\n")
        later = self.commit()
        self.reject("--commit=" + later, *flags, mode="commit")
        self.reject("--commit=" + later, "--brief-commit=" + later, flags[1], mode="commit")
        for leaf in ("link.md", "dir/r.md", "tree.md"):
            self.reject(base, mode="commit", path=REL.replace("r.md", leaf))

    def test_text_and_limits(self):
        for value in ("", "\0", "\r", "\v", "\f", "\x7f", "\x85", "\u2028", "\u2029"):
            self.file.write_bytes(value.encode())
            self.reject()
        self.file.write_bytes(b"\xff")
        self.reject()
        self.file.write_bytes(b"x"*1048577)
        self.assertEqual(self.reject(), "not-read too-large\n")

    def test_sha256(self):
        other = self.root / "sha256"
        self.git("init", "-q", "--object-format=sha256", str(other))
        self.repo = other
        (other / REL).parent.mkdir(parents=True)
        (other / REL).write_bytes(DATA)
        rev = self.commit()
        oid = self.git("rev-parse", rev + ":" + REL)
        self.assertEqual(len(oid), 64)
        self.assertEqual(self.call().split()[3], oid)
        self.assertEqual(self.call("--commit=" + rev, mode="commit"),
                         f"bound commit 1 {oid} {len(DATA)} {rev}\n")

    def test_missing_file_and_unavailable_dependency(self):
        self.assertEqual(self.reject(path=REL + ".missing.md"), "not-read missing\n")
        if sys.platform == "darwin":
            self.assertEqual(self.reject(extra={"TMPDIR": str(self.root / "absent")}),
                             "not-read unavailable\n")

    @unittest.skipUnless(sys.platform == "darwin", "macOS Git shim")
    def test_private_temp_before_git(self):
        self.repo.chmod(0o700)
        inside = self.repo / "inside"
        inside.mkdir(mode=0o700)
        alias = self.root / "alias"
        alias.symlink_to(inside)
        git_dir = self.repo / ".git"
        git_dir.chmod(0o700)
        # A common dir can be outside the working directory.
        common = self.root / "other.git"
        self.git("init", "-q", "--bare", str(common))
        common.chmod(0o700)
        for tmp in ("", ".", "inside", str(self.repo), str(inside), str(alias),
                    str(git_dir), str(common)):
            with self.subTest(tmp=tmp):
                self.assertEqual(self.reject(extra={"TMPDIR": tmp}), "not-read refused\n")
        for directory in (self.repo, inside, git_dir, common):
            self.assertFalse((directory / "xcrun_db").exists())
        self.call()

    def test_git_warning(self):
        with (self.repo / ".git/config").open("a") as stream:
            stream.write("\n[core]\n\tfsync = unknown-item\n")
        self.assertEqual(self.reject(), "not-read unavailable\n")

    def test_python39(self):
        ast.parse(SCRIPT.read_text(), feature_version=(3, 9))
