"""Tests for skills/dev-gate/scripts/fix_delta.py (Issue #134, plan section D1 and section Tests).

Temporary repositories only, git config isolated (GIT_CONFIG_GLOBAL and GIT_CONFIG_SYSTEM are
/dev/null, HOME is a temporary directory, no GIT_* variable), no network. The script runs through
stdin as in the run form (`... | python3 -I -B - check ...`); only the BY_PATH test runs it by path.
The objective is `x`; F adds `.dev/x/plan.md` on top of the base M0, which is also B and B0.
"""

import os
import re
import shutil
import stat
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPT = os.path.join(ROOT, "skills", "dev-gate", "scripts", "fix_delta.py")
with open(SCRIPT, "rb") as _fh:
    SOURCE = _fh.read()
NAME, EMAIL = "Test", "test@example.invalid"
PLAN = ".dev/x/plan.md"
LINES = [f"line {n:02d}\n" for n in range(1, 21)]  # 20 lines; each one is function context for git
PASS = (0, "FIX_DELTA PASS\n")


def fail(token):
    return (1, f"FIX_DELTA FAIL {token}\n")


def edit(lines, changes):
    """A copy of `lines` with 1-based line numbers replaced by a list of lines (an empty list deletes)."""
    out = []
    for n, line in enumerate(lines, 1):
        out.extend(changes.get(n, [line]))
    return out


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = os.path.realpath(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp)
        home = os.path.join(self.tmp, "home")
        os.mkdir(home)
        env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_") and k != "XDG_CONFIG_HOME"}
        env.update(GIT_CONFIG_GLOBAL="/dev/null", GIT_CONFIG_SYSTEM="/dev/null", GIT_CONFIG_NOSYSTEM="1",
                   HOME=home, TZ="UTC")
        self.env = env
        self.repo = os.path.join(self.tmp, "work")
        self.git("init", "-q", "-b", "main", self.repo, cwd=self.tmp)
        self.git("config", "user.name", NAME)
        self.git("config", "user.email", EMAIL)
        self.git("config", "commit.gpgsign", "false")

    def git(self, *args, cwd=None, stdin=None):
        p = subprocess.run(["git", *args], cwd=cwd or self.repo, env=self.env, input=stdin, capture_output=True)
        if p.returncode != 0:
            self.fail(f"git {args} failed: {p.stderr!r}")
        return p.stdout

    def head(self):
        return self.git("rev-parse", "HEAD").decode().strip()

    def commit(self, files=None, msg="c"):
        """Write files (str or bytes; None deletes), stage all, commit; the new head."""
        for rel, data in (files or {}).items():
            path = os.path.join(self.repo, rel)
            if data is None:
                os.remove(path)
                continue
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "wb") as fh:
                fh.write(data.encode() if isinstance(data, str) else data)
        self.git("add", "-A")
        self.git("commit", "-q", "--allow-empty", "-m", msg)
        return self.head()

    def index_commit(self, mode, oid, path, msg="c"):
        """Commit an index entry of the given mode directly (symlink or gitlink)."""
        self.git("update-index", "--add", "--cacheinfo", f"{mode},{oid},{path}")
        self.git("commit", "-q", "-m", msg)
        return self.head()

    def start(self, f_files=None, base_files=None):
        """M0 (README.md and an untouched objective folder .dev/y/), then F; returns (M0, F)."""
        files = {"README.md": "readme\n", ".dev/y/plan.md": "".join(LINES)}
        files.update(base_files or {})
        m0 = self.commit(files, "base")
        return m0, self.commit(f_files if f_files is not None else {PLAN: "".join(LINES)}, "full head")

    def plan(self, changes, path=PLAN, base=None):
        """Commit PLAN (or `path`) as LINES (or `base`) with `changes`; the new head."""
        return self.commit({path: "".join(edit(base or LINES, changes))}, "fix")

    def argv(self, m0, f, h1, ranges=("R1 .dev/x/plan.md 3-3",), objective="x", base=None, recorded_base=None,
             merge_base=None):
        args = ["check", "--base", base or m0, "--recorded-base", recorded_base or base or m0,
                "--recorded-merge-base", merge_base or m0, "--full-head", f, "--head", h1, "--objective", objective]
        for r in ranges:
            args += ["--range", r]
        return args

    def run_raw(self, args, source=SOURCE, cwd=None, env=None, by_path=False):
        cmd = [sys.executable, "-I", "-B"] + ([SCRIPT] if by_path else ["-"]) + list(args)
        p = subprocess.run(cmd, cwd=cwd or self.repo, env=env or self.env, input=b"" if by_path else source,
                           capture_output=True, timeout=60)
        self.assertEqual(p.stderr, b"", "stderr must stay empty")
        self.assertNotIn(self.tmp.encode(), p.stdout, "output carries a path")
        self.assertEqual(p.stdout.count(b"\n"), 1, p.stdout)
        return p.returncode, p.stdout.decode()

    def check(self, m0, f, h1, cwd=None, env=None, **kw):
        return self.run_raw(self.argv(m0, f, h1, **kw), cwd=cwd, env=env)

    def script_file(self, name, body):
        path = os.path.join(self.tmp, name)
        with open(path, "w") as fh:
            fh.write("#!/bin/sh\n" + body)
        os.chmod(path, 0o755)
        return path


