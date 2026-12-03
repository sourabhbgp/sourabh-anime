#!/bin/zsh
# Scene 2 stills + S2-mix.wav -> media/s2/preview/S2-preview.mp4 (each still its own exact-length clip, then concat).
set -e
zmodload zsh/mathfunc
cd "$(dirname $0)/../.."
T=media/s2/preview/tmp; mkdir -p $T; rm -rf $T; mkdir -p $T
i=0; cum=0.0; fr0=0
for pair in S2-01a:1.000 S2-01b:1.200 S2-02a:2.730 S2-03a:0.600 S2-03b:1.670 S2-04a:2.000 S2-04b:6.070 S2-05a:2.180 S2-05b:2.080 S2-06a:6.670 white:0.300; do
  f=${pair%%:*}; d=${pair##*:}; i=$((i+1))
  src=board/frames/$f.png; [ $f = white ] && src=media/s2/preview/white.png
  # frames from the cumulative cut time (rounded once), so per-clip rounding never drifts the cuts
  cum=$(( cum + d )); fr1=$(( int(rint(cum * 30)) )); n=$(( fr1 - fr0 )); fr0=$fr1
  ffmpeg -loglevel error -y -loop 1 -framerate 30 -i $src -frames:v $n -vf "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,format=yuv420p" -r 30 -c:v libx264 -crf 18 $T/$(printf %02d $i).mp4
  echo "file '$(printf %02d $i).mp4'" >> $T/list.txt
done
ffmpeg -loglevel error -y -f concat -safe 0 -i $T/list.txt -i media/s2/S2-mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest media/s2/preview/S2-preview.mp4
ffprobe -v error -show_entries format=duration -of csv=p=0 media/s2/preview/S2-preview.mp4
