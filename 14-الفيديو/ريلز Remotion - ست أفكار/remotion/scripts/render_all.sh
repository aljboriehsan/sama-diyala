#!/bin/bash
# Render the six reels one after another (h264, CRF 18).
cd "$(dirname "$0")/.."
for id in "$@"; do
  start=$(date +%s)
  npx remotion render "$id" "out/$id.mp4" --codec h264 --crf 18 --concurrency 4 --log error > "out/$id.log" 2>&1 && echo "done $id $(( $(date +%s) - start ))s" || echo "FAIL $id"
done
