#!/bin/zsh
# worker final 2026-11-18 (FINAL-BRIEF-EDITS-FULL.md): the full film with S1 v14-steps + the E3 ending, both fps + QA.
set -e
trap "rm -f /Users/sourabh/Desktop/sourabh-anime/projects/thoda-waqt-hi/anim/RENDER.lock" EXIT
cd /Users/sourabh/Desktop/sourabh-anime
P=.venv-parler/bin/python
J=projects/thoda-waqt-hi/anim/JOIN
for f in 30 24; do
  $P $J/join_s1_s5.py --fps $f --audio-only
  $P $J/join_s1_s7.py --fps $f
  $P $J/qa_join_s1_s7.py --fps $f
done
echo ALLDONE
