#!/bin/zsh
# qa1: wait for anim/RENDER.lock, take it atomically, render S1 v12 at 24 and 30 fps, release it.
cd /Users/sourabh/Desktop/sourabh-anime/projects/thoda-waqt-hi/anim
PY=/Users/sourabh/Desktop/sourabh-anime/.venv-parler/bin/python
until ( set -o noclobber; echo "qa1 S1 v12 24+30 $(date +%H:%M)" > RENDER.lock ) 2>/dev/null; do sleep 20; done
echo "lock taken $(date +%H:%M:%S)"
cd S1/motion
$PY build_motion_v12.py --jobs 4 && $PY build_motion_v12.py --fps 30 --jobs 4
rc=$?
rm -f ../../RENDER.lock
echo "done rc=$rc $(date +%H:%M:%S)"
exit $rc
