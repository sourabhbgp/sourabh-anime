#!/bin/zsh
cd /Users/sourabh/Desktop/sourabh-anime/projects/thoda-waqt-hi/anim
P=/Users/sourabh/Desktop/sourabh-anime/.venv-parler/bin/python
while [ -e RENDER.lock ]; do sleep 20; done
echo "qa23 S2 v14 + S3 v5e renders $(date +%H:%M)" > RENDER.lock
trap "rm -f RENDER.lock" EXIT
set -e
(cd S2 && $P build_slideshow_v14.py --fps 24 && $P build_slideshow_v14.py --fps 30)
(cd S3 && $P build_slideshow_v5e.py --fps 24 && $P build_slideshow_v5e.py --fps 30)
rm -f RENDER.lock
echo ALLDONE
