"""Local PR merge evidence for an external installation. Invoke with python3 -I at the head root.

start --repo OWNER/NAME --pr N --base SHA --head SHA --security required
  (or --security exempt --reason TEXT). Use the returned case for this gate.
  CLI automatic session ID availability is unverified. Missing ID stops here.
  Restart in Desktop with new reviews if needed. Never copy an ID.
  This version supports only github.com and the default projects directory.
begin CASE review|scan|security --model FAMILY --effort LEVEL [--resume | --retry]
  Give the reviewer the returned template for one GATE-RESULT line in the report.
  Use a single plain line without Markdown. Set findings to [[ID, SEVERITY], ...]
  with MUST-FIX, SHOULD-FIX, NIT, REQ-GAP or SCOPE-CREEP. Include these instructions
  in the brief. If any required part did not run or is incomplete, list known
  findings and leave status and scan as supplied (UNSET where applicable).
  Only for complete work, set status to FINDINGS if any, else PASSED. For a
  completed security review or scan, also set scan to PASSED or FINDINGS.
  The caller compares the line to the full report. The script reads only this line.
  Ask the same reviewer to correct format errors on the same ticket. Do not edit
  their result. Give any UNPARSED entry a disposition under ID @result.
  Keep reports outside the reviewed tree until decide. Finish returned reports before
  retry or restart. The next successful begin binds the preceding new dispatch.
  The last new dispatch binds at its own finish. Until binding succeeds, start
  no unrelated agent, including an explorer. Use --retry for a new agent.
  Resume only a completed review of this case. Use the new ticket and completion event.
finish CASE ROLE --ticket VALUE --agent ID --notification ID --report ABSOLUTE_PATH
  Use a physical path without symlinks. Reports must fit in 262144 bytes.
  An oversized report is not recorded. Have the same reviewer shorten it
  without dropping findings and submit it on the same ticket before retry.
  Use the harness dispatch ID and its completion ID, never IDs from report text.
decide CASE --repo OWNER/NAME --pr N --base SHA --head SHA --content passed|blocked|undecided
  --dispositions FILE reads a JSON array of report (digest), id, disposition and evidence.
  Fixed also needs verification and re_review. Deferred needs follow_up, owner, reason,
  risk, verification and trigger. --policy-decision BLOB identifies the approved head config.
  Return the platform output and record the exemption reason separately from its digest.
  The caller judges content and dispositions. This tool cannot verify a host notification,
  transcription, actual agent role or authority to merge.
"""

import argparse
import contextlib
import fcntl
import hashlib
import json
import os
import re
import secrets
import stat
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
CORE = HERE.parents[1] / "dev-core"
PROJECTS = Path.home() / ".claude" / "projects"
ROLES = ("review", "scan", "security")
ID = r"[0-9a-f]{17}"
SESSION = r"[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}"


class Block(Exception):
    pass


def require(ok, why):
    if not ok:
        raise Block(why)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def run(*args):
    return subprocess.run(args, stdin=subprocess.DEVNULL, capture_output=True, check=False, timeout=60)


def git(*args):
    proc = run("git", "--no-replace-objects", *args)
    require(proc.returncode == 0 and not proc.stderr, "git")
    return proc.stdout


def installed():
    root = Path.cwd()
    require(git("rev-parse", "--show-toplevel").rstrip(b"\n") == bytes(root), "worktree root")
    require(root not in HERE.parents, "use installed pack")
    if any((p / ".git").exists() for p in HERE.parents):
        require(git("-C", str(HERE), "rev-parse", "--path-format=absolute", "--git-common-dir")
                != git("rev-parse", "--path-format=absolute", "--git-common-dir"), "use external pack")
    files = [Path(__file__), HERE / "platform_profile.py", CORE / "model-config.json",
             CORE / "scripts/reviewer_acceptance.py", CORE / "scripts/model_effort_readback.py"]
    return [sha(bytes(HERE))] + [sha(path.read_bytes()) for path in files]


def snapshot():
    return [git("rev-parse", "HEAD").decode().strip(),
            sha(git("--no-optional-locks", "status", "--porcelain=v1", "--untracked-files=all")),
            sha(git("diff", "HEAD", "--binary", "--no-ext-diff", "--no-textconv"))]


