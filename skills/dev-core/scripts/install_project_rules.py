"""Install the accepted single file from a trusted external pack (REQ-036).

The caller must first confirm the user's authority for this pin and root.
This command cannot give consent, update a record or replace an entry.
"""
import hashlib
import os
from pathlib import Path
import re
import stat
import sys
import tempfile

HERE = Path(__file__).resolve().parent
NAME = "project_rules.py"


def accepted_pin(text):
    """Require the sole pin to be inside the actual acceptance section."""
    lines = text.split("\n")
    start, = (i for i, s in enumerate(lines) if s.startswith("## Accepted text"))
    end, = (i for i, s in enumerate(lines) if s == "## The record")
    pos, = (i for i, s in enumerate(lines) if s.startswith("Project rule pin:"))
    if (not start < pos < end or any(s.startswith("## ") for s in lines[start + 1:end])
            or not re.fullmatch(r"## Accepted text \(version [0-9]+\)", lines[start])):
        raise ValueError
    match = re.fullmatch(r"Project rule pin: sha1 ([0-9a-f]{40}) skills/dev-core/scripts/project_rules\.py", lines[pos])
    if not match:
        raise ValueError
    return match.group(1)


def check(ok):
    if not ok:
        raise ValueError


def private_dir(path):
    info = path.lstat()
    check(stat.S_ISDIR(info.st_mode) and info.st_uid == os.getuid()
          and stat.S_IMODE(info.st_mode) == 0o700)


def verify(path, data):
    info = path.lstat()
    check(stat.S_ISREG(info.st_mode) and info.st_uid == os.getuid()
          and stat.S_IMODE(info.st_mode) == 0o400 and info.st_size == len(data)
          and path.read_bytes() == data)


def sync_dir(directory):
    fd = os.open(directory, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


def install(root):
    check(root.is_absolute() and root.resolve(strict=True) == root
          and re.fullmatch(r"/[A-Za-z0-9._/-]+", str(root)))
    private_dir(root)
    for ancestor in root.parents:
        st = ancestor.stat()
        check(st.st_uid in (0, os.getuid()) and
              (not st.st_mode & 0o022 or st.st_uid == 0 and st.st_mode & stat.S_ISVTX))
    text = (HERE.parent / "references/reviewer-acceptance.md").read_text(encoding="utf-8")
    pin = accepted_pin(text)
    source = HERE / NAME
    check(stat.S_ISREG(source.lstat().st_mode))
    data = source.read_bytes()
    check(hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest() == pin)
    destination = root / pin
    try:
        destination.mkdir(mode=0o700)
    except FileExistsError:
        pass
    private_dir(destination)
    entry = destination / NAME
    for child in destination.iterdir():
        if child != entry:
            info = child.lstat()
            check(re.fullmatch(r"\.project_rules-[a-z0-9_]+", child.name)
                  and stat.S_ISREG(info.st_mode) and info.st_uid == os.getuid()
                  and stat.S_IMODE(info.st_mode) in (0o400, 0o600))
    if not os.path.lexists(entry):
        with tempfile.NamedTemporaryFile(dir=destination, prefix=".project_rules-", delete=False) as tmp:
            tmp.write(data)
            tmp.flush()
            os.fchmod(tmp.fileno(), 0o400)
            os.fsync(tmp.fileno())
        try:
            os.link(tmp.name, entry, follow_symlinks=False)
        finally:
            os.unlink(tmp.name)
        sync_dir(destination)
        sync_dir(root)
    verify(entry, data)
    return pin


if __name__ == "__main__":
    try:
        check(len(sys.argv) == 2)
        print("VERIFIED", install(Path(sys.argv[1])))
    except (OSError, ValueError, RuntimeError):
        print("STOP INSTALL")
        sys.exit(2)
