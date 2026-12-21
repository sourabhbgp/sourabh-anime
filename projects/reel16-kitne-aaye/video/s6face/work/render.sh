#!/bin/zsh
# render.sh CACHE NAME : from the reel folder. 120 frames in 4 parts, silent and with the locked sound (s6-r1.wav, 17.90 to 21.90)
PY=../../.venv-parler/bin/python; C=$1; O=video/s6face/$2; [ -e $O.mp4 ] && { echo "exists: $O.mp4"; exit 1; }
mkdir video/.render-lock || { echo LOCKED; exit 2; }; trap 'rmdir video/.render-lock' EXIT
PARTS=("0 30" "30 60" "60 90" "90 120"); [ -n "$3" ] && PARTS=("${@:3}")      # after a small change: only the frames that change
for r in $PARTS; do $PY video/s6face/work/build.py frames $C ${=r} & done; wait
[ $(ls $C | wc -l) -eq 120 ] || { echo "frames missing"; exit 3; }
$PY video/s6face/work/build.py encode $C $O.mp4 && ffmpeg -v error -n -i $O.mp4 -ss 17.9 -t 4 -i sound/s6/s6-r1.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -ar 48000 -ac 2 -t 4 $O-sound.mp4
