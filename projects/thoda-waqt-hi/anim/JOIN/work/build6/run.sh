#!/bin/zsh
A=/Users/sourabh/Desktop/sourabh-anime; L=$A/projects/thoda-waqt-hi/anim/RENDER.lock; PY=$A/.venv-parler/bin/python
cd $A
while [ -e $L ]; do sleep 15; done
echo "build6 FULL film v6 24+30 $(date +%H:%M)" > $L
$PY projects/thoda-waqt-hi/anim/JOIN/join_s1_s7.py --fps 24 > projects/thoda-waqt-hi/anim/JOIN/work/build6/j7-24.log 2>&1 && echo J24-OK
$PY projects/thoda-waqt-hi/anim/JOIN/join_s1_s7.py --fps 30 > projects/thoda-waqt-hi/anim/JOIN/work/build6/j7-30.log 2>&1 && echo J30-OK
$PY projects/thoda-waqt-hi/anim/JOIN/qa_join_s1_s7.py --fps 24 > projects/thoda-waqt-hi/anim/JOIN/work/build6/qa7-24.log 2>&1 && echo QA24-OK
$PY projects/thoda-waqt-hi/anim/JOIN/qa_join_s1_s7.py --fps 30 > projects/thoda-waqt-hi/anim/JOIN/work/build6/qa7-30.log 2>&1 && echo QA30-OK
rm -f $L; echo ALLDONE