class Passing(Base):
    def test_in_range_change_and_header_without_counts(self):
        m0, f = self.start()
        h1 = self.plan({3: ["line three\n"]})
        self.assertIn(b"\n@@ -3 +3 @@", self.git("diff", "-U0", f, h1))  # git leaves out ",1"
        self.assertEqual(self.check(m0, f, h1), PASS)

    def test_function_context_text_in_hunk_header(self):
        m0, f = self.start()
        h1 = self.plan({3: ["line three\n"]})
        self.assertRegex(self.git("diff", "-U0", f, h1), rb"\n@@ -3 \+3 @@ line 02\n")
        self.assertEqual(self.check(m0, f, h1), PASS)

    def test_two_fix_commits_within_caps(self):
        m0, f = self.start()
        self.plan({3: ["line three\n"]})
        h1 = self.plan({3: ["line three\n"], 12: ["line twelve\n"]})
        self.assertEqual(self.check(m0, f, h1, ranges=("R1 .dev/x/plan.md 3-3", "S2 .dev/x/plan.md 10-14")), PASS)

    def test_insertion_rule_edges(self):
        cases = {"at line 0": ({1: ["new\n", LINES[0]]}, "R1 .dev/x/plan.md 1-1"),
                 "after the end of a range": ({5: [LINES[4], "new\n"]}, "R1 .dev/x/plan.md 1-5"),
                 "a deletion": ({3: []}, "R1 .dev/x/plan.md 3-3")}
        for label, (changes, rng) in cases.items():
            with self.subTest(label):
                self.setUp()
                m0, f = self.start()
                self.assertEqual(self.check(m0, f, self.plan(changes), ranges=(rng,)), PASS)

    def test_content_that_looks_like_a_file_header(self):
        cases = {"removed `-- `": ({3: ["-- old\n"]}, {3: ["new\n"]}),
                 "added `++ `": (None, {3: ["++ new\n"]})}
        for label, (f_changes, h_changes) in cases.items():
            with self.subTest(label):
                self.setUp()
                f_lines = edit(LINES, f_changes or {})
                m0, f = self.start({PLAN: "".join(f_lines)})
                h1 = self.plan(h_changes, base=f_lines)
                self.assertRegex(self.git("diff", "-U0", f, h1), rb"\n(---|\+\+\+) (old|new)\n")
                self.assertEqual(self.check(m0, f, h1), PASS)

    def test_file_without_final_newline(self):
        text = "".join(LINES)[:-1]
        m0, f = self.start({PLAN: text})
        h1 = self.commit({PLAN: text[:-len("line 20")] + "line twenty"})
        self.assertIn(b"\\ No newline at end of file", self.git("diff", f, h1))
        self.assertEqual(self.check(m0, f, h1, ranges=("R1 .dev/x/plan.md 20-20",)), PASS)

    def test_run_form_pipeline(self):
        """The exact run form: the script copy at M0 piped into `python3 -I -B - check`."""
        m0, f = self.start(base_files={"skills/dev-gate/scripts/fix_delta.py": SOURCE})
        h1 = self.plan({3: ["line three\n"]})
        args = " ".join(f"'{a}'" for a in self.argv(m0, f, h1))
        command = f"git --no-replace-objects cat-file blob {m0}:skills/dev-gate/scripts/fix_delta.py | python3 -I -B - {args}"
        p = subprocess.run(["bash", "-c", command], cwd=self.repo, env=self.env, capture_output=True, timeout=60)
        self.assertEqual((p.returncode, p.stdout, p.stderr), (0, b"FIX_DELTA PASS\n", b""))


