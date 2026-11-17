#!/bin/zsh
# build6: Scenes 6+7 v6 = v5 + kitchen shoulder2 (approved drop-in) + QA-FULL-FINAL #4 (4-frame feet>hall soft cut) and #6 (hall mouth 2 frames earlier) + the S5 > S6 join + QA, under the render lock.

A=/Users/sourabh/Desktop/sourabh-anime
L=$A/projects/thoda-waqt-hi/anim/RENDER.lock
cd $A/projects/thoda-waqt-hi/anim/S6-S7
PY=$A/.venv-parler/bin/python
while [ -e $L ]; do sleep 15; done
echo "build6 S6S7-v6 24+30 $(date +%H:%M)" > $L
$PY build_s6s7.py --v5 --moves walk,kitchen --v6 --tag v6 > work/render-v6.log 2>&1 && echo V6-24-OK
$PY build_s6s7.py --v5 --moves walk,kitchen --v6 --tag v6 --fps 30 > work/render-v6-30.log 2>&1 && echo V6-30-OK
for f in S6S7-v6.mp4 S6S7-v6-30fps.mp4; do   # AAC 256k (192k overshot the true peak in v4)
  ffmpeg -y -v error -i $f -i ../../audio/S6-S7/S6S7-v7-E1walk.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k \
    -ar 48000 -shortest -movflags +faststart work/_remux.mp4 && mv work/_remux.mp4 $f; done; echo REMUX-OK
ffmpeg -y -v error -i ../S5/S5-v5-30fps.mp4 -i S6S7-v6-30fps.mp4 -i ../../audio/S5/S5-FINAL-music.wav \
  -i ../../audio/S6-S7/S6S7-v7-E1walk.wav -filter_complex \
  "[0:v]trim=start=9.35:end=12.0,setpts=PTS-STARTPTS[a];[1:v]setpts=PTS-STARTPTS[b];[a][b]concat=n=2:v=1:a=0[v];\
[2:a]atrim=start=9.35:end=12.2,asetpts=PTS-STARTPTS[x];[3:a]asetpts=PTS-STARTPTS[y];[x][y]acrossfade=d=0.2:c1=tri:c2=tri[au]" \
  -map "[v]" -map "[au]" -c:v libx264 -preset slow -crf 16 -pix_fmt yuv420p -r 30 -c:a aac -b:a 256k -ar 48000 \
  -movflags +faststart S5S6-join-v6.mp4 && echo JOIN-OK
$PY qa_s6s7.py S6S7-v6.mp4 > work/qa-v6.log 2>&1 && echo QA24-OK
$PY qa_s6s7.py S6S7-v6-30fps.mp4 > work/qa-v6-30.log 2>&1 && echo QA30-OK
rm -f $L
echo ALL-DONE
