#!/bin/zsh
# Version C join (2026-10-03): the hook (out/c-hook.mp4, 417 frames = 13.90 s) in front of version B (out/final-instagram-b.mp4,
#   untouched) -> out/final-instagram-c.mp4. Never overwrites an existing file.
# Audio: the hook from video-v9c/hook/hook.wav directly (HyperFrames changes levels), cut at 13.90 s (its last 0.1 s is digital
#   silence), then version B's own lossless mix video-v9b/mix/mix-full.wav (what join-b.sh put under B), with a 5 ms fade-in
#   because B's mix starts at full level on its first samples. Encode settings as join-b.sh.
set -e
cd ${0:A:h}/..
OUT=out/final-instagram-c.mp4
[ -e $OUT ] && { echo "$OUT exists; move it away first"; exit 1; }
ffmpeg -y -v error -i out/c-hook.mp4 -i out/final-instagram-b.mp4 -i video-v9c/hook/hook.wav -i video-v9b/mix/mix-full.wav -filter_complex \
  "[0:v]trim=end_frame=417,setpts=PTS-STARTPTS,format=yuv420p[v0];[1:v]setpts=PTS-STARTPTS,format=yuv420p[v1];[v0][v1]concat=n=2:v=1:a=0[v];\
[2:a]aformat=sample_rates=48000:channel_layouts=stereo,atrim=0:13.9,asetpts=PTS-STARTPTS[a0];\
[3:a]aformat=sample_rates=48000:channel_layouts=stereo,afade=t=in:d=0.005,asetpts=PTS-STARTPTS[a1];[a0][a1]concat=n=2:v=0:a=1,apad[a]" \
  -map "[v]" -map "[a]" \
  -c:v libx264 -preset slow -crf 16 -r 30 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv \
  -c:a aac -b:a 256k -shortest -movflags +faststart $OUT
ffprobe -v error -count_frames -show_entries stream=codec_type,nb_read_frames,duration -of csv=p=0 $OUT
