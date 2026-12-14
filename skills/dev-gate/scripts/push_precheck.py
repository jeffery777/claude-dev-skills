#!/usr/bin/env python3
"""Deterministic pre-checks of R-REV-9 push steps 4a and 4b (Issue #68, Issue #137, REQ-011; stdlib only).

Usage (run in the worktree of the dry-run, as `python3 -I`):
  push_precheck.py verify --dry-run FILE --remote-ids FILE
  push_precheck.py pr-records --dry-run FILE --remote-ids FILE

FILE of --dry-run is the saved output of the real push command with
`--dry-run --porcelain` added; FILE of --remote-ids is the step 6 ID list (one
full object ID per line). verify runs the source checks of step 7 on the
tab-separated ref lines: at least one ref line; one `:` per refspec; no `+`
(forced update), `-` (delete) or `!` (rejected) line; a known flag; for each
line except `=` (up to date), source and destination names of
[A-Za-z0-9._/-]+, a source that starts with refs/heads/ or refs/tags/ or is a
full object ID, an old value (`<old>..<new>` or `<old>...<new>`) that is the
start of a remote ID, and a source that is a commit or a tag whose target is a commit.
verify output carries only counts and reason codes.

pr-records (step 4b, DL-056) runs the same checks, then, for each pushed
branch whose pushed or old commit has a GitHub profile in .dev/config.json,
asks `gh pr list` for the open pull requests of that branch. For a branch
with one, it reads the diff of every commit that the push sends for that
branch, except merge commits, and reports each added line of a new file under
.dev/<objective-id>/reviews/ (rule P) and each added line that names the start
(7 to 64 hexadecimal characters) of a commit of the pull request or of a
commit that the push sends for that branch (rule H). Its output carries counts, reason codes, and for each hit the
commit, the file path (escaped) and the line number; never the text of a
line and never gh output. Every output line starts with `R-REV-9 step 4b:`.

Neither replaces any scan: steps 6 to 8 of R-REV-9 always run.

Every git call is `git --no-replace-objects ...` and every gh call is a
subprocess without a shell; a git or gh error is a STOP, never an empty result.

Exit codes: 0 the checks passed (pr-records: no hit; it is no evidence that the
push holds no record); 2 `STOP <reason>` (a failed check, bad input, a git or
gh error or an unexpected error) or, for pr-records, `pr-record` hits: stop the
push; 3 (pr-records only) `NOT_RUN no-profile`: a pushed branch has no GitHub
profile and no hit or stop was found.
"""

from __future__ import annotations

import argparse
import bisect
import json
import os
import re
import stat
import subprocess
import sys

NAME_RE = re.compile(r"[A-Za-z0-9._/-]+")
ID_RE = {"sha1": re.compile(r"[0-9a-f]{40}"), "sha256": re.compile(r"[0-9a-f]{64}")}
OLD_NEW_RE = re.compile(r"([0-9a-f]+)\.\.\.?[0-9a-f]+")
PORCELAIN_FLAGS = {" ", "*", "="}
# pr-records (step 4b)
REPO_RE = re.compile(r"[A-Za-z0-9-]+/(?!\.\.?\Z)[A-Za-z0-9._-]+")  # as platform_profile.py
GH_TIMEOUT = 60  # seconds for one gh call
GH_LIMIT = 100
GH_DROP = ("GH_HOST", "GH_REPO", "GH_DEBUG", "DEBUG", "GH_FORCE_TTY", "CLICOLOR_FORCE")
GH_SET = {"GH_PROMPT_DISABLED": "1", "GH_NO_UPDATE_NOTIFIER": "1", "NO_COLOR": "1"}
GH_KEYS = {"number": int, "headRefName": str, "headRefOid": str, "baseRefOid": str, "isCrossRepository": bool}
LOG_ARGS = ("-c", "core.quotePath=true", "log", "--no-walk=unsorted", "--stdin", "--format=%x00commit %H",
            "--root", "--no-color", "--no-relative", "--src-prefix=a/", "--dst-prefix=b/",
            "--no-show-signature", "--no-ext-diff", "--no-textconv", "--text", "--no-renames", "-p", "-U0",
            "--inter-hunk-context=0", "--ignore-submodules=none", "--submodule=short")
