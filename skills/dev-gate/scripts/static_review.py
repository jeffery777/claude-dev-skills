"""Run an authorized isolated exercise on synthetic data only. NOT COUNTABLE.

Before a trial, get the user's direct confirmation of the purpose, number
of runs and metadata read-back.
The restricted child skips user settings files. The metadata reader uses
the runner's environment. By default the child gets only HOME, USER and
TMPDIR when present and PATH set to /usr/bin:/bin. HTTP(S) proxy variables
stop the default launch.

Use --proxy inherit only on explicit owner selection. It passes present
HTTP_PROXY, HTTPS_PROXY, http_proxy, https_proxy, NO_PROXY and no_proxy
unchanged. Never set, edit or remove them for a launch or ask for values.
The only exception is a separately reviewed and authorized failure test
harness. On a proxy-free network it may set
proxy variables for its own synthetic children.
Otherwise do not use this option live until proxy failure tests pass
review for this CLI version and the owner approves the trial.
For each launch with --proxy inherit
the orchestrator must verify that the parent stayed in the same controlled
synthetic clone, with no .claude entries at the bound HEAD and no local
.claude/settings.json or .claude/settings.local.json (including links)
from creation onward. Verify the runner is outside the Bash sandbox.
Check presence only. Stop if evidence is missing.

Get the owner's direct authorization for review and login/account traffic, possible
decryption, direct NO_PROXY exceptions and limited route visibility.
Ask if the proxy is mandatory. If so, require independent evidence that
the network enforces it. Reconfirm on host, account, network, proxy or
authorization change. OS-only proxies and PAC are unsupported.

The user must confirm that no required protection depends on skipped
settings or omitted environment values. Examples include proxies, client
certificates, credentials, privacy, telemetry and retention settings.
Do not read settings files. Stop if unsure. Never remove a variable
that stops the launch. Claude Desktop with
ANTHROPIC_BASE_URL stops before launch. Synthetic content goes to the local CLI
account, which may differ from the parent account. No automatic login.
Use python3 -I -B /path/to/external/skills/dev-gate/scripts/static_review.py
from the synthetic clone root. Run in the background for a long test and
wait for the final private JSON. Keep its identity fields out of public text. Never invoke from production review or CI.
Earlier reviewer text can also contain private data. Keep the entire output private.
The pack digest is SHA-256 of the raw SHA-256 digests of the seven
program inputs sorted by resolved path, excluding the separate brief.
"""

import argparse
import asyncio
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import signal
import sys
import tempfile

HERE = Path(__file__).resolve().parent
if sys.flags.isolated:
    sys.path.insert(0, str(HERE))

from restricted_transport import Incomplete, launch, readback, require
from restricted_packet import collect, snapshot, CORE, RULES

ADAPTER = HERE.parent / "references/restricted-review.md"
READER = CORE / "scripts/model_effort_readback.py"
CONFIG = CORE / "model-config.json"


def trusted(path):
    path = path.resolve(strict=True)
    require(path.is_file() and os.access(path, os.X_OK), "CLI")
    for item in (path, *path.parents):
        meta = item.stat()
        require(
            meta.st_uid in (0, os.getuid()) and not meta.st_mode & 0o022 and not (item / ".git").exists(),
            "CLI location",
        )
    return path


def fingerprint(files):
    return [(str(p), hashlib.sha256(p.read_bytes()).digest()) for p in sorted(files)]


def packet_files(root):
    files = []
    for item in root.rglob("*"):
        require(not item.is_symlink(), "packet link")
        if not item.is_dir():
            require(item.is_file() and item.stat().st_nlink == 1, "packet type")
            files.append(item)
    return fingerprint(files)


def check_root(root):
    for path in root.parents:
        require(
            not any(
                (path / s).exists()
                for s in (".git", "CLAUDE.md", "CLAUDE.local.md", "AGENTS.md", ".claude")
            ),
            "parent instructions",
        )


ROLES = {
    "review-deep": "Perform the general review.",
    "review-security": "Perform the security review.",
}


