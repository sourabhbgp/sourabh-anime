#!/bin/zsh
# build67b: after the v3 renders (lock already held by build67b): remux S6S7-v3.mp4's sound onto the final E1 wav
# (its head was rebuilt with Scene 5 v5's stems during the 24 fps encode), the S5>S6 join, scripted QA.
set -e
cd "$(dirname "$0")/.."
A=../../audio/S6-S7/S6S7-v5-E1.wav
ffmpeg -y -v error -i S6S7-v3.mp4 -i $A -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart work/_v3mux.mp4
mv work/_v3mux.mp4 S6S7-v3.mp4
sed -n '/^# S5S6-join-v3/,/S5S6-join-v3.mp4$/p' render_v3.sh > work/_join.sh && zsh work/_join.sh && rm work/_join.sh
../../../../.venv-parler/bin/python qa_s6s7.py S6S7-v3.mp4
../../../../.venv-parler/bin/python qa_s6s7.py S6S7-v3-30fps.mp4
echo POST-DONE
