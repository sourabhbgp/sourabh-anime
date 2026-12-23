#!/bin/sh
# stills.sh DIR f1 f2 ...   three at a time
d=$1; shift; mkdir -p "$d"; printf '%s\n' "$@" | xargs -P 3 -n 4 sh -c 'build/work/py.sh build/work/render.py x --still $(echo "$@"|tr " " ,) --dir '"$d"' $HALFOPT' _
