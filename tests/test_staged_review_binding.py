"""Issue #154 (REQ-034, D-042, DL-061): the review that the commit gate uses binds the staged candidate,
no binding command writes the index, and the commit must record the reviewed candidate.

One test class per defect of Issue #154:
- defect 1: the binding asked for `git add -N`, which writes the index;
- defect 2: a review bound to `git diff HEAD` can miss the staged commit candidate.
The text tests pin wording only; they prove nothing about how an agent acts. The Git tests run the
commands that `dev-gate` step 1 names, taken from its text, in temporary repositories only (git config
isolated: GIT_CONFIG_GLOBAL and GIT_CONFIG_SYSTEM are the null device, HOME is a temporary directory)."""

import os
import re
import shlex
import shutil
import subprocess
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GATE = "skills/dev-gate/SKILL.md"
REVIEW = "skills/dev-review/SKILL.md"
REPORT = "skills/dev-review/references/review-report.md"
IMPLEMENT = "skills/dev-implement/SKILL.md"
CONTINUE = "skills/dev-continue/SKILL.md"

STAGED_DIFF = ("git --no-replace-objects diff --cached --no-relative --binary --no-textconv --no-ext-diff "
               "--ignore-submodules=none --submodule=short")
STATUS = "git --no-optional-locks status --porcelain=v1 --untracked-files=all --ignore-submodules=none"


def read(rel):
    with open(os.path.join(ROOT, rel), encoding="utf-8") as handle:
        return handle.read()


def flat(text):
    return re.sub(r"\s+", " ", text)


def gate_step_1():
    """`dev-gate` workflow step 1, flattened: from its first line to step 2."""
    text = read(GATE)
    start = text.index("1. Bind the identity:")
    return flat(text[start:text.index("\n2. ", start)])


def review_step_1():
    text = read(REVIEW)
    start = text.index("1. Fix the review target.")
    return flat(text[start:text.index("\n2. ", start)])


def commit_binding():
    """The sentences of `dev-gate` step 1 that bind a commit: from "Before a commit" to "Also bind"."""
    step = gate_step_1()
    start = step.index("Before a commit,")
    return step[start:step.index("Also bind what the R-REV-9 scan covered", start)]


def commit_check():
    """Step 3 of the `dev-implement` commit order: it compares the commit with the reviewed candidate."""
    text = flat(read(IMPLEMENT))
    start = text.index("3. Pass the `dev-gate` commit gate")
    return text[start:text.index("4. Before the push", start)]


def named_commands(text):
    """Every backtick span of the text that starts with `git `."""
    return [span for span in re.findall(r"`([^`]+)`", text) if span.startswith("git ")]


class GitRepo(unittest.TestCase):
    def setUp(self):
        self.tmp = os.path.realpath(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp)
        home = os.path.join(self.tmp, "home")
        os.mkdir(home)
        env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_") and k != "XDG_CONFIG_HOME"}
        env.update(GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_SYSTEM=os.devnull, GIT_CONFIG_NOSYSTEM="1",
                   HOME=home, LC_ALL="C", TZ="UTC", GIT_AUTHOR_NAME="t", GIT_AUTHOR_EMAIL="t@example.invalid",
                   GIT_COMMITTER_NAME="t", GIT_COMMITTER_EMAIL="t@example.invalid")
        self.env = env
        self.repo = os.path.join(self.tmp, "repo")
        os.mkdir(self.repo)
        self.git("init", "-q")
        self.write("f", "a\n")
        self.git("add", "f")
        self.git("commit", "-q", "-m", "base")

    def git(self, *args):
        p = subprocess.run(["git", *args], cwd=self.repo, env=self.env, capture_output=True)
        if p.returncode != 0:
            self.fail(f"git {args} failed: {p.stderr!r}")
        return p.stdout

    def run_named(self, command):
        """Run a command named in the rule text, split as a shell would split it (it has no quotes)."""
        argv = shlex.split(command)
        self.assertEqual(argv[0], "git")
        return self.git(*argv[1:])

    def write(self, name, text):
        with open(os.path.join(self.repo, name), "w", encoding="utf-8") as handle:
            handle.write(text)

    def index_bytes(self):
        with open(os.path.join(self.repo, ".git", "index"), "rb") as handle:
            return handle.read()

    def objects(self):
        found = []
        for dirpath, _dirs, files in os.walk(os.path.join(self.repo, ".git", "objects")):
            found.extend(os.path.join(dirpath, name) for name in files)
        return sorted(found)

    def stage_then_restore(self):
        """A staged change, and the working file set back to the HEAD content."""
        self.write("f", "b\n")
        self.git("add", "f")
        self.write("f", "a\n")


