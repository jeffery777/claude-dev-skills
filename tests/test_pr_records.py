"""Tests for `push_precheck.py pr-records`, R-REV-9 push step 4b (Issue #137, DL-056).

Temporary repositories only, a bare repository as the remote, real
`git push --dry-run --porcelain`, no network. The script runs with an
explicit environment whose PATH is a temporary folder that holds only a link
to `git` and a fake `gh`. The fake answers only the argv that a test expects,
records its argv and the values of a fixed list of environment keys, and
carries marker strings in its output that must never appear in the output of
the script.
"""

import json
import os
import re
import shutil
import stat
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPT = os.path.join(ROOT, "skills", "dev-gate", "scripts", "push_precheck.py")
NAME, EMAIL = "Test", "test@example.invalid"
MAIN = "refs/heads/main"
TOPIC = "refs/heads/topic"
REPO = "o/r"
P4B = "R-REV-9 step 4b:"
STOP_LINE = (f"{P4B} stop and ask the user; a move that the user directs moves the whole record "
             "(verdicts, read-back results, counts), not only the ID")
MARKERS = ("Marker Person", "marker@example.invalid", "gh.marker.invalid", "MARKER-LINE-TEXT")
ENV_KEYS = ("GH_HOST", "GH_REPO", "GH_DEBUG", "DEBUG", "GH_FORCE_TTY", "CLICOLOR_FORCE", "GH_PROMPT_DISABLED",
            "GH_NO_UPDATE_NOTIFIER", "NO_COLOR", "GH_CONFIG_DIR", "PATH")
PROFILE = json.dumps({"platform_profile": {"provider": "github", "repository": REPO}}) + "\n"

FAKE_GH = '''import json, os, sys, time
here = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(here, "..", "gh-spec.json")) as fh:
    spec = json.load(fh)
keys = %r
with open(os.path.join(here, "..", "gh-log.jsonl"), "a") as fh:
    fh.write(json.dumps({"argv": sys.argv[1:], "env": {k: os.environ[k] for k in keys if k in os.environ}}) + "\\n")
answer = spec.get("\\0".join(sys.argv[1:]))
sys.stderr.write("Marker Person <marker@example.invalid> gh.marker.invalid\\n")
if answer is None:
    sys.exit(1)
time.sleep(answer.get("sleep", 0))
sys.stdout.write(answer["stdout"])
sys.exit(answer.get("exit", 0))
''' % (ENV_KEYS,)


def gh_argv(branch="topic", repo=REPO):
    return ["pr", "list", f"--repo=github.com/{repo}", f"--head={branch}", "--state=open",
            "--json=number,headRefName,headRefOid,baseRefOid,isCrossRepository", "--limit=100"]


