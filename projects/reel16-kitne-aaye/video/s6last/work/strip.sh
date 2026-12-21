#!/bin/zsh
# strip.sh S6-4b.mp4 OUT.jpg : the whole ending in 8 frames: palm, smile, eyes dead, smile gone, ball at rest, grey, lips pressed, last face
T=$(mktemp -d); g(){ ffmpeg -v error -y -i $1 -vf "select=eq(n\,$2),scale=540:-1:flags=area" -frames:v 1 $T/$3.png </dev/null; }
g video/s6door/S6-23-r1.mp4 259 1; g video/s6face-r2/S6-4a-r2.mp4 10 2; g video/s6face-r2/S6-4a-r2.mp4 66 3; g video/s6face-r2/S6-4a-r2.mp4 110 4; g video/s6floor/S6-5-r2.mp4 74 5; g $1 6 6; g $1 31 7; g $1 76 8
[ -e $2 ] && { echo exists $2; exit 1; }; ffmpeg -v error -framerate 1 -start_number 1 -i $T/%d.png -vf "tile=4x2:padding=12:color=white" -frames:v 1 -q:v 2 $2
