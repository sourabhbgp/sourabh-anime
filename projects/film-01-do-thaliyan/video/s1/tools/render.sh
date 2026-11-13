#!/bin/zsh
# Build, validate and render the Scene 1 picture cut (silent, 1920x1080, 24 fps). Run from anywhere.
# One render at a time on this Mac (16 GB): two Chrome workers.
set -e
cd ${0:A:h}/..
out=${1:-../../render/s1-picture-v1.mp4}
python3 build_s1.py
node tools/validate.mjs
npx --yes hyperframes@0.9.20 render --fps 24 --quality high --workers 2 --output $out .
ffprobe -v error -show_entries stream=codec_type,codec_name,width,height,r_frame_rate,nb_frames -show_entries format=duration -of default=nw=1 $out
