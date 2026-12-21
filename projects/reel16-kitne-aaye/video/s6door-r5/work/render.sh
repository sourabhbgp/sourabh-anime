#!/bin/zsh
# render.sh CACHE NAME : from the reel folder. 174 frames in 3 processes, the silent file and one with s6-r5.wav (10.00 to 15.80)
PY=../../.venv-parler/bin/python; B=video/s6door-r5/work/build.py; C=$1; O=video/s6door-r5/$2
until mkdir video/.render-lock 2>/dev/null; do sleep 4; done; trap 'rmdir video/.render-lock' EXIT
for r in "0 58" "58 116" "116 174"; do $PY $B frames $C ${=r} & done; wait
[ $(ls $C | wc -l) -eq 174 ] || { echo "frames missing"; exit 3; }
$PY $B encode $C $O.mp4 && ffmpeg -v error -n -i $O.mp4 -ss 10 -t 5.8 -i sound/s6/s6-r5.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 320k -ar 48000 -movflags +faststart $O-sound.mp4 && echo done
