#!/bin/zsh
# build67b: Scenes 6+7 v4 (Sourabh's round on v3: shorter walk/gate + feet, warm S6-04 smile, one slow blink) on the
# v6 audio, + the S5 > S6 join + scripted QA, under the render lock (anim/RENDER.lock).
A=/Users/sourabh/Desktop/sourabh-anime
L=$A/projects/thoda-waqt-hi/anim/RENDER.lock
cd $A/projects/thoda-waqt-hi/anim/S6-S7
PY=$A/.venv-parler/bin/python
while [ -e $L ]; do sleep 15; done
echo "build67b S6S7-v4 24+30 $(date +%H:%M)" > $L
$PY build_s6s7.py --v4 --moves walk,kitchen --tag v4 > work/render-v4.log 2>&1 && echo V4-24-OK
$PY build_s6s7.py --v4 --moves walk,kitchen --tag v4 --fps 30 > work/render-v4-30.log 2>&1 && echo V4-30-OK
ffmpeg -y -v error -i ../S5/S5-v5-30fps.mp4 -i S6S7-v4-30fps.mp4 -i ../../audio/S5/S5-FINAL-music.wav \
  -i ../../audio/S6-S7/S6S7-v6-E1short.wav -filter_complex \
  "[0:v]trim=start=9.35:end=12.0,setpts=PTS-STARTPTS[a];[1:v]setpts=PTS-STARTPTS[b];[a][b]concat=n=2:v=1:a=0[v];\
[2:a]atrim=start=9.35:end=12.2,asetpts=PTS-STARTPTS[x];[3:a]asetpts=PTS-STARTPTS[y];[x][y]acrossfade=d=0.2:c1=tri:c2=tri[au]" \
  -map "[v]" -map "[au]" -c:v libx264 -preset slow -crf 16 -pix_fmt yuv420p -r 30 -c:a aac -b:a 192k -ar 48000 \
  -movflags +faststart S5S6-join-v4.mp4 && echo JOIN-OK
$PY qa_s6s7.py S6S7-v4.mp4 > work/qa-v4.log 2>&1 && echo QA24-OK
$PY qa_s6s7.py S6S7-v4-30fps.mp4 > work/qa-v4-30.log 2>&1 && echo QA30-OK
rm -f $L
echo ALL-DONE
