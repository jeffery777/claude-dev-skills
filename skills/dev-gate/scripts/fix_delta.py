#!/usr/bin/env python3
"""Precondition of the Merge Review form `fix-delta` (GitHub Issue #134; standard library only).

Source: `.dev/issue-134/plan.md`, section "D1 Precondition command
`fix_delta.py check`"; cards I134-C1 (a) (allowlist), I134-C2 (a) (caps),
I134-C4 (d) (cumulative diff from the last `full` head F) and I134-C5 (a')
(only in the pack's own repository).

Run form (the only one; the caller checks every value in the command text):
  git --no-replace-objects cat-file blob <full M0>:skills/dev-gate/scripts/fix_delta.py \
    | python3 -I -B - check --base B --recorded-base B0 --recorded-merge-base M0 \
      --full-head F --head H1 --objective <id> --range '<finding ID> <path> <start>-<end>' [--range ...]

Output: exactly one line on stdout, nothing that holds content:
  FIX_DELTA PASS              exit 0
  FIX_DELTA FAIL <token>      exit 1
  FIX_DELTA FAIL BAD_ARGS     exit 2
Every other outcome (no output, more lines, another exit code, no end within
60 s) is FAIL for the caller. Without `pipefail`, an empty script (a base
without this file) exits 0 with no output: that is FAIL too.

Tokens (each names a check, never content):
  BAD_ARGS    the arguments do not parse: unknown or abbreviated option, a
              help option, a missing option
  BY_PATH     the script does not run from stdin (`__file__` is not `<stdin>`)
  IDS         check 1: an ID is not 40 or 64 lowercase hexadecimal digits, does
              not fit the object format, or does not name a commit
  OBJECTIVE   `<id>` does not match [A-Za-z0-9][A-Za-z0-9._-]*, or check 5:
              `git diff-tree -r --name-only M0 F -- .dev/<id>/` lists no path
  RANGES      check 7: a `--range` value has the wrong form or size
  BASE        check 1: B is not B0
  MERGE_BASE  check 2: `merge-base --all` of B and F, or of B and H1, is not
              exactly one line equal to M0
  ANCESTRY    check 3: F is H1, or F is not an ancestor of H1
  MERGES      check 3: F..H1 holds a merge commit
  ENTRIES     check 4: an entry is not status M with mode 100644 on both sides
  PATHS       check 5: a changed path is outside the allowlist
  NUMSTAT     check 6: numstat output that is not only numstat records, a
              binary entry, other paths than check 4, or counts that differ
              from the hunks
  HUNKS       check 6: patch output with a line that is not a header, `-`,
              `+` or `\\` line, counts that differ from a hunk header, other
              paths than check 4, or no hunk at all (identical trees)
  CAPS        check 8: a hunk with more than 5 removed or 5 added lines, or
              more than 20 removed and added lines in total
  OUTSIDE     check 8: a hunk that lies inside no range of its path
  LINE_BYTES  check 8: a removed or added line longer than 400 bytes
  TOTAL_BYTES check 8: removed and added lines longer than 4096 bytes in total
  GIT         a git command failed in an unexpected way or did not end in time
  INTERNAL    any other exception

Every git call is `git --no-replace-objects ...` without a shell, with
GIT_DIFF_OPTS and GIT_EXTERNAL_DIFF removed from its environment, inside one
time budget. The first call, `rev-parse --show-toplevel`, runs from the
directory of the caller; every later call runs from the top of the worktree
that the first call prints. Lines count as bytes as git
prints them (never decoded; a CR is one byte), without the `+` or `-` prefix
and without the newline.
"""

import argparse
import os
import re
import subprocess
import sys
import time

BUDGET_S = 40.0  # all git calls together; the caller's limit is 60 s
HUNK_MAX, TOTAL_LINES_MAX, LINE_BYTES_MAX, TOTAL_BYTES_MAX, RANGE_MAX = 5, 20, 400, 4096, 5

ID_RE = re.compile(r"[0-9a-f]{40}|[0-9a-f]{64}")
OBJECTIVE_RE = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]*")
PATH_RE = re.compile(r"[A-Za-z0-9._/-]+")
RANGE_RE = re.compile(r"([A-Z0-9][A-Z0-9-]*) ([A-Za-z0-9._/-]+) ([0-9]+)-([0-9]+)")
RAW_RE = re.compile(rb":100644 100644 [0-9a-f]+ [0-9a-f]+ M")
NUMSTAT_RE = re.compile(rb"([0-9]+|-)\t([0-9]+|-)\t([A-Za-z0-9._/-]+)")
DIFF_GIT_RE = re.compile(rb"diff --git a/([A-Za-z0-9._/-]+) b/([A-Za-z0-9._/-]+)")
INDEX_RE = re.compile(rb"index [0-9a-f]+\.\.[0-9a-f]+ 100644")
HUNK_RE = re.compile(rb"@@ -([0-9]+)(?:,([0-9]+))? \+([0-9]+)(?:,([0-9]+))? @@(?: .*)?")
DIFF_OPTS = ("--no-color", "--no-ext-diff", "--no-textconv", "--no-relative", "--ignore-submodules=none")
ALGO_OPTS = ("--diff-algorithm=myers", "--no-indent-heuristic")