LOG_DROP = ("GIT_DIFF_OPTS", "GIT_EXTERNAL_DIFF")
REVIEWS_RE = re.compile(rb"\.dev/[^/]+/reviews/")
HEX_RE = re.compile(rb"(?<![0-9A-Za-z])[0-9a-fA-F]{7,64}(?![0-9A-Za-z])")
HUNK_RE = re.compile(rb"@@ -([0-9]+)(?:,([0-9]+))? \+([0-9]+)(?:,([0-9]+))? @@(?: .*)?", re.S)
P4B = "R-REV-9 step 4b:"


class Stop(Exception):
    pass


def git(*args: str, stdin: bytes = b"", drop: tuple[str, ...] = ()) -> bytes:
    """stdout of `git --no-replace-objects <args>`; any nonzero exit raises Stop."""
    env = {k: v for k, v in os.environ.items() if k not in drop}
    env["LC_ALL"] = "C"
    proc = subprocess.run(["git", "--no-replace-objects", *args], input=stdin, capture_output=True, env=env)
    if proc.returncode != 0:
        raise Stop(f"git {args[0]} failed (exit {proc.returncode})")
    return proc.stdout


def ascii_line(out: bytes) -> str:
    if not out.endswith(b"\n") or b"\n" in out[:-1]:
        raise Stop("unexpected git output")
    try:
        return out[:-1].decode("ascii")
    except UnicodeDecodeError:
        raise Stop("unexpected git output") from None


def read_text(path: str) -> str:
    """The UTF-8 text of a regular file (not a symlink)."""
    try:
        if not stat.S_ISREG(os.lstat(path).st_mode):
            raise Stop("input file unreadable")
        fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
        with open(fd, "rb") as fh:
            if not stat.S_ISREG(os.fstat(fh.fileno()).st_mode):
                raise Stop("input file unreadable")
            data = fh.read()
    except OSError:
        raise Stop("input file unreadable") from None
    try:
        return data.decode("utf-8")
    except UnicodeDecodeError:
        raise Stop("input file not UTF-8") from None


def checked_push(dry_run: str, remote_ids_file: str):
    """The checks of step 4a. Returns (ID pattern, remote IDs, ref line count, [(source, destination, old)])."""
    fmt = ascii_line(git("rev-parse", "--show-object-format"))
    if fmt not in ID_RE:
        raise Stop("unknown object format")
    rid = ID_RE[fmt]
    dry = read_text(dry_run)
    remote_ids = read_text(remote_ids_file).split("\n")
    if remote_ids[-1] == "":
        remote_ids.pop()
    if not all(rid.fullmatch(i) for i in remote_ids):
        raise Stop("remote-id")

    ref_lines = [line.split("\t") for line in dry.split("\n") if line.count("\t") >= 2]
    if not ref_lines:
        raise Stop("no-ref-line")
    entries: list[tuple[str, str, str | None]] = []
    for f in ref_lines:
        flag, spec, summary = f[0], f[1], f[2]
        if spec.count(":") != 1:
            raise Stop("refspec")
        if flag in ("+", "-"):
            raise Stop("force-or-delete")
        if flag == "!":
            raise Stop("rejected")
        if flag not in PORCELAIN_FLAGS:
            raise Stop("flag")
        if flag == "=":
            continue
        src, dst = spec.split(":")
        if not NAME_RE.fullmatch(src) or not NAME_RE.fullmatch(dst):
            raise Stop("name")
        if not (src.startswith("refs/heads/") or src.startswith("refs/tags/") or rid.fullmatch(src)):
            raise Stop("source")
        m = OLD_NEW_RE.match(summary)
        if m and not any(i.startswith(m.group(1)) for i in remote_ids):
            raise Stop("old-value")
        entries.append((src, dst, m.group(1) if m else None))

    for src, _, _ in entries:  # every name above is checked before it goes into a command
        kind = ascii_line(git("cat-file", "-t", src))
        if kind == "tag":
            lines = git("cat-file", "-p", src).split(b"\n")
            if len(lines) < 2 or lines[1] != b"type commit":
                raise Stop("source-type")
        elif kind != "commit":
            raise Stop("source-type")
    return rid, remote_ids, len(ref_lines), entries