class Bytes(Base):
    def test_line_of_400_and_401_bytes(self):
        cases = {"400": ("a" * 400, None, PASS), "401": ("a" * 401, None, fail("LINE_BYTES")),
                 "399 and CR": ("a" * 399 + "\r", None, PASS), "400 and CR": ("a" * 400 + "\r", None, fail("LINE_BYTES")),
                 "200 two-byte characters": ("é" * 200, None, PASS),
                 "200 two-byte characters and one": ("é" * 200 + "a", None, fail("LINE_BYTES")),
                 "removed 401": ("short", "b" * 401, fail("LINE_BYTES"))}
        for label, (new, old, want) in cases.items():
            with self.subTest(label):
                self.setUp()
                f_lines = edit(LINES, {3: [old + "\n"]} if old else {})
                m0, f = self.start({PLAN: "".join(f_lines)})
                h1 = self.plan({3: [new + "\n"]}, base=f_lines)
                self.assertEqual(self.check(m0, f, h1), want)

    def test_total_of_4096_and_4097_bytes(self):
        """Two hunks of 5 removed and 5 added lines: 10 lines of 400 bytes and 10 of 9 or 10 bytes."""
        def pad(prefix, size):
            return prefix + "." * (size - len(prefix)) + "\n"

        for extra, want in ((0, PASS), (1, fail("TOTAL_BYTES"))):
            with self.subTest(total=4096 + extra):
                self.setUp()
                f_lines = edit(LINES, {n: [pad(f"old {n}", 400 if n < 6 else 10)] for n in (1, 2, 3, 4, 5, 11, 12, 13, 14, 15)})
                m0, f = self.start({PLAN: "".join(f_lines)})
                changes = {n: [pad(f"new {n}", 400 if n < 6 else 9)] for n in (1, 2, 3, 4, 5, 11, 12, 13, 14, 15)}
                changes[11] = [pad("new 11", 10)]
                if extra:
                    changes[12] = [pad("new 12", 10)]
                h1 = self.plan(changes, base=f_lines)
                total = sum(len(line) - 1 for line in f_lines if line.startswith("old"))
                total += sum(len(v[0]) - 1 for v in changes.values())
                self.assertEqual(total, 4096 + extra)
                self.assertEqual(self.check(m0, f, h1, ranges=("R1 .dev/x/plan.md 1-5", "R2 .dev/x/plan.md 11-15")),
                                 want)