def target(base, head):
    root = Path.cwd()
    for value in (base, head):
        require(re.fullmatch(r"[0-9a-f]{40}(?:[0-9a-f]{24})?", value), "revision")
    pack = installed()
    require(git("rev-parse", "HEAD").strip() == head.encode(), "head drift")
    common = (root / os.fsdecode(git("rev-parse", "--git-common-dir").rstrip(b"\n"))).resolve()
    merge_base = git("merge-base", "--all", base, head).decode().splitlines()
    require(len(merge_base) == 1, "merge base")
    patch = git("diff", "--no-relative", "--binary", "--no-textconv", "--no-ext-diff",
                "--ignore-submodules=none", "--submodule=short", merge_base[0], head)
    return {"root": sha(bytes(root)), "common": sha(bytes(common)), "pack": pack,
                "base": base, "head": head, "merge_base": merge_base[0], "diff": sha(patch)}


def check():
    result = run(sys.executable, "-I", CORE / "scripts/reviewer_acceptance.py", "check")
    require((result.returncode, result.stdout, result.stderr) == (0, b"PASS\n", b""), "acceptance")


def native_session():
    value = os.environ.get("CLAUDE_CODE_SESSION_ID", "")
    require(re.fullmatch(SESSION, value), "missing or invalid native session")
    return value


def check_session(case):
    require(case.get("native_session") == sha(native_session().encode()), "session mismatch")


def inventory(names=None):
    # Match only this session. Never open transcript files here.
    current = native_session()
    result = {}
    found = False
    require(PROJECTS.is_dir() and not PROJECTS.is_symlink(), "default projects directory unavailable")
    for slug in PROJECTS.iterdir():
        if slug.is_symlink() or not slug.is_dir() or not re.fullmatch(r"[A-Za-z0-9._-]+", slug.name):
            continue
        session = slug / current
        require(not session.is_symlink(), "linked session")
        if not session.is_dir():
            continue
        require(not found, "ambiguous session")
        found = True
        directory = session / "subagents"
        require(not directory.is_symlink(), "linked subagents")
        if not directory.is_dir():
            continue
        for entry in directory.iterdir():
            match = re.fullmatch(r"agent-(" + ID + r")\.jsonl", entry.name)
            if match:
                key = sha(match[1].encode())
                if names is not None:
                    names[key] = match[1]
                info = entry.lstat()
                item = [sha(session.name.encode()), info.st_ino, info.st_size]
                result[key] = item if key not in result and stat.S_ISREG(info.st_mode) else None
    return result


def readback(slot, agent):
    model, effort, floor = slot["settings"]
    proc = run(sys.executable, "-I", CORE / "scripts/model_effort_readback.py", "subagent",
               "--floor", floor, "--projects-dir", PROJECTS, "--agent-id", agent,
               "--expect-model", model, "--expect-effort", effort)
    word = {0: "PASS", 4: "WARN"}.get(proc.returncode)
    line = proc.stdout.decode()
    if not word and re.fullmatch(r"(?:STOP [A-Z_]+|BELOW [A-Za-z0-9_/= .-]+)\n", line):
        raise Block("read-back failed " + line.strip())
    require(word and not proc.stderr and re.fullmatch(
        rf"{word} model=[a-z0-9-]+ tier=\d+ effort=[a-z]+ expected={re.escape(model)}/{effort}"
        rf" expected_tier=\d+ floor={floor}\n", line), "read-back failed")
    return {"rc": proc.returncode, "line": line.strip()}


def start(args):
    require(re.fullmatch(r"[\w.-]+/[\w.-]+", args.repo) and args.pr > 0, "PR")
    required = ["review", "scan"]
    if args.security == "required":
        required.append("security")
    else:
        require(args.reason and args.reason.strip(), "missing security decision")
    return {"target": target(args.base, args.head), "request": sha(f"{args.repo.lower()}#{args.pr}".encode()),
                "required": required, "slots": {}, "native_session": sha(native_session().encode()), "used": [], "history": {}, "tickets": {},
                "exemption": sha(args.reason.encode()) if args.security == "exempt" else None}