def pr(head, base, branch="topic", cross=False, number=1):
    return {"number": number, "headRefName": branch, "headRefOid": head, "baseRefOid": base,
            "isCrossRepository": cross}


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = os.path.realpath(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp)
        home = os.path.join(self.tmp, "home")
        self.ghconf = os.path.join(self.tmp, "ghconf")
        self.bin = os.path.join(self.tmp, "bin")
        for d in (home, self.ghconf, self.bin):
            os.mkdir(d)
        git_exe = shutil.which("git")
        os.symlink(git_exe, os.path.join(self.bin, "git"))
        fake = os.path.join(self.bin, "gh")
        with open(fake, "w") as fh:
            fh.write(f"#!{sys.executable} -I\n" + FAKE_GH)
        os.chmod(fake, stat.S_IRWXU)
        self.spec_file = os.path.join(self.tmp, "gh-spec.json")
        self.log_file = os.path.join(self.tmp, "gh-log.jsonl")
        self.set_gh({})
        base = {"GIT_CONFIG_GLOBAL": "/dev/null", "GIT_CONFIG_SYSTEM": "/dev/null", "GIT_CONFIG_NOSYSTEM": "1",
                "HOME": home, "LC_ALL": "C", "TZ": "UTC"}
        # Git commands of the tests: the normal PATH, no other GIT_* value.
        self.env = dict(base, PATH=os.environ.get("PATH", "/usr/bin:/bin"))
        # The script: an explicit environment; the keys that step 4b removes are set on purpose.
        self.senv = dict(base, PATH=self.bin, GH_CONFIG_DIR=self.ghconf, GH_HOST="gh.marker.invalid",
                         GH_REPO="marker/repo", GH_DEBUG="1", DEBUG="1", GH_FORCE_TTY="1", CLICOLOR_FORCE="1")
        self.assertEqual(shutil.which("gh", path=self.bin), fake)
        self.counter = 0

    # -- helpers -------------------------------------------------------------------------------------

    def git(self, cwd, *args, stdin=None, env=None):
        p = subprocess.run(["git", *args], cwd=cwd, env=env or self.env, input=stdin, capture_output=True)
        if p.returncode != 0:
            self.fail(f"git {args} failed: {p.stderr!r}")
        return p.stdout

    def init(self, name="work", fmt="sha1"):
        path = os.path.join(self.tmp, name)
        bare = os.path.join(self.tmp, name + "-remote.git")
        self.git(self.tmp, "init", "-q", "-b", "main", f"--object-format={fmt}", path)
        self.git(self.tmp, "init", "-q", "--bare", "-b", "main", f"--object-format={fmt}", bare)
        self.config(path)
        self.git(path, "remote", "add", "origin", bare)
        return path

    def config(self, repo):
        self.git(repo, "config", "user.name", NAME)
        self.git(repo, "config", "user.email", EMAIL)

    def commit(self, repo, files, msg="change"):
        """files: path -> text, bytes, or None (delete). Returns the new HEAD."""
        for rel, data in files.items():
            path = os.path.join(repo, rel)
            if data is None:
                self.git(repo, "rm", "-q", "--", rel)
                continue
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "wb") as fh:
                fh.write(data.encode() if isinstance(data, str) else data)
        self.git(repo, "add", "-A")
        self.git(repo, "commit", "-q", "--allow-empty", "-m", msg)
        return self.head(repo)

    def head(self, repo, rev="HEAD"):
        return self.git(repo, "rev-parse", rev).decode().strip()

    def push(self, repo, *refspecs):
        self.git(repo, "push", "-q", "--no-recurse-submodules", "origin", *refspecs)

    def inputs(self, repo, *refspecs):
        p = subprocess.run(["git", "push", "--no-recurse-submodules", "--dry-run", "--porcelain", "--no-verify",
                            "origin", *refspecs], cwd=repo, env=self.env, capture_output=True)
        self.assertEqual(p.returncode, 0, p.stderr)
        ids = sorted({line.split("\t")[0] for line in self.git(repo, "ls-remote", "--heads", "--tags", "origin")
                      .decode().splitlines() if re.fullmatch(r"[0-9a-f]{40}|[0-9a-f]{64}", line.split("\t")[0])})
        return self.files(p.stdout.decode(), "".join(i + "\n" for i in ids))

    def files(self, dry_text, ids_text):
        self.counter += 1
        dry = os.path.join(self.tmp, f"dry-run-{self.counter}.txt")
        rem = os.path.join(self.tmp, f"remote-ids-{self.counter}.txt")
        with open(dry, "w") as fh:
            fh.write(dry_text)
        with open(rem, "w") as fh:
            fh.write(ids_text)
        return dry, rem

    def set_gh(self, answers):
        """answers: list of (argv, stdout text or a JSON value, exit, sleep)."""
        spec = {}
        for argv, out, *rest in answers:
            spec["\0".join(argv)] = {"stdout": out if isinstance(out, str) else json.dumps(out),
                                     "exit": rest[0] if rest else 0, "sleep": rest[1] if len(rest) > 1 else 0}
        with open(self.spec_file, "w") as fh:
            json.dump(spec, fh)
        if os.path.exists(self.log_file):
            os.remove(self.log_file)

    def gh_calls(self):
        if not os.path.exists(self.log_file):
            return []
        with open(self.log_file) as fh:
            return [json.loads(line) for line in fh]

    def check_output(self, p):
        out = p.stdout + p.stderr
        for value in (NAME, EMAIL, self.tmp, *MARKERS):
            self.assertNotIn(value.encode(), out, "output carries an identity, a path, line text or gh output")
        self.assertNotIn(b"Traceback", out)
        self.assertEqual(p.stderr, b"")
        text = p.stdout.decode()
        for line in text.splitlines():
            self.assertTrue(line.startswith(P4B), line)
        return p.returncode, text

    def run4b(self, repo, dry, rem, cwd=None, env=None, timeout=None):
        if timeout is None:
            cmd = [sys.executable, "-I", "-B", SCRIPT]
        else:
            wrap = ("import importlib.util, sys\n"
                    "spec = importlib.util.spec_from_file_location('push_precheck', sys.argv[1])\n"
                    "m = importlib.util.module_from_spec(spec)\n"
                    "spec.loader.exec_module(m)\n"
                    f"m.GH_TIMEOUT = {timeout}\n"
                    "sys.exit(m.main(sys.argv[2:]))\n")
            cmd = [sys.executable, "-I", "-B", "-c", wrap, SCRIPT]
        p = subprocess.run([*cmd, "pr-records", "--dry-run", dry, "--remote-ids", rem], cwd=cwd or repo,
                           env=env or self.senv, capture_output=True)
        return self.check_output(p)

    def step4b(self, repo, *refspecs, **kw):
        dry, rem = self.inputs(repo, *refspecs)
        return self.run4b(repo, dry, rem, **kw)

    # -- fixtures ------------------------------------------------------------------------------------

    def pr_repo(self, profile=True, fmt="sha1", name="work"):
        """main (with the profile) and topic pushed; returns repo, base (main tip), head (topic tip)."""
        repo = self.init(name, fmt)
        files = {"a.txt": "a\n"}
        if profile:
            files[".dev/config.json"] = PROFILE
        base = self.commit(repo, files, "base")
        self.push(repo, f"{MAIN}:{MAIN}")
        self.git(repo, "checkout", "-q", "-b", "topic")
        head = self.commit(repo, {"t.txt": "t\n", ".dev/issue-1/reviews/old.md": "old record\n",
                                  ".dev/issue-1/reviews/gone.md": "gone\n"}, "topic work")
        self.push(repo, f"{TOPIC}:{TOPIC}")
        return repo, base, head

    def open_pr(self, head, base, **kw):
        self.set_gh([(gh_argv(), [pr(head, base, **kw)])])

    def summary(self, branches=1, with_pr=1, cross=0, read=1):
        return (f"{P4B} no PR-head record found; {branches} branch lines, {with_pr} with an open PR, "
                f"{cross} cross-repository PRs skipped, {read} commits read; steps 6 to 8 still run\n")

    def hit(self, rule, commit, path, line, names=None):
        extra = f" names={names[:12]}" if names else ""
        return f"{P4B} pr-record {rule} commit={commit[:12]} file={path} line={line}{extra}"

    def assert_hits(self, rc, out, *hits):
        self.assertEqual(rc, 2, out)
        self.assertEqual(out, "".join(h + "\n" for h in hits) + STOP_LINE + "\n")

    def assert_stop(self, rc, out, code):
        self.assertEqual((rc, out), (2, f"{P4B} STOP {code}\n"))


