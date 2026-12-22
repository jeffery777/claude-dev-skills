"""Bind a single earlier report for the main agent (REQ-037). Never emit its text."""
import hashlib
import os
from pathlib import Path
import re
import stat
import subprocess
import sys
import unicodedata


BLOCKED = {
    "GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_OBJECT_DIRECTORY",
    "GIT_ALTERNATE_OBJECT_DIRECTORIES", "GIT_COMMON_DIR", "GIT_NAMESPACE",
    "GIT_CONFIG", "GIT_EXTERNAL_DIFF", "GIT_CEILING_DIRECTORIES",
    "GIT_DISCOVERY_ACROSS_FILESYSTEM", "GIT_REPLACE_REF_BASE",
    "GIT_NO_REPLACE_OBJECTS", "GIT_SHALLOW_FILE", "GIT_GRAFT_FILE",
}
LIMIT = 1024 * 1024
SHOW_LIMIT = 16900
COMMON = {"objective", "path", "ordinal"}
COMPARE = {"worktree": {"brief-path", "expect-blob", "expect-digest"},
           "commit": {"brief-commit", "brief-blob"}}


class Refusal(Exception):
    """Only fixed reasons may cross the output boundary."""


def require(ok, reason="refused"):
    if not ok:
        raise Refusal(reason)


def components(path):
    parts = path.split("/")
    require(all(re.fullmatch(r"[A-Za-z0-9._-]+", s) and
                s.lower() not in (".", "..", ".git") for s in parts))
    return parts


def arguments(argv):
    mode, *flags = argv
    require(mode in COMPARE)
    args = {}
    for flag in flags:
        name, sep, value = flag[2:].partition("=")
        require(flag.startswith("--") and sep and value and name not in args)
        args[name] = value
    names = COMMON if mode == "worktree" else COMMON | {"commit"}
    require(set(args) in (names, names | COMPARE[mode]))
    require(re.fullmatch("[1-9][0-9]*", args["ordinal"]))
    parts = components(args["path"])
    require(len(parts) >= 4 and parts[:3] == [".dev", args["objective"], "reviews"])
    if mode == "worktree":
        require(parts[-1].endswith(".md"))
    if "brief-path" in args:
        require(args["brief-path"].startswith("/"))
        components(args["brief-path"][1:])
    for name in set(args) - COMMON - {"brief-path"}:
        require(re.fullmatch("[0-9a-f]{40}|[0-9a-f]{64}", args[name]))
    if "expect-digest" in args:
        require(len(args["expect-digest"]) == 64)
    return mode, args, parts


def private_temp():
    # The macOS Git shim can create xcrun_db even during the first rev-parse.
    raw = Path(os.environ["TMPDIR"])
    require(raw.is_absolute())
    tmp = raw.resolve(strict=True)
    meta = tmp.stat()
    require(tmp.is_dir() and meta.st_uid == os.getuid() and stat.S_IMODE(meta.st_mode) == 0o700)
    top = Path.cwd()
    for directory in (tmp, *tmp.parents):
        require(not directory.samefile(top))
        # Also cover linked worktrees and a separate common Git directory.
        require(not (directory / ".git").exists())
        require(not ((directory / "HEAD").is_file() and (directory / "objects").is_dir()))
    return str(tmp)


def git(*args, data=b""):
    env = dict(PATH="/usr/bin:/bin", LC_ALL="C", GIT_CONFIG_NOSYSTEM="1",
               GIT_CONFIG_GLOBAL="/dev/null", GIT_TERMINAL_PROMPT="0", GIT_ALLOW_PROTOCOL="")
    if sys.platform == "darwin":
        env["TMPDIR"] = private_temp()
    cmd = ["git", "--no-pager", "--no-replace-objects", "--no-optional-locks",
           "--no-lazy-fetch", "-c", "core.fsmonitor=false",
           "-c", "core.untrackedCache=false", "-c", "submodule.recurse=false", *args]
    result = subprocess.run(cmd, input=data, env=env, capture_output=True, timeout=30)
    require(not result.returncode and not result.stderr, "unavailable")
    return result.stdout


def check_location(entry, common, worktrees):
    # On a case-insensitive host, resolved spellings can differ for one directory.
    for parent in entry.parents:
        require(not parent.samefile(common))
        require(not any(parent.samefile(tree) for tree in worktrees))


