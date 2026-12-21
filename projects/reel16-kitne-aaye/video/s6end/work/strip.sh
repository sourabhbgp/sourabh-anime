#!/bin/zsh
# strip.sh S6-6.mp4 OUT.jpg : from the palm on the door to the end in 8 frames
T=$(mktemp -d); g(){ ffmpeg -v error -y -i $1 -vf "select=eq(n\,$2),scale=540:-1:flags=area" -frames:v 1 $T/$3.png </dev/null; }
[ -e $2 ] && { echo exists $2; exit 1; }
g video/s6door/S6-23-r1.mp4 259 1; g video/s6face-r3/S6-4a-r3.mp4 10 2; g video/s6face-r3/S6-4a-r3.mp4 110 3; g video/s6floor/S6-5-r3.mp4 74 4; g video/s6last/S6-4b-r3.mp4 76 5; g $1 76 6; g $1 97 7; g $1 268 8
ffmpeg -v error -framerate 1 -start_number 1 -i $T/%d.png -vf "tile=4x2:padding=12:color=white" -frames:v 1 -q:v 2 $2