class NoProfile(Base):
    def test_no_profile_is_not_run(self):
        repo, base, head = self.pr_repo(profile=False)
        self.commit(repo, {".dev/issue-1/reviews/new.md": f"{head}\n"})
        rc, out = self.step4b(repo, f"{TOPIC}:{TOPIC}")
        self.assertEqual((rc, out), (3, f"{P4B} NOT_RUN no-profile 1 unchecked\n"))
        self.assertEqual(self.gh_calls(), [])

    def test_no_profile_with_missing_remote_object(self):
        repo, base, head = self.pr_repo(profile=False)
        other = os.path.join(self.tmp, "other")
        self.git(self.tmp, "clone", "-q", os.path.join(self.tmp, "work-remote.git"), other)
        self.config(other)
        self.commit(other, {"o.txt": "o\n"})
        self.git(other, "push", "-q", "origin", "HEAD:refs/heads/elsewhere")
        self.commit(repo, {"n.txt": "n\n"})
        rc, out = self.step4b(repo, f"{TOPIC}:{TOPIC}")
        self.assertEqual((rc, out), (3, f"{P4B} NOT_RUN no-profile 1 unchecked\n"))

    def shallow_clone(self, profile):
        repo, base, head = self.pr_repo(profile=profile)
        self.commit(repo, {"deep.txt": "1\n"})
        self.push(repo, f"{TOPIC}:{TOPIC}")
        shallow = os.path.join(self.tmp, "shallow")
        self.git(self.tmp, "clone", "-q", "--depth", "1", "--branch", "topic",
                 "file://" + os.path.join(self.tmp, "work-remote.git"), shallow)
        self.config(shallow)
        self.assertEqual(self.git(shallow, "rev-parse", "--is-shallow-repository"), b"true\n")
        return shallow

    def test_no_profile_shallow(self):
        shallow = self.shallow_clone(profile=False)
        self.commit(shallow, {"s.txt": "s\n"})
        rc, out = self.step4b(shallow, f"{TOPIC}:{TOPIC}")
        self.assertEqual((rc, out), (3, f"{P4B} NOT_RUN no-profile 1 unchecked\n"))

    def test_tags_only(self):
        repo, base, head = self.pr_repo()
        self.git(repo, "tag", "-a", "-m", "release", "v1")
        rc, out = self.step4b(repo, "refs/tags/v1:refs/tags/v1")
        self.assertEqual((rc, out), (0, self.summary(0, 0, 0, 0)))

    def test_tags_only_shallow(self):
        shallow = self.shallow_clone(profile=True)
        self.git(shallow, "tag", "-a", "-m", "release", "v2")
        rc, out = self.step4b(shallow, "refs/tags/v2:refs/tags/v2")
        self.assertEqual((rc, out), (0, self.summary(0, 0, 0, 0)))
        self.assertEqual(self.gh_calls(), [])

    def test_no_open_pr_reads_nothing(self):
        """Profile, no open PR: no object check (a shallow clone passes) and nothing is read."""
        shallow = self.shallow_clone(profile=True)
        top = self.head(shallow)
        self.commit(shallow, {".dev/x/reviews/r.md": f"record of {top}\n"})
        self.set_gh([(gh_argv(), [])])
        rc, out = self.step4b(shallow, f"{TOPIC}:{TOPIC}")
        self.assertEqual((rc, out), (0, self.summary(1, 0, 0, 0)))
        self.assertEqual(len(self.gh_calls()), 1)

    def test_only_commit_state_is_no_profile(self):
        repo, base, head = self.pr_repo(profile=False)
        self.commit(repo, {".dev/config.json": json.dumps({"commit_state": "staged"}) + "\n"})
        rc, out = self.step4b(repo, f"{TOPIC}:{TOPIC}")
        self.assertEqual((rc, out), (3, f"{P4B} NOT_RUN no-profile 1 unchecked\n"))


class OpenPr(Base):
    def test_clean_push_and_gh_call(self):
        repo, base, head = self.pr_repo()
        self.commit(repo, {"b.txt": "b\n"})
        self.open_pr(head, base)
        rc, out = self.step4b(repo, f"{TOPIC}:{TOPIC}")
        self.assertEqual((rc, out), (0, self.summary(read=1)))
        calls = self.gh_calls()
        self.assertEqual(len(calls), 1)
        self.assertEqual(calls[0]["argv"], gh_argv())
        self.assertEqual(calls[0]["env"], {"GH_PROMPT_DISABLED": "1", "GH_NO_UPDATE_NOTIFIER": "1", "NO_COLOR": "1",
                                           "GH_CONFIG_DIR": self.ghconf, "PATH": self.bin})

    def test_rule_p(self):
        """MR133B-01-like: new files under .dev/<id>/reviews/ after the PR exists."""
        repo, base, head = self.pr_repo()
        c = self.commit(repo, {".dev/issue-1/reviews/impl-1.md": "verdict PASS\nMARKER-LINE-TEXT\n"})
        self.open_pr(head, base)
        rc, out = self.step4b(repo, f"{TOPIC}:{TOPIC}")
        self.assert_hits(rc, out, self.hit("P", c, ".dev/issue-1/reviews/impl-1.md", 1),
                         self.hit("P", c, ".dev/issue-1/reviews/impl-1.md", 2))

    def test_rule_h_plan_and_cards(self):
        """MR136-01-like: summaries that name the PR head in plan and card files."""
        repo, base, head = self.pr_repo()
        self.commit(repo, {".dev/issue-1/plan.md": "# plan\n\nstep one\n"})
        self.push(repo, f"{TOPIC}:{TOPIC}")
        head2 = self.head(repo)
        c = self.commit(repo, {".dev/issue-1/plan.md": f"# plan\n\nstep one\nreview of {head} PASS MARKER-LINE-TEXT\n",
                               ".dev/issue-1/cards-4.md": f"cards\nhead {head[:7].upper()} read back\n"})
        self.open_pr(head2, base)
        rc, out = self.step4b(repo, f"{TOPIC}:{TOPIC}")
        self.assert_hits(rc, out, self.hit("H", c, ".dev/issue-1/cards-4.md", 2, head),
                         self.hit("H", c, ".dev/issue-1/plan.md", 4, head))

    def test_rule_h_commit_of_same_push(self):
        repo, base, head = self.pr_repo()
        c2 = self.commit(repo, {"x.txt": "x\n"})
        c3 = self.commit(repo, {"notes.md": f"scan of {c2[:10]}\n"})
        self.open_pr(head, base)
        rc, out = self.step4b(repo, f"{TOPIC}:{TOPIC}")
        self.assert_hits(rc, out, self.hit("H", c3, "notes.md", 1, c2))

    def test_changed_and_deleted_record_files_pass(self):
        repo, base, head = self.pr_repo()
        self.commit(repo, {".dev/issue-1/reviews/old.md": "old record\nmore\n", ".dev/issue-1/reviews/gone.md": None})
        self.open_pr(head, base)
        self.assertEqual(self.step4b(repo, f"{TOPIC}:{TOPIC}"), (0, self.summary(read=1)))

    def test_added_and_removed_in_same_push(self):
        repo, base, head = self.pr_repo()
        c2 = self.commit(repo, {".dev/issue-1/reviews/tmp.md": "r\n"})
        self.commit(repo, {".dev/issue-1/reviews/tmp.md": None})
        self.open_pr(head, base)
        rc, out = self.step4b(repo, f"{TOPIC}:{TOPIC}")
        self.assert_hits(rc, out, self.hit("P", c2, ".dev/issue-1/reviews/tmp.md", 1))

    def test_sha256(self):
        repo, base, head = self.pr_repo(fmt="sha256")
        self.assertEqual(len(head), 64)
        c = self.commit(repo, {"n.md": f"{head}\n{head}0\n"})
        self.open_pr(head, base)
        rc, out = self.step4b(repo, f"{TOPIC}:{TOPIC}")
        self.assert_hits(rc, out, self.hit("H", c, "n.md", 1, head))


