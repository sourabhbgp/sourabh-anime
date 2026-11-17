#!/bin/bash
# kitchen-gif-preview.mp4: frames24 (9.0-12.6) at 24 fps + the E1 mix (file time = t + 0.35), played twice.
set -e
cd "$(dirname "$0")"
A=../../../../audio/S6-S7/S6S7-v5-E1.wav
ffmpeg -y -loglevel error -framerate 24 -start_number 216 -i frames24/%04d.png -ss 9.35 -t 3.6 -i "$A" \
  -vf "scale=1080:1920:flags=lanczos,format=yuv420p" -c:v libx264 -crf 16 -c:a aac -b:a 192k -shortest /tmp/kgif-once.mp4
printf "file '/tmp/kgif-once.mp4'\nfile '/tmp/kgif-once.mp4'\n" > /tmp/kgif-list.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i /tmp/kgif-list.txt -c copy ../kitchen-gif-preview.mp4
echo done