def preflight():
    require(sys.flags.isolated and sys.flags.no_site and sys.dont_write_bytecode)
    require(not any(k in BLOCKED or k.startswith("GIT_CONFIG_") for k in os.environ))
    top = Path.cwd()
    require(top != Path("/") and git("rev-parse", "--show-toplevel") == os.fsencode(top) + b"\n")
    common = git("rev-parse", "--path-format=absolute", "--git-common-dir")
    require(common.endswith(b"\n"))
    entry = Path(__file__).resolve(strict=True)
    trees = []
    for row in git("worktree", "list", "--porcelain", "-z").split(b"\0"):
        require(row.partition(b" ")[0] != b"prunable", "unavailable")
        if row.startswith(b"worktree "):
            tree = Path(os.fsdecode(row[9:]))
            require(tree.is_dir(), "unavailable")
            trees.append(tree)
    require(any(tree.samefile(top) for tree in trees))
    check_location(entry, Path(os.fsdecode(common[:-1])), trees)
    width = {b"sha1\n": 40, b"sha256\n": 64}[git("rev-parse", "--show-object-format")]
    return top, width


def check_gitlinks(parts):
    # An untracked report is eligible. A gitlink in any index stage is not.
    prefixes = {"/".join(parts[:n]).encode().lower() for n in range(1, len(parts) + 1)}
    rows = git("ls-files", "--stage", "-z", "--", ":(icase,literal).dev")
    for row in rows.split(b"\0"):
        if row.partition(b"\t")[2].lower() in prefixes:
            require(not row.startswith(b"160000 "))


def regular_file(top, parts):
    flags = os.O_RDONLY | os.O_NOFOLLOW
    parent = os.open(top, flags | os.O_DIRECTORY)
    try:
        for name in parts[:-1]:
            require(stat.S_ISDIR(os.lstat(name, dir_fd=parent).st_mode))
            child = os.open(name, flags | os.O_DIRECTORY, dir_fd=parent)
            os.close(parent)
            parent = child
            try:
                os.lstat(".git", dir_fd=parent)
            except FileNotFoundError:
                continue
            raise Refusal("refused")
        require(stat.S_ISREG(os.lstat(parts[-1], dir_fd=parent).st_mode))
        fd = os.open(parts[-1], flags | os.O_NONBLOCK, dir_fd=parent)
        with os.fdopen(fd, "rb") as stream:
            require(stat.S_ISREG(os.fstat(fd).st_mode))
            data = stream.read(LIMIT + 1)
            require(len(data) <= LIMIT, "too-large")
            return data
    finally:
        os.close(parent)


def commit_file(args, width):
    commit = args["commit"]
    require(len(commit) == width and git("cat-file", "-t", commit) == b"commit\n")
    row = git("--literal-pathspecs", "ls-tree", "--full-tree", "-z", commit, "--", args["path"])
    require(row, "missing")
    meta, _, path = row.partition(b"\t")
    require(path == args["path"].encode() + b"\0")
    mode, kind, oid = meta.decode("ascii").split()
    require(mode in ("100644", "100755") and kind == "blob")
    require(len(oid) == width and re.fullmatch("[0-9a-f]+", oid))
    if "brief-commit" in args:
        require((commit, oid) == (args["brief-commit"], args["brief-blob"]), "mismatch")
    size = int(git("cat-file", "-s", oid))
    require(size <= SHOW_LIMIT, "too-large")
    data = git("show", "--no-textconv", oid + "^{blob}", "--")
    require(len(data) == size, "unavailable")
    return data, oid, commit


def bind(argv):
    mode, args, parts = arguments(argv)
    top, width = preflight()
    if mode == "worktree":
        components(str(top)[1:])
        key = hashlib.sha256(os.fsencode(top) + b"\0" + args["path"].encode()).hexdigest()
        if "brief-path" in args:
            require(args["brief-path"] == str(top / args["path"]) and
                    key == args["expect-digest"], "mismatch")
        check_gitlinks(parts)
        try:
            data = regular_file(top, parts)
        except FileNotFoundError:
            raise Refusal("missing") from None
        oid = git("hash-object", "--no-filters", "--stdin", data=data).decode("ascii").removesuffix("\n")
        require(len(oid) == width and re.fullmatch("[0-9a-f]+", oid))
        if "expect-blob" in args:
            require(oid == args["expect-blob"], "mismatch")
    else:
        data, oid, key = commit_file(args, width)
    text = data.decode("utf-8").replace("\r\n", "\n")
    require(text and all(c in "\n\t" or (unicodedata.category(c) != "Cc"
                                         and c not in "\u2028\u2029") for c in text))
    return f"bound {mode} {args['ordinal']} {oid} {len(data)} {key}"


if __name__ == "__main__":
    try:
        print(bind(sys.argv[1:]))
    except (Exception, KeyboardInterrupt) as error:
        reason = "unavailable"
        if isinstance(error, Refusal):
            reason = str(error)
        elif isinstance(error, (UnicodeError, ValueError)):
            reason = "refused"
        print("not-read", reason)
        sys.exit(1)
