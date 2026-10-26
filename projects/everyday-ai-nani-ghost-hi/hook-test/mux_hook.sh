#!/bin/bash
# Full hook test build: grade/matte, UI, cues, picture, sound, mux -> out/hook-test-v10.1.mp4 (sounds: media/sfx/hook-v2 from make_sfx_v2.py)
# Run from the repo root: projects/everyday-ai-nani-ghost-hi/hook-test/mux_hook.sh [--mux-only]
set -e
H="$(cd "$(dirname "$0")" && pwd)"
PY="$H/../../../.venv-parler/bin/python"
OUT="$H/../out"
if [ "$1" != "--mux-only" ]; then
  "$PY" "$H/matte.py"
  "$H/render_ui.sh"
  "$PY" "$H/cues.py"
  "$PY" "$H/render_hook.py"
fi
"$PY" "$H/mix_hook.py"
ffmpeg -y -loglevel error -i "$OUT/hook-test-v10.1-picture.mp4" -i "$OUT/hook-test-v10.1-mix.wav" \
  -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -shortest -movflags +faststart "$OUT/hook-test-v10.1.mp4"
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,bit_rate,duration -of compact "$OUT/hook-test-v10.1.mp4"