class Config(Base):
    """Configuration and environment that change `git diff` output; the script resists each."""

    def valid_change(self):
        m0, f = self.start()
        return m0, f, self.plan({3: ["line three\n"]})

    def test_repository_config(self):
        ext = self.script_file("ext.sh", "echo junk\n")
        conv = self.script_file("conv.sh", "echo same\n")
        cases = {"diff.external": {"diff.external": ext}, "textconv": {"diff.conv.textconv": conv},
                 "color.diff=always": {"color.diff": "always", "color.ui": "always"},
                 "diff.noprefix": {"diff.noprefix": "true"}, "diff.srcPrefix": {"diff.srcPrefix": "x/"},
                 "diff.dstPrefix": {"diff.dstPrefix": "y/"}, "diff.mnemonicPrefix": {"diff.mnemonicPrefix": "true"},
                 "diff.ignoreSubmodules": {"diff.ignoreSubmodules": "all"},
                 "diff.algorithm and context": {"diff.algorithm": "patience", "diff.context": "5",
                                                "diff.indentHeuristic": "true", "diff.renames": "copies"}}
        for label, settings in cases.items():
            with self.subTest(label):
                self.setUp()
                m0, f, h1 = self.valid_change()
                with open(os.path.join(self.repo, ".git", "info", "attributes"), "w") as fh:
                    fh.write("*.md diff=conv\n")
                for key, value in settings.items():
                    self.git("config", key, value)
                self.assertEqual(self.check(m0, f, h1), PASS)

    def test_external_diff_does_not_hide_a_change_outside_a_range(self):
        ext = self.script_file("ext.sh", "echo junk\n")
        m0, f = self.start()
        h1 = self.plan({7: ["line seven\n"]})
        self.git("config", "diff.external", ext)
        self.assertEqual(self.check(m0, f, h1, env=dict(self.env, GIT_EXTERNAL_DIFF=ext)), fail("OUTSIDE"))

    def test_environment(self):
        ext = self.script_file("ext.sh", "echo junk\n")
        for label, extra in {"GIT_DIFF_OPTS": {"GIT_DIFF_OPTS": "-u3"}, "GIT_EXTERNAL_DIFF": {"GIT_EXTERNAL_DIFF": ext}}.items():
            with self.subTest(label):
                self.setUp()
                m0, f, h1 = self.valid_change()
                self.assertEqual(self.check(m0, f, h1, env=dict(self.env, **extra)), PASS)

    def test_diff_relative_from_a_subdirectory(self):
        m0, f, h1 = self.valid_change()
        self.git("config", "diff.relative", "true")
        sub = os.path.join(self.repo, ".dev", "x")
        self.assertEqual(self.check(m0, f, h1, cwd=sub), PASS)
        h2 = self.commit({"README.md": "changed\n"})
        self.assertEqual(self.check(m0, f, h2, cwd=sub), fail("PATHS"))

    def test_inter_hunk_context(self):
        m0, f = self.start()
        h1 = self.plan({3: ["line three\n"], 5: ["line five\n"]})
        self.git("config", "diff.interHunkContext", "10")
        self.assertEqual(self.git("diff", "-U0", f, h1).count(b"\n@@ "), 1)  # control: the setting joins them
        self.assertEqual(self.check(m0, f, h1, ranges=("R1 .dev/x/plan.md 3-3", "R2 .dev/x/plan.md 5-5")), PASS)

    def test_ignored_gitlink_is_an_entry(self):
        m0 = self.commit({"README.md": "readme\n"}, "base")
        f = self.index_commit("160000", m0, ".dev/x/sub.md")
        other = self.commit({"README.md": "other\n"})
        self.git("reset", "-q", "--soft", f)
        h1 = self.index_commit("160000", other, ".dev/x/sub.md")
        self.git("config", "diff.ignoreSubmodules", "all")
        self.assertEqual(self.check(m0, f, h1, ranges=("R1 .dev/x/sub.md 1-1",)), fail("ENTRIES"))


class FakeNumstat(Base):
    """A `git` first on PATH that appends bytes to the `--numstat` output (parser cases of check 6)."""

    def run_with_extra(self, extra):
        real = shutil.which("git", path=self.env["PATH"])
        extra_file = os.path.join(self.tmp, "extra")
        with open(extra_file, "wb") as fh:
            fh.write(extra)
        bindir = os.path.join(self.tmp, "bin")
        os.makedirs(bindir, exist_ok=True)
        fake = os.path.join(bindir, "git")
        with open(fake, "w") as fh:
            fh.write(f'#!/bin/sh\nfor a in "$@"; do\n  if [ "$a" = "--numstat" ]; then\n'
                     f'    "{real}" "$@" || exit $?\n    cat "{extra_file}"\n    exit 0\n  fi\ndone\n'
                     f'exec "{real}" "$@"\n')
        os.chmod(fake, stat.S_IRWXU)
        m0, f = self.start()
        h1 = self.plan({3: ["line three\n"]})
        env = dict(self.env, PATH=bindir + os.pathsep + self.env["PATH"])
        return self.check(m0, f, h1, env=env)

    def test_control(self):
        self.assertEqual(self.run_with_extra(b""), PASS)

    def test_extra_record(self):
        self.assertEqual(self.run_with_extra(b"1\t1\t.dev/x/other.md\0"), fail("NUMSTAT"))

    def test_patch_after_numstat(self):
        patch = b"diff --git a/.dev/x/plan.md b/.dev/x/plan.md\n@@ -3 +3 @@\n-line 03\n+line three\n"
        self.assertEqual(self.run_with_extra(patch), fail("NUMSTAT"))


