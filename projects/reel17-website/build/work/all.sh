#!/bin/sh
# all.sh OUT.mp4 A B [--half]   renders A..B in 3 parts at once, joins without re-encoding
o=$1; a=$2; b=$3; h=$4; n=3; t=build/work/parts-$$; mkdir -p $t; i=0
while [ $i -lt $n ]; do x=$((a+(b-a)*i/n)); y=$((a+(b-a)*(i+1)/n)); build/work/py.sh build/work/render.py $t/$i.mp4 --from $x --to $y $h & echo "file '$i.mp4'" >> $t/l.txt; i=$((i+1)); done; wait
ffmpeg -v error -y -f concat -i $t/l.txt -c copy $o && rm -r $t
