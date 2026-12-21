#!/bin/zsh
# render.sh CACHE OUT.mp4 : from the reel folder. 270 frames in 3 parts under the render lock
PY=../../.venv-parler/bin/python; C=$1; O=$2; [ -e $O ] && { echo "exists: $O"; exit 1; }
until mkdir video/.render-lock 2>/dev/null; do sleep 3; done; trap 'rmdir video/.render-lock' EXIT INT TERM
for r in "0 70" "70 170" "170 270"; do $PY video/s6end/work/build.py frames $C ${=r} & done; wait
[ $(ls $C | wc -l) -eq 270 ] || { echo "frames missing"; exit 3; }
$PY video/s6end/work/build.py encode $C $O && echo done