class Failing(Base):
    def test_ids(self):
        m0, f = self.start()
        h1 = self.plan({3: ["line three\n"]})
        tree = self.git("rev-parse", f"{h1}^{{tree}}").decode().strip()
        for bad in (h1[:39], h1[:7], h1.upper(), h1 + "0", "0" * 40, tree, "0" * 64, " " + h1[1:], "HEAD"):
            with self.subTest(bad):
                self.assertEqual(self.check(m0, f, bad), fail("IDS"))
                self.assertEqual(self.check(m0, bad, h1), fail("IDS"))

    def test_base_not_recorded_base(self):
        m0, f = self.start()
        h1 = self.plan({3: ["line three\n"]})
        self.assertEqual(self.check(m0, f, h1, recorded_base=f), fail("BASE"))

    def test_moved_merge_base(self):
        m0, f = self.start()
        h1 = self.plan({3: ["line three\n"]})
        self.assertEqual(self.check(m0, f, h1, merge_base=f), fail("MERGE_BASE"))

    def test_merge_base_with_two_lines(self):
        m0 = self.commit({"README.md": "readme\n"}, "base")
        self.git("checkout", "-q", "-b", "p")
        x = self.commit({"p.txt": "p\n"})
        self.git("checkout", "-q", "-b", "q", m0)
        y = self.commit({"q.txt": "q\n"})
        self.git("checkout", "-q", "p")
        self.git("merge", "-q", "--no-ff", "-m", "m1", y)
        b = self.head()
        self.git("checkout", "-q", "q")
        self.git("merge", "-q", "--no-ff", "-m", "m2", x)
        f = self.commit({PLAN: "".join(LINES)})
        h1 = self.plan({3: ["line three\n"]})
        self.assertEqual(len(self.git("merge-base", "--all", b, f).split()), 2)
        self.assertEqual(self.check(m0, f, h1, base=b, merge_base=x), fail("MERGE_BASE"))

    def test_ancestry(self):
        m0, f = self.start()
        self.assertEqual(self.check(m0, f, f), fail("ANCESTRY"))
        self.git("reset", "-q", "--hard", m0)
        self.commit({PLAN: "".join(LINES)}, "rebased full head")
        h1 = self.plan({3: ["line three\n"]})
        self.assertEqual(self.check(m0, f, h1), fail("ANCESTRY"))

    def test_merge_commit_in_range(self):
        m0, f = self.start()
        self.git("checkout", "-q", "-b", "side")
        self.plan({3: ["line three\n"]})
        self.git("checkout", "-q", "main")
        self.plan({12: ["line twelve\n"]})
        self.git("merge", "-q", "--no-ff", "-m", "merge", "side")
        h1 = self.head()
        ranges = ("R1 .dev/x/plan.md 3-3", "R2 .dev/x/plan.md 12-12")
        self.assertEqual(self.check(m0, f, h1, ranges=ranges), fail("MERGES"))

    def test_entries(self):
        other = ".dev/x/other.md"
        cases = {"added": {".dev/x/new.md": "new\n"}, "deleted": {other: None},
                 "renamed": {other: None, ".dev/x/other2.md": "other\n"}}
        for label, files in cases.items():
            with self.subTest(label):
                self.setUp()
                m0, f = self.start({PLAN: "".join(LINES), other: "other\n"})
                self.assertEqual(self.check(m0, f, self.commit(files)), fail("ENTRIES"))
        with self.subTest("mode only"):
            self.setUp()
            m0, f = self.start()
            self.git("update-index", "--chmod=+x", PLAN)
            self.git("commit", "-q", "-m", "mode")
            self.assertEqual(self.check(m0, f, self.head()), fail("ENTRIES"))
        with self.subTest("symlink"):
            self.setUp()
            m0 = self.commit({"README.md": "readme\n"}, "base")
            target = self.git("hash-object", "-w", "--stdin", stdin=b"plan.md").decode().strip()
            f = self.index_commit("120000", target, ".dev/x/link.md")
            target2 = self.git("hash-object", "-w", "--stdin", stdin=b"other.md").decode().strip()
            h1 = self.index_commit("120000", target2, ".dev/x/link.md")
            self.assertEqual(self.check(m0, f, h1, ranges=("R1 .dev/x/link.md 1-1",)), fail("ENTRIES"))

    def test_paths(self):
        for path in ("README.md", ".dev/y/plan.md", ".dev/x/notes.txt", ".dev/x/cards-1.md", ".dev/x/Cards-1.md",
                     ".dev/x/reviews/r.md", ".dev/x/Reviews/r.md", ".dev/x/a b.md", ".dev/x/ä.md",
                     ".dev/xx/plan.md"):
            with self.subTest(path):
                self.setUp()
                m0, f = self.start({PLAN: "".join(LINES), path: "".join(LINES)})
                h1 = self.plan({3: ["line three\n"]}, path=path)
                self.assertEqual(self.check(m0, f, h1), fail("PATHS"))

    def test_objective_folder_not_touched_by_m0_to_f(self):
        m0, f = self.start()
        h1 = self.plan({3: ["line three\n"]}, path=".dev/y/plan.md")
        self.assertEqual(self.check(m0, f, h1, objective="y", ranges=("R1 .dev/y/plan.md 3-3",)), fail("OBJECTIVE"))

    def test_bad_objective(self):
        m0, f = self.start()
        h1 = self.plan({3: ["line three\n"]})
        for bad in (".x", "_x", "x/y", "x y", "ä", "x\n", ""):
            with self.subTest(bad):
                self.assertEqual(self.check(m0, f, h1, objective=bad), fail("OBJECTIVE"))

    def test_bad_ranges(self):
        m0, f = self.start()
        h1 = self.plan({3: ["line three\n"]})
        for bad in ("R1 .dev/x/plan.md 3-8", "R1 .dev/x/plan.md 0-1", "R1 .dev/x/plan.md 4-3", "R1 .dev/x/plan.md 3",
                    "R1 .dev/x/plan.md ٣-3", "R1 .dev/x/plan.md 3-３", "r1 .dev/x/plan.md 3-3",
                    "-R1 .dev/x/plan.md 3-3", "R1  .dev/x/plan.md 3-3", "R1 .dev/x/plan.md 3-3 ", ".dev/x/plan.md 3-3",
                    "R1 .dev/y/plan.md 3-3", "R1 .dev/x/cards-1.md 3-3", "R1 .dev/x/reviews/a.md 3-3",
                    "R1 .dev/x/plan.txt 3-3", "R1 .dev/x/a b.md 3-3", "R1 .dev/x/plan.md 3-3\n", ""):
            with self.subTest(bad):
                self.assertEqual(self.check(m0, f, h1, ranges=("R2 .dev/x/plan.md 3-3", bad)), fail("RANGES"))

    def test_hunk_outside_a_range(self):
        cases = {"other line": ({7: ["line seven\n"]}, "R1 .dev/x/plan.md 1-5"),
                 "partial overlap": ({5: ["five\n"], 6: ["six\n"]}, "R1 .dev/x/plan.md 1-5"),
                 "other path": ({3: ["line three\n"]}, "R1 .dev/x/other.md 3-3"),
                 "insertion after s - 2": ({1: [LINES[0], "new\n"]}, "R1 .dev/x/plan.md 3-3"),
                 "insertion after e + 1": ({6: [LINES[5], "new\n"]}, "R1 .dev/x/plan.md 1-5")}
        for label, (changes, rng) in cases.items():
            with self.subTest(label):
                self.setUp()
                m0, f = self.start()
                self.assertEqual(self.check(m0, f, self.plan(changes), ranges=(rng,)), fail("OUTSIDE"))

    def test_caps(self):
        six = [f"new {n}\n" for n in range(6)]
        cases = {"6 removed": ({n: ([] if n > 1 else six[:1]) for n in range(1, 7)}, ("R1 .dev/x/plan.md 1-5",
                                                                                      "R2 .dev/x/plan.md 6-6")),
                 "6 added": ({3: [LINES[2]] + six}, ("R1 .dev/x/plan.md 3-3",)),
                 "21 lines": ({**{n: [f"new {n}\n"] for n in range(1, 6)}, **{n: [f"new {n}\n"] for n in range(11, 16)},
                               20: [LINES[19], "new\n"]},
                              ("R1 .dev/x/plan.md 1-5", "R2 .dev/x/plan.md 11-15", "R3 .dev/x/plan.md 20-20"))}
        for label, (changes, ranges) in cases.items():
            with self.subTest(label):
                self.setUp()
                m0, f = self.start()
                self.assertEqual(self.check(m0, f, self.plan(changes), ranges=ranges), fail("CAPS"))

    def test_cumulative_diff_above_caps(self):
        m0, f = self.start()
        first = {**{n: [f"new {n}\n"] for n in range(1, 6)}, **{n: [f"new {n}\n"] for n in range(11, 16)}}
        h0 = self.plan(first)
        h1 = self.plan({**first, 20: [LINES[19], "new\n"]})
        ranges = ("R1 .dev/x/plan.md 1-5", "R2 .dev/x/plan.md 11-15", "R3 .dev/x/plan.md 20-20")
        self.assertEqual(self.check(m0, f, h0, ranges=ranges), PASS)
        self.assertEqual(self.check(m0, f, h1, ranges=ranges), fail("CAPS"))

    def test_binary_change(self):
        m0, f = self.start()
        h1 = self.plan({3: ["line\0three\n"]})
        self.assertEqual(self.check(m0, f, h1), fail("NUMSTAT"))

    def test_identical_trees(self):
        m0, f = self.start()
        h1 = self.commit(msg="empty")
        self.assertEqual(self.check(m0, f, h1), fail("HUNKS"))


