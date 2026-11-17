#!/bin/sh
# S4S5-join-v3.mp4 = Scene 4 v4 frames 62 to 173 + S5-v3.mp4 (24 fps), audio audio/S5/S4S5-join.mp3 (as v2's join).
cd "$(dirname "$0")"
ffmpeg -v error -y -i ../S4/S4-v4.mp4 -i S5-v3.mp4 -i ../../audio/S5/S4S5-join.mp3 -filter_complex \
 "[0:v]trim=start_frame=62:end_frame=174,setpts=PTS-STARTPTS[a];[1:v]setpts=PTS-STARTPTS[b];[a][b]concat=n=2:v=1:a=0,format=yuv420p[v]" \
 -map "[v]" -map 2:a -r 24 -c:v libx264 -preset slow -crf 16 -c:a aac -b:a 192k -shortest -movflags +faststart S4S5-join-v3.mp4
