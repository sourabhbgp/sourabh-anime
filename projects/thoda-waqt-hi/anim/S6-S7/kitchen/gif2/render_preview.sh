#!/bin/bash
# kitchen-gif2-preview.mp4: gif2/frames24 (9.0-12.6) at 24 fps + the E1 mix (file time = t + 0.35), played twice.
set -e
cd "$(dirname "$0")"
A=../../../../audio/S6-S7/S6S7-v5-E1.wav
T=$(mktemp -d)
ffmpeg -y -loglevel error -framerate 24 -start_number 216 -i frames24/%04d.png -ss 9.35 -t 3.6 -i "$A" \
  -vf "scale=1080:1920:flags=lanczos,format=yuv420p" -c:v libx264 -crf 16 -c:a aac -b:a 192k -shortest "$T/once.mp4"
printf "file '$T/once.mp4'\nfile '$T/once.mp4'\n" > "$T/list.txt"
ffmpeg -y -loglevel error -f concat -safe 0 -i "$T/list.txt" -c copy ../kitchen-gif2-preview.mp4
rm -rf "$T"; echo done
