#!/bin/zsh
# ask.sh STRIP OUT_PREFIX : 3 cold calls (sonnet, muted, empty folder, only the strip); the third at phone size (each frame about 200 px wide)
for n in 1 2 3; do ( T=$(mktemp -d); W=1600; [ $n = 3 ] && W=850; ffmpeg -v error -i $1 -vf scale=$W:-1:flags=area $T/a.png </dev/null; O=$PWD/qa/s6-last-stranger/$2-$n.txt; cd $T
 { echo "call $n, strip $W px wide, sonnet"; claude -p --model sonnet --setting-sources "" --strict-mcp-config --settings '{"advisorModel":""}' --allowedTools Read -- "Open the picture a.png in this folder. It shows eight moments, in order (top row left to right, then bottom row), of the last seconds of a silent animated film. What happened? What does he feel? At most 90 words." </dev/null; } > $O 2>&1 ) & done; wait
