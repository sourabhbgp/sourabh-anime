#!/bin/bash
# Hook v11.7 build: two shadow flashes (SHD1, SHD2), the footsteps alone, the clink, the eye flash (EG1), the J-cut ring -> out/hook-test-v11.7.mp4
# Run from anywhere: projects/everyday-ai-nani-ghost-hi/hook-test/v11/build_v117.sh [--mux-only]
set -e
H="$(cd "$(dirname "$0")" && pwd)"
PY="$H/../../../../.venv-parler/bin/python"
OUT="$H/../../out"
V=v11.7
if [ "$1" != "--mux-only" ]; then
  [ -f "$H/register_v117.json" ] || cp "$H/register_v116.json" "$H/register_v117.json"
  "$PY" "$H/cues_v117.py" > /dev/null
  "$PY" "$H/render_v117.py"
fi
"$PY" "$H/mix_v117.py" | tail -3
ffmpeg -y -loglevel error -i "$OUT/hook-test-$V-picture.mp4" -i "$OUT/hook-test-$V-mix.wav" \
  -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -ar 48000 -shortest -movflags +faststart "$OUT/hook-test-$V.mp4"
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,sample_rate,channels,duration -of compact "$OUT/hook-test-$V.mp4"
cd "$H/../.."
"$PY" hook-test/v11/measure_v117.py "out/hook-test-$V.mp4"
"$PY" hook-test/contact.py "out/hook-test-$V.mp4" "out/hook-test-$V-contact.png" \
  D0=0.0 D1-slit=1.5 curtain=2.7 flash1=3.6 dark=4.5 flash2=5.0 steps1=6.0 steps4=7.6 step6=8.65 clink-hair=9.2 \
  eye=9.8 eye-p2=9.95 quiet=10.5 bell=10.85 YA-cut=12.75 YC=13.55 Y1=13.9 Y2-ring=14.4 Y2=14.9 Y3=16.0 PV-nani=18.4 Y4=20.3
