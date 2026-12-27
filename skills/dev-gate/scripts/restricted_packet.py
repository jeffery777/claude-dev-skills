"""Build a private, non-counting merge review exercise from Git objects."""

import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import unicodedata

from restricted_transport import require


LIMIT = 233300
PIN = "6625c44cda73e39aa48c426513240ed12b60abdf"
HERE = Path(__file__).resolve().parent
CORE = HERE.parents[1] / "dev-core"
RULES = CORE / "scripts/project_rules.py"


def clean_env():
    env = {"PATH": "/usr/bin:/bin", "LC_ALL": "C"}
    if sys.platform == "darwin":
        env["TMPDIR"] = (
            subprocess.check_output(["/usr/bin/getconf", "DARWIN_USER_TEMP_DIR"], env=env).decode().strip()
        )
    return env


def git(*args, grep=False):
    env = dict(
        clean_env(),
        GIT_CONFIG_GLOBAL=os.devnull,
        GIT_CONFIG_NOSYSTEM="1",
        GIT_TERMINAL_PROMPT="0",
        GIT_ALLOW_PROTOCOL="",
    )
    result = subprocess.run(
        [
            "/usr/bin/git",
            "--no-replace-objects",
            "--no-optional-locks",
            "--no-lazy-fetch",
            "-c",
            "core.fsmonitor=false",
            *args,
        ],
        env=env,
        stdin=subprocess.DEVNULL,
        capture_output=True,
        timeout=60,
    )
    require(
        not result.stderr
        and (result.returncode == 0 or (grep and result.returncode == 1 and not result.stdout)),
        "git",
    )
    return result.stdout


def sha(data):
    return hashlib.sha256(data).hexdigest()


def snapshot():
    return (
        git("rev-parse", "HEAD").decode().strip(),
        sha(git("status", "--porcelain=v1", "--untracked-files=all")),
        sha(git("diff", "HEAD", "--binary", "--no-ext-diff", "--no-textconv")),
        sha(
            git(
                "diff", "--cached", "--binary", "--no-ext-diff", "--no-textconv", "--ignore-submodules=none"
            )
        ),
    )


def show_text(raw):
    require(
        b"\0" not in raw and not raw.startswith(b"version https://git-lfs.github.com/spec/"),
        "binary or LFS",
    )
    text = raw.decode("utf-8")
    if "\r" in text:
        return text.replace("\\", "\\\\").replace("\r", "\\r")
    return text


def chunks(text):
    buf, start, size, lines = [], 1, 0, 0
    for c in text:
        length = len(c.encode())
        if size + length > 10240 or lines >= 220:
            yield start, "".join(buf)
            start += lines
            buf, size, lines = [], 0, 0
        buf.append(c)
        size += length
        lines += int(c == "\n")
    if buf:
        yield start, "".join(buf)


def safe_name(path):
    fields = path.split("/")
    require(all(p not in ("", ".", "..") and p.isprintable() and p == p.strip() for p in fields), "path")
    return "/".join(
        "data-" + p
        if p.startswith(".") or p.casefold() in ("claude.md", "agents.md", "claude.local.md")
        else p
        for p in fields
    )


def pages(action, opts, base, head):
    content = bytearray()
    number = 1
    while True:
        cmd = [
            "/usr/bin/python3",
            "-I",
            "-S",
            "-B",
            str(RULES),
            action,
            "--expect-blob",
            PIN,
            *opts,
            "--page",
            str(number),
        ]
        result = subprocess.run(
            cmd, capture_output=True, timeout=60, env=clean_env(), stdin=subprocess.DEVNULL
        )
        require(result.returncode == 0 and not result.stderr, "rule tool")
        first, header, *rows, end = result.stdout.split(b"\n")[:-1]
        require(
            first == b"PREFLIGHT PASS"
            and header.startswith(b"META ")
            and rows
            and result.stdout.endswith(b"\n"),
            "rule frame",
        )
        meta = json.loads(header[5:])
        require(
            meta["kind"] == action
            and meta["target"] == opts[opts.index("--target") + 1]
            and meta["mode"] == "merge",
            "rule target",
        )
        if number == 1:
            digest, total = meta["digest"], meta["pages"]
        require(
            meta["digest"] == digest
            and meta["offset"] == len(content)
            and meta["page"] == number <= total == meta["pages"]
            and meta["base"] == base
            and meta["head"] == head
            and end == f"END {number}/{total} {digest}".encode(),
            "rule coverage",
        )
        content.extend(b"\n".join(rows) + b"\n")
        if number == total:
            return digest, bytes(content), total
        number += 1