class Fail(Exception):
    pass


class BadArgs(Exception):
    pass


class Parser(argparse.ArgumentParser):
    def error(self, message):  # never usage text, never exit from argparse
        raise BadArgs


ENV = {k: v for k, v in os.environ.items() if k not in ("GIT_DIFF_OPTS", "GIT_EXTERNAL_DIFF")}
DEADLINE = time.monotonic() + BUDGET_S
TOP = None  # the top of the worktree, set before any other git call


def git(*args, ok=(0,), fail="GIT"):
    """(exit code, stdout bytes) of `git --no-replace-objects <args>`; another exit code raises Fail(fail)."""
    remaining = DEADLINE - time.monotonic()
    if remaining <= 0:
        raise Fail("GIT")
    try:
        proc = subprocess.run(["git", "--no-replace-objects", *args], cwd=TOP, env=ENV, stdin=subprocess.DEVNULL,
                              stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, timeout=remaining)
    except subprocess.TimeoutExpired:
        raise Fail("GIT") from None
    if proc.returncode not in ok:
        raise Fail(fail)
    return proc.returncode, proc.stdout


def one_line(out):
    if not out.endswith(b"\n") or b"\n" in out[:-1] or len(out) < 2:
        raise Fail("GIT")
    return out[:-1]


def path_ok(path, objective):
    """Check 5 for one path (card I134-C1 (a))."""
    if not PATH_RE.fullmatch(path) or not path.startswith(f".dev/{objective}/") or not path.endswith(".md"):
        return False
    parts = path.lower().split("/")
    name = parts[-1]
    return "reviews" not in parts and not (name.startswith("cards-") and name.endswith(".md"))


def parse_ranges(values, objective):
    """Check 7: {path: [(start, end), ...]}."""
    ranges = {}
    for value in values:
        m = RANGE_RE.fullmatch(value)
        if not m or not path_ok(m[2], objective):
            raise Fail("RANGES")
        start, end = int(m[3]), int(m[4])
        if not 1 <= start <= end or end - start + 1 > RANGE_MAX:
            raise Fail("RANGES")
        ranges.setdefault(m[2], []).append((start, end))
    return ranges


def parse_numstat(out):
    """Check 6 counts: {path: (added, removed)}; anything other than numstat records fails."""
    records = out.split(b"\0")
    if records.pop() != b"":
        raise Fail("NUMSTAT")
    counts = {}
    for record in records:
        m = NUMSTAT_RE.fullmatch(record)
        if not m or m[1] == b"-" or m[2] == b"-" or m[3] in counts:
            raise Fail("NUMSTAT")
        counts[m[3]] = (int(m[1]), int(m[2]))
    return counts


def parse_patch(out):
    """Check 6 hunks: [(path, a, b, d, [line sizes]), ...]; only header, `-`, `+` and `\\` lines pass."""
    lines = out.split(b"\n")
    if lines.pop() != b"":
        raise Fail("HUNKS")
    hunks, seen, i = [], set(), 0
    while i < len(lines):
        m = DIFF_GIT_RE.fullmatch(lines[i])
        if not m or m[1] != m[2] or m[1] in seen or len(lines) < i + 4:
            raise Fail("HUNKS")
        path = m[1]
        seen.add(path)
        if not INDEX_RE.fullmatch(lines[i + 1]) or lines[i + 2] != b"--- a/" + path or lines[i + 3] != b"+++ b/" + path:
            raise Fail("HUNKS")
        i += 4
        count = 0
        while i < len(lines) and lines[i].startswith(b"@@"):
            h = HUNK_RE.fullmatch(lines[i])
            if not h:
                raise Fail("HUNKS")
            a = int(h[1])
            b = 1 if h[2] is None else int(h[2])
            d = 1 if h[4] is None else int(h[4])
            i += 1
            removed, added, sizes = 0, 0, []
            while i < len(lines) and lines[i][:1] in (b"-", b"+", b"\\"):
                if lines[i][:1] == b"-":
                    removed += 1
                    sizes.append(len(lines[i]) - 1)
                elif lines[i][:1] == b"+":
                    added += 1
                    sizes.append(len(lines[i]) - 1)
                i += 1
            if removed != b or added != d:
                raise Fail("HUNKS")
            hunks.append((path, a, b, d, sizes))
            count += 1
        if count == 0:
            raise Fail("HUNKS")
    return hunks


