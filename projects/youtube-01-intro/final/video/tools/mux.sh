#!/bin/zsh
# hook-v5 (v4: hook4, hook-v4): HyperFrames video (render/hook5/video-only.mp4, 250 frames = 8.333 s) + part 1 hook.wav cut hard at
# T.freeze = 205/30 s, then digital silence to the end (the 1.5 s hold). Encode settings as part 1's join-c.sh.
# QA v5: a faint room tone (brown noise, about -60 dBFS RMS) from 5.1 s, cut dead with the rest at T.freeze, so the
# freeze is the only digital silence. True peak of the kept audio is -1.5 dBTP, so no limiter. Run render first:
#   cd video && npx --yes hyperframes@0.8.78 render -w 2 -q high -o ../render/hook5/video-only.mp4
set -e
cd ${0:A:h}/../..
OUT=render/hook-v5.mp4
ffmpeg -y -v error -i render/hook5/video-only.mp4 -i voice/part1-hook.wav -filter_complex \
  "[1:a]aformat=sample_rates=48000:channel_layouts=stereo,atrim=0:6.833333,asetpts=PTS-STARTPTS[h];\
anoisesrc=color=brown:sample_rate=48000:amplitude=1:seed=7,lowpass=f=700,highpass=f=60,volume=-41dB,atrim=0:1.733333,\
afade=t=in:d=0.4,aformat=channel_layouts=stereo,adelay=5100:all=1[rt];\
[h][rt]amix=inputs=2:duration=first:normalize=0,apad=whole_dur=8.333333[a]" \
  -map 0:v -map "[a]" -c:v libx264 -preset slow -crf 16 -r 30 -pix_fmt yuv420p \
  -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv \
  -c:a aac -b:a 256k -ar 48000 -ac 2 -t 8.333333 -movflags +faststart $OUT
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,sample_rate,channels,duration -of csv=p=0 $OUT