def bind(case, files):
    for slot in case["slots"].values():
        if "bound" in slot or slot.get("void"):
            continue
        new = files.keys() - set(slot["before"])
        require(len(new) == 1, "expected one new dispatch")
        key = next(iter(new))
        require(files[key] and key not in case["used"], "old or reused dispatch")
        slot["bound"] = key


def verify_target(case, path):
    """A single observation of drift invalidates every overlapping dispatch."""
    bound = case["target"]
    pending = [s for s in case["slots"].values() if "result" not in s and not s.get("void")]
    try:
        require(bound == target(bound["base"], bound["head"]), "target drift")
        current = snapshot()
        require(all(s["pre"] == current for s in pending), "CB-4 drift")
        return current
    except Exception:
        if pending:
            for slot in pending:
                slot["void"] = True
            save_case(path, case)
        raise


def begin(case, args, path):
    pre = verify_target(case, path)
    role = args.role
    require(role in case["required"], "unexpected role")
    config = json.loads((CORE / "model-config.json").read_bytes())
    profile = config["roles"][{"review": "review-deep", "security": "review-security", "scan": "scan"}[role]]
    families = config["families"]
    effort = ["low", "medium", "high", "xhigh", "max"]
    require(args.model in families and families[args.model]["tier"] >= families[profile["family"]]["tier"]
            and effort.index(args.effort) >= effort.index(profile["effort"][0]), "role mismatch")
    old = case["slots"].get(role)
    require(not old or args.retry or args.resume, "explicit retry or resume required")
    floor = "review-scan"
    settings = [args.model, args.effort, floor]
    before = inventory()
    check()
    require(pre[0] == case["target"]["head"] and pre[1] == sha(b""), "dirty review worktree")
    if old and "result" not in old:
        require(args.retry and not args.resume, "unfinished dispatch")
        del case["slots"][role]
    bind(case, before)
    previous = None
    if args.resume:
        require(old and old.get("result") and old["settings"] == settings, "resume mismatch")
        previous = old["agent"]
        require(before.get(previous) == old["file"], "resume source changed")
    nonce = secrets.token_hex(16)
    case["slots"][role] = {
        "ticket": sha(nonce.encode()), "settings": settings,
        "before": list(before) if not previous else {previous: before[previous]},
        "previous": previous, "pre": pre, "generation": 1 if not old else old["generation"] + 1,
    }
    if previous:
        case["slots"][role]["bound"] = previous
    case["tickets"][case["slots"][role]["ticket"]] = False
    bound = case["target"]
    template = {"ticket": nonce, "target": f"{bound['base']}..{bound['head']}",
                "status": "UNSET", "scan": "NOT_APPLICABLE" if role == "review" else "UNSET",
                "findings": []}
    return {"ticket": nonce, "role": role, "floor": floor, "diff": bound["diff"],
            "acceptance": "PASS", "cb4": "captured", "template": "GATE-RESULT: " + json.dumps(template)}


def read_report(case, args, path):
    report = report_bytes(args.report)
    digest = sha(report)
    # A malformed report needs a disposition even after a clean retry.
    case["history"].setdefault(digest, {"@result": "UNPARSED"})
    save_case(path, case)
    rows = [line.strip() for line in report.decode().splitlines()
            if line.strip().startswith("GATE-RESULT:")]
    require(len(rows) == 1, "one GATE-RESULT line required")
    data = json.loads(rows[0].partition(":")[2], object_pairs_hook=unique_fields)
    required = {"ticket", "target", "status", "scan", "findings"}
    require(isinstance(data, dict) and set(data) == required, "result fields")
    require(data["ticket"] == args.ticket, "report mismatch")
    case["tickets"][sha(args.ticket.encode())] = True
    save_case(path, case)  # A rejected report still arrived for this ticket.
    bound = case["target"]
    require(data["target"] == f"{bound['base']}..{bound['head']}", "report target mismatch")
    findings = {}
    require(isinstance(data["findings"], list), "result findings")
    for pair in data["findings"]:
        require(isinstance(pair, list) and len(pair) == 2, "result finding row")
        name, severity = pair
        require(isinstance(name, str) and re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,79}", name)
                and name not in findings and severity in ("MUST-FIX", "SHOULD-FIX", "NIT",
                                                        "REQ-GAP", "SCOPE-CREEP"), "result finding row")
        findings[name] = severity
    if findings:
        case["history"][digest] = findings
        save_case(path, case)
    verdict = "FINDINGS" if findings else "PASSED"
    require(data["status"] == verdict, "finding status mismatch")
    if args.role == "review":
        require(data["scan"] == "NOT_APPLICABLE", "unexpected scan")
    else:
        require(data["scan"] == "PASSED" or (data["scan"] == "FINDINGS" and findings),
                "incomplete scan")
    if not findings:
        del case["history"][digest]
        save_case(path, case)
    return report, verdict