class IndexWriteDefect1(GitRepo):
    """Defect 1: the binding wrote the index (`git add -N`)."""

    def test_no_rule_or_agent_text_asks_for_intent_to_add(self):
        for folder in ("skills", "agents"):
            for dirpath, _dirs, files in os.walk(os.path.join(ROOT, folder)):
                for name in files:
                    if not name.endswith(".md"):
                        continue
                    rel = os.path.relpath(os.path.join(dirpath, name), ROOT)
                    text = read(rel)
                    self.assertNotIn("add -N", text, rel)
                    self.assertNotIn("intent-to-add", text, rel)

    def test_commit_binding_names_no_index_write(self):
        binding = commit_binding()
        for command in named_commands(binding):
            self.assertNotRegex(command, r"\bgit (?:\S+ )*add\b", command)
        self.assertIn("No binding command writes the index or the working tree", binding)
        self.assertIn(STATUS, binding)
        self.assertIn(STAGED_DIFF, binding)

    def test_binding_commands_leave_the_index_unchanged(self):
        self.write("t", "same\n")
        self.git("add", "t")
        self.git("commit", "-q", "-m", "t")
        self.stage_then_restore()
        self.write("u", "new\n")
        os.utime(os.path.join(self.repo, "f"), (1, 1))  # stat-dirty: the index entry and the file disagree
        os.utime(os.path.join(self.repo, "t"), (1, 1))  # stat-dirty, same content: a refresh would rewrite its entry
        before = self.index_bytes()  # taken first: a plain `git status` would refresh the index
        status_before = self.git("--no-optional-locks", "status", "--porcelain=v1", "--untracked-files=all")
        commands = named_commands(commit_binding())
        self.assertTrue(commands)
        for command in commands:
            self.run_named(command)
        self.assertEqual(self.index_bytes(), before)
        self.assertEqual(self.git("--no-optional-locks", "status", "--porcelain=v1", "--untracked-files=all"),
                         status_before)
        self.assertIn(b"?? u", status_before)
        self.git("status")  # sensitivity: a plain `git status` refreshes the index and changes its bytes
        self.assertNotEqual(self.index_bytes(), before)

    def test_reviewer_reads_without_staging(self):
        step = review_step_1()
        self.assertIn("Apart from staging the commit content, nobody stages a file or changes the working tree to "
                      "bind or read a target", step)
        self.assertIn("`git --no-replace-objects show <blob ID>`", step)
        self.assertIn("`[0-9a-f]{40}` or `[0-9a-f]{64}`", step)
        self.assertIn("an untracked file with Read", step)
        self.assertNotIn("git show :", step)
        self.stage_then_restore()
        self.write("u", "new\n")
        before = self.index_bytes()
        raw = "git --no-replace-objects diff --cached --raw --no-abbrev --no-relative --ignore-submodules=none"
        self.assertIn(f"`{raw}` gives for it", step)
        blob = self.run_named(raw).decode().split()[3]
        self.assertRegex(blob, r"^(?:[0-9a-f]{40}|[0-9a-f]{64})$")
        self.assertEqual(self.run_named("git --no-replace-objects show " + blob), b"b\n")  # the staged form, not the working-tree copy
        self.assertEqual(self.index_bytes(), before)

    def test_report_template_asks_no_command_outside_the_reviewer_list(self):
        report = read(REPORT)
        self.assertNotIn("git add", report)
        line = next(item for item in report.splitlines() if item.startswith("- Diff identity"))
        self.assertIn("the main agent fills it in from the commands that it ran, with their exit-status check; "
                      "the reviewer leaves it empty", line)

    def test_working_tree_identity_command_writes_nothing(self):
        line = next(item for item in read(REPORT).splitlines() if item.startswith("- Diff identity"))
        self.assertIn("`git ls-files --others --exclude-standard | git hash-object --no-filters --stdin-paths`", line)
        self.assertIn("when it fails, for example on an untracked nested repository or a dangling symbolic link, this "
                      "identity is `NOT_RUN` and the record says so, and nobody stages a file to get it", line)
        self.write("u", "new\n")
        marker = os.path.join(self.tmp, "marker")
        with open(os.path.join(self.repo, ".git", "info", "attributes"), "w", encoding="utf-8") as handle:
            handle.write("u filter=mark\n")
        self.git("config", "filter.mark.clean", "touch " + shlex.quote(marker) + "; cat")
        before, objects = self.index_bytes(), self.objects()
        listed = self.git("ls-files", "--others", "--exclude-standard")

        def hash_listed(*options):
            p = subprocess.run(["git", "hash-object", *options, "--stdin-paths"], cwd=self.repo, env=self.env,
                               input=listed, capture_output=True)
            self.assertEqual(p.returncode, 0, p.stderr)
            return p.stdout.split()

        self.assertEqual(hash_listed("--no-filters"), [self.git("hash-object", "--no-filters", "u").strip()])
        self.assertEqual((self.index_bytes(), self.objects()), (before, objects))
        self.assertFalse(os.path.exists(marker))  # no filter ran
        hash_listed()  # sensitivity: without `--no-filters` the clean filter runs
        self.assertTrue(os.path.exists(marker))


