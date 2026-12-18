#!/bin/zsh
# put.sh <id> "<note>": best picture from refs/s2 into its Studio slot (note first, then tmp + rename)
cd /Users/sourabh/Desktop/sourabh-anime/projects/reel16-kitne-aaye/board
python3 -c "import json,sys;json.dump({'by':'s2-refs-artist','note':sys.argv[2],'source':'Codex image_gen'},open('frames/'+sys.argv[1]+'.json','w'))" "$1" "$2"
cp refs/s2/$1.png frames/.$1.tmp.png && mv frames/.$1.tmp.png frames/$1.png