class Merges(Base):
    def advance_main(self, repo, files):
        """A new main commit on the remote, made in another clone; returns its ID."""
        other = os.path.join(self.tmp, f"other{self.counter}")
        self.counter += 1
        self.git(self.tmp, "clone", "-q", os.path.join(self.tmp, "work-remote.git"), other)
        self.config(other)
        new = self.commit(other, files, "main work")
        self.git(other, "push", "-q", "origin", f"{MAIN}:{MAIN}")
        return new

    def test_merge_of_main_with_new_records(self):
        repo, base, head = self.pr_repo()
        new_main = self.advance_main(repo, {".dev/issue-9/reviews/r.md": "main record\n"})
        self.git(repo, "fetch", "-q", "origin")
        self.git(repo, "merge", "-q", "--no-edit", "origin/main")
        self.open_pr(head, new_main)
        self.assertEqual(self.step4b(repo, f"{TOPIC}:{TOPIC}"), (0, self.summary(read=0)))

    def test_stale_main_merge_then_objects_local(self):
        repo, base, head = self.pr_repo()
        self.git(repo, "fetch", "-q", "origin")
        stale = self.advance_main(repo, {"m1.txt": "1\n"})
        self.git(repo, "fetch", "-q", "origin")
        self.git(repo, "merge", "-q", "--no-edit", "origin/main")
        newer = self.advance_main(repo, {"m2.txt": "2\n"})  # GitHub's base is newer than the local main
        self.assertNotEqual(stale, newer)
        self.open_pr(head, newer)
        dry, rem = self.inputs(repo, f"{TOPIC}:{TOPIC}")
        self.assert_stop(*self.run4b(repo, dry, rem), "objects-missing")
        self.git(repo, "fetch", "-q", "origin")  # the user fetches (card I137-C4 (a))
        dry, rem = self.inputs(repo, f"{TOPIC}:{TOPIC}")
        self.assertEqual(self.run4b(repo, dry, rem), (0, self.summary(read=0)))

    def test_merge_only_push_while_head_elsewhere(self):
        repo, base, head = self.pr_repo()
        new_main = self.advance_main(repo, {"m.txt": "m\n"})
        self.git(repo, "fetch", "-q", "origin")
        self.git(repo, "merge", "-q", "--no-edit", "origin/main")
        self.git(repo, "checkout", "-q", "-b", "side")
        self.commit(repo, {".dev/issue-1/reviews/side.md": f"{head}\n"})
        self.open_pr(head, new_main)
        self.assertEqual(self.step4b(repo, f"{TOPIC}:{TOPIC}"), (0, self.summary(read=0)))

    def test_merge_that_deletes_and_octopus(self):
        repo, base, head = self.pr_repo()
        for name in ("b1", "b2", "b3"):
            self.git(repo, "checkout", "-q", "-b", name, "topic")
            self.commit(repo, {f"{name}.txt": f"{name}\n"})
        self.git(repo, "checkout", "-q", "topic")
        self.git(repo, "merge", "-q", "--no-ff", "--no-commit", "b1")
        self.git(repo, "rm", "-q", "t.txt")
        self.git(repo, "commit", "-q", "-m", "merge b1, delete t.txt")
        self.git(repo, "merge", "-q", "--no-edit", "b2", "b3")
        self.assertEqual(len(self.git(repo, "rev-list", "--parents", "-1", "HEAD").split()), 4)  # an octopus
        self.open_pr(head, base)
        self.assertEqual(self.step4b(repo, f"{TOPIC}:{TOPIC}"), (0, self.summary(read=3)))


