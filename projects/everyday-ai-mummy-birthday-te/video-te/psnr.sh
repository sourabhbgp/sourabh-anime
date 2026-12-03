#!/bin/zsh
# psnr.sh <render.mp4> <posted start frame> <frames> : per-frame PSNR (Y) of a scene render vs the posted master
R=$1; S=$2; N=$3
P=/Users/sourabh/Desktop/sourabh-anime/projects/everyday-ai-mummy-birthday-hi/out/final-instagram-c.mp4
ffmpeg -v error -i $R -i $P -filter_complex "[0:v]trim=end_frame=${N},setpts=PTS-STARTPTS,format=yuv420p[a];[1:v]trim=start_frame=${S}:end_frame=$((S+N)),setpts=PTS-STARTPTS,format=yuv420p[b];[a][b]psnr=stats_file=-" -f null - | awk '{for(i=1;i<=NF;i++) if($i ~ /^psnr_y:/){split($i,a,":"); print NR-1, a[2]}}'
