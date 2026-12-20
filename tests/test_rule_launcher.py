"""REQ-036. Check the shipped Bash text, installation and local read boundaries."""
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import shlex
import shutil
import stat
import subprocess
import tempfile
import unittest
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
CORE = ROOT / "skills/dev-core"
TOOL = CORE / "scripts/project_rules.py"
INSTALL = CORE / "scripts/install_project_rules.py"
PYTHON = ["/usr/bin/python3", "-I", "-S", "-B"]
GIT = "/usr/bin/git"


def output(cmd, cwd, env, ok=True):
    run = subprocess.run(cmd, cwd=cwd, env=env, capture_output=True, timeout=30)
    if (run.returncode == 0) != ok:
        raise AssertionError((run.returncode, run.stdout[:200], run.stderr[:200]))
    return run.stdout


class Pins(unittest.TestCase):
    def test_pin_must_be_unique_and_inside_acceptance(self):
        text = (CORE / "references/reviewer-acceptance.md").read_text(encoding="utf-8")
        pin, = (s for s in text.splitlines() if s.startswith("Project rule pin:"))
        for path in (TOOL, INSTALL, ROOT / "scripts/check_pack.py"):
            spec = importlib.util.spec_from_file_location(path.stem, path)
            mod = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(mod)
            self.assertEqual(mod.accepted_pin(text), pin.split()[4])
            for changed in (text + pin, text.replace(pin, "") + pin, text.replace("## The record", ""),
                            text.replace(pin, "## Extra\n" + pin), text.replace(pin, "")):
                with self.subTest(file=path.name), self.assertRaises(ValueError):
                    mod.accepted_pin(changed)

    def test_changed_agent_block_or_pin_fails_pack_check(self):
        spec = importlib.util.spec_from_file_location("check_pack", ROOT / "scripts/check_pack.py")
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for rel in ("agents/dev-reviewer.md", "agents/dev-security-reviewer.md",
                        "skills/dev-core/references/reviewer-acceptance.md",
                        "skills/dev-review/references/project-rules.md", "skills/dev-core/scripts/project_rules.py"):
                (root / rel).parent.mkdir(parents=True, exist_ok=True)
                shutil.copy(ROOT / rel, root / rel)
            self.assertEqual(mod.project_rule_errors(root), [])
            agent = root / "agents/dev-reviewer.md"
            original = agent.read_text()
            for changed in (original.replace("check|show", "check|show|gather"),
                            original.replace("Project rule pin: sha1 ", "Project rule pin: sha1 0"),
                            original + "project_rules.py"):
                agent.write_text(changed)
                self.assertTrue(mod.project_rule_errors(root))

    def test_records_exclude_private_project_rule_inputs(self):
        report = ROOT / "skills/dev-review/references/review-report.md"
        self.assertIn("digest comparison (match, mismatch or not checked)", report.read_text())
        for rel in ("skills/dev-review/references/project-rules.md", "skills/dev-deliver/references/task-brief.md",
                    "agents/dev-reviewer.md", "agents/dev-security-reviewer.md", "skills/dev-review/references/review-report.md"):
            text = " ".join((ROOT / rel).read_text().split())
            self.assertIn("Omit list and row digests, host paths, encoded host paths and the entire top row", text)

    def test_project_rule_policy_is_bound(self):
        self.assertIn("does not gather project rules", (ROOT / "skills/dev-retro/SKILL.md").read_text())
        core = (CORE / "SKILL.md").read_text()
        self.assertIn("not by itself a Core blocker", core)
        self.assertIn("R-REV-9 scans never use project rules", core)
        self.assertIn("A reproducible rule violation affects a requirement", core)
        for name in ("dev-reviewer", "dev-security-reviewer"):
            agent = (ROOT / "agents" / (name + ".md")).read_text()
            for phrase in ("Never in an R-REV-9 scan", "only your brief sets policy",
                           "only add criteria", "never from a brief", "never install"):
                self.assertIn(phrase.lower(), agent.lower())


