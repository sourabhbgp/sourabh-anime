#!/bin/zsh
# stranger.sh <picture.png> ...: the gate. Per picture 3 cold calls (sonnet), each in its own empty folder with only a.png.
# call 1 and 2: picture 900 px high. call 3: phone size, head about 130 px wide (HEAD = head width / picture width).
# every answer is saved whole in answers/<name>-<call>.txt; nothing is ever run again silently: a rerun gets a new name (TAG=...)
HERE=${0:A:h}; S=/private/tmp/claude-501/s/124437612513/scratchpad/blind; mkdir -p $S $HERE/answers
HEAD=${HEAD:-0.48}; for f in "$@"; do [ -s "$f" ] || { echo "missing $f"; exit 1; }; done
for f in "$@"; do for c in 1 2 3; do (
  n=$(basename $f .png)${TAG:+-$TAG}; d=$(mktemp -d $S/XXXXXX); w=900; [ $c = 3 ] && w=$(python3 -c "print(round(130/$HEAD))")
  python3 -c "import sys;from PIL import Image;i=Image.open(sys.argv[1]).convert('RGB');w=int(sys.argv[3]);i.resize((w,round(i.height*w/i.width)),3).save(sys.argv[2])" $f $d/a.png $w
  cd $d; r=$(claude -p --model sonnet --setting-sources "" --strict-mcp-config --settings '{"advisorModel":""}' --allowedTools Read -- "Open the picture a.png in this folder. What has just happened to this man? What does he feel?" </dev/null 2>&1)
  { echo "picture $n, call $c, width $w px, sonnet, $(date +%H:%M)"; echo "$r"; } > $HERE/answers/$n-$c.txt
) & done; done; wait
