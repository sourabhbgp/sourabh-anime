#!/bin/zsh
# dump a time range of the render as a contact sheet: dump.sh <mp4> <from> <to> <out.png> [cols] [crop]
in=$1; a=$2; b=$3; out=$4; cols=${5:-8}; crop=${6:-}
vf="fps=15"; [[ -n $crop ]] && vf="crop=$crop,$vf"
n=$(python3 -c "import math;print(math.ceil(($b-$a)*15/$cols))")
ffmpeg -v error -y -ss $a -t $(python3 -c "print($b-$a)") -i $in -vf "$vf,scale=240:-2,tile=${cols}x${n}" -frames:v 1 $out
