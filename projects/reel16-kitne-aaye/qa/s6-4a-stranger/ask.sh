#!/bin/zsh
# ask.sh FRAMES_DIR OUT_PREFIX : 3 cold calls (sonnet, muted, 6 stills of the 4 s, no context); the third at 360 px. Run from the reel folder
F=$1; O=$PWD/qa/s6-4a-stranger/$2
for n in 1 2 3; do ( W=540; [ $n = 3 ] && W=360; T=$(mktemp -d); i=1; for f in 0010 0040 0066 0079 0095 0119; do ffmpeg -v error -i $F/$f.png -vf scale=$W:-1:flags=area $T/$i.png </dev/null; i=$((i+1)); done; cd $T
 { echo "call $n, $W px wide, sonnet"; claude -p "Look at 1.png, 2.png, 3.png, 4.png, 5.png and 6.png in $T, in this order. They are six moments of one 4 second silent shot from an animated film. What happens to this man? Answer in at most 90 words. Do not ask questions." --model sonnet --settings '{"advisorModel":""}' --allowedTools Read </dev/null; } > $O-$n.txt 2>&1 ) & done; wait
