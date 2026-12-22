#!/bin/zsh
# render.sh CACHE : from the reel folder, under the render lock. New frames and the old ones (OLD=1, for the proof), then both clips
PY=../../.venv-parler/bin/python; C=$1; W=video/s6fix-r6; A=$W/S6-4b-r6.mp4; B=$W/S6-6-r6.mp4; for o in $A $B; do [ -e $o ] && { echo "exists: $o"; exit 1; }; done
until mkdir video/.render-lock 2>/dev/null; do sleep 3; done; trap 'rmdir video/.render-lock' EXIT INT TERM
for r in "0 26" "26 52" "52 78"; do ( $PY $W/work/last.py frames $C/a ${=r}; OLD=1 $PY $W/work/last.py frames $C/a0 ${=r} ) & done; wait
for r in "0 60" "60 165" "165 270"; do ( $PY $W/work/end.py frames $C/b ${=r}; OLD=1 $PY $W/work/end.py frames $C/b0 ${=r} ) & done; wait
for d in a:78 a0:78 b:270 b0:270; do [ $(ls $C/${d%:*} | wc -l) -eq ${d#*:} ] || { echo "frames missing $d"; exit 3; }; done
$PY video/s6last/work/build.py encode $C/a $A && $PY video/s6end/work/build.py encode $C/b $B && echo done
