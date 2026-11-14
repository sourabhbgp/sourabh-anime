#!/bin/zsh
# Final join (finisher): scene renders trimmed to audio/timing.json frame counts + the struggle from rough-v2, copy-audio.wav under it.
set -e
cd ${0:A:h}/..
OUT=render/film02-copy-final.mp4
R=render; RV=../render/rough-v2.mp4
ffmpeg -y -v error -threads 4 \
 -i $R/hook-c-wide.mp4 -i $R/s1-wide.mp4 -ss 40.75 -t 14 -i $RV -i $R/s3-wide.mp4 -i $R/s4-wide.mp4 -i $R/b-s5-wide.mp4 \
 -i $R/s6-wide.mp4 -i $R/b-s7-wide.mp4 -i $R/s8-wide.mp4 -i audio/copy-audio.wav -filter_complex "\
[0:v]trim=end_frame=417,setpts=PTS-STARTPTS,format=yuv420p[v0];\
[1:v]trim=end_frame=575,setpts=PTS-STARTPTS,format=yuv420p[v1];\
[2:v]fps=30,scale=1920:1080,trim=end_frame=420,setpts=PTS-STARTPTS,format=yuv420p[v2];\
[3:v]trim=end_frame=266,setpts=PTS-STARTPTS,format=yuv420p[v3];\
[4:v]trim=end_frame=360,setpts=PTS-STARTPTS,format=yuv420p[v4];\
[5:v]trim=end_frame=632,setpts=PTS-STARTPTS,format=yuv420p[v5];\
[6:v]trim=end_frame=420,setpts=PTS-STARTPTS,format=yuv420p[v6];\
[7:v]trim=end_frame=506,setpts=PTS-STARTPTS,format=yuv420p[v7];\
[8:v]trim=end_frame=620,setpts=PTS-STARTPTS,format=yuv420p[v8];\
[v0][v1][v2][v3][v4][v5][v6][v7][v8]concat=n=9:v=1:a=0[v]" -map "[v]" -map 9:a \
 -c:v libx264 -preset medium -crf 20 -r 30 -c:a aac -b:a 256k -shortest -movflags +faststart $OUT
ffprobe -v error -show_entries format=duration -of csv=p=0 $OUT