def check(a):
    ids = (a.base, a.recorded_base, a.recorded_merge_base, a.full_head, a.head)
    if not all(ID_RE.fullmatch(v) for v in ids):
        raise Fail("IDS")
    if not OBJECTIVE_RE.fullmatch(a.objective):
        raise Fail("OBJECTIVE")
    ranges = parse_ranges(a.range, a.objective)

    global TOP
    TOP = os.fsdecode(one_line(git("rev-parse", "--show-toplevel")[1]))
    width = {b"sha1": 40, b"sha256": 64}.get(one_line(git("rev-parse", "--show-object-format")[1]))
    for v in ids:  # check 1
        if len(v) != width or git("cat-file", "-t", v, fail="IDS")[1] != b"commit\n":
            raise Fail("IDS")
    if a.base != a.recorded_base:
        raise Fail("BASE")
    for other in (a.full_head, a.head):  # check 2
        if git("merge-base", "--all", a.base, other, ok=(0, 1))[1] != a.recorded_merge_base.encode() + b"\n":
            raise Fail("MERGE_BASE")
    if a.full_head == a.head or git("merge-base", "--is-ancestor", a.full_head, a.head, ok=(0, 1))[0] != 0:
        raise Fail("ANCESTRY")  # check 3
    if git("rev-list", "--merges", f"{a.full_head}..{a.head}")[1] != b"":
        raise Fail("MERGES")

    raw = git("diff-tree", "-r", "--raw", "-z", "--no-renames", "--ignore-submodules=none", a.full_head, a.head)[1]
    fields = raw.split(b"\0")  # check 4
    if fields.pop() != b"" or len(fields) % 2:
        raise Fail("ENTRIES")
    paths = set()
    for meta, path in zip(fields[0::2], fields[1::2]):
        if not RAW_RE.fullmatch(meta) or path in paths:
            raise Fail("ENTRIES")
        paths.add(path)
    for path in paths:  # check 5
        if not PATH_RE.fullmatch(path.decode("latin-1")) or not path_ok(path.decode("ascii"), a.objective):
            raise Fail("PATHS")
    if git("diff-tree", "-r", "--name-only", a.recorded_merge_base, a.full_head, "--", f".dev/{a.objective}/")[1] == b"":
        raise Fail("OBJECTIVE")

    counts = parse_numstat(git("-c", "core.quotePath=false", "diff", "--numstat", "-z", *DIFF_OPTS, *ALGO_OPTS,
                               "--no-renames", a.full_head, a.head, "--")[1])  # check 6
    hunks = parse_patch(git("-c", "core.quotePath=false", "diff", *DIFF_OPTS, "--src-prefix=a/", "--dst-prefix=b/",
                            *ALGO_OPTS, "--inter-hunk-context=0", "--no-renames", "-U0", a.full_head, a.head, "--")[1])
    if not hunks or {h[0] for h in hunks} != paths:
        raise Fail("HUNKS")
    if set(counts) != paths:
        raise Fail("NUMSTAT")
    for path in paths:
        if counts[path] != (sum(h[3] for h in hunks if h[0] == path), sum(h[2] for h in hunks if h[0] == path)):
            raise Fail("NUMSTAT")

    for path, start, b, d, _ in hunks:  # check 8
        if b > HUNK_MAX or d > HUNK_MAX:
            raise Fail("CAPS")
        spans = ranges.get(path.decode("ascii"), [])
        if b > 0:
            inside = any(s <= start and start + b - 1 <= e for s, e in spans)
        else:  # an insertion after line `start`
            inside = any(s - 1 <= start <= e for s, e in spans)
        if not inside:
            raise Fail("OUTSIDE")
    if sum(h[2] + h[3] for h in hunks) > TOTAL_LINES_MAX:
        raise Fail("CAPS")
    sizes = [size for h in hunks for size in h[4]]
    if any(size > LINE_BYTES_MAX for size in sizes):
        raise Fail("LINE_BYTES")
    if sum(sizes) > TOTAL_BYTES_MAX:
        raise Fail("TOTAL_BYTES")


def parse_args(argv):
    ap = Parser(add_help=False, allow_abbrev=False)
    sub = ap.add_subparsers(dest="command", required=True)
    p = sub.add_parser("check", add_help=False, allow_abbrev=False)
    for name in ("--base", "--recorded-base", "--recorded-merge-base", "--full-head", "--head", "--objective"):
        p.add_argument(name, required=True)
    p.add_argument("--range", required=True, action="append")
    return ap.parse_args(argv)


def main(argv):
    try:
        if globals().get("__file__") != "<stdin>":
            raise Fail("BY_PATH")
        try:
            args = parse_args(argv)
        except BadArgs:
            print("FIX_DELTA FAIL BAD_ARGS")
            return 2
        check(args)
    except Fail as exc:
        print(f"FIX_DELTA FAIL {exc}")
        return 1
    except BaseException:  # never a pass, never a traceback (it can show paths or content)
        print("FIX_DELTA FAIL INTERNAL")
        return 1
    print("FIX_DELTA PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
