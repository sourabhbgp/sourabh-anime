#!/bin/zsh
# waits for part 1's BOY-FIX-DONE, then draws e-d-half (max-parallel 3) and rebuilds shot 61
R=/Users/sourabh/Desktop/sourabh-anime-reel13; W=$R/projects/reel13-story-copy/s456anim/work-a
until [ -f $R/projects/reel13-story-copy/s3anim/out/BOY-FIX-DONE ]; do sleep 20; done
cd $R && .venv-parler/bin/python - <<'PY'
import json
J=[j for j in json.load(open("projects/reel13-story-copy/s456anim/work-a/jobs-wave1.json"))["jobs"] if j["id"]=="61-e-d-half"]
json.dump({"jobs":J},open("projects/reel13-story-copy/s456anim/work-a/jobs-wave4.json","w"),indent=1)
PY
.venv-parler/bin/python scripts/codex_image.py --jobs $W/jobs-wave4.json --max-parallel 3 --retries 3 > $W/wave4.log 2>&1
cd $W && $R/.venv-parler/bin/python tools/s61.py build 2>&1 | grep -i "e-d-half\|NOT DRAWN\|entries\|Error"