class GitSettings(Base):
    SETTINGS = (("diff.relative", "true"), ("diff.noprefix", "true"), ("diff.mnemonicPrefix", "true"),
                ("color.ui", "always"), ("log.showSignature", "true"), ("log.showRoot", "false"),
                ("diff.submodule", "log"), ("diff.renames", "copies"), ("diff.context", "5"),
                ("diff.interHunkContext", "9"), ("core.quotePath", "false"), ("diff.external", "false"))

    def test_settings_do_not_change_the_result(self):
        repo, base, head = self.pr_repo()
        for key, value in self.SETTINGS:
            self.git(repo, "config", key, value)
        os.mkdir(os.path.join(repo, "sub"))
        env = dict(self.senv, GIT_DIFF_OPTS="-u3", GIT_EXTERNAL_DIFF="false")
        self.open_pr(head, base)
        c = self.commit(repo, {"sub/clean.txt": "c\n"})
        rc, out = self.step4b(repo, f"{TOPIC}:{TOPIC}", cwd=os.path.join(repo, "sub"), env=env)
        self.assertEqual((rc, out), (0, self.summary(read=1)))
        c = self.commit(repo, {".dev/issue-1/reviews/r.md": "r\n", "sub/n.txt": f"{head}\n"})
        rc, out = self.step4b(repo, f"{TOPIC}:{TOPIC}", cwd=os.path.join(repo, "sub"), env=env)
        self.assert_hits(rc, out, self.hit("P", c, ".dev/issue-1/reviews/r.md", 1),
                         self.hit("H", c, "sub/n.txt", 1, head))

    def test_root_commit_read_with_show_root_false(self):
        repo, base, head = self.pr_repo()
        self.git(repo, "config", "log.showRoot", "false")
        self.git(repo, "checkout", "-q", "--orphan", "fresh")
        self.git(repo, "rm", "-q", "-r", "-f", ".")
        root = self.commit(repo, {".dev/config.json": PROFILE, ".dev/issue-2/reviews/r.md": "r\n"}, "root")
        self.set_gh([(gh_argv("fresh"), [pr(base, base, branch="fresh")])])
        rc, out = self.step4b(repo, "refs/heads/fresh:refs/heads/fresh")
        self.assert_hits(rc, out, self.hit("P", root, ".dev/issue-2/reviews/r.md", 1))


class ParserForms(Base):
    def test_forms_pass_and_quoted_record_path_hits(self):
        repo, base, head = self.pr_repo()
        self.commit(repo, {"lines.txt": "-- a/x\n+ b/x\nkeep\n", "func.py": "def f():\n    x = 1\n",
                           "ü.txt": "u\n", "ä.txt": "gone\n", "mode.sh": "echo\n"})
        self.push(repo, f"{TOPIC}:{TOPIC}")
        head2 = self.head(repo)
        os.chmod(os.path.join(repo, "mode.sh"), 0o755)
        self.commit(repo, {"lines.txt": "-- a/y\n++ b/x\nkeep",  # body lines `--- a/x` and `+++ b/x`; no newline
                           "func.py": "def f():\n    x = 2\n",  # header with context text
                           "ü.txt": "u2\n", "ä.txt": None,  # quoted modify and delete
                           "dir b/x y.md": "space\n", "q\"uote.txt": "q\n",  # ` b/`, space, TAB; quote
                           "bin.dat": b"\x00\xff\x01binary\n\x00", "empty.txt": "",  # binary; empty new file
                           "t.txt": None})  # deleted
        self.open_pr(head2, base)
        rc, out = self.step4b(repo, f"{TOPIC}:{TOPIC}")
        self.assertEqual((rc, out), (0, self.summary(read=1)))
        names = "\x01ctl\\backü.md"
        c = self.commit(repo, {f".dev/issue-1/reviews/{names}": "r\n"})
        rc, out = self.step4b(repo, f"{TOPIC}:{TOPIC}")
        self.assert_hits(rc, out, self.hit("P", c, ".dev/issue-1/reviews/\\x01ctl\\x5cback\\xc3\\xbc.md", 1))

    def test_hex_bounds(self):
        repo, base, head = self.pr_repo()
        lines = [head[:6], head[:7], "g" + head[:7], head[:7] + "z", head + "0", head[:7].upper(), f"x {head[:8]}."]
        c = self.commit(repo, {"n.md": "".join(x + "\n" for x in lines)})
        self.open_pr(head, base)
        rc, out = self.step4b(repo, f"{TOPIC}:{TOPIC}")
        self.assert_hits(rc, out, self.hit("H", c, "n.md", 2, head), self.hit("H", c, "n.md", 6, head),
                         self.hit("H", c, "n.md", 7, head))


class GhStops(Base):
    def setUp(self):
        super().setUp()
        self.repo, self.base, self.head_id = self.pr_repo()
        self.commit(self.repo, {"b.txt": "b\n"})
        self.dry, self.rem = self.inputs(self.repo, f"{TOPIC}:{TOPIC}")

    def answer(self, out, code="gh-output", exit=0, sleep=0, timeout=None):
        self.set_gh([(gh_argv(), out, exit, sleep)])
        self.assert_stop(*self.run4b(self.repo, self.dry, self.rem, timeout=timeout), code)

    def test_missing(self):
        os.remove(os.path.join(self.bin, "gh"))
        self.assert_stop(*self.run4b(self.repo, self.dry, self.rem), "gh-missing")

    def test_exit_and_timeout(self):
        self.answer("[]", "gh-exit", exit=1)
        self.answer("[]", "gh-timeout", sleep=5, timeout=1)
        self.set_gh([])  # an argv that the fake does not expect: exit 1
        self.assert_stop(*self.run4b(self.repo, self.dry, self.rem), "gh-exit")

    def test_bad_output(self):
        good = pr(self.head_id, self.base)
        for out in ("not json MARKER-LINE-TEXT", "{}", json.dumps({"x": 1}), "[1]",
                    [dict(good, extra="Marker Person")], [{k: v for k, v in good.items() if k != "number"}],
                    [dict(good, number=True)], [dict(good, number="1")], [dict(good, isCrossRepository=0)],
                    [dict(good, headRefOid=self.head_id.upper())], [dict(good, baseRefOid=self.base[:7])],
                    [dict(good, headRefName=None)], b"\xff".decode("latin-1")):
            with self.subTest(out=out):
                self.answer(out)

    def test_limit(self):
        self.answer([pr(self.head_id, self.base, number=n) for n in range(100)], "gh-limit")

    def test_cross_repository_and_other_name(self):
        self.set_gh([(gh_argv(), [pr(self.head_id, self.base, cross=True),
                                  pr(self.head_id, self.base, branch="Topic", number=2)])])
        self.assertEqual(self.run4b(self.repo, self.dry, self.rem), (0, self.summary(1, 0, 1, 0)))

    def test_old_value_not_pr_head(self):
        self.answer([pr(self.base, self.base)], "pr-head-differs")


