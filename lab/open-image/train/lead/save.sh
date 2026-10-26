#!/bin/bash
# save.sh NAME : decode dl.json via dl.py, refuse if identical to another saved image
cd "$(dirname "$0")"
python3 dl.py "$1" || exit 1
h=$(md5 -q "v2-new/$1.png")
dup=$(md5 v2-new/*.png | grep "$h" | grep -v "v2-new/$1.png")
if [ -n "$dup" ]; then echo "DUPLICATE of: $dup"; rm "v2-new/$1.png"; exit 2; fi
echo "unique"
