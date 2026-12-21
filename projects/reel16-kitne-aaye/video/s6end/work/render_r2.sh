#!/bin/zsh
# render_r2.sh CACHE OLDCACHE OUT.mp4 : from the reel folder, under the render lock. New frames (build_r2.py), the old ones again for the proof (build.py), then the encode of build.py
PY=../../.venv-parler/bin/python; C=$1; K=$2; O=$3; [ -e $O ] && { echo "exists: $O"; exit 1; }
until mkdir video/.render-lock 2>/dev/null; do sleep 3; done; trap 'rmdir video/.render-lock' EXIT INT TERM
for j in "build_r2.py $C" "build.py $K"; do a=(${=j}); for r in "0 70" "70 170" "170 270"; do $PY video/s6end/work/$a[1] frames $a[2] ${=r} & done; wait; [ $(ls $a[2] | wc -l) -eq 270 ] || { echo "frames missing $a[2]"; exit 3; }; done
$PY video/s6end/work/build.py encode $C $O && echo done
