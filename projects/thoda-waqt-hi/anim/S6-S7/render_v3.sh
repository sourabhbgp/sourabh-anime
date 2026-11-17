#!/bin/zsh
# build67b: Scenes 6+7 v3 FINAL renders (E1 audio, kitchen gif2, ending option A) + S5>S6 join + scripted QA.
set -e
cd "$(dirname "$0")"
R=../../../..
PY=$R/.venv-parler/bin/python
$PY build_s6s7.py --v3 --moves walk,kitchen --tag v3                 # S6S7-v3.mp4 (24 fps; kitchen = gif2 hook)
$PY build_s6s7.py --v3 --moves walk,kitchen --tag v3 --fps 30        # S6S7-v3-30fps.mp4
# S5S6-join-v3.mp4: Scene 5 v5 (30 fps, file 9.35 to 12.0) + S6S7-v3-30fps; sound: Scene 5's wav to its file 12.2 and
# S6S7's wav under a 0.2 s equal-gain crossfade (identical signals there, timing.json join_in), as v1/v2
ffmpeg -y -v error -i ../S5/S5-v5-30fps.mp4 -i S6S7-v3-30fps.mp4 -i ../../audio/S5/S5-FINAL-music.wav \
  -i ../../audio/S6-S7/S6S7-v5-E1.wav -filter_complex \
  "[0:v]trim=start=9.35:end=12.0,setpts=PTS-STARTPTS[a];[1:v]setpts=PTS-STARTPTS[b];[a][b]concat=n=2:v=1:a=0[v];\
[2:a]atrim=start=9.35:end=12.2,asetpts=PTS-STARTPTS[x];[3:a]asetpts=PTS-STARTPTS[y];[x][y]acrossfade=d=0.2:c1=tri:c2=tri[au]" \
  -map "[v]" -map "[au]" -c:v libx264 -preset slow -crf 16 -pix_fmt yuv420p -r 30 -c:a aac -b:a 192k -ar 48000 \
  -movflags +faststart S5S6-join-v3.mp4
$PY qa_s6s7.py S6S7-v3.mp4
echo ALL-DONE
