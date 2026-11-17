#!/bin/zsh
# build67b: the full film with S6+S7 v3 (24 + 30 fps) + QA, under the render lock.
A=/Users/sourabh/Desktop/sourabh-anime
L=$A/projects/thoda-waqt-hi/anim/RENDER.lock
J=$A/projects/thoda-waqt-hi/anim/JOIN
PY=$A/.venv-parler/bin/python
while [ -e $L ]; do sleep 15; done
echo "build67b full film S1-S7 v3 $(date +%H:%M)" > $L
cd $A
$PY $J/join_s1_s7.py --fps 24 && echo FULL24-OK
$PY $J/qa_join_s1_s7.py --fps 24 > $J/work/qa-full-24.log 2>&1 && echo QA24-OK
$PY $J/join_s1_s7.py --fps 30 && echo FULL30-OK
$PY $J/qa_join_s1_s7.py --fps 30 > $J/work/qa-full-30.log 2>&1 && echo QA30-OK
rm -f $L
echo ALL-DONE
