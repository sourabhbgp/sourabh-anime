#!/bin/zsh
# run.sh j1 : images of <name>.json
cd /Users/sourabh/Desktop/sourabh-anime && exec .venv-parler/bin/python projects/reel16-kitne-aaye/video/s1/workA/img.py --jobs projects/reel16-kitne-aaye/board/work-s6b/$1.json --max-parallel 3
