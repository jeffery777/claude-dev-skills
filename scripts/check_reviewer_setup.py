"""Compare two Git snapshots without loading Python from either snapshot."""
import argparse
import ast
import hashlib
import re
import subprocess


def git(*args):
    return subprocess.run(["git", "--no-replace-objects", *args], capture_output=True, check=True).stdout


def constant(source, name):
    values = [node.value for node in ast.parse(source).body if isinstance(node, ast.Assign)
              and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name)
              and node.targets[0].id == name]
    value, = values
    return ast.literal_eval(value)


def section(data, first, last, include=False):
    lines = data.split(b"\n")
    start, = (i for i, line in enumerate(lines) if line.startswith(first))
    end, = (i for i, line in enumerate(lines) if line.startswith(last))
    if end <= start:
        raise ValueError
    return b"\n".join(lines[start:end + int(include)])


def snapshot(oid, kind):
    if not re.fullmatch("[0-9a-f]{40}", oid) or git("cat-file", "-t", oid).strip() != kind:
        raise ValueError

    def read(path):
        entry = git("ls-tree", "-z", oid, "--", path)
        if not re.fullmatch(rb"100(?:644|755) blob [0-9a-f]{40}\t" + re.escape(path.encode()) + b"\0", entry):
            raise ValueError
        return git("cat-file", "blob", entry.split()[2].decode())

    core = "skills/dev-core/"
    version = constant(read(core + "scripts/reviewer_acceptance.py"), "ACCEPTANCE_VERSION")
    pins = constant(read("tests/test_reviewer_acceptance.py"), "PINNED")
    rules = constant(read("scripts/check_pack.py"), "READ_ONLY_AGENTS")
    if (type(version) is not int or not isinstance(pins, dict) or not isinstance(rules, dict)
            or version != len(pins) or version < 4 or set(pins) != set(range(1, version + 1))
            or not all(re.fullmatch("[0-9a-f]{64}", v) for v in pins.values())):
        raise ValueError
    tool = read(core + "scripts/project_rules.py")
    blob = hashlib.sha1(b"blob %d\0" % len(tool) + tool).hexdigest()
    ref = read(core + "references/reviewer-acceptance.md")
    accepted = section(ref, b"## Accepted text", b"## The record")
    pin = f"Project rule pin: sha1 {blob} skills/dev-core/scripts/project_rules.py".encode()
    ok = (accepted.splitlines()[0] == f"## Accepted text (version {version})".encode()
          and accepted.splitlines().count(pin) == 1)
    parts = [ref, section(read(core + "SKILL.md"), b"- **CB-4**", b"- **CB-6**"),
             section(read("skills/dev-retro/SKILL.md"), b"## Read-back", b"## capture")]
    permissions = []
    for name in ("dev-reviewer", "dev-security-reviewer"):
        data = read(f"agents/{name}.md")
        block = section(data, b"<!-- BEGIN PROJECT RULE COMMANDS -->", b"<!-- END PROJECT RULE COMMANDS -->", True)
        header = data.split(b"\n---\n", 1)
        if len(header) != 2 or not header[0].startswith(b"---\n"):
            raise ValueError
        fields = header[0].splitlines()[1:]
        keys = [field.partition(b": ")[0] for field in fields]
        if (len(keys) != len(set(keys)) or not set(keys) <=
                {b"name", b"description", b"model", b"effort", b"color", b"tools", b"disallowedTools"}
                or b"name: " + name.encode() not in fields):
            raise ValueError
        lines = [s for s in fields if s.startswith((b"tools:", b"disallowedTools:"))]
        expected = [f"{key}: {rules[name][key]}".encode() for key in ("tools", "disallowedTools")]
        ok = ok and lines == expected and block.splitlines().count(pin) == 1
        permissions.extend(lines)
        parts.extend([block, *lines])
    digest = hashlib.sha256(b"".join(hashlib.sha256(part).digest() for part in parts)).hexdigest()
    return rules, permissions, pins, blob, digest, ok and pins[version] == digest


def compare(base, tree, review):
    old = snapshot(base, b"commit")
    new = snapshot(tree, b"tree")
    if not old[-1]:
        raise ValueError
    if old[:2] != new[:2]:
        return "PERMISSION USER VERSION ACCEPT"
    if not new[-1] or len(new[2]) < len(old[2]):
        raise ValueError
    changed = old[2:5] != new[2:5]
    label = "PINNED" if changed else "PINS-SAME"
    if (old[3] != new[3] or len(old[2]) != len(new[2]) or review == "bound-change"
            or (changed and review != "preserved")):
        return label + " USER VERSION ACCEPT"
    if review != "preserved" or any(new[2][i] != old[2][i] for i in old[2] if i < len(old[2])):
        return label + " USER"
    return label + " REVIEW-ONLY"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("base", help="bound merge base or approved commit ID for a second comparison")
    parser.add_argument("tree", help="reviewed candidate tree ID")
    parser.add_argument("--review", choices=("preserved", "looser", "unclear", "bound-change"), default="unclear")
    args = parser.parse_args()
    try:
        result = compare(args.base, args.tree, args.review)
        print(f"base={args.base} tree={args.tree}")
    except (ValueError, KeyError, TypeError, SyntaxError, OSError, subprocess.CalledProcessError, RecursionError):
        result = "UNKNOWN STOP"
    print(result)
    return 0 if result.endswith("REVIEW-ONLY") else 1


if __name__ == "__main__":
    raise SystemExit(main())