class MissedCandidateDefect2(GitRepo):
    """Defect 2: a review bound to `git diff HEAD` can miss the staged commit candidate."""

    def test_staged_diff_shows_what_git_diff_head_misses(self):
        self.stage_then_restore()
        self.assertEqual(self.git("diff", "HEAD", "--binary"), b"")
        staged = self.run_named(STAGED_DIFF)
        self.assertIn(b"+b", staged)

    def test_gate_binds_the_staged_candidate(self):
        binding = commit_binding()
        self.assertIn("bind the staged candidate instead", binding)
        self.assertIn("The current review for the exact diff is a review of this staged hash", binding)
        self.assertNotIn("git diff HEAD", binding)
        self.assertNotIn("bind the working tree", gate_step_1())
        self.assertIn("for a commit, the same staged hash and the author, committer and message", gate_step_1())
        self.assertIn("with the exit-status check of CB-4 (a failed or missing command makes the binding `NOT_RUN`)",
                      binding)

    def test_review_binds_the_staged_candidate_before_and_after(self):
        step = review_step_1()
        self.assertIn("A review that the commit gate uses has the staged candidate as its target", step)
        self.assertIn("The main agent takes the staged hash and the CB-4 values, each with its exit-status check, "
                      "before and after the review (a resume included)", step)
        self.assertIn("when the staged hash differs, the review is not a review of the candidate: report it and keep "
                      "its record (R-REV-6)", step)

    def check_commit(self, bound, reviewed):
        """The check of the `dev-implement` commit order, run with the commands that its text names."""
        step = commit_check()
        new_id, read_back, quiet = named_commands(step)
        self.assertEqual(new_id, "git --no-replace-objects rev-parse --verify HEAD")
        self.assertEqual(read_back, "git --no-replace-objects cat-file commit <new commit ID>")
        self.assertEqual(quiet, "git --no-replace-objects diff --cached --quiet --no-relative --no-ext-diff "
                                "--no-textconv --ignore-submodules=none --submodule=short <new commit ID>")
        self.assertIn("(i) The commit header (the lines of the read-back before its first empty line) has one "
                      "`parent` line, and it names the pre-commit HEAD that `dev-gate` step 1 bound.", step)
        self.assertIn("exits 0. Exit 1 is a difference, and any other exit code is a failure of the check; the "
                      "record says which of the two it was.", step)
        self.assertIn("(iii) The staged-diff command of `dev-gate` step 1, with the pre-commit HEAD that `dev-gate` "
                      "step 1 bound as its last argument, gives the reviewed staged hash, with the exit-status check "
                      "of CB-4.", step)
        self.assertIn("Otherwise, or when a check does not run, the commit is a new candidate: no push before its "
                      "review and scan.", step)
        commit = self.run_named(new_id).strip().decode()
        self.assertRegex(commit, r"^(?:[0-9a-f]{40}|[0-9a-f]{64})$")
        header = self.run_named(read_back.replace("<new commit ID>", commit)).split(b"\n\n", 1)[0]
        parents = [line for line in header.splitlines() if line.startswith(b"parent ")]
        argv = shlex.split(quiet.replace("<new commit ID>", commit))
        self.assertEqual(argv[0], "git")
        p = subprocess.run(argv, cwd=self.repo, env=self.env, capture_output=True)
        self.assertIn(p.returncode, (0, 1), p.stderr)  # any other code is a failure of the check, not a result
        return (parents == [b"parent " + bound] and p.returncode == 0
                and self.run_named(STAGED_DIFF + " " + bound.decode()) == reviewed)

    def stage_gitlink_move(self):
        """A gitlink `sub` staged to move from commit A to commit B of a nested repository, a staged change of `f`,
        and `diff.ignoreSubmodules all`. Returns the bound HEAD and the reviewed staged diff."""
        self.git("init", "-q", "sub")
        ids = []
        for text in ("A\n", "B\n"):
            self.write("sub/s", text)
            self.git("-C", "sub", "add", "s")
            self.git("-C", "sub", "commit", "-q", "-m", text.strip())
            ids.append(self.git("-C", "sub", "rev-parse", "HEAD").strip().decode())
        self.git("update-index", "--add", "--cacheinfo", f"160000,{ids[0]},sub")
        self.git("commit", "-q", "-m", "sub at A")
        bound = self.git("rev-parse", "HEAD").strip()
        self.git("update-index", "--cacheinfo", f"160000,{ids[1]},sub")
        self.write("f", "b\n")
        self.git("add", "f")
        self.git("config", "diff.ignoreSubmodules", "all")
        reviewed = self.run_named(STAGED_DIFF)
        self.assertIn(f"+Subproject commit {ids[1]}".encode(), reviewed)  # the candidate holds the gitlink move
        return bound, reviewed

    def test_commit_records_the_reviewed_candidate(self):
        self.write("f", "b\n")
        self.git("add", "f")
        self.write("g", "unstaged\n")
        self.git("add", "g")
        self.git("commit", "-q", "-m", "g")
        self.write("g", "changed\n")  # an unstaged change that is not in the candidate
        bound = self.git("rev-parse", "HEAD").strip()
        self.write("f", "c\n")
        self.git("add", "f")
        reviewed = self.run_named(STAGED_DIFF)
        self.git("commit", "-q", "-m", "plain")
        self.assertTrue(self.check_commit(bound, reviewed))

    def test_commit_with_other_content_fails_the_check(self):
        bound = self.git("rev-parse", "HEAD").strip()
        self.write("f", "b\n")
        self.git("add", "f")
        reviewed = self.run_named(STAGED_DIFF)
        self.write("f", "c\n")  # an unstaged change; `commit -a` records it
        self.git("commit", "-q", "-a", "-m", "all")
        self.assertFalse(self.check_commit(bound, reviewed))

    def test_path_commit_that_leaves_a_staged_gitlink_out_fails_the_check(self):
        bound, reviewed = self.stage_gitlink_move()
        self.git("commit", "-q", "-m", "x", "--", "f")  # records `f` only; the gitlink move stays staged
        old = subprocess.run(["git", "--no-replace-objects", "diff", "--cached", "--quiet", "HEAD"], cwd=self.repo,
                             env=self.env, capture_output=True)
        self.assertEqual(old.returncode, 0, old.stderr)  # sensitivity: without the flags, the configuration hides it
        self.assertFalse(self.check_commit(bound, reviewed))

    def test_plain_commit_of_a_staged_gitlink_passes_the_check(self):
        bound, reviewed = self.stage_gitlink_move()
        self.git("commit", "-q", "-m", "x")
        self.assertTrue(self.check_commit(bound, reviewed))

    def test_parent_line_in_the_message_body_does_not_change_the_parent_check(self):
        bound = self.git("rev-parse", "HEAD").strip()
        self.write("f", "b\n")
        self.git("add", "f")
        reviewed = self.run_named(STAGED_DIFF)
        body = b"parent " + bound
        self.git("commit", "-q", "-m", "x", "-m", body.decode())
        self.assertTrue(self.check_commit(bound, reviewed))  # the body line is not a second `parent` line
        self.git("checkout", "-q", "--orphan", "root")
        self.git("commit", "-q", "-m", "x", "-m", body.decode())  # a root commit: no `parent` line in its header
        self.assertIn(b"\n\n" + body + b"\n", self.git("cat-file", "commit", "HEAD"))  # sensitivity: the body has it
        self.assertFalse(self.check_commit(bound, reviewed))

    def test_checkpoint_commit_names_the_check_after_the_commit(self):
        self.assertIn("Every commit rule still applies: the `dev-gate` commit gate, the R-REV-9 scan before the commit, "
                      "the check after it (`dev-implement` commit order step 3)", flat(read(CONTINUE)))
        self.assertTrue(commit_check().startswith("3. Pass the `dev-gate` commit gate"))

    def test_report_names_the_staged_candidate(self):
        report = read(REPORT)
        target = next(item for item in report.splitlines() if item.startswith("- Target:"))
        self.assertIn("the staged candidate at <HEAD> (the unstaged changes and untracked files that are not in it",
                      target)
        identity = next(item for item in report.splitlines() if item.startswith("- Diff identity"))
        self.assertIn("for a staged candidate, sha256 of the staged diff of `dev-gate` step 1", identity)
        self.assertNotIn("git diff HEAD", identity)


if __name__ == "__main__":
    unittest.main()