def unique_fields(pairs):
    result = dict(pairs)
    require(len(result) == len(pairs), "duplicate result field")
    return result


def active_slot(case, args):
    slot = case["slots"].get(args.role)
    require(slot and not slot.get("void") and slot["ticket"] == sha(args.ticket.encode())
            and "result" not in slot, "missing or used dispatch")
    return slot


def match_dispatch(case, args):
    slot = active_slot(case, args)
    require(re.fullmatch(ID, args.agent) and args.agent == args.notification, "completion mismatch")
    key = sha(args.agent.encode())
    files = inventory()
    if "bound" not in slot:
        bind(case, files)
    require(slot["bound"] == key, "wrong dispatch")
    file = files.get(key)
    require(file and case["native_session"] == file[0], "session mismatch")
    if slot["previous"]:
        old = slot["before"][slot["previous"]]
        require(key == slot["previous"] and old[:-1] == file[:-1] and file[-1] > old[-1], "stale resume")
    else:
        require(key not in slot["before"] and key not in case["used"], "old or reused dispatch")
    return slot, key, file


def finish(case, args, path):
    require(sha(args.ticket.encode()) in case["tickets"], "missing or used dispatch")
    require(Path.cwd() not in args.report.resolve().parents, "move report outside reviewed worktree")
    # Keep findings even from a late report. Malformed reports cannot mask drift.
    try:
        report, status = read_report(case, args, path)
    finally:
        require(case["attempt"] == args.case[32:], "superseded case")
        slot = active_slot(case, args)
        verify_target(case, path)
    check_session(case)
    slot, key, file = match_dispatch(case, args)
    # Consume before verification. An interrupted or failed check cannot be retried as success.
    slot["void"] = True
    if not slot["previous"]:
        case["used"].append(key)
    save_case(path, case)
    require(verify_target(case, path) == slot["pre"], "CB-4 drift")
    proof = readback(slot, args.agent)
    require(verify_target(case, path) == slot["pre"] and inventory().get(key) == file, "evidence drift")
    del slot["void"]
    slot.pop("before")
    slot.update(agent=key, file=file, result={"readback": proof, "status": status,
                "report": sha(report), "generation": slot["generation"], "cb4": "matched"})
    return slot["result"]


def platform(case, args):
    bound = case["target"]
    repo, pr = args.repo, str(args.pr)
    result = run(sys.executable, "-I", HERE / "platform_profile.py", "--repo-dir", ".",
                 "--repo", repo, "--pr", pr, "--base", bound["base"], "--head", bound["head"],
                 "--pack-dir", HERE.parents[2])
    lines = result.stdout.decode().splitlines()
    if result.returncode != 0 or result.stderr:
        state = next((line for line in lines if line.startswith("platform_enforcement: ")), "")
        raise Block("platform unavailable " + state)
    require(sum(line.startswith("policy change: ") for line in lines) == 1, "ambiguous policy result")
    if "policy change: no" not in lines:
        policy = [line for line in lines if line.startswith("policy change: yes ")]
        require(len(policy) == 1 and args.policy_decision and
                f", head {args.policy_decision})" in policy[0] and args.policy_decision != "unreadable",
                "policy change needs decision for head blob")
    if "platform_enforcement: NOT_CONFIGURED" in lines:
        live = run("gh", "pr", "view", pr, "--repo", "github.com/" + repo, "--json",
                   "baseRefOid,headRefOid,statusCheckRollup")
        require(live.returncode == 0 and not live.stderr, "platform unavailable")
        data = json.loads(live.stdout)
        require(data["baseRefOid"] == bound["base"] and data["headRefOid"] == bound["head"],
                "platform drift")
        checks = data["statusCheckRollup"]
        require(isinstance(checks, list) and all(
            x.get("state") == "SUCCESS" if x.get("__typename") == "StatusContext"
            else x.get("status") == "COMPLETED" and x.get("conclusion") in ("SUCCESS", "SKIPPED", "NEUTRAL")
            for x in checks), "platform checks")
        return "NOT_CONFIGURED", [*lines, checks]
    require("platform_enforcement: VERIFIED (checks ran this PR's own definitions)" in lines,
            "unverified platform")
    return "VERIFIED", lines


