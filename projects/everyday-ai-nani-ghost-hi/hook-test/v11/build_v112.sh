#!/bin/bash
# Hook v11.2 build: register, cues, picture, two mixes (v11.2 without, v11.2b with the bangle clink), mux, measure,
# contact sheet -> out/hook-test-v11.2.mp4 and out/hook-test-v11.2b.mp4 (same picture)
# Run from anywhere: projects/everyday-ai-nani-ghost-hi/hook-test/v11/build_v112.sh [--mux-only]
set -e
H="$(cd "$(dirname "$0")" && pwd)"
PY="$H/../../../../.venv-parler/bin/python"
OUT="$H/../../out"
V=v11.2
if [ "$1" != "--mux-only" ]; then
  [ -f "$H/register_v112.json" ] || "$PY" "$H/register_v112.py"
  "$PY" "$H/cues_v112.py" > /dev/null
  "$PY" "$H/render_v112.py"
fi
"$PY" "$H/mix_v112.py"
"$PY" "$H/mix_v112.py" --bangles | tail -1
for v in $V ${V}b; do
  ffmpeg -y -loglevel error -i "$OUT/hook-test-$V-picture.mp4" -i "$OUT/hook-test-$v-mix.wav" \
    -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -ar 48000 -shortest -movflags +faststart "$OUT/hook-test-$v.mp4"
done
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,sample_rate,channels,duration -of compact "$OUT/hook-test-$V.mp4"
cd "$H/../.."
"$PY" hook-test/v11/measure_v112.py "out/hook-test-$V.mp4"
"$PY" hook-test/contact.py "out/hook-test-$V.mp4" "out/hook-test-$V-contact.png" \
  D0=0.0 D1-slit=1.5 W1-gust=2.8 flash1=3.6 D1=4.5 flash2=5.0 flash2-p2=5.13 D1=6.0 flash3=6.5 \
  silence=7.6 bell=8.75 bell-ring2=9.5 MA-cut=10.65 MA=11.1 ML1=11.8 PV-mummy=12.5 PV-push=13.3 PV-nani=14.35