def rule_rows(raw):
    pieces = []
    for line in raw.splitlines():
        if line.startswith(b"PART "):
            _, count, piece = line.split(b" ", 2)
            i, n = map(int, count.split(b"/"))
            require(i == len(pieces) + 1 <= n, "part")
            pieces.append(piece)
            if i < n:
                continue
            line, pieces = b"".join(pieces), []
        require(not pieces and line.startswith(b"DATA "), "row")
        yield json.loads(line[5:])
    require(not pieces, "missing part")


def rules(target, base, head, cites, expected):
    tool = RULES.read_bytes()
    require(hashlib.sha1(b"blob %d\0" % len(tool) + tool).hexdigest() == PIN, "pin")
    opts = ["--target", target, "--namespace", "commit", "--mode", "merge"]
    for value in cites:
        require(re.fullmatch("[0-9a-f]{64}", value), "citation")
        opts += ["--cite", value]
    digest, gathered, count = pages("gather", opts, base, head)
    require(digest == expected, "main gather mismatch")
    opts += ["--top-hex", bytes(Path.cwd()).hex(), "--digest", digest]
    require(pages("check", opts, base, head) == (digest, gathered, count), "rule mismatch")
    yield "gather/check", f"exit 0 each, {count} pages each\n"
    for row in rule_rows(gathered):
        if row["kind"] == "absent":
            yield "absent", row["display"] + "\n"
        if row["kind"] != "rule":
            continue
        require("target_hex" not in row, "linked rule")
        args = opts + ["--layer", row["layer"], "--path-id", row["path_id"], "--blob", row["blob"]]
        actual, text, total = pages("show", args, base, head)
        require(actual == digest, "show mismatch")
        yield f"show {row['layer']} {row['display']} exit 0 pages {total}", text.decode()


