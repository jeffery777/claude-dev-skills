#!/usr/bin/env bash
# Requires Git, Python 3, Ruff, ShellCheck and the Claude CLI (D-046).
# A missing linter or Claude CLI makes the run INCOMPLETE (exit 2). Keep independent checks.
set -euo pipefail
cd "$(dirname "$0")/.."
export PYTHONDONTWRITEBYTECODE=1

python3 scripts/verify_core.py
python3 scripts/check_core_coverage.py
python3 scripts/check_pack.py
incomplete=""
python3 -I -B scripts/lint.py || {
  status=$?
  if [[ $status -ne 2 ]]; then exit "$status"; fi
  incomplete="Ruff and ShellCheck"
}
python3 -m unittest discover -s tests -q
if command -v claude >/dev/null 2>&1; then
  claude plugin validate .                            # marketplace manifest
  claude plugin validate .claude-plugin/plugin.json   # plugin manifest
else
  incomplete="${incomplete:+$incomplete, }plugin manifest check (claude CLI not found)"
fi
if [[ -n $incomplete ]]; then
  echo "validate.sh: INCOMPLETE - checks not completed: $incomplete"
  exit 2
fi
echo "validate.sh: all checks passed"
