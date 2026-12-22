"""Check tracked working files with the repository's pinned linters."""

import os
from pathlib import Path
import subprocess
import sys


def check_versions(env):
    for tool, expected in (("ruff", "ruff 0.17.8"), ("shellcheck", "version: 0.12.0")):
        result = subprocess.run([tool, "--version"], env=env, capture_output=True, text=True)
        if result.returncode or expected not in result.stdout.splitlines():
            raise ValueError(f"{tool}: expected {expected}")


def sources(env):
    result = subprocess.run(
        ["git", "ls-files", "-z", "--", "*.py", "*.sh", ":(exclude)vendor/**"],
        env=env, check=True, stdout=subprocess.PIPE,
    )
    files = {".py": [], ".sh": []}
    for name in os.fsdecode(result.stdout).split("\0"):
        if not name:
            continue
        path = Path(name)
        if path.is_symlink() or any(p.is_symlink() for p in path.parents) or not path.is_file():
            raise ValueError(f"expected a regular tracked file: {name!r}")
        files[".py" if name.endswith(".py") else ".sh"].append("./" + name)
    if not all(files.values()):
        raise ValueError("expected tracked Python and shell files")
    return files[".py"], files[".sh"]


def main():
    env = {k: v for k, v in os.environ.items()
           if not k.startswith(("GIT_", "RUFF_")) and k != "SHELLCHECK_OPTS"}
    try:
        try:
            check_versions(env)
        except (OSError, ValueError) as error:
            print(f"lint: INCOMPLETE - tool unavailable: {error}", file=sys.stderr)
            return 2
        python, shell = sources(env)
        print(f"lint: {len(python)} Python and {len(shell)} shell files "
              "(tracked working files only, excluding vendor/)", flush=True)
        ruff = subprocess.run(
            ["ruff", "check", "--isolated", "--no-cache", "--no-fix",
             "--target-version", "py39", "--select", "E9,F", *python], env=env,
        )
        sc = subprocess.run(["shellcheck", "--norc", *shell], env=env)
        return int(bool(ruff.returncode or sc.returncode))
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        print(f"lint: INCOMPLETE - {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
