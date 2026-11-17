#!/bin/zsh
set -e
trap "rm -f /Users/sourabh/Desktop/sourabh-anime/projects/thoda-waqt-hi/anim/RENDER.lock" EXIT
cd /Users/sourabh/Desktop/sourabh-anime
P=.venv-parler/bin/python
J=projects/thoda-waqt-hi/anim/JOIN
for f in 24 30; do
  $P $J/join_s1_s5.py --fps $f --audio-only
  $P $J/join_s1_s7.py --fps $f
  $P $J/qa_join_s1_s7.py --fps $f
done
rm -f projects/thoda-waqt-hi/anim/RENDER.lock
echo ALLDONE