def probe(args):
    require(sys.flags.isolated and sys.dont_write_bytecode, "use -I -B")
    parent = os.environ.get("CLAUDE_CODE_SESSION_ID", "")
    require(re.fullmatch("[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}", parent), "parent")
    require(not any((p / ".git").exists() for p in HERE.parents), "external copy only")
    cli = trusted(Path(shutil.which("claude") or ""))
    bound = [
        HERE / "static_review.py",
        HERE / "restricted_transport.py",
        HERE / "restricted_packet.py",
        ADAPTER,
        CONFIG,
        READER,
        RULES,
        args.brief,
    ]
    require(
        args.brief.is_absolute() and args.brief.resolve() == args.brief and args.brief.is_file(), "brief"
    )
    before = snapshot(), fingerprint(bound)
    pack = hashlib.sha256(
        b"".join(digest for name, digest in before[1] if name != str(args.brief))
    ).hexdigest()
    require(before[0][0] == args.head and before[0][1] == hashlib.sha256(b"").hexdigest(), "dirty target")
    role = json.loads(CONFIG.read_bytes())["roles"][args.role]
    require(role["family"] == "opus" and role["effort"][0] == "xhigh", "exercise role")
    with tempfile.TemporaryDirectory(prefix="review-") as temp:
        folder = Path(temp).resolve()
        root = folder / "work"
        source = folder / "source"
        root.mkdir()
        source.mkdir()
        check_root(root)
        mandatory, index = collect(
            source, args.base, args.head, args.brief.read_bytes(), args.cite, args.digest, args.search
        )
        (source / "index.txt").write_text(index, encoding="utf-8")
        required = {root / "packet" / path.relative_to(source): value for path, value in mandatory.items()}
        required[root / "packet/index.txt"] = index
        packet = [
            (str(root / "packet" / Path(path).relative_to(source)), digest)
            for path, digest in packet_files(source)
        ]
        adapter = ROLES[args.role] + "\n" + ADAPTER.read_text(encoding="utf-8")
        require(before == (snapshot(), fingerprint(bound)), "preflight drift")
        stream = asyncio.run(launch(cli, root, source, adapter, required, role, proxy=getattr(args, "proxy", None)))
        require(stream.session != parent, "parent reuse")
        check = readback(READER, stream, role)
        require(packet_files(root) == packet and before == (snapshot(), fingerprint(bound)), "drift")
        complete = stream.result.rstrip().split("\n")[-1] == "PROBE COMPLETE"
        return dict(
            qualification="NOT COUNTABLE",
            transport="complete" if complete else "incomplete",
            pack=pack,
            readback=check,
            cli=stream.version,
            maintenance="baseline" if stream.version == "2.1.339" else "unmeasured version",
            base=args.base,
            head=args.head,
            role=args.role,
            limitations=stream.limitations,
            brief=hashlib.sha256(args.brief.read_bytes()).hexdigest(),
            packet=hashlib.sha256(b"".join(digest for _, digest in packet)).hexdigest(),
            parts=len(mandatory),
            exercise=stream.result,
        )


class Parser(argparse.ArgumentParser):
    def error(self, message):
        raise Incomplete("arguments")


def main():
    parser = Parser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--synthetic", action="store_true", required=True)
    for option in ("base", "head", "digest"):
        parser.add_argument("--" + option, required=True)
    parser.add_argument("--role", choices=("review-deep", "review-security"), required=True)
    parser.add_argument("--proxy", choices=("inherit",))
    parser.add_argument("--brief", type=Path, required=True)
    parser.add_argument("--cite", action="append", default=[])
    parser.add_argument("--search", action="append", default=[])
    os.umask(0o077)
    try:
        result = probe(parser.parse_args())
    except (KeyboardInterrupt, Exception) as exc:
        reason = (
            str(exc)
            if isinstance(exc, Incomplete)
            else "interrupted"
            if isinstance(exc, KeyboardInterrupt)
            else type(exc).__name__
        )
        print(json.dumps(dict(qualification="NOT COUNTABLE", transport="incomplete", reason=reason)))
        return 1
    print(json.dumps(result, ensure_ascii=True))
    return 0 if result["transport"] == "complete" else 1


if __name__ == "__main__":
    # Let asyncio cancel the task and run its child/process-group cleanup.
    signal.signal(signal.SIGTERM, signal.default_int_handler)
    sys.exit(main())
