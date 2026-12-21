#!/bin/zsh
# blind.sh <picture.png> ...: one stranger (haiku) per face: empty folder, only the picture as a.png, face at phone size (about 420 px) on its own
S=/private/tmp/claude-501/s/588975909509/scratchpad/blind; mkdir -p $S; PY=/Users/sourabh/Desktop/sourabh-anime/.venv-parler/bin/python
for f in "$@"; do ( n=$(basename $f .png); d=$(mktemp -d $S/XXXXXX)
$PY -c "import sys;from PIL import Image;i=Image.open(sys.argv[1]).convert('RGB');k=int(sys.argv[3])/i.height;i.resize((round(i.width*k),round(i.height*k)),3).save(sys.argv[2])" $f $d/a.png ${SIZE:-420}
cd $d; r=$(claude -p --model haiku --strict-mcp-config --settings '{"advisorModel":""}' --allowedTools Read -- "Open the picture a.png in this folder. What is this person feeling, and what are they doing with their face? Answer in one short sentence, your first impression. Then on a second line give the three most likely words for it with a percent each." </dev/null 2>&1 | tail -4)
echo "== $n: $r" ) & done; wait