def verify(dry_run: str, remote_ids_file: str) -> int:
    _, _, count, _ = checked_push(dry_run, remote_ids_file)
    print(f"R-REV-9 step 4a: checks passed for {count} ref lines; steps 6 to 8 still run")
    return 0


def _no_duplicates(pairs):
    keys = [k for k, _ in pairs]
    if len(keys) != len(set(keys)):
        raise Stop("profile")
    return dict(pairs)


def profile_repo(commit: str) -> str | None:
    """The GitHub repository of the profile in .dev/config.json of a commit, or None (no file, no profile)."""
    out = git("ls-tree", "--full-tree", "-z", commit, "--", ".dev/config.json")
    if out == b"":
        return None
    entries = out.split(b"\0")
    if len(entries) != 2 or entries[1] != b"":
        raise Stop("profile")
    head, _, path = entries[0].partition(b"\t")
    fields = head.split(b" ")
    if path != b".dev/config.json" or len(fields) != 3 or fields[1] != b"blob":
        raise Stop("profile")
    try:
        data = json.loads(git("cat-file", "blob", fields[2].decode("ascii")).decode("utf-8"),
                          object_pairs_hook=_no_duplicates)
    except (ValueError, UnicodeDecodeError):
        raise Stop("profile") from None
    if not isinstance(data, dict):
        raise Stop("profile")
    if "platform_profile" not in data:
        return None
    prof = data["platform_profile"]
    if not isinstance(prof, dict) or prof.get("provider") != "github":
        raise Stop("profile")
    repo = prof.get("repository")
    if not isinstance(repo, str) or not REPO_RE.fullmatch(repo) or repo.startswith("-"):
        raise Stop("profile")
    return repo


def open_prs(repo: str, branch: str, rid) -> list[dict]:
    """The open pull requests of a head branch name, from `gh pr list`; every failure is a Stop."""
    env = {k: v for k, v in os.environ.items() if k not in GH_DROP}
    env.update(GH_SET)
    argv = ["gh", "pr", "list", f"--repo=github.com/{repo}", f"--head={branch}", "--state=open",
            "--json=number,headRefName,headRefOid,baseRefOid,isCrossRepository", f"--limit={GH_LIMIT}"]
    try:
        proc = subprocess.run(argv, input=b"", capture_output=True, env=env, timeout=GH_TIMEOUT)
    except FileNotFoundError:
        raise Stop("gh-missing") from None
    except subprocess.TimeoutExpired:
        raise Stop("gh-timeout") from None
    if proc.returncode != 0:
        raise Stop("gh-exit")
    try:
        data = json.loads(proc.stdout.decode("utf-8"))
    except (ValueError, UnicodeDecodeError):
        raise Stop("gh-output") from None
    if not isinstance(data, list):
        raise Stop("gh-output")
    if len(data) >= GH_LIMIT:
        raise Stop("gh-limit")
    for pr in data:
        if not isinstance(pr, dict) or set(pr) != set(GH_KEYS):
            raise Stop("gh-output")
        for key, kind in GH_KEYS.items():
            if type(pr[key]) is not kind:
                raise Stop("gh-output")
        if not rid.fullmatch(pr["headRefOid"]) or not rid.fullmatch(pr["baseRefOid"]):
            raise Stop("gh-output")
    return data


def local_ids(ids: list[str]) -> list[str]:
    """The IDs that are objects in this repository (step 8 of R-REV-9 drops the others the same way)."""
    if not ids:
        return []
    out = git("cat-file", "--batch-check=%(objectname) %(objecttype)", stdin="".join(i + "\n" for i in ids).encode())
    found = []
    for line in out.decode("ascii").split("\n")[:-1]:
        name, _, kind = line.partition(" ")
        if kind != "missing":
            found.append(name)
    return found