def dispositions(history, path):
    pending = {(report, name): severity for report, rows in history.items()
               for name, severity in rows.items()}
    if path is not None:
        entries = json.loads(report_bytes(path))
        require(isinstance(entries, list), "invalid dispositions")
        for item in entries:
            severity = pending.pop((item["report"], item["id"]), None)
            require(severity and isinstance(item["evidence"], str) and item["evidence"].strip(),
                    "missing or unrelated disposition")
            if item["disposition"] == "Deferred":
                require(severity not in ("MUST-FIX", "UNPARSED") and all(
                    isinstance(item.get(k), str) and item[k].strip()
                    for k in ("follow_up", "owner", "reason", "risk", "verification", "trigger")),
                    "unresolved finding")
            elif item["disposition"] == "Fixed":
                require(all(isinstance(item.get(k), str) and item[k].strip()
                            for k in ("verification", "re_review")), "missing fix verification")
            else:
                require(item["disposition"] == "Rejected", "unresolved finding on current head")
    return not pending


def decide(case, args):
    require(case["request"] == sha(f"{args.repo.lower()}#{args.pr}".encode()) and
            args.base == case["target"]["base"], "wrong task")
    require(args.head == case["target"]["head"], "head drift")
    require("security" in case["required"] or case["exemption"], "missing security decision")
    require(case["required"] in (["review", "scan"], list(ROLES)), "invalid scope")
    require(set(case["slots"]) == set(case["required"]), "missing review verification")
    require(all("result" in slot for slot in case["slots"].values()), "unfinished dispatch")
    reports = {}
    names = {}
    current = inventory(names)
    agents = set()
    check()
    for role in case["required"]:
        slot = case["slots"][role]
        agent = slot["agent"]
        require(agent not in agents and agent in case["used"], "duplicate or unknown dispatch")
        agents.add(agent)
        require(slot["pre"] == snapshot(), "CB-4 drift")
        require(current.get(agent) == slot["file"], "stale generation")
        result = slot["result"]
        require(result["generation"] == slot["generation"] and
                result["readback"] == readback(slot, names[agent]), "invalid verification")
        require(result["status"] in ("PASSED", "FINDINGS"), "no verdict")
        reports[role] = result
    if not dispositions(case["history"], args.dispositions):
        return {"gate": "BLOCKED", "reason": "FINDINGS require dispositions", "reviews": reports, "findings": case["history"]}
    require(args.content == "passed", "content blockers")
    state, details = platform(case, args)
    after = inventory()
    require(all(after.get(s["agent"]) == s["file"] and snapshot() == s["pre"]
                for s in case["slots"].values()), "changed during gate")
    return {"gate": "PASS", "content_review": "PASSED", "platform": state, "details": details, "security_exemption_digest": case["exemption"],
            "target": {k: case["target"][k] for k in ("base", "head", "merge_base", "diff")},
            "reviews": reports, "findings": case["history"], "merge_authorized": False}


def report_bytes(path):
    require(path.is_absolute() and path.resolve() == path and path.is_file(), "report path")
    with path.open("rb") as report:
        data = report.read(262145)
    require(0 < len(data) <= 262144, "report size")
    return data