class Profiles(Base):
    def test_old_has_profile_new_none(self):
        repo, base, head = self.pr_repo()
        c = self.commit(repo, {".dev/config.json": None, ".dev/issue-1/reviews/n.md": "n\n"})
        self.open_pr(head, base)
        rc, out = self.step4b(repo, f"{TOPIC}:{TOPIC}")
        self.assert_hits(rc, out, self.hit("P", c, ".dev/issue-1/reviews/n.md", 1))
        self.assertEqual([x["argv"] for x in self.gh_calls()], [gh_argv()])

    def test_new_has_profile_old_none(self):
        repo, base, head = self.pr_repo(profile=False)
        c = self.commit(repo, {".dev/config.json": PROFILE, ".dev/issue-1/reviews/n.md": "n\n"})
        self.open_pr(head, base)
        rc, out = self.step4b(repo, f"{TOPIC}:{TOPIC}")
        self.assert_hits(rc, out, self.hit("P", c, ".dev/issue-1/reviews/n.md", 1))

    def test_two_repositories(self):
        repo, base, head = self.pr_repo()
        other = json.dumps({"platform_profile": {"provider": "github", "repository": "o/s"}})
        self.commit(repo, {".dev/config.json": other})
        self.set_gh([(gh_argv(), []), (gh_argv(repo="o/s"), [pr(head, base)])])
        rc, out = self.step4b(repo, f"{TOPIC}:{TOPIC}")
        self.assertEqual((rc, out), (0, self.summary(read=1)))
        self.assertEqual([x["argv"] for x in self.gh_calls()], [gh_argv(), gh_argv(repo="o/s")])

    def test_malformed(self):
        bad = {"not json": "{", "duplicate": '{"platform_profile": {}, "platform_profile": {}}',
               "top list": "[]", "short repo": json.dumps({"platform_profile": {"provider": "github", "repository": "o"}}),
               "dash owner": json.dumps({"platform_profile": {"provider": "github", "repository": "-o/r"}}),
               "dot name": json.dumps({"platform_profile": {"provider": "github", "repository": "o/.."}}),
               "other provider": json.dumps({"platform_profile": {"provider": "gitlab", "repository": "o/r"}}),
               "not object": json.dumps({"platform_profile": "o/r"}), "not utf-8": b"\xff"}
        for label, data in bad.items():
            with self.subTest(label):
                repo, base, head = self.pr_repo(profile=False, name=f"m{self.counter}")
                self.counter += 1
                self.commit(repo, {".dev/config.json": data})
                self.open_pr(head, base)
                self.assert_stop(*self.step4b(repo, f"{TOPIC}:{TOPIC}"), "profile")

    def test_tree_at_path_and_missing_blob(self):
        repo, base, head = self.pr_repo(profile=False)
        self.commit(repo, {".dev/config.json/x": "x\n"})
        self.open_pr(head, base)
        self.assert_stop(*self.step4b(repo, f"{TOPIC}:{TOPIC}"), "profile")
        missing = "1" * 40
        dev = self.git(repo, "mktree", "--missing", stdin=f"100644 blob {missing}\tconfig.json\n".encode())
        tree = self.git(repo, "mktree", stdin=b"040000 tree " + dev.strip() + b"\t.dev\n").decode().strip()
        c = self.git(repo, "commit-tree", tree, "-p", "HEAD", "-m", "missing", env=dict(
            self.env, GIT_AUTHOR_NAME=NAME, GIT_AUTHOR_EMAIL=EMAIL, GIT_COMMITTER_NAME=NAME,
            GIT_COMMITTER_EMAIL=EMAIL)).decode().strip()
        self.git(repo, "update-ref", "refs/heads/topic", c)
        dry, rem = self.files(f" \t{TOPIC}:{TOPIC}\t{head[:7]}..{c[:7]}\nDone\n", head + "\n" + base + "\n")
        self.assert_stop(*self.run4b(repo, dry, rem), "git cat-file failed (exit 128)")

    def test_mixed_lines(self):
        repo, base, head = self.pr_repo()
        self.git(repo, "checkout", "-q", "--orphan", "bare")
        self.git(repo, "rm", "-q", "-r", "-f", ".")
        orphan = self.commit(repo, {"o.txt": "o\n"}, "orphan")
        self.git(repo, "checkout", "-q", "topic")
        self.set_gh([(gh_argv(), [pr(head, base)])])
        with self.subTest("clean profiled line and unchecked line"):
            self.commit(repo, {"c.txt": "c\n"})
            rc, out = self.step4b(repo, f"{TOPIC}:{TOPIC}", "refs/heads/bare:refs/heads/bare")
            self.assertEqual((rc, out), (3, f"{P4B} NOT_RUN no-profile 1 unchecked\n"))
        with self.subTest("hit next to an unchecked line"):
            c = self.commit(repo, {".dev/issue-1/reviews/h.md": "h\n"})
            rc, out = self.step4b(repo, f"{TOPIC}:{TOPIC}", "refs/heads/bare:refs/heads/bare")
            self.assert_hits(rc, out, self.hit("P", c, ".dev/issue-1/reviews/h.md", 1))
        with self.subTest("gh stop next to an unchecked line"):
            self.set_gh([(gh_argv(), "[", 0)])
            self.assert_stop(*self.step4b(repo, f"{TOPIC}:{TOPIC}", "refs/heads/bare:refs/heads/bare"), "gh-output")
        with self.subTest("several branches, one with a PR"):
            self.git(repo, "branch", "two", base)
            self.set_gh([(gh_argv(), [pr(head, base)]), (gh_argv("two"), [])])
            rc, out = self.step4b(repo, f"{TOPIC}:{TOPIC}", "refs/heads/two:refs/heads/two")
            self.assert_hits(rc, out, self.hit("P", c, ".dev/issue-1/reviews/h.md", 1))
        del orphan


