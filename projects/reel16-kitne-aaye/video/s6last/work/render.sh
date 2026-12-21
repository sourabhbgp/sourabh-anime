#!/bin/zsh
# render.sh CACHE NAME : from the reel folder. 78 frames in 2 parts, + CACHE-fall (variant F, frames 74 to 77)
PY=../../.venv-parler/bin/python; C=$1; O=video/s6last/$2.mp4; [ -e $O ] && { echo "exists: $O"; exit 1; }
until mkdir video/.render-lock 2>/dev/null; do sleep 5; done; trap 'rmdir video/.render-lock' EXIT
for r in "0 39" "39 78"; do $PY video/s6last/work/build.py frames $C ${=r} & done; wait
$PY video/s6last/work/build.py fall $C-fall 74 78
[ $(ls $C | wc -l) -eq 78 ] || { echo "frames missing"; exit 3; }
$PY video/s6last/work/build.py encode $C $O && echo done
