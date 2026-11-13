#!/bin/zsh
# Self-check of the rendered animatic. Usage: video/s1-ek/tools/check.sh [mp4] [out-dir]
# Prints stream facts, identical consecutive frames (framemd5) outside the BLACK cut, black spans.
# Writes: panels-N.jpg (one frame per panel, the middle of the time it is alone on screen, 4x3 per sheet, in order),
# cuts-N.jpg (the frame on every cut boundary, mid dissolve); panels-full/ and cuts-full/ hold the same frames at full size.
set -e
cd ${0:A:h}/..
mp4=${1:-../../render/s1-ek-animatic-v1.mp4}
out=${2:-check}
rm -rf $out; mkdir -p $out/cuts-full
echo "== stream"; ffprobe -v error -show_entries stream=codec_type,codec_name,pix_fmt,width,height,r_frame_rate,nb_frames -show_entries format=duration -of default=nw=1 $mp4
echo "== identical consecutive frames"
ffmpeg -v error -i $mp4 -f framemd5 - | grep -v '^#' | awk -F', *' '{ if ($6 == p) printf "%d ", NR-1; p = $6 }' | python3 -c "
import sys, json
d = json.load(open('ek-data.json')); b0, b1 = [round(x * 24) for x in d['black'][0]]
fr = [int(x) for x in sys.stdin.read().split()]
print('identical to previous: %d frames, outside BLACK %d-%d: %s' % (len(fr), b0, b1, [f for f in fr if not b0 <= f <= b1] or 'none'))"
echo "== black spans (pic_th 0.98, pix_th 0.06)"; ffmpeg -v info -i $mp4 -vf blackdetect=d=0.04:pic_th=0.98:pix_th=0.06 -an -f null - 2>&1 | grep -o "black_start.*" || echo none
echo "== sheets"
python3 tools/sheets.py $mp4 $out
ls $out
