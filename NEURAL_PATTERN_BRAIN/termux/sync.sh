#!/data/data/com.termux/files/usr/bin/bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"
cd "$ROOT"
ACTION="${1:-}"
BRANCH="$(git branch --show-current)"
case "$ACTION" in
  pull)
    git pull --ff-only
    ;;
  push)
    REPORT="$(find NEURAL_PATTERN_BRAIN/reports -maxdepth 1 -type f -name 'organization-*.json' | sort | tail -n 1)"
    if [ -z "$REPORT" ]; then
      echo "No generated report found. Run termux/run.sh first." >&2
      exit 2
    fi
    git add "$REPORT"
    if git diff --cached --quiet; then
      echo "No report changes to commit."
      exit 0
    fi
    git commit -m "Add reviewed local pattern organization report"
    git push origin "$BRANCH"
    ;;
  *)
    echo "Usage: bash NEURAL_PATTERN_BRAIN/termux/sync.sh {pull|push}" >&2
    exit 2
    ;;
esac