class Invocation(Base):
    def test_by_path(self):
        m0, f = self.start()
        h1 = self.plan({3: ["line three\n"]})
        for args in (self.argv(m0, f, h1), ["-h"]):
            with self.subTest(args[0]):
                self.assertEqual(self.run_raw(args, by_path=True), fail("BY_PATH"))

    def test_bad_args(self):
        m0, f = self.start()
        h1 = self.plan({3: ["line three\n"]})
        good = self.argv(m0, f, h1)
        cases = {"none": [], "no command": good[1:], "abbreviated command": ["chec"] + good[1:],
                 "-h": ["-h"], "--help": ["--help"], "check -h": good + ["-h"], "check --help": good + ["--help"],
                 "abbreviated option": [a.replace("--base", "--bas") if a == "--base" else a for a in good],
                 "abbreviated --range": [a.replace("--range", "--rang") for a in good],
                 "unknown option": good + ["--extra", "1"], "missing option": good[:-2],
                 "positional": good + ["more"]}
        for label, args in cases.items():
            with self.subTest(label):
                self.assertEqual(self.run_raw(args), (2, "FIX_DELTA FAIL BAD_ARGS\n"))

    def test_internal_exception(self):
        m0, f = self.start()
        h1 = self.plan({3: ["line three\n"]})
        guard = b'\nif __name__ == "__main__":'
        self.assertEqual(SOURCE.count(guard), 1)
        boom = b"\ndef git(*a, **k):\n    raise RuntimeError('boom ' + __import__('os').getcwd())\n"
        source = SOURCE.replace(guard, boom + guard)
        self.assertEqual(self.run_raw(self.argv(m0, f, h1), source=source), fail("INTERNAL"))


if __name__ == "__main__":
    unittest.main()
