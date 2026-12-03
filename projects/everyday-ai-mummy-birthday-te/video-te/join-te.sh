#!/bin/zsh
# Job 3B join: the Telugu scene renders (out/te-<scene>-v2.mp4) trimmed to the posted reel's frame counts, S6 taken
# unchanged from the posted master (frames 2677 to 3096), then audio/dub-te-v2.wav muxed as is (AAC 256k, like join-c.sh).
# Never overwrites. Usage: zsh join-te.sh <out.mp4> [audio.wav]
set -e
cd ${0:A:h}
OUT=$1; AUD=${2:-../audio/dub-te-v2.wav}
[ -e $OUT ] && { echo "$OUT exists; pick a new name"; exit 1; }
POSTED=/Users/sourabh/Desktop/sourabh-anime/projects/everyday-ai-mummy-birthday-hi/out/final-instagram-c.mp4
N=(417 575 427 266 360 632 420 506 620)
IN=(); FC=""; CAT=""; k=0
# order on the reel: hook, s1, b-s2, s3, s4, b-s5, s6, b-s7, s8
ORDER=(hook-c s1 b-s2 s3 s4 b-s5 s6 b-s7 s8)
for i in {1..9}; do
  s=${ORDER[$i]}; n=${N[$i]}
  if [ $s = s6 ]; then
    IN+=(-i $POSTED); FC+="[${k}:v]trim=start_frame=2677:end_frame=3097,setpts=PTS-STARTPTS,format=yuv420p[v$i];"
  else
    [ -e out/te-$s-v2.mp4 ] || { echo "missing out/te-$s-v2.mp4"; exit 1; }
    IN+=(-i out/te-$s-v2.mp4); FC+="[${k}:v]trim=end_frame=${n},setpts=PTS-STARTPTS,format=yuv420p[v$i];"
  fi
  CAT+="[v$i]"; k=$((k+1))
done
ffmpeg -y -v error ${IN[@]} -i $AUD -filter_complex "${FC}${CAT}concat=n=9:v=1:a=0[v];[${k}:a]aformat=sample_rates=48000:channel_layouts=stereo,apad[a]" \
  -map "[v]" -map "[a]" \
  -c:v libx264 -preset slow -crf 16 -r 30 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv \
  -c:a aac -b:a 256k -shortest -movflags +faststart $OUT
ffprobe -v error -count_frames -show_entries stream=codec_type,nb_read_frames,duration -of csv=p=0 $OUT