def cli():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter, allow_abbrev=False)
    commands = parser.add_subparsers(dest="command", required=True)
    for name in ("start", "begin", "finish", "decide"):
        sub = commands.add_parser(name, allow_abbrev=False)
        if name != "start":
            sub.add_argument("case")
        if name in ("start", "decide"):
            sub.add_argument("--repo", required=True)
            sub.add_argument("--pr", type=int, required=True)
            sub.add_argument("--base", required=True)
            sub.add_argument("--head", required=True)
        else:
            sub.add_argument("role", choices=ROLES)
        if name == "start":
            sub.add_argument("--security", choices=["required", "exempt"], required=True)
            sub.add_argument("--reason")
        elif name == "begin":
            sub.add_argument("--resume", action="store_true")
            sub.add_argument("--retry", action="store_true")
            sub.add_argument("--model", required=True)
            sub.add_argument("--effort", choices=["medium", "high", "xhigh", "max"], required=True)
        elif name == "finish":
            sub.add_argument("--ticket", required=True)
            sub.add_argument("--agent", required=True)
            sub.add_argument("--notification", required=True)
            sub.add_argument("--report", type=Path, required=True)
        else:
            sub.add_argument("--policy-decision")
            sub.add_argument("--dispositions", type=Path)
            sub.add_argument("--content", choices=["passed", "blocked", "undecided"], required=True)
    return parser.parse_args()


@contextlib.contextmanager
def locked_state():
    folder = Path.home().resolve() / ".local/state/claude-dev-skills/review-gate"
    require(Path.cwd() not in folder.parents, "storage inside worktree")
    require(folder.resolve() == folder, "linked state directory")
    folder.mkdir(parents=True, exist_ok=True, mode=0o700)
    st = folder.lstat()
    require(stat.S_ISDIR(st.st_mode) and st.st_uid == os.getuid() and not st.st_mode & 0o077,
            "private storage unavailable")
    with (folder / "lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        yield folder


def save_case(path, case):
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as out:
        out.write(json.dumps(case).encode())
    os.replace(out.name, path)


def main(args):
    with locked_state() as folder:
        if args.command == "start":
            case = start(args)
            key = sha(json.dumps([args.repo.lower(), args.pr, args.head]).encode())[:32]
            active = folder / key
            if active.exists():
                previous = json.loads(active.read_bytes())
                case["history"] = previous["history"]
                if "security" in previous["required"]:
                    require("security" in case["required"], "security review required")
                case["tickets"] = previous["tickets"]
                case["used"] = previous["used"]
            case["attempt"] = secrets.token_hex(16)
            result = {"case": key + case["attempt"], "required": case["required"]}
        else:
            require(re.fullmatch("[0-9a-f]{64}", args.case), "case")
            key = args.case[:32]
            path = folder / key
            require(path.is_file(), "missing review verification")
            case = json.loads(path.read_bytes())
            # Only the current attempt can count. A late report can still add findings.
            if case["attempt"] == args.case[32:]:
                require(case["target"]["root"] == sha(bytes(Path.cwd())), "wrong working directory")
            if args.command == "finish":
                result = finish(case, args, path)
            else:
                require(case["attempt"] == args.case[32:], "superseded case")
                check_session(case)
                if args.command == "decide":
                    verify_target(case, path)
                    result = decide(case, args)
                    result["tickets_without_report"] = sum(not done for done in case["tickets"].values())
                    return result
                result = begin(case, args, path)
        save_case(folder / key, case)
        return result


if __name__ == "__main__":
    os.umask(0o077)
    try:
        result = main(cli())
        print(json.dumps(result, sort_keys=True))
        sys.exit(1 if result.get("gate") == "BLOCKED" else 0)
    except Block as exc:
        reason = str(exc)
        # A late or invalid ticket must not hide a report error or expose a host path.
        if exc.__context__ is not None:
            prior = str(exc.__context__) if isinstance(exc.__context__, Block) else "invalid or unavailable evidence"
            reason = f"{prior} / {reason}"
        print(json.dumps({"gate": "BLOCKED", "reason": reason}))
        sys.exit(1)
    except (OSError, subprocess.SubprocessError, ValueError, TypeError, AttributeError, KeyError, RuntimeError):
        print('{"gate":"BLOCKED","reason":"invalid or unavailable evidence"}')
        sys.exit(1)