class Launch(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        self.env = dict(PATH="/usr/bin:/bin", TMPDIR=tempfile.gettempdir(), LC_ALL="C")
        self.repo = self.root / "subject"
        self.repo.mkdir()
        self.git("init", "-q", "-b", "topic", "--object-format=sha1")
        (self.repo / "AGENTS.md").write_text("keep the rule", encoding="utf-8")
        self.git("add", "-f", "AGENTS.md")
        self.git("-c", "user.name=Test", "-c", "user.email=test@example.invalid", "commit", "-qm", "base")
        self.target = self.git("rev-parse", "HEAD").strip().decode()
        (self.repo / "change").write_text("review", encoding="utf-8")
        self.tool_root = self.root / "tools"
        self.tool_root.mkdir(mode=0o700)
        self.pin = self.git("hash-object", "--no-filters", "--", str(TOOL)).strip().decode()
        self.entry = self.tool_root / self.pin / TOOL.name
        self.install()
        agent = (ROOT / "agents/dev-reviewer.md").read_text(encoding="utf-8")
        self.launch = agent.split("<!-- BEGIN PROJECT RULE COMMANDS -->")[1].split("```bash\n")[1].split("```")[0]
        self.options = ["--namespace", "commit", "--target", self.target, "--mode", "work"]

    def git(self, *args):
        return output([GIT, *args], self.repo, dict(self.env, HOME=str(self.root),
                                                   GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1"))

    def install(self, ok=True):
        return output(PYTHON + [str(INSTALL), str(self.tool_root)], self.root, self.env, ok)

    def run_tool(self, *more, ok=True, env=None):
        return output(PYTHON + [str(self.entry), "gather", "--expect-blob", self.pin,
                               *self.options, *more], self.repo, env or self.env, ok)

    def shell(self, *args, env=None, ok=True, shell="/bin/bash"):
        flags = ["-f"] if shell == "/bin/zsh" else ["--norc", "--noprofile"]
        return output([shell, *flags, "-c",
                       self.launch + '\nproject_rule_read "$@"', "fixture", *args],
                      self.repo, env or self.env, ok)

    def test_main_launcher_from_subdirectory_and_partial_install(self):
        main = (ROOT / "skills/dev-review/references/project-rules.md").read_text()
        self.launch = main.split("```bash\n")[1].split("```")[0]
        self.assertNotIn("../../agents/", main)
        top = self.repo
        self.repo = top / "sub folder"
        self.repo.mkdir()
        result = self.shell(str(self.tool_root), "installed", "gather", *self.options)
        self.assertIn(b"PREFLIGHT PASS", result)
        self.assertEqual(self.shell(str(self.tool_root), "installed", "check", ok=False), b"STOP ACTION\n")
        interrupted = self.entry.rename(self.entry.with_name("interrupted"))
        self.assertEqual(self.install(ok=False), b"STOP INSTALL\n")
        self.assertFalse(self.entry.exists())
        self.assertEqual(interrupted.read_bytes(), TOOL.read_bytes())
        interrupted.rename(self.entry.with_name(".project_rules-12345678"))
        self.install()
        self.assertEqual(self.entry.read_bytes(), TOOL.read_bytes())
        self.assertTrue(self.entry.with_name(".project_rules-12345678").exists())
        alias = self.root / "alias"
        alias.symlink_to(self.tool_root, target_is_directory=True)
        self.assertEqual(self.shell(str(alias), "installed", "gather", *self.options, ok=False),
                         b"STOP LOCATION\n")

    def test_no_agent_can_infer_installation_authority(self):
        guide = " ".join((ROOT / "skills/dev-review/references/project-rules.md").read_text().split())
        self.assertIn("explicitly authorize the main agent for the exact pin and absolute private root", guide)
        self.assertIn("Check the user's own words and the destination first", guide)
        self.assertIn("Reviewers never install", guide)
        self.assertIn("Only the user can accept", guide)
        # The program cannot infer consent. It must not take an agent's
        # claimed consent, a selected version or a pin override as input.
        other = self.root / "empty"
        other.mkdir(mode=0o700)
        for option in ("--authorized", "--version", "--pin"):
            result = output(PYTHON + [str(INSTALL), str(other), option, self.pin],
                            self.repo, self.env, ok=False)
            self.assertEqual(result, b"STOP INSTALL\n")
            self.assertEqual(list(other.iterdir()), [])

    def test_fixed_search_and_agent_pin(self):
        fake = self.root / "private-bin"
        fake.mkdir()
        for name in ("python3", "git"):
            program = fake / name
            program.write_text('#!/bin/sh\nexit 97\n')
            program.chmod(0o700)
        env = dict(self.env, PATH=str(fake) + ":/usr/bin:/bin")
        digest = json.loads(self.run_tool().splitlines()[1][5:])["digest"]
        args = [str(self.tool_root), "installed", "check", *self.options,
                "--top-hex", os.fsencode(self.repo).hex(), "--digest", digest]
        self.assertIn(b"PREFLIGHT PASS", self.shell(*args, env=env))
        wrong = "0" * 40
        self.launch = self.launch.replace("pin=" + self.pin, "pin=" + wrong)
        version = self.tool_root / wrong
        version.mkdir(mode=0o700)
        shutil.copy(self.entry, version / TOOL.name)
        self.assertEqual(self.shell(*args, ok=False), b"STOP PIN\n")
        self.assertEqual(output(PYTHON + [str(self.entry), "gather", "--expect-blob", wrong,
                                         *self.options], self.repo, self.env, ok=False), b"STOP PIN\n")

    def test_missing_git_capability_no_retry_without_flag(self):
        from unittest.mock import patch
        spec = importlib.util.spec_from_file_location("rules", TOOL)
        rules = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(rules)
        repo = rules.Repository.__new__(rules.Repository)
        repo.git, repo.env, repo.root = Path(GIT), self.env, self.repo
        unsupported = subprocess.CompletedProcess([], 129, b"", b"unknown option")
        with patch.object(rules.subprocess, "run", return_value=unsupported) as call:
            with self.assertRaisesRegex(rules.Stop, "^GIT$"):
                repo.run("rev-parse", "--show-toplevel")
            call.assert_called_once()
            self.assertIn("--no-lazy-fetch", call.call_args.args[0])

    def test_worktree_case_variant_does_not_bypass_location(self):
        # Use the same on-disk identity on insensitive volumes. On sensitive
        # volumes the alias is absent and must not resolve as the worktree.
        alias = self.repo.with_name(self.repo.name.upper())
        folder = self.repo / self.pin
        folder.mkdir(mode=0o700)
        shutil.copy(self.entry, folder / TOOL.name)
        if alias.exists():
            self.assertTrue(alias.samefile(self.repo))
            self.entry = alias / self.pin / TOOL.name
            self.assertEqual(self.run_tool(ok=False), b"STOP LOCATION\n")
        else:
            alias.mkdir()
            self.assertFalse(alias.samefile(self.repo))
            self.entry = folder / TOOL.name
            self.assertEqual(self.run_tool(ok=False), b"STOP LOCATION\n")

    def test_host_shells_use_exact_launchers_and_stop_on_environment_failure(self):
        meta = json.loads(self.run_tool().splitlines()[1][5:])
        main = (ROOT / "skills/dev-review/references/project-rules.md").read_text().split("```bash\n")[1].split("```")[0]
        reviewer = self.launch
        marker = self.repo / "startup-ran"
        startup = self.root / "startup.sh"
        startup.write_text(": > startup-ran\n")
        # Export after the host starts to isolate the launcher's child Bash.
        prefix = "export BASH_ENV=" + shlex.quote(str(startup)) + "\n"
        for shell in ("/bin/bash", "/bin/zsh"):
            if not Path(shell).is_file():
                continue
            for action, block in (("gather", main), ("check", reviewer)):
                with self.subTest(shell=shell, action=action):
                    args = [str(self.tool_root), "installed", action, *self.options]
                    if action == "check":
                        args.extend(["--top-hex", os.fsencode(self.repo).hex(), "--digest", meta["digest"]])
                    self.launch = prefix + block
                    bad = dict(self.env, GIT_DIR="private")
                    self.assertEqual(self.shell(*args, env=bad, shell=shell, ok=False), b"STOP GIT_ENV\n")
                    good = dict(self.env, GIT_EDITOR="unused", NOTE="first\nGIT_DIR=example")
                    self.assertIn(b"PREFLIGHT PASS", self.shell(*args, env=good, shell=shell))
                    self.assertFalse(marker.exists())
                    self.launch = block.replace("builtin compgen -e", "exit 1")
                    self.assertNotEqual(self.launch, block)
                    self.assertEqual(self.shell(*args, shell=shell, ok=False), b"STOP GIT_ENV\n")

    def test_real_launcher_and_environment(self):
        meta = json.loads(self.run_tool().splitlines()[1][5:])
        args = [str(self.tool_root), "installed", "check", *self.options,
                "--top-hex", str(self.repo).encode().hex(), "--digest", meta["digest"]]
        self.assertTrue(self.shell(*args, env=dict(self.env, GIT_EDITOR="unused")).startswith(b"PREFLIGHT PASS\n"))
        self.assertEqual(self.shell(*args, env=dict(self.env, GIT_CONFIG_COUNT="private"),
                                    ok=False), b"STOP GIT_ENV\n")
        for variable in ("GIT_INDEX_FILE", "GIT_WORK_TREE", "GIT_DIR", "GIT_CONFIG_PARAMETERS",
                         "GIT_SHALLOW_FILE", "GIT_EXTERNAL_DIFF", "GIT_OBJECT_DIRECTORY"):
            env = dict(self.env, **{variable: "private"})
            self.assertEqual(self.shell(*args, env=env, ok=False), b"STOP GIT_ENV\n")
            self.assertEqual(self.run_tool(env=env, ok=False), b"STOP GIT_ENV\n")
        for invalid in ("A" * 64, "a" * 63, "'" + "b" * 63):
            self.assertEqual(self.shell(*args[:-1], invalid, ok=False), b"STOP ARGS\n")
        self.assertEqual(self.shell(*args[:-3], "ab" * 4097, *args[-2:], ok=False), b"STOP HEX\n")
        self.assertEqual(self.shell(*args[:2], "gather", ok=False), b"STOP ACTION\n")
        self.assertEqual(self.shell("/../unsafe", *args[1:], ok=False), b"STOP ROOT\n")
        self.entry.chmod(0o600)
        self.entry.write_text("not a tool")
        self.assertEqual(self.shell(*args, ok=False), b"STOP PIN\n")

    def test_install_is_exclusive_and_does_not_accept(self):
        inode = self.entry.stat().st_ino
        self.assertEqual(self.entry.stat().st_mode & 0o777, 0o400)
        self.assertEqual(self.entry.read_bytes(), TOOL.read_bytes())
        self.assertEqual(self.install(), f"VERIFIED {self.pin}\n".encode())
        self.assertEqual(inode, self.entry.stat().st_ino)
        self.assertEqual(list(self.entry.parent.iterdir()), [self.entry])
        self.entry.chmod(0o600)
        self.entry.write_bytes(b"other")
        self.entry.chmod(0o400)
        self.assertEqual(self.install(ok=False), b"STOP INSTALL\n")
        self.assertEqual(self.entry.read_bytes(), b"other")
        self.assertFalse((self.root / ".claude").exists())

    def test_cache_copy_and_merge_base_pin(self):
        cache = self.root / "cache"
        self.entry = cache / TOOL.relative_to(ROOT)
        self.entry.parent.mkdir(parents=True)
        shutil.copy(TOOL, self.entry)
        result = self.run_tool()
        digest = json.loads(result.splitlines()[1][5:])["digest"]
        self.assertIn(b"PREFLIGHT PASS", self.shell(str(cache), "cache", "check", *self.options,
                                                   "--top-hex", os.fsencode(self.repo).hex(), "--digest", digest))
        package = self.repo / ".claude-plugin"
        package.mkdir()
        (package / "plugin.json").write_text('{"name":"dev-skills"}')
        self.git("add", "-f", ".claude-plugin/plugin.json")
        self.git("-c", "user.name=Test", "-c", "user.email=test@example.invalid", "commit", "-qm", "pack")
        self.options[3] = self.git("rev-parse", "HEAD").strip().decode()
        self.assertEqual(self.run_tool(ok=False), b"STOP PACK\n")

    def test_pack_structure_requires_matching_manifest_and_pin(self):
        def checkpoint():
            self.git("add", "-f", ".")
            self.git("-c", "user.name=Test", "-c", "user.email=test@example.invalid", "commit", "-qm", "pack")
            self.options[3] = self.git("rev-parse", "HEAD").strip().decode()
        for path in ("agents/dev-reviewer.md", "agents/dev-security-reviewer.md", "skills/dev-core/SKILL.md"):
            (self.repo / path).parent.mkdir(parents=True, exist_ok=True)
            (self.repo / path).write_text("fixture")
        checkpoint()
        self.assertEqual(self.run_tool(ok=False), b"STOP PACK\n")
        for source in (TOOL, CORE / "references/reviewer-acceptance.md"):
            dest = self.repo / source.relative_to(ROOT)
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(source, dest)
        checkpoint()
        self.assertIn(b"PREFLIGHT PASS", self.run_tool())
        (self.repo / TOOL.relative_to(ROOT)).write_text("different")
        checkpoint()
        self.assertEqual(self.run_tool(ok=False), b"STOP PACK\n")
        manifest = self.repo / ".claude-plugin/plugin.json"
        manifest.parent.mkdir()
        manifest.write_text('{"name":"other"}')
        checkpoint()
        self.assertEqual(self.run_tool(ok=False), b"STOP MANIFEST\n")

    def test_writable_host_path_and_nonprivate_temp_directory_stop(self):
        spec = importlib.util.spec_from_file_location("project_rules", TOOL)
        tool = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(tool)
        with self.assertRaisesRegex(tool.Stop, "^HOST$"):
            tool.host_path(self.root)
        with mock.patch.object(tool.sys, "platform", "darwin"), mock.patch.dict(
                os.environ, {"TMPDIR": str(self.tool_root)}, clear=True):
            self.tool_root.chmod(0o755)
            with self.assertRaisesRegex(tool.Stop, "^TMPDIR$"):
                tool.git_environment()

    def test_sticky_exception_only_for_directories_above_install_root(self):
        spec = importlib.util.spec_from_file_location("project_rules", TOOL)
        tool = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(tool)
        original = Path.stat
        for writable in (self.entry, self.entry.parent, self.tool_root, self.root):
            def sticky(node, *args, **kwargs):
                info = original(node, *args, **kwargs)
                if node != writable:
                    return info
                return mock.Mock(st_uid=0, st_mode=info.st_mode | stat.S_ISVTX | 0o002)
            with self.subTest(node=writable.name), mock.patch.object(Path, "stat", sticky):
                if writable == self.root:
                    self.assertEqual(tool.trusted_entry(self.entry, self.pin), self.tool_root)
                else:
                    with self.assertRaisesRegex(tool.Stop, "^OWNER$"):
                        tool.trusted_entry(self.entry, self.pin)

    def test_copy_in_another_worktree_stops(self):
        other = self.root / "linked"
        self.git("worktree", "add", "--detach", "-q", str(other), "HEAD")
        folder = other / self.pin
        folder.mkdir(mode=0o700)
        self.entry = Path(shutil.copy(self.entry, folder / TOOL.name))
        self.assertEqual(self.run_tool(ok=False), b"STOP LOCATION\n")

    def test_read_keeps_index_objects_and_worktree_unchanged(self):
        meta = self.repo / ".git"
        sentinel = self.root / "marker"
        marker = self.root / "invoked"
        sentinel.write_text('#!/bin/sh\n: > ' + shlex.quote(str(marker)) + '\nexit 1\n')
        sentinel.chmod(0o700)
        (self.repo / ".gitattributes").write_text("* filter=custom diff=custom\n")
        for setting in ("core.fsmonitor", "diff.external", "diff.custom.textconv", "filter.custom.clean",
                        "filter.custom.process", "gpg.program", "core.pager"):
            self.git("config", setting, str(sentinel))
        self.git("config", "log.showSignature", "true")
        self.git("config", "core.hooksPath", str(self.root))
        (self.root / "post-index-change").symlink_to(sentinel)

        output([str(self.root / "post-index-change")], self.repo, self.env, ok=False)
        self.assertTrue(marker.is_file())
        marker.unlink()

        def snapshot():
            return {p.relative_to(self.repo): hashlib.sha256(p.read_bytes()).digest()
                    for p in self.repo.rglob("*") if p.is_file()}

        before = snapshot()
        self.assertIn(Path(".git/index"), before)
        self.assertIn(b"PREFLIGHT PASS", self.run_tool())
        self.assertFalse(marker.exists())
        self.assertEqual(before, snapshot())
        oid = hashlib.sha1(b"blob 13\0keep the rule").hexdigest()
        obj = meta / "objects" / oid[:2] / oid[2:]
        self.assertTrue(obj.is_file(), oid)
        obj.rename(self.root / "held-blob")
        self.git("config", "remote.origin.promisor", "true")
        self.git("config", "remote.origin.url", str(self.root / "missing-origin"))
        before = snapshot()
        self.assertRegex(self.run_tool(ok=False), b"^STOP ")
        self.assertFalse(marker.exists())
        self.assertEqual(before, snapshot())


if __name__ == "__main__":
    unittest.main()