class InputStops(Base):
    def test_branch_names(self):
        repo, base, head = self.pr_repo()
        for dst in ("refs/heads/", "refs/heads/-x"):
            with self.subTest(dst):
                dry, rem = self.files(f"*\t{TOPIC}:{dst}\t[new branch]\nDone\n", base + "\n")
                self.assert_stop(*self.run4b(repo, dry, rem), "branch")

    def test_step_4a_checks_run(self):
        repo, base, head = self.pr_repo()
        dry, rem = self.files(f"+\t{TOPIC}:{TOPIC}\t{head[:7]}...{base[:7]} (forced update)\nDone\n", head + "\n")
        self.assert_stop(*self.run4b(repo, dry, rem), "force-or-delete")

    def test_old_value_expansion(self):
        repo, base, head = self.pr_repo()
        new = self.commit(repo, {"n.txt": "n\n"})
        twin = head[:7] + "0" * 33
        for ids in ([twin, head], ):
            dry, rem = self.files(f" \t{TOPIC}:{TOPIC}\t{head[:7]}..{new[:7]}\nDone\n", "".join(i + "\n" for i in ids))
            self.assert_stop(*self.run4b(repo, dry, rem), "old-value")
        dry, rem = self.files(f" \t{TOPIC}:{TOPIC}\t{base[:7]}..{new[:7]}\nDone\n", head + "\n")
        self.assert_stop(*self.run4b(repo, dry, rem), "old-value")

    def test_shallow_with_open_pr(self):
        repo, base, head = self.pr_repo()
        self.commit(repo, {"deep.txt": "1\n"})
        self.push(repo, f"{TOPIC}:{TOPIC}")
        shallow = os.path.join(self.tmp, "shallow")
        self.git(self.tmp, "clone", "-q", "--depth", "1", "--branch", "topic",
                 "file://" + os.path.join(self.tmp, "work-remote.git"), shallow)
        self.config(shallow)
        top = self.head(shallow)
        self.commit(shallow, {"s.txt": "s\n"})
        self.open_pr(top, base)
        self.assert_stop(*self.step4b(shallow, f"{TOPIC}:{TOPIC}"), "shallow")

    def test_help_is_no_pass(self):
        for args in (["pr-records", "-h"], ["pr-records", "--help"], ["pr-records"]):
            p = subprocess.run([sys.executable, "-I", "-B", SCRIPT, *args], cwd=self.tmp, env=self.senv,
                               capture_output=True)
            self.assertNotEqual(p.returncode, 0, args)
            self.assertNotEqual(p.returncode, 3, args)

    def test_unexpected_error_stops(self):
        repo, base, head = self.pr_repo()
        wrap = ("import importlib.util, sys\n"
                "spec = importlib.util.spec_from_file_location('push_precheck', sys.argv[1])\n"
                "m = importlib.util.module_from_spec(spec)\n"
                "spec.loader.exec_module(m)\n"
                "def boom(*a, **k):\n"
                "    raise RuntimeError('boom /private/path')\n"
                "m.scan_diff = boom\n"
                "sys.exit(m.main(sys.argv[2:]))\n")
        self.commit(repo, {"b.txt": "b\n"})
        self.open_pr(head, base)
        dry, rem = self.inputs(repo, f"{TOPIC}:{TOPIC}")
        p = subprocess.run([sys.executable, "-I", "-B", "-c", wrap, SCRIPT, "pr-records", "--dry-run", dry,
                            "--remote-ids", rem], cwd=repo, env=self.senv, capture_output=True)
        self.assertEqual((p.returncode, p.stdout, p.stderr), (2, f"{P4B} STOP error\n".encode(), b""))

    def test_repo_re_matches_platform_profile(self):
        def repo_re(path):
            with open(path, encoding="utf-8") as fh:
                return re.findall(r'^REPO_RE = re\.compile\((r"[^"]+")\)', fh.read(), re.M)
        found = repo_re(SCRIPT)
        self.assertEqual(len(found), 1)
        self.assertEqual(found, repo_re(os.path.join(ROOT, "skills", "dev-gate", "scripts", "platform_profile.py")))


def load_script():
    """The script as a module, in this process, without bytecode."""
    import importlib.util
    old = sys.dont_write_bytecode
    sys.dont_write_bytecode = True
    try:
        spec = importlib.util.spec_from_file_location("push_precheck_under_test", SCRIPT)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
    finally:
        sys.dont_write_bytecode = old
    return mod


class LogStops(Base):
    """A malformed diff and a failing `git log` stop step 4b."""
    C = b"\0commit " + b"a" * 40 + b"\n"
    HEAD = C + b"diff --git a/x b/x\n--- a/x\n+++ b/x\n"
    MALFORMED = {
        "binary": C + b"diff --git a/x b/x\nindex 1111111..2222222 100644\nBinary files a/x and b/x differ\n",
        "too few lines": HEAD + b"@@ -1,2 +1,2 @@\n-a\n+b\n",
        "too many lines": HEAD + b"@@ -1 +1 @@\n-a\n+b\n+c\n",
        "lone no-newline": C + b"\\ No newline at end of file\n",
        "no-newline after header": HEAD + b"\\ No newline at end of file\n",
        "similarity index": C + b"diff --git a/x b/y\nsimilarity index 90%\nrename from x\nrename to y\n",
        "missing last newline": HEAD + b"@@ -1 +1 @@\n-a\n+b",
        "line before the first commit": b"diff --git a/x b/x\n",
        "unknown header": C + b"diff --git a/x b/x\ncopy from y\n",
        "bad hunk header": HEAD + b"@@ -1 +1\n-a\n+b\n",
        "bad quoted path": C + b"diff --git a/x b/x\n--- a/x\n+++ \"b/x\n@@ -0,0 +1 @@\n+b\n",
    }

    def test_scan_diff_parse_stops(self):
        mod = load_script()
        for name, out in self.MALFORMED.items():
            with self.subTest(name):
                with self.assertRaises(mod.Stop) as ctx:
                    mod.scan_diff(out, [])
                self.assertEqual(str(ctx.exception), "parse")

    def wrapped(self, patch, repo):
        wrap = ("import importlib.util, sys\n"
                "spec = importlib.util.spec_from_file_location('push_precheck', sys.argv[1])\n"
                "m = importlib.util.module_from_spec(spec)\n"
                "spec.loader.exec_module(m)\n"
                f"{patch}"
                "sys.exit(m.main(sys.argv[2:]))\n")
        dry, rem = self.inputs(repo, f"{TOPIC}:{TOPIC}")
        p = subprocess.run([sys.executable, "-I", "-B", "-c", wrap, SCRIPT, "pr-records", "--dry-run", dry,
                            "--remote-ids", rem], cwd=repo, env=self.senv, capture_output=True)
        return self.check_output(p)

    def test_malformed_log_output_prints_stop_parse(self):
        repo, base, head = self.pr_repo()
        self.commit(repo, {"b.txt": "b\n"})
        self.open_pr(head, base)
        patch = ("real = m.git\n"
                 "def fake(*args, **kw):\n"
                 "    out = real(*args, **kw)\n"
                 "    if args == m.LOG_ARGS:\n"
                 "        return out.split(b'\\n', 1)[0] + b'\\nBinary files a/b.txt and b/b.txt differ\\n'\n"
                 "    return out\n"
                 "m.git = fake\n")
        self.assert_stop(*self.wrapped(patch, repo), "parse")

    def test_failing_git_log_stops(self):
        repo, base, head = self.pr_repo()
        self.commit(repo, {"b.txt": "b\n"})
        self.open_pr(head, base)
        rc, out = self.wrapped("m.LOG_ARGS = m.LOG_ARGS + ('--no-such-option-for-the-test',)\n", repo)
        self.assertEqual(rc, 2, out)
        self.assertRegex(out, rf"\A{re.escape(P4B)} STOP git -c failed \(exit [0-9]+\)\n\Z")


