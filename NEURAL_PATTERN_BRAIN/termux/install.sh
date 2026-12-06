#!/data/data/com.termux/files/usr/bin/bash
set -euo pipefail
pkg update -y
pkg install -y python git
ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"
mkdir -p "$ROOT/NEURAL_PATTERN_BRAIN/reports"
touch "$ROOT/NEURAL_PATTERN_BRAIN/reports/.gitkeep"
echo "Termux setup complete."
echo "Repository: $ROOT"
echo "Run: bash NEURAL_PATTERN_BRAIN/termux/run.sh"