def rev_list(*lines: str, merges: bool = True) -> list[str]:
    args = ["rev-list", "--stdin"] if merges else ["rev-list", "--no-merges", "--stdin"]
    out = git(*args, stdin="".join(x + "\n" for x in lines).encode())
    return out.decode("ascii").split("\n")[:-1]


def c_unquote(text: bytes) -> bytes:
    """A path that Git quoted with C rules (core.quotePath), without its quotes."""
    if len(text) < 2 or text[:1] != b'"' or text[-1:] != b'"':
        raise Stop("parse")
    body, out, i = text[1:-1], bytearray(), 0
    simple = {ord("\\"): 92, ord('"'): 34, ord("a"): 7, ord("b"): 8, ord("t"): 9, ord("n"): 10,
              ord("v"): 11, ord("f"): 12, ord("r"): 13}
    while i < len(body):
        c = body[i]
        if c == 34:
            raise Stop("parse")
        if c != 92:
            out.append(c)
            i += 1
            continue
        nxt = body[i + 1:i + 2]
        if nxt and nxt[0] in simple:
            out.append(simple[nxt[0]])
            i += 2
        elif re.fullmatch(rb"[0-3][0-7][0-7]", body[i + 1:i + 4]):
            out.append(int(body[i + 1:i + 4], 8))
            i += 4
        else:
            raise Stop("parse")
    return bytes(out)


def diff_path(rest: bytes, prefix: bytes) -> bytes:
    """The path of a `--- a/…` or `+++ b/…` line after its marker; a trailing TAB removed."""
    if rest.endswith(b"\t"):
        rest = rest[:-1]
    if rest.startswith(b'"'):
        rest = c_unquote(rest)
    if not rest.startswith(prefix) or len(rest) == len(prefix):
        raise Stop("parse")
    return rest[len(prefix):]


def escape_path(path: bytes) -> str:
    return "".join(chr(b) if 0x20 <= b < 0x7f and b != 0x5c else f"\\x{b:02x}" for b in path)


def scan_diff(out: bytes, h_ids: list[str]):
    """Hits [(rule, commit, path, line number, named ID)] in the output of the step 4b log command."""
    hits = []
    commit = None
    path = None  # bytes of the `+++ b/` path, None for /dev/null or no such line yet
    added = False
    minus = plus = 0  # body lines left in the hunk
    line_no = 0
    after_body = False
    lines = out.split(b"\n")
    if lines[-1] != b"":
        raise Stop("parse")
    for line in lines[:-1]:
        if minus or plus:
            if line.startswith(b"-") and minus:
                minus -= 1
            elif line.startswith(b"+") and plus:
                plus -= 1
                if commit is None or path is None:
                    raise Stop("parse")
                if added and REVIEWS_RE.match(path):
                    hits.append(("P", commit, path, line_no, None))
                for m in HEX_RE.finditer(line, 1):
                    word = m.group(0).lower().decode("ascii")
                    k = bisect.bisect_left(h_ids, word)
                    if k < len(h_ids) and h_ids[k].startswith(word):
                        hits.append(("H", commit, path, line_no, h_ids[k]))
                line_no += 1
            elif line == b"\\ No newline at end of file" and after_body:
                pass
            else:
                raise Stop("parse")
            after_body = not line.startswith(b"\\")
            continue
        if line == b"\\ No newline at end of file" and after_body:
            after_body = False
            continue
        after_body = False
        if line.startswith(b"\0commit "):
            commit = line[len(b"\0commit "):].decode("ascii")
            path, added = None, False
        elif commit is None:
            raise Stop("parse")
        elif line == b"":
            pass
        elif line.startswith(b"diff --git "):
            path, added = None, False
        elif line.startswith((b"index ", b"old mode ", b"new mode ", b"deleted file mode ")):
            pass
        elif line.startswith(b"new file mode "):
            added = True
        elif line == b"--- /dev/null" or line == b"+++ /dev/null":
            if line.startswith(b"+"):
                path = None
        elif line.startswith(b"--- "):
            diff_path(line[4:], b"a/")
        elif line.startswith(b"+++ "):
            path = diff_path(line[4:], b"b/")
        else:
            m = HUNK_RE.fullmatch(line)
            if not m:
                raise Stop("parse")
            minus = 1 if m.group(2) is None else int(m.group(2))
            plus = 1 if m.group(4) is None else int(m.group(4))
            line_no = int(m.group(3))
    if minus or plus:
        raise Stop("parse")
    return hits


