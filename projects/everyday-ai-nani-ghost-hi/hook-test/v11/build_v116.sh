#!/bin/bash
# Hook v11.6 build: the night as ONE drawing (D1) with camera moves and composited regions, the wake YA..Y1, the J-cut ring -> out/hook-test-v11.6.mp4
# Run from anywhere: projects/everyday-ai-nani-ghost-hi/hook-test/v11/build_v116.sh [--mux-only]
set -e
H="$(cd "$(dirname "$0")" && pwd)"
PY="$H/../../../../.venv-parler/bin/python"
OUT="$H/../../out"
V=v11.6
if [ "$1" != "--mux-only" ]; then
  [ -f "$H/register_v116.json" ] || "$PY" "$H/register_v116.py"
  "$PY" "$H/cues_v116.py" > /dev/null
  "$PY" "$H/render_v116.py"
fi
"$PY" "$H/mix_v116.py" | tail -3
ffmpeg -y -loglevel error -i "$OUT/hook-test-$V-picture.mp4" -i "$OUT/hook-test-$V-mix.wav" \
  -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -ar 48000 -shortest -movflags +faststart "$OUT/hook-test-$V.mp4"
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,sample_rate,channels,duration -of compact "$OUT/hook-test-$V.mp4"
cd "$H/../.."
"$PY" hook-test/v11/measure_v116.py "out/hook-test-$V.mp4"
"$PY" hook-test/contact.py "out/hook-test-$V.mp4" "out/hook-test-$V-contact.png" \
  D0=0.0 D1-slit=1.5 curtain=2.7 back=3.4 flash1=3.6 dark=4.5 flash2=5.0 dark=5.8 flash3=6.3 hair=7.0 \
  clink=8.45 bell=9.45 YA-cut=11.35 YB=11.9 YC=12.15 Y1=12.5 Y2-ring=13.0 Y2=13.5 Y3=14.6 PV-mummy=15.6 PV-nani=17.0 Y4=18.9
