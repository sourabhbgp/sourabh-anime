#!/bin/zsh
# Self-check of the rendered picture cut. Usage: video/s1/tools/check.sh [mp4] [out-dir]
# Writes: sheet-2s-*.jpg (a frame every 2 s, 6 per row, 36 per sheet = 72 s), sheet-transitions.jpg (the middle frame of every transition),
# and prints stream facts, identical consecutive frames (framemd5) and black spans.
set -e
cd ${0:A:h}/..
mp4=${1:-../../render/s1-picture-v1.mp4}
out=${2:-check}
mkdir -p $out
echo "== stream"; ffprobe -v error -show_entries stream=codec_type,codec_name,pix_fmt,width,height,r_frame_rate,nb_frames -show_entries format=duration -of default=nw=1 $mp4
echo "== identical consecutive frames (frame numbers), expected only inside BLACK 1968-2039"
ffmpeg -v error -i $mp4 -f framemd5 - | grep -v '^#' | awk -F', *' '{ if ($6 == p) { n++; printf "%d ", NR-1 } p = $6 } END { print "\ncount", n+0 }' | python3 -c "
import sys
t=sys.stdin.read().split('count'); fr=[int(x) for x in t[0].split()]
outside=[f for f in fr if not (1968<=f<=2039)]
print('identical to previous: %d frames, outside BLACK: %s' % (len(fr), outside or 'none'))"
echo "== black spans (pic_th 0.98, pix_th 0.06)"; ffmpeg -v info -i $mp4 -vf blackdetect=d=0.04:pic_th=0.98:pix_th=0.06 -an -f null - 2>&1 | grep -o "black_start.*" || echo none
echo "== sheets"
ffmpeg -v error -y -i $mp4 -vf "select='not(mod(n,48))',scale=480:-1,tile=6x6" -vsync vfr $out/sheet-2s-%d.jpg
sel=$(python3 -c "
import json;d=json.load(open('s1-data.json'))
fr=[round((s['in0']+s['in1'])/2*24) for s in d['shots']]
print('+'.join('eq(n,%d)'%f for f in fr))")
ffmpeg -v error -y -i $mp4 -vf "select='$sel',scale=480:-1,tile=6x3" -vsync vfr -frames:v 1 $out/sheet-transitions.jpg
ls $out