def pr_records(dry_run: str, remote_ids_file: str) -> int:
    rid, remote_ids, _, entries = checked_push(dry_run, remote_ids_file)
    local_remote = local_ids(remote_ids)
    branch_lines = with_pr = cross = read = unchecked = 0
    hits = []
    for src, dst, old in entries:
        if not dst.startswith("refs/heads/"):
            continue
        branch = dst[len("refs/heads/"):]
        if not branch or branch.startswith("-"):
            raise Stop("branch")
        branch_lines += 1
        old_id = None
        if old is not None:
            full = [i for i in remote_ids if i.startswith(old)]
            if len(full) != 1:
                raise Stop("old-value")
            old_id = full[0]
        repos = {profile_repo(src)}
        if old_id is not None:
            repos.add(profile_repo(old_id))
        repos.discard(None)
        if not repos:
            unchecked += 1
            continue
        counted = []
        for repo in sorted(repos):
            for pr in open_prs(repo, branch, rid):
                if pr["isCrossRepository"] or pr["headRefName"] != branch:
                    cross += pr["isCrossRepository"]
                    continue
                counted.append(pr)
        if not counted:
            continue
        with_pr += 1
        if ascii_line(git("rev-parse", "--is-shallow-repository")) != "false":
            raise Stop("shallow")
        if old_id is not None and not any(pr["headRefOid"] == old_id for pr in counted):
            raise Stop("pr-head-differs")
        ends = sorted({pr[k] for pr in counted for k in ("headRefOid", "baseRefOid")})
        kinds = git("cat-file", "--batch-check=%(objecttype)", stdin="".join(i + "\n" for i in ends).encode())
        if kinds.decode("ascii", "replace").split("\n")[:-1] != ["commit"] * len(ends):
            raise Stop("objects-missing")
        h_set = set()
        for pr in counted:
            h_set.update(rev_list(pr["headRefOid"], "^" + pr["baseRefOid"]))
            h_set.add(pr["headRefOid"])
        not_remote = ["^" + i for i in local_remote]
        h_set.update(rev_list(src, *not_remote))
        commits = rev_list(src, *not_remote, *sorted({"^" + pr["baseRefOid"] for pr in counted}), merges=False)
        read += len(commits)
        if commits:
            out = git(*LOG_ARGS, stdin="".join(c + "\n" for c in commits).encode(), drop=LOG_DROP)
            hits.extend(scan_diff(out, sorted(h_set)))
    if hits:
        for rule, commit, path, line_no, named in hits:
            extra = f" names={named[:12]}" if named else ""
            print(f"{P4B} pr-record {rule} commit={commit[:12]} file={escape_path(path)} line={line_no}{extra}")
        print(f"{P4B} stop and ask the user; a move that the user directs moves the whole record "
              "(verdicts, read-back results, counts), not only the ID")
        return 2
    if unchecked:
        print(f"{P4B} NOT_RUN no-profile {unchecked} unchecked")
        return 3
    print(f"{P4B} no PR-head record found; {branch_lines} branch lines, {with_pr} with an open PR, "
          f"{cross} cross-repository PRs skipped, {read} commits read; steps 6 to 8 still run")
    return 0


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0], add_help=False)
    sub = ap.add_subparsers(dest="command", required=True)
    for name in ("verify", "pr-records"):
        p = sub.add_parser(name, add_help=False)  # -h is no exit-0 pass
        p.add_argument("--dry-run", required=True)
        p.add_argument("--remote-ids", required=True)
    a = ap.parse_args(argv)
    run, prefix = (verify, "") if a.command == "verify" else (pr_records, f"{P4B} ")
    try:
        return run(a.dry_run, a.remote_ids)
    except Stop as exc:
        print(f"{prefix}STOP {exc}")
        return 2
    except Exception:  # an unexpected error: never a pass, never a traceback (it can show paths)
        print(f"{prefix}STOP error")
        return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
