#!/bin/zsh
# decode.sh <a> <b> <outdir> : r14l frames [a,b) as fNNNN.png
M=/Users/sourabh/Desktop/sourabh-anime/projects/reel14-darwaza/video/r14/darwaza-r14l.mp4
mkdir -p $3
ffmpeg -v error -y -i $M -vf "trim=start_frame=${1}:end_frame=${2},setpts=PTS-STARTPTS" -vsync 0 -start_number $1 $3/f%04d.png