def read(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as fh:
        return fh.read()


class RuleText(unittest.TestCase):
    """The rule text of step 4b in dev-core, dev-implement, dev-gate, dev-plan and the records (Issue #137)."""

    def test_push_scan_step_4b_and_step_5(self):
        text = read("skills", "dev-core", "references", "push-scan.md")
        for part in (
                "  4b. When a pushed branch has an open pull request, no record of a review, scan or gate of a head "
                "of that pull request goes into a commit on it (DL-013, DL-056).",
                "`python3 -I ${CLAUDE_SKILL_DIR}/../dev-core/../dev-gate/scripts/push_precheck.py pr-records "
                "--dry-run <saved dry-run output> --remote-ids <file with the step-6 ID list>` alone, not in a pipeline,",
                "Only two results let the push continue at step 6: exit 0 with the summary line as its only line,",
                "and exit 3 with the one line `R-REV-9 step 4b: NOT_RUN no-profile <n> unchecked`.",
                "which is never a pass and does not block the push gate.",
                "  5. When a check in steps 1 to 4 fails or step 4a, step 4b or step 6a stops,",
                "the main agent asks the user and never rewrites history by itself (card I137-C2 (a)).",
                "The whole record (verdicts, read-back results, counts), not only the ID, moves out of the commits;",
                "Each new commit gets the R-REV-9 commit scan before it is made,",
                "No answer lets a push pass while step 4b gives a result other than the two that continue at step 6,",
                "On its own, the main agent gets no objects by any command",
                "\nStep 4b does not find: ",
                "before the scan of step 8, also when the push goes to another host; the user accepted this "
                "residual risk (card I137-C5 (a)).\n"):
            self.assertEqual(text.count(part), 1, part)
        for rule_id in ("R-EXH-3", "R-VER-2", "R-EXH-4"):  # REQ-022 item 2: the push-scan reviewer reads this file
            self.assertNotIn(rule_id, text)
        self.assertLess(text.index("  4a. "), text.index("  4b. "))
        self.assertLess(text.index("  4b. "), text.index("  5. "))

    def test_skills_and_records(self):
        checks = {
            ("skills", "dev-implement", "SKILL.md"): [
                "`python3 -I ${CLAUDE_SKILL_DIR}/../dev-gate/scripts/push_precheck.py pr-records --dry-run <saved "
                "dry-run output> --remote-ids <file with the ID list of R-REV-9 step 6>`\n   alone, not in a pipeline,",
                "exit 0 whose only line is its summary line, or exit 3 with its one\n   `NOT_RUN no-profile` line, continues "
                "at the scan; any other result stops the push."],
            ("skills", "dev-gate", "SKILL.md"): [
                "R-REV-9 push step 4b does not apply to a pushed\n     branch whose pushed and old commits have no "
                "GitHub profile (card\n     I137-C1 (a)): its `NOT_RUN no-profile` is no blocker and never a pass,"],
            ("skills", "dev-core", "SKILL.md"): [
                "For a branch with a GitHub profile, R-REV-9 push step 4b stops a push that adds such records in two "
                "forms (an added line of a new file "
                "under `.dev/<objective-id>/reviews/`, or an added line that names a commit of the open PR or a commit "
                "that the push sends for that branch); it does not find every record, and its exit 0 is no evidence that this rule was kept (DL-056)."],
            ("skills", "dev-core", "deltas.md"): ["| DL-056 | R-EXH-3, R-REV-9 | tighten | Issue #137."],
            ("skills", "dev-plan", "references", "graph-schema.md"): [
                "Once a PR exists, an event whose evidence names a commit of that PR is a\nrecord of its head:"],
            ("docs", "design-proposal.md"): [
                "### D-037 push 前用確定性檢查擋下 PR head 審查紀錄（Issue #137）",
                "### D-037 A deterministic check stops a push of PR-head review records (Issue #137)"],
        }
        for parts, needles in checks.items():
            text = read(*parts)
            for needle in needles:
                with self.subTest(file="/".join(parts)):
                    self.assertEqual(text.count(needle), 1, needle)

    def test_subcommand_names_match(self):
        script = read("skills", "dev-gate", "scripts", "push_precheck.py")
        self.assertIn('for name in ("verify", "pr-records"):', script)
        self.assertIn('P4B = "R-REV-9 step 4b:"', script)


if __name__ == "__main__":
    unittest.main()
