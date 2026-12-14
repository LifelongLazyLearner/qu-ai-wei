#!/usr/bin/env bash
set -euo pipefail
export PYTHONDONTWRITEBYTECODE=1

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

if [ "$#" -gt 1 ] || { [ "$#" -eq 1 ] && [ "$1" != "--local" ]; }; then
  echo "usage: bash tests/validate.sh [--local]" >&2
  exit 2
fi

PYTHONPATH=tests python3 -m skill_checks.package
bash tests/check-runs.sh --help >/dev/null
python3 tests/blind-review/prepare.py --help >/dev/null
python3 -m unittest discover -s tests -p 'test_*.py'

if [ "${1:-}" != "--local" ]; then
  PYTHONPATH=tests python3 -m skill_checks.distribution
else
  echo "skills CLI installation skipped (--local)"
fi

git diff --check
git diff --cached --check

echo "validation ok"