def collect(root, target, head, brief, cites, expected, searches):
    blocked = {
        "GIT_DIR",
        "GIT_WORK_TREE",
        "GIT_INDEX_FILE",
        "GIT_OBJECT_DIRECTORY",
        "GIT_ALTERNATE_OBJECT_DIRECTORIES",
        "GIT_COMMON_DIR",
        "GIT_NAMESPACE",
        "GIT_CONFIG",
        "GIT_EXTERNAL_DIFF",
        "GIT_CEILING_DIRECTORIES",
        "GIT_DISCOVERY_ACROSS_FILESYSTEM",
        "GIT_REPLACE_REF_BASE",
        "GIT_NO_REPLACE_OBJECTS",
        "GIT_SHALLOW_FILE",
        "GIT_GRAFT_FILE",
    }
    require(not any(k in blocked or k.startswith("GIT_CONFIG_") for k in os.environ), "Git overrides")
    require(all(re.fullmatch("[0-9a-f]{40}(?:[0-9a-f]{24})?", x) for x in (target, head)), "revision")
    require(
        git("rev-parse", "--show-toplevel") == bytes(Path.cwd()) + b"\n"
        and git("rev-parse", "HEAD") == head.encode() + b"\n",
        "head",
    )
    bases = git("merge-base", "--all", target, head).decode().splitlines()
    require(len(bases) == 1, "merge base count")
    base = bases[0]
    sections = [
        ("brief" + (" CR escaped" if b"\r" in brief else ""), show_text(brief)),
        (f"git merge-base --all {target} {head} exit 0", base + "\n"),
        ("base rules and candidate changes", "Only base rules apply.\n"),
    ]
    sections.extend(rules(target, base, head, cites, expected))
    patch = git(
        "-c",
        "core.quotePath=false",
        "diff",
        "--no-relative",
        "--no-ext-diff",
        "--no-textconv",
        "--text",
        "--no-color",
        "--ignore-submodules=none",
        "--submodule=short",
        base,
        head,
    )
    sections.append(
        (
            f"git diff --text {base} {head} exit 0" + (" CR escaped" if b"\r" in patch else ""),
            show_text(patch) or "no changes\n",
        )
    )
    commits = git("rev-list", "--reverse", f"{target}..{head}").decode().splitlines()
    sections.append((f"git rev-list --reverse {target}..{head} exit 0", f"{len(commits)} commits\n"))
    for oid in commits:
        parents = git("rev-list", "--parents", "-n", "1", oid).split()[1:]
        sections.append(
            (
                f"git rev-list --parents -n 1 {oid} exit 0",
                f"{len(parents)} parents" + ("; review merge manually" if len(parents) > 1 else "") + "\n",
            )
        )
        names = git(
            "-c",
            "core.quotePath=false",
            "diff",
            "--text",
            "--name-status",
            "--no-ext-diff",
            "--no-textconv",
            oid + "^1",
            oid,
        )
        sections.append(
            (f"git diff --text --name-status {oid}^1 {oid} exit 0", names.decode() or "no changes\n")
        )
        flags = (
            "--literal-pathspecs",
            "-c",
            "core.quotePath=false",
            "diff",
            "--no-relative",
            "--no-ext-diff",
            "--no-textconv",
            "--no-renames",
            "--text",
            "--no-color",
            "--ignore-submodules=none",
        )
        for flag, path in (("--name-only", "docs/requirements"), ("-U0", "docs/requirements/log.md")):
            result = git(*flags, flag, oid + "^1", oid, "--", path)
            sections.append(
                (
                    f"git diff --text {flag} {path} {oid}^1 {oid} exit 0"
                    + (" CR escaped" if b"\r" in result else ""),
                    show_text(result) or "no changes\n",
                )
            )
    if not searches:
        sections.append(("search plan", "no search terms provided\n"))
    for term in searches:
        require(term and term.isprintable() and "'" not in term and "\\" not in term, "search")
        hits = git(
            "--literal-pathspecs",
            "-c",
            "core.quotePath=false",
            "grep",
            "-c",
            "-F",
            "-i",
            "-e",
            term,
            head,
            "--",
            grep=True,
        )
        sections.append(
            (f"git grep -c -F -i -e {term} {head} exit {0 if hits else 1}", hits.decode() or "no hits\n")
        )
    listing = []
    for layer, oid in (("base", base), ("head", head)):
        seen = set()
        entries = git("ls-tree", "-rz", oid).split(b"\0")[:-1]
        for row in entries:
            meta, raw = row.split(b"\t", 1)
            mode, kind, obj = meta.decode().split()
            require(kind == "blob" and mode in ("100644", "100755"), "unsupported entry")
            path = raw.decode()
            dest = root / layer / safe_name(path)
            key = unicodedata.normalize("NFC", str(dest)).casefold()
            require(key not in seen, "path collision")
            seen.add(key)
            dest.parent.mkdir(parents=True, exist_ok=True)
            data = git("cat-file", "blob", obj)
            with dest.open("x", encoding="utf-8") as f:
                f.write(show_text(data))
            listing.append(
                [
                    layer,
                    path,
                    "packet/" + str(dest.relative_to(root)),
                    mode,
                    obj,
                    "CR escaped" if b"\r" in data else "raw",
                ]
            )
        sections.append((f"git ls-tree and cat-file {layer} exit 0", f"{len(entries)} files\n"))
    index = root / "paths.json"
    index.write_text(
        "[\n" + ",\n".join((json.dumps(row, ensure_ascii=False) for row in listing)) + "\n]\n",
        encoding="utf-8",
    )
    # Keep small evidence together. The section map is data, never a command.
    contents = []
    steps = []
    line = 1
    for label, value in sections:
        require(value, "empty section")
        rows = value.count("\n") + int(not value.endswith("\n"))
        contents.append(f"=== {label} ===\n")
        line += 1
        steps.append(
            [
                label,
                line,
                0 if label.startswith("git grep ") and value == "no hits\n" else rows,
                len(value.encode()),
            ]
        )
        contents.append(value if value.endswith("\n") else value + "\n")
        line += rows
    combined = "".join(contents)
    required = {}
    manifest = []
    byte_offset = 0
    for start, part in chunks(combined):
        dest = root / f"part-{len(required):05d}"
        dest.write_text(part, encoding="utf-8")
        required[dest] = part
        length = len(part.encode())
        manifest.append(["packet/" + dest.name, start, length, byte_offset])
        byte_offset += length

    def rows(items):
        return ",\n".join(json.dumps(row) for row in items)

    index_text = (
        json.dumps(dict(base=base, head=head))[:-1]
        + ',\n"steps": [\n'
        + rows(steps)
        + '\n],\n"parts": [\n'
        + rows(manifest)
        + "\n]}"
    )
    require(len(index_text.encode()) <= 10240 and len(index_text.splitlines()) <= 220, "index size")
    require(len(combined.encode()) + len(index_text.encode()) <= LIMIT, "mandatory input")
    return required, index_text
