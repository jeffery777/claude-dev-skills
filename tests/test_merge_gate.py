"""Exercise the installed merge gate on disposable inputs. No real user records or network."""

import hashlib
import json
import os
import runpy
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock, patch

SKILLS = Path(__file__).resolve().parents[1] / "skills"
SESSION = "abcdeabc-1234-1234-1234-123456789012"
A, B, C = "1"*17, "2"*17, "3"*17


class MergeGate(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.home = Path(temp.name).resolve()
        self.repo = self.home / "repo"
        self.repo.mkdir()
        self.env = {"HOME": str(self.home), "TMPDIR": str(self.home),
                        "GIT_CONFIG_NOSYSTEM": "1", "GIT_CONFIG_GLOBAL": os.devnull,
                        "PATH": str(self.home)+os.pathsep+os.environ["PATH"],
                        "CLAUDE_CODE_SESSION_ID": SESSION}
        self.folder = self.home / ".claude/projects/project" / SESSION / "subagents"
        self.folder.mkdir(parents=True)
        for name in ("dev-gate/scripts/merge_gate.py", "dev-gate/scripts/platform_profile.py",
                     "dev-core/scripts/model_effort_readback.py", "dev-core/model-config.json",
                     "dev-core/scripts/reviewer_acceptance.py"):
            dst = self.home / "skills" / name
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(SKILLS / name, dst)
        self.script = self.home / "skills/dev-gate/scripts/merge_gate.py"
        self.git("init", "-q")
        self.commit("base")
        self.base = self.git("rev-parse", "HEAD")
        self.commit("head")
        self.head = self.git("rev-parse", "HEAD")
        self.configure()

    def commit(self, name):
        self.git("-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
                 "commit", "-q", "--allow-empty", "-m", name)

    def configure(self):
        common = (self.repo / self.git("rev-parse", "--git-common-dir")).resolve()
        key = hashlib.sha256(f"{common}\0{common.stat().st_ino}".encode()).hexdigest()
        self.record = self.home / ".claude/dev-skills/reviewer-acceptance" / (key+".json")
        self.record.parent.mkdir(parents=True)
        self.record.write_text(json.dumps({"version": 5, "decision": "synthetic", "date": "fixture"}))
        self.identity = ["--repo", "example/project", "--pr", "173", "--base", self.base,
                         "--head", self.head]
        gh = self.home / "gh"
        gh.write_text("#!/bin/sh\nprintf '%s\n' '" + json.dumps(
            {"baseRefOid": self.base, "headRefOid": self.head, "statusCheckRollup": []}) + "'\n")
        gh.chmod(0o700)
        self.restart()

    def restart(self):
        if self.identity[1] == "example/project":
            self.case = self.call("start", *self.identity, "--security", "exempt", "--reason", "fixture")["case"]
        else:
            self.case = self.call("start", *self.identity, "--security", "required")["case"]
            self.complete("security", "6"*17)

    def git(self, *args):
        return subprocess.check_output(["git", *args], cwd=self.repo, env=self.env, text=True).strip()

    def call(self, *args, failure=None):
        proc = subprocess.run([sys.executable, "-IB", self.script, *args], env=self.env,
                              cwd=self.repo, capture_output=True, check=False, text=True, timeout=30)
        self.assertEqual(proc.returncode, int(bool(failure)), (args, proc.stdout, proc.stderr))
        data = json.loads(proc.stdout)
        if failure:
            self.assertEqual(data["gate"], "BLOCKED")
            if isinstance(failure, tuple):
                self.assertIn(data["reason"], failure)
            else:
                self.assertIn(failure, data["reason"])
        return data

    def begin(self, role, *extra, **kw):
        return self.call("begin", self.case, role, "--model", "opus", "--effort", "xhigh", *extra, **kw).get("ticket")

    def emit(self, agent, effort="xhigh", model="claude-opus-5-5"):
        path = self.folder / ("agent-"+agent+".jsonl")
        with path.open("a") as stream:
            print(json.dumps({"type": "assistant", "isSidechain": True, "agentId": agent, "sessionId": self.env["CLAUDE_CODE_SESSION_ID"],
                                  "message": {"model": model}, "effort": effort}), file=stream)

    def finish(self, role, agent, ticket, status="PASSED", notification=None,
               findings=None, scan=None, target=None, raw=None, **kw):
        path = self.home / ticket
        if findings is None:
            findings = [["F-1", "MUST-FIX"]] if status == "FINDINGS" else []
        result = {"ticket": ticket, "target": target or f"{self.base}..{self.head}", "status": status,
                  "scan": scan or ("NOT_APPLICABLE" if role == "review" else "PASSED"), "findings": findings}
        path.write_text(raw if raw is not None else "GATE-RESULT: " + json.dumps(result) + "\n")
        return self.call("finish", self.case, role, "--ticket", ticket, "--agent", agent,
                         "--notification", notification or agent, "--report", path, **kw)

    def decide(self, *extra, **kw):
        return self.call("decide", self.case, *self.identity, "--content", "passed", *extra, **kw)

    def complete(self, role, agent, status="PASSED"):
        token = self.begin(role)
        self.emit(agent)
        return self.finish(role, agent, token, status)

    def test_skip_entire_verification(self):
        self.decide(failure="missing review verification")
        self.complete("review", A)
        self.decide(failure="missing review verification")

    def test_last_dispatch_needs_its_own_finish(self):
        review = self.begin("review")
        self.emit(A)
        scan = self.begin("scan")
        self.emit(B)
        self.finish("review", A, review)
        self.emit(C)
        self.finish("scan", B, scan, failure="expected one new dispatch")
        retry = self.begin("scan", "--retry")
        replacement = "5" * 17
        self.emit(replacement)
        self.finish("scan", replacement, retry)
        self.assertEqual(self.decide()["gate"], "PASS")

    def test_decide_checks_completed_work_and_resume_source(self):
        self.complete("review", A)
        self.complete("scan", B)
        (self.repo / "change").write_text("after finish")
        self.decide(failure="CB-4 drift")
        (self.repo / "change").rename(self.home / "outside")
        self.call("begin", self.case, "review", "--model", "opus", "--effort", "max",
                  "--resume", failure="resume mismatch")
        self.emit(A)
        self.begin("review", "--resume", failure="resume source changed")

    def test_exemption_and_disposition_fields(self):
        self.call("start", *self.identity, "--security", "exempt", failure="missing security decision")
        ticket = self.begin("review")
        self.emit(A)
        result = self.finish("review", A, ticket, "FINDINGS", findings=[["F-1", "SHOULD-FIX"]])
        self.complete("scan", B)
        path = self.home / "decision"
        for action, error in (("Fixed", "missing fix verification"), ("Deferred", "unresolved finding")):
            path.write_text(json.dumps([{"report": result["report"], "id": "F-1",
                                         "disposition": action, "evidence": "fixture"}]))
            self.decide("--dispositions", path, failure=error)

    def test_control_and_resume(self):
        self.complete("review", A)
        self.complete("scan", B)
        self.assertEqual(self.decide()["gate"], "PASS")
        token = self.begin("review", "--resume")
        self.decide(failure="unfinished")
        self.finish("review", A, token, failure="stale resume")
        self.emit(A)
        self.assertEqual(self.finish("review", A, token)["generation"], 2)
        self.assertEqual(self.decide()["gate"], "PASS")
        self.emit(A)
        self.decide(failure="stale generation")

    def test_findings(self):
        review = self.complete("review", A, "FINDINGS")
        self.complete("scan", B)
        result = self.decide(failure="FINDINGS")
        self.assertEqual(result["reviews"]["review"]["status"], "FINDINGS")
        record = self.home / "dispositions"
        record.write_text(json.dumps([{"id": "F-1", "report": review["report"],
                                       "disposition": "Rejected", "evidence": "fixture counterexample"}]))
        result = self.decide("--dispositions", record)
        self.assertEqual(result["reviews"]["review"]["status"], "FINDINGS")
        self.assertFalse(result["merge_authorized"])

    def test_unknown_old_and_wrong_notification(self):
        self.emit(C)
        token = self.begin("review")
        self.finish("review", C, token, failure="one new dispatch")
        self.emit(A)
        self.finish("review", C, token, failure="wrong dispatch")
        self.finish("review", A, token, notification=B, failure="completion mismatch")
        self.finish("review", A, token)
        self.finish("review", A, token, failure="used dispatch")

    def test_parallel_and_cross_task(self):
        first = self.begin("review")
        self.emit(A)
        second = self.begin("scan")
        self.emit(B)
        self.finish("review", B, first, failure="wrong dispatch")
        self.finish("scan", B, second)
        self.finish("review", A, first)
        self.assertEqual(self.decide()["gate"], "PASS")
        self.identity[3] = "174"
        self.decide(failure="wrong task")

    def test_low_effort(self):
        self.complete("scan", B)
        token = self.begin("review")
        self.emit(A, "low")
        self.finish("review", A, token, failure="read-back failed")
        self.finish("review", A, token, failure="missing or used dispatch")
        self.decide(failure="unfinished")

    def test_warn_still_requires_current_acceptance(self):
        ticket = self.begin("review")
        self.emit(A, model="claude-opus-6-0")
        proof = self.finish("review", A, ticket)["readback"]
        self.assertEqual(proof["rc"], 4)
        self.assertTrue(proof["line"].startswith("WARN "))
        self.complete("scan", B)
        self.assertEqual(self.decide()["gate"], "PASS")
        self.record.rename(self.home / "missing")
        self.decide(failure="acceptance")

    def test_unfinished_review_keeps_template_status(self):
        ticket = self.begin("review")
        self.emit(A)
        self.finish("review", A, ticket, status="UNSET", failure="finding status mismatch")
        self.complete("scan", B)
        self.decide(failure="unfinished")
        replacement = self.begin("review", "--retry")
        self.emit(C)
        self.finish("review", C, replacement)
        result = self.decide(failure="FINDINGS")
        self.assertEqual(list(result["findings"].values()), [{"@result": "UNPARSED"}])
        self.assertEqual(result["tickets_without_report"], 0)

    def test_no_acceptance(self):
        self.record.rename(self.home / "missing")
        self.begin("review", failure="acceptance")

    def test_cb4(self):
        token = self.begin("review")
        self.emit(A)
        (self.repo / "changed").write_text("changed")
        self.finish("review", A, token, failure="CB-4 drift")
        (self.repo / "changed").rename(self.home / "removed")
        self.finish("review", A, token, failure="used dispatch")
        replacement = self.begin("review", "--retry")
        self.emit(B)
        self.finish("review", B, replacement)


    def test_prior_findings_survive_resume_and_restart(self):
        first = self.complete("review", A, "FINDINGS")
        self.complete("scan", B)
        token = self.begin("review", "--resume")
        self.emit(A)
        self.finish("review", A, token)
        result = self.decide(failure="FINDINGS")
        self.assertIn(first["report"], result["findings"])
        old = self.case
        self.restart()
        self.call("decide", old, *self.identity, "--content", "passed", failure="superseded")
        self.complete("review", C)
        self.complete("scan", "5"*17)
        self.decide(failure="FINDINGS")

    def test_malformed_finding_survives_retry(self):
        self.complete("scan", B)
        token = self.begin("review")
        self.emit(A)
        self.finish("review", A, token, raw="PASSED\nF-1 MUST-FIX data loss", failure="one GATE-RESULT")
        self.finish("review", A, token)
        (self.home / token).write_text("Status: PASSED")
        self.decide(failure="FINDINGS")

    def test_ambiguous_dispatch(self):
        token = self.begin("review")
        self.emit(A)
        self.emit(B)
        self.finish("review", A, token, failure="one new dispatch")

    def test_incomplete_report_does_not_clear_finding_on_retry(self):
        token = self.begin("review")
        self.emit(A)
        self.finish("review", A, token, "INCOMPLETE", findings=[["F-9", "MUST-FIX"]],
                    failure="finding status")
        self.env["TMPDIR"] = str(self.home / "other")
        (self.home / "other").mkdir()
        self.restart()
        self.complete("review", B)
        self.complete("scan", C)
        decisions = self.decide(failure="FINDINGS")
        self.assertEqual(list(decisions["findings"].values()), [{"F-9": "MUST-FIX"}])

    def test_native_session_required_and_bound_before_dispatch(self):
        for invalid in ("", "../invalid"):
            self.env["CLAUDE_CODE_SESSION_ID"] = invalid
            self.call("start", *self.identity, "--security", "exempt", "--reason", "fixture",
                      failure="invalid native session")
        self.env["CLAUDE_CODE_SESSION_ID"] = SESSION
        ticket = self.begin("review")
        self.emit(A)
        self.env["CLAUDE_CODE_SESSION_ID"] = SESSION.replace("abcdeabc", "99999999")
        self.finish("review", A, ticket, failure="session mismatch")
        self.begin("scan", failure="session mismatch")
        self.env["CLAUDE_CODE_SESSION_ID"] = SESSION
        self.finish("review", A, ticket)
        self.complete("scan", B)
        self.env["CLAUDE_CODE_SESSION_ID"] = SESSION.replace("abcdeabc", "99999999")
        self.decide(failure="session mismatch")

    def test_foreign_first_dispatch_and_duplicate_session(self):
        ticket = self.begin("review")
        own = self.folder
        self.folder = own.parents[1] / SESSION.replace("abcdeabc", "99999999") / "subagents"
        self.folder.mkdir(parents=True)
        self.emit(B)
        self.finish("review", B, ticket, failure="one new dispatch")
        self.folder = own
        self.emit(A)
        self.finish("review", A, ticket)
        (own.parents[2] / "other" / SESSION).mkdir(parents=True)
        self.begin("scan", failure="ambiguous session")

    def test_mismatched_dispatch_preserves_findings(self):
        ticket = self.begin("review")
        self.emit(A)
        self.emit(B)
        self.finish("review", A, ticket, "FINDINGS", failure="one new dispatch")
        self.restart_and_check_finding()

    def test_mismatched_session_preserves_findings(self):
        ticket = self.begin("review")
        self.emit(A)
        self.env["CLAUDE_CODE_SESSION_ID"] = SESSION.replace("abcdeabc", "99999999")
        self.finish("review", A, ticket, "FINDINGS", failure="session mismatch")
        self.env["CLAUDE_CODE_SESSION_ID"] = SESSION
        self.restart_and_check_finding()

    def restart_and_check_finding(self):
        self.restart()
        self.complete("review", C)
        self.complete("scan", "5"*17)
        result = self.decide(failure="FINDINGS")
        self.assertEqual(list(result["findings"].values()), [{"F-1": "MUST-FIX"}])

    def test_private_state_across_sessions(self):
        self.complete("review", A, "FINDINGS")
        directory = self.home / ".local/state/claude-dev-skills/review-gate"
        path = directory / self.case[:32]
        self.assertEqual(directory.stat().st_mode & 0o777, 0o700)
        self.assertEqual(path.stat().st_mode & 0o777, 0o600)
        data = path.read_text()
        for forbidden in [SESSION, str(self.home), self.identity[1], "fixture", "in-scope", A]:
            self.assertNotIn(forbidden, data)
        other = SESSION.replace("abcdeabc", "99999999")
        self.env["CLAUDE_CODE_SESSION_ID"] = other
        self.folder = self.folder.parents[1] / other / "subagents"
        self.folder.mkdir(parents=True)
        self.restart()
        self.complete("review", B)
        self.complete("scan", C)
        self.decide(failure="FINDINGS")

    def test_required_cannot_disappear(self):
        self.call("start", *self.identity, "--security", "required")
        self.call("start", *self.identity, "--security", "exempt", "--reason", "fixture",
                  failure="security review required")

    def test_late_report_blocks_new_attempt(self):
        old = self.case
        ticket = self.begin("review")
        self.restart()
        current = self.case
        self.case = old
        self.finish("review", A, ticket, "FINDINGS", failure="superseded")
        self.case = current
        self.complete("review", B)
        self.complete("scan", C)
        self.decide(failure="FINDINGS")

    def test_late_finding_after_worktree_handoff(self):
        origin = self.repo
        other = self.home / "handoff"
        self.git("worktree", "add", "--detach", "-q", str(other), self.head)
        old = self.case
        ticket = self.begin("review")
        self.repo = other
        self.restart()
        current = self.case
        self.repo = origin
        self.case = old
        refused = self.finish("review", A, ticket, raw="x" * 262145, failure="report size")
        self.assertIn("superseded case", refused["reason"])
        self.finish("review", A, ticket, "FINDINGS", failure="superseded")
        self.repo = other
        self.case = current
        self.complete("review", B)
        self.complete("scan", C)
        self.decide(failure="FINDINGS")

    def test_report_format_and_target(self):
        token = self.begin("review")
        self.emit(A)
        self.finish("review", A, token, target="wrong", failure="report target")
        self.finish("review", A, token, findings=[["F-2", "MUST-FIX"]],
                    failure="finding status")
        self.finish("review", A, token, "FINDINGS", findings=[["F-3", "NIT"]])
        self.complete("scan", B)
        self.decide(failure="FINDINGS")

    def test_role_and_content(self):
        self.call("begin", self.case, "review", "--model", "sonnet", "--effort", "medium", failure="role mismatch")
        self.complete("review", A)
        self.complete("scan", B)
        self.call("decide", self.case, *self.identity, "--content", "blocked", failure="content blockers")
        self.head = "0"*40
        self.identity[-1] = self.head
        self.decide(failure="head drift")

    def test_security_and_platform_required(self):
        self.case = self.call("start", *self.identity, "--security", "required")["case"]
        self.complete("review", A)
        self.complete("scan", B)
        self.decide(failure="missing review verification")
        self.complete("security", C)
        self.assertEqual(self.decide()["gate"], "PASS")
        (self.home / "gh").write_text("#!/bin/sh\nexit 1\n")
        self.decide(failure="platform")

    def test_dirty_and_ambiguous_retry(self):
        (self.repo / "dirty").write_text("local")
        self.begin("review", failure="dirty")
        (self.repo / "dirty").rename(self.home / "outside")
        self.complete("scan", C)
        token = self.begin("review")
        self.emit(A)
        self.emit(B)
        self.finish("review", B, token, failure="one new dispatch")
        fresh = self.begin("review", "--retry")
        self.emit("7"*17)
        self.finish("review", "7"*17, fresh)
        self.assertEqual(self.decide()["gate"], "PASS")

    def test_overlapping_finish_preserves_findings_and_voids_both(self):
        first = self.begin("review")
        self.emit(A)
        second = self.begin("scan")
        self.emit(B)
        self.git("checkout", "--detach", "-q", self.base)
        self.finish("scan", B, second, "FINDINGS", failure="head drift")
        self.git("checkout", "--detach", "-q", self.head)
        self.emit(A)
        self.finish("review", A, first, failure="used dispatch")
        self.finish("scan", B, second, failure="used dispatch")
        self.restart_and_check_finding()

    def test_begin_and_decide_void_pending_on_drift(self):
        for command, agent in (("begin", A), ("decide", B)):
            token = self.begin("review", "--retry")
            self.emit(agent)
            (self.repo / "drift").write_text("temporary change")
            if command == "begin":
                self.begin("scan", failure="CB-4 drift")
            else:
                self.decide(failure="CB-4 drift")
            (self.repo / "drift").rename(self.home / agent)
            self.finish("review", agent, token, failure="used dispatch")

    def test_pack_inside_checkout_or_sibling_worktree(self):
        sibling = self.home / "sibling"
        self.git("worktree", "add", "-q", "--detach", str(sibling), self.head)
        relative = self.script.relative_to(self.home / "skills")
        for root, reason in ((self.repo, "installed pack"), (sibling, "external pack")):
            self.script = shutil.copytree(self.home / "skills", root / "fixture-pack/skills") / relative
            self.call("start", *self.identity, "--security", "required", failure=reason)

    def test_head_drift_retains_report_and_voids_ticket(self):
        token = self.begin("review")
        self.emit(A)
        self.git("checkout", "--detach", "-q", self.base)
        self.finish("review", A, token, "FINDINGS", failure="head drift")
        self.git("checkout", "--detach", "-q", self.head)
        self.finish("review", A, token, failure="used dispatch")
        self.restart_and_check_finding()

    def test_invalid_report_cannot_mask_cb4_drift(self):
        token = self.begin("review")
        self.emit(A)
        (self.repo / "drift").write_text("temporary change")
        self.finish("review", A, token, "INCOMPLETE", failure="CB-4 drift")
        (self.repo / "drift").rename(self.home / "outside")
        self.finish("review", A, token, failure="used dispatch")

    def test_pack_change_keeps_findings(self):
        token = self.begin("review")
        self.emit(A)
        profile = self.script.with_name("platform_profile.py")
        original = profile.read_bytes()
        profile.write_bytes(original + b"\n")
        self.finish("review", A, token, "FINDINGS", failure="target drift")
        profile.write_bytes(original)
        self.restart_and_check_finding()

    def test_incomplete_security_scan_never_counts(self):
        self.case = self.call("start", *self.identity, "--security", "required")["case"]
        token = self.begin("security")
        self.emit(A)
        self.finish("security", A, token, scan="INCOMPLETE", failure="incomplete scan")
        self.complete("review", B)
        self.complete("scan", C)
        self.decide(failure="unfinished")

    def test_scan_not_run_never_counts(self):
        token = self.begin("scan")
        self.emit(A)
        for scan in ("NOT_RUN", "INCOMPLETE", "PARTIAL", "NOT_APPLICABLE", "FINDINGS"):
            self.finish("scan", A, token, scan=scan, failure="incomplete scan")
        self.complete("review", B)
        self.decide(failure="unfinished")

    def test_nonstandard_severity_retained(self):
        token = self.begin("review")
        self.emit(A)
        for level in ("MUST FIX", "MUST‑FIX", "MUST–FIX", "HIGH", "CRITICAL"):
            self.finish("review", A, token, findings=[["F", level]], failure="result finding row")
        self.finish("review", A, token)
        self.complete("scan", B)
        self.assertEqual(len(self.decide(failure="FINDINGS")["findings"]), 5)

    def test_no_deferral_for_must_fix(self):
        review = self.complete("review", A, "FINDINGS")
        self.complete("scan", B)
        path = self.home / "decision"
        path.write_text(json.dumps([dict(report=review["report"], id="F-1", disposition="Deferred",
                                         evidence="fixture", follow_up="later", owner="user", reason="why",
                                         risk="impact", verification="check", trigger="next")]))
        self.decide("--dispositions", path, failure="unresolved finding")

    def test_higher_effort_and_redacted_output(self):
        token = self.call("begin", self.case, "review", "--model", "opus", "--effort", "max")["ticket"]
        self.emit(A, "max")
        self.finish("review", A, token)
        self.complete("scan", B)
        result = self.decide()
        self.assertEqual(set(result["target"]), {"base", "head", "diff", "merge_base"})

    def test_template_and_invalid_results(self):
        item = self.call("begin", self.case, "review", "--model", "opus", "--effort", "xhigh")
        ticket = item["ticket"]
        self.emit(A)
        line = item["template"].replace("UNSET", "PASSED")
        self.finish("review", A, ticket, raw=line+"\n"+line, failure="one GATE-RESULT")
        self.finish("review", A, ticket, raw=line.replace("{", '{"status":"PASSED",'),
                    failure="duplicate result field")
        self.finish("review", A, ticket, findings=[["F", "NIT"], ["F", "NIT"]], failure="result finding")
        self.finish("review", A, ticket, raw="Text about the MUST-FIX threshold.\n"+line)
        self.begin("review", failure="explicit retry")
        self.complete("scan", B)
        self.decide(failure="FINDINGS")

    def test_wrong_directory_does_not_void_ticket(self):
        token = self.begin("review")
        self.emit(A)
        original = self.repo
        self.repo = original / "sub"
        self.repo.mkdir()
        self.begin("scan", failure="wrong working directory")
        self.decide(failure="wrong working directory")
        self.finish("review", A, token, failure="wrong working directory")
        self.repo = original
        self.finish("review", A, token)


    def test_unsubmitted_ticket_visible_after_restart(self):
        self.begin("review")
        self.emit(A)
        self.restart()
        self.complete("review", B)
        self.complete("scan", C)
        self.assertEqual(self.decide()["tickets_without_report"], 1)

    def test_report_location_and_ticket(self):
        token = self.begin("review")
        self.emit(A)
        loop = self.home / "loop"
        loop.symlink_to(loop)
        self.call("finish", self.case, "review", "--ticket", token, "--agent", A,
                  "--notification", A, "--report", loop,
                  failure=("invalid or unavailable evidence", "report path"))
        location = self.repo / "report"
        location.write_text("wrong location")
        self.call("finish", self.case, "review", "--ticket", token, "--agent", A,
                  "--notification", A, "--report", location, failure="outside reviewed worktree")
        location.rename(self.home / "report")
        data = dict(ticket="wrong", target=f"{self.base}..{self.head}",
                    findings=[], status="PASSED", scan="NOT_APPLICABLE")
        self.finish("review", A, token, raw="GATE-RESULT: "+json.dumps(data), failure="report mismatch")
        result = self.finish("review", A, token)
        self.assertIn("floor=review-scan", result["readback"]["line"])

    def test_unknown_disposition_stays_blocked(self):
        result = self.complete("review", A, "FINDINGS")
        self.complete("scan", B)
        path = self.home / "unknown"
        path.write_text(json.dumps([dict(report=result["report"], id="F-1",
                                         disposition="Ignored", evidence="fixture")]))
        self.decide("--dispositions", path, failure="unresolved finding")


    def test_swapped_report_is_not_a_submission(self):
        first = self.begin("review")
        self.emit(A)
        scan = self.begin("scan")
        self.emit(B)
        row = dict(ticket=scan, target=f"{self.base}..{self.head}", status="PASSED",
                   scan="PASSED", findings=[])
        report = "GATE-RESULT: " + json.dumps(row)
        self.finish("review", A, first, raw=report, failure="report mismatch")
        self.finish("scan", B, scan, raw=report)
        replacement = self.begin("review", "--retry")
        self.emit(C)
        self.finish("review", C, replacement)
        self.assertEqual(self.decide()["tickets_without_report"], 1)


class DiffIdentity(unittest.TestCase):
    def test_record_matches_rename_and_submodule(self):
        gate = runpy.run_path(str(SKILLS / "dev-gate/scripts/merge_gate.py"))
        env = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
        env.update({
            "GIT_CONFIG_NOSYSTEM": "1", "GIT_CONFIG_GLOBAL": os.devnull,
            "GIT_AUTHOR_NAME": "Fixture", "GIT_AUTHOR_EMAIL": "fixture@example.invalid",
            "GIT_COMMITTER_NAME": "Fixture", "GIT_COMMITTER_EMAIL": "fixture@example.invalid",
        })
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp).resolve()

            def git(*args):
                return subprocess.check_output(["git", "--no-replace-objects", *args], cwd=repo, env=env)

            def check(base, marker, pr_base=None):
                head = git("rev-parse", "HEAD").decode().strip()
                expected = git("diff", "--no-relative", "--binary", "--no-textconv",
                               "--no-ext-diff", "--ignore-submodules=none", "--submodule=short",
                               base, head)
                self.assertIn(marker, expected)
                with patch.dict(gate["target"].__globals__, {"installed": lambda: [], "git": git}):
                    self.assertEqual(gate["target"](pr_base or base, head)["diff"],
                                     hashlib.sha256(expected).hexdigest())

            git("init", "-q")
            git("config", "diff.renames", "true")
            git("config", "diff.ignoreSubmodules", "all")
            (repo / "old").write_text("sample")
            git("add", "old")
            git("commit", "-qm", "base")
            first = git("rev-parse", "HEAD").decode().strip()
            git("mv", "old", "new")
            git("commit", "-qm", "rename")
            second = git("rev-parse", "HEAD").decode().strip()
            with self.subTest("rename"):
                check(first, b"rename from old")
            git("update-index", "--add", "--cacheinfo", "160000," + first + ",module")
            git("commit", "-qm", "module")
            third = git("rev-parse", "HEAD").decode().strip()
            git("update-index", "--cacheinfo", "160000," + second + ",module")
            git("commit", "-qm", "update")
            with self.subTest("module"):
                check(third, b"Subproject commit")
            with self.subTest("base advanced"):
                moved = git("commit-tree", second + "^{tree}", "-p", first, "-m", "upstream").decode().strip()
                check(first, b"rename from old", pr_base=moved)


