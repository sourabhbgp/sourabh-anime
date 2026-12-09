#!/bin/bash
# r14o clips: lossless FFV1 (bgr0 = the rendered RGB exactly), keyed to r14n frames [a, b)
set -e
cd /Users/sourabh/Desktop/sourabh-anime/projects/reel14-darwaza/video/r14o
for r in "2358 2507" "2537 2581" "2656 2684" "2819 2843" "2959 3034" "3292 3316" "3364 3529" "3876 4010"; do
  set -- $r
  ffmpeg -v error -y -framerate 30 -start_number $1 -i work/RN/f%04d.png -frames:v $(($2-$1)) -c:v ffv1 -level 3 -pix_fmt bgr0 parts/o-$1-$2.mkv
  echo "$1 $2 $(ffprobe -v error -select_streams v -count_packets -show_entries stream=nb_read_packets -of csv=p=0 parts/o-$1-$2.mkv)"
done
