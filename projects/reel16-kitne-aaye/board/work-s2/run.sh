#!/bin/zsh
# run.sh <id>: one job at a time through scene 1's img.py (shared limits, no board key)
cd /Users/sourabh/Desktop/sourabh-anime
python3 projects/reel16-kitne-aaye/video/s1/workA/img.py --jobs projects/reel16-kitne-aaye/board/work-s2/jobs-$1.json --max-parallel 1
