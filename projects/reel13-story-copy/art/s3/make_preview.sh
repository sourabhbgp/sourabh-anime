#!/bin/zsh
# Scene 3 stills + S3-mix.wav -> media/s3/preview/S3-preview.mp4 (each still its own exact-length clip, then concat),
# then media/preview/S1S2S3-preview.mp4 = the S1S2 motion cut (s2anim/out/s1s2-v1.mp4) + the Scene 3 clips, under the continuous joined
# audio media/preview/S1S2S3-join.wav (written by sound/s3/build_s3.py). Never the image-list concat (it went white once).
# In-shot frame changes from the reference: door open 2.5 (ref 56.9), eyes down 13.7 (before "Meri aankhein", ref 68.1),
# smile 23.2 (ref 77.6); the cuts are the reference cuts.
set -e
zmodload zsh/mathfunc
cd "$(dirname $0)/../.."
T=media/s3/preview/tmp; rm -rf $T; mkdir -p $T
i=0; cum=0.0; fr0=0
for pair in S3-01a:2.500 S3-01b:1.730 S3-02a:4.370 S3-03a:5.100 S3-03b:4.970 S3-04a:4.530 S3-04b:4.530 S3-05a:3.940 S3-06a:5.700 S3-07a:4.230; do
  f=${pair%%:*}; d=${pair##*:}; i=$((i+1))
  cum=$(( cum + d )); fr1=$(( int(rint(cum * 30)) )); n=$(( fr1 - fr0 )); fr0=$fr1
  ffmpeg -loglevel error -y -loop 1 -framerate 30 -i board/frames/$f.png -frames:v $n -vf "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,format=yuv420p" -r 30 -c:v libx264 -crf 18 $T/$(printf %02d $i).mp4
  echo "file '$(printf %02d $i).mp4'" >> $T/list.txt
done
ffmpeg -loglevel error -y -f concat -safe 0 -i $T/list.txt -c copy $T/s3-video.mp4
# the scene file starts mid-sound (it runs on from Scene 2): a 20 ms fade-in for this standalone preview only
ffmpeg -loglevel error -y -i $T/s3-video.mp4 -i media/s3/S3-mix.wav -map 0:v -map 1:a -c:v copy -af "afade=t=in:d=0.02" -c:a aac -b:a 192k -shortest media/s3/preview/S3-preview.mp4
# joined: Scenes 1 and 2 with motion (s2anim/out/s1s2-v1.mp4, 55.5 s; its audio is S1S2-join.wav) then the Scene 3 picture, one re-encode; audio = the joined, once-limited mix
ffmpeg -loglevel error -y -i s2anim/out/s1s2-v1.mp4 -i $T/s3-video.mp4 -i media/preview/S1S2S3-join.wav \
  -filter_complex "[0:v]setsar=1,fps=30[a];[1:v]setsar=1,fps=30[b];[a][b]concat=n=2:v=1:a=0,format=yuv420p[v]" \
  -map "[v]" -map 2:a -c:v libx264 -crf 18 -r 30 -c:a aac -b:a 192k -shortest media/preview/S1S2S3-preview.mp4
for f in media/s3/preview/S3-preview.mp4 media/preview/S1S2S3-preview.mp4; do
  echo "$f $(ffprobe -v error -show_entries format=duration -of csv=p=0 $f) s, $(ffprobe -v error -count_frames -select_streams v -show_entries stream=nb_read_frames -of csv=p=0 $f) frames"
done
