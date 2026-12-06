#!/data/data/com.termux/files/usr/bin/bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"
INPUT="${1:-$ROOT/NEURAL_PATTERN_BRAIN/examples/patterns.json}"
ORGANIZER="$ROOT/NEURAL_PATTERN_BRAIN/organizer/organize_patterns.py"
OUTDIR="$ROOT/NEURAL_PATTERN_BRAIN/reports"
mkdir -p "$OUTDIR"
if [ ! -f "$INPUT" ]; then
  echo "Input file not found: $INPUT" >&2
  exit 2
fi
if [ ! -f "$ORGANIZER" ]; then
  echo "Organizer not found: $ORGANIZER" >&2
  exit 3
fi
STAMP="$(date -u +%Y%m%dT%H%M%SZ)"
OUTPUT="$OUTDIR/organization-$STAMP.json"
python "$ORGANIZER" --input "$INPUT" --output "$OUTPUT"
echo "Report created: $OUTPUT"
