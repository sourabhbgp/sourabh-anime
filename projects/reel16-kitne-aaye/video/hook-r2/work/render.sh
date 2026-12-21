#!/bin/zsh
# render.sh snap|door|snap2 CACHE a b : frames a..b-1 in 3 processes under the shared render lock. From the reel folder.
until mkdir video/.render-lock 2>/dev/null; do sleep 2; done; trap 'rmdir video/.render-lock' EXIT
PY=../../.venv-parler/bin/python; n=$(( ($4-$3+2)/3 ))
for i in 0 1 2; do a=$(($3+i*n)); b=$((a+n)); [ $b -gt $4 ] && b=$4; [ $a -lt $b ] && { $PY video/hook-r2/work/$1.py $2 $a $b & }; done; wait; ls $2 | wc -l
