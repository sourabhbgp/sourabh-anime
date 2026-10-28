#!/bin/bash
# Hook v11 build: register, cues, picture, sound, mux, measure, contact sheet -> out/hook-test-<VERSION>.mp4 (VERSION in cues_v11.py)
# Run from anywhere: projects/everyday-ai-nani-ghost-hi/hook-test/v11/build_v11.sh [--mux-only]
set -e
H="$(cd "$(dirname "$0")" && pwd)"
PY="$H/../../../../.venv-parler/bin/python"
OUT="$H/../../out"
V=$("$PY" -c "import sys; sys.path.insert(0, '$H'); import cues_v11; print(cues_v11.VERSION)")
if [ "$1" != "--mux-only" ]; then
  [ -f "$H/register.json" ] || "$PY" "$H/register_v11.py"
  "$PY" "$H/cues_v11.py"
  "$PY" "$H/render_v11.py"
fi
"$PY" "$H/mix_v11.py"
ffmpeg -y -loglevel error -i "$OUT/hook-test-$V-picture.mp4" -i "$OUT/hook-test-$V-mix.wav" \
  -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -ar 48000 -shortest -movflags +faststart "$OUT/hook-test-$V.mp4"
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,sample_rate,channels,duration -of compact "$OUT/hook-test-$V.mp4"
cd "$H/../.."
"$PY" hook-test/v11/measure_v11.py "out/hook-test-$V.mp4"
"$PY" hook-test/contact.py "out/hook-test-$V.mp4" "out/hook-test-$V-contact.png" \
  door=0.0 n1b=0.52 n2=1.02 curtain=1.9 flash1=2.5 n4dark=2.85 n2=3.4 flash2=3.8 \
  n4-gust2=4.5 creep=5.3 n4c-step=5.85 creep-end=6.95 close=7.5 light_up=8.55 m1-cut=8.85 m2-ring-stop=9.65 \
  m3-breath=10.65 end=11.95
