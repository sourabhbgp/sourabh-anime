#!/bin/bash
# Hook v11.5 build (v11.4 picture and fixes; no words: the whisper out, one close bangle clink) -> out/hook-test-v11.5.mp4
# Run from anywhere: projects/everyday-ai-nani-ghost-hi/hook-test/v11/build_v115.sh [--mux-only]
set -e
H="$(cd "$(dirname "$0")" && pwd)"
PY="$H/../../../../.venv-parler/bin/python"
OUT="$H/../../out"
V=v11.5
if [ "$1" != "--mux-only" ]; then
  [ -f "$H/register_v115.json" ] || cp "$H/register_v114.json" "$H/register_v115.json"  # same SH set
  "$PY" "$H/cues_v115.py" > /dev/null
  "$PY" "$H/render_v115.py"
fi
"$PY" "$H/mix_v115.py" | tail -3
ffmpeg -y -loglevel error -i "$OUT/hook-test-$V-picture.mp4" -i "$OUT/hook-test-$V-mix.wav" \
  -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -ar 48000 -shortest -movflags +faststart "$OUT/hook-test-$V.mp4"
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,sample_rate,channels,duration -of compact "$OUT/hook-test-$V.mp4"
cd "$H/../.."
"$PY" hook-test/v11/measure_v115.py "out/hook-test-$V.mp4"
"$PY" hook-test/contact.py "out/hook-test-$V.mp4" "out/hook-test-$V-contact.png" \
  D0=0.0 D1=1.5 W1=2.6 SH3=3.3 SH1-flash=3.6 SH3=4.5 SH2-flash=5.0 SH3=5.8 SH3-flash=6.3 SH4=7.0 \
  clink=8.45 bell=9.45 Y1-cut=11.35 Y2=12.8 Y3=14.0 PV-mummy=15.0 PV-nani=16.5 Y4=17.6 Y4-end=18.5
