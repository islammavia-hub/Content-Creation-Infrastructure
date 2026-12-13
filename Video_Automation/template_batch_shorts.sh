#!/usr/bin/env bash
# Turn one long video into short vertical clips, ready for Reels / TikTok / Shorts.
#
# Usage:
#   ./template_batch_shorts.sh input.mp4 [segment_seconds] [output_dir]
#
# Defaults: 60-second segments into ./shorts
# Requires: ffmpeg

set -euo pipefail

INPUT="${1:?usage: $0 input.mp4 [segment_seconds] [output_dir]}"
SEGMENT="${2:-60}"
OUTDIR="${3:-shorts}"

[ -f "$INPUT" ] || { echo "no such file: $INPUT" >&2; exit 1; }
mkdir -p "$OUTDIR/raw" "$OUTDIR"

# 1. Cut the long video into equal parts without re-encoding (fast, lossless)
ffmpeg -hide_banner -loglevel error -i "$INPUT" -c copy -map 0 \
  -f segment -segment_time "$SEGMENT" -reset_timestamps 1 \
  "$OUTDIR/raw/part_%03d.mp4"

# 2. Convert every part to a vertical 1080x1920 clip.
#    The crop takes the centre of the frame; change the crop if the subject sits off-centre.
count=0
for f in "$OUTDIR"/raw/part_*.mp4; do
  name="$(basename "$f" .mp4)"
  ffmpeg -hide_banner -loglevel error -y -i "$f" \
    -vf "scale=-2:1920,crop=1080:1920" \
    -c:v libx264 -preset veryfast -crf 20 -c:a aac -b:a 160k \
    "$OUTDIR/${name}_vertical.mp4"
  count=$((count + 1))
  echo "done: $OUTDIR/${name}_vertical.mp4"
done

echo "finished: $count clip(s) in $OUTDIR"