class PlatformResults(unittest.TestCase):
    def test_no_profile_checks_and_policy(self):
        gate = runpy.run_path(str(SKILLS / "dev-gate/scripts/merge_gate.py"))
        args = SimpleNamespace(repo="example/test", pr=1, policy_decision=None)
        bound = {"base": "a"*40, "head": "b"*40}
        data = dict(baseRefOid=bound["base"], headRefOid=bound["head"], statusCheckRollup=[])

        def invoke(policy="no"):
            profile = f"platform_enforcement: NOT_CONFIGURED\npolicy change: {policy}\n".encode()
            results = [subprocess.CompletedProcess([], 0, raw, b"")
                       for raw in (profile, json.dumps(data).encode())]
            with patch.dict(gate["platform"].__globals__, run=Mock(side_effect=results)):
                return gate["platform"]({"target": bound}, args)

        head = "1"*40
        policy = f"yes (config base none, head {head}) - decision card"
        with self.assertRaisesRegex(gate["Block"], "policy change"):
            invoke(policy)
        args.policy_decision = head
        self.assertEqual(invoke(policy)[0], "NOT_CONFIGURED")
        for check in ({"status": "COMPLETED", "conclusion": "FAILURE"},
                      {"status": "COMPLETED", "conclusion": "CANCELLED"},
                      {"status": "IN_PROGRESS", "conclusion": None},
                      {"__typename": "StatusContext", "state": "PENDING"}):
            data["statusCheckRollup"] = [check]
            with self.assertRaisesRegex(gate["Block"], "platform checks"):
                invoke()
        data["headRefOid"] = "c"*40
        with self.assertRaisesRegex(gate["Block"], "platform drift"):
            invoke()

    def test_verified_platform(self):
        gate = runpy.run_path(str(SKILLS / "dev-gate/scripts/merge_gate.py"))
        args = SimpleNamespace(repo="example/test", pr=1, policy_decision=None)
        case = {"target": {"base": "a"*40, "head": "b"*40}}
        raw = b"platform_enforcement: VERIFIED (checks ran this PR's own definitions)\npolicy change: no\n"
        result = subprocess.CompletedProcess([], 0, raw, b"")
        with patch.dict(gate["platform"].__globals__, run=Mock(return_value=result)):
            self.assertEqual(gate["platform"](case, args)[0], "VERIFIED")
            result.stdout += b"policy change: no\n"
            with self.assertRaisesRegex(gate["Block"], "ambiguous policy"):
                gate["platform"](case, args)
