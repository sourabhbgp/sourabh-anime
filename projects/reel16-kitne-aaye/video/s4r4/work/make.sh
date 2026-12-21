# make.sh HEAD.mp4 (127 new frames, encoded with s4r3/work/build.py) : + r3 frames 147 to 524 copied without re-encoding (147 is a keyframe)
set -e; D=$(cd $(dirname $1); pwd)
ffmpeg -v error -y -ss 4.9 -i video/s4r3/S4-r3.mp4 -map 0:v -c copy -avoid_negative_ts make_zero $D/tail.mp4
printf "file '%s'\nduration 4.233333333\nfile '%s'\n" $D/$(basename $1) $D/tail.mp4 > $D/list.txt
ffmpeg -v error -n -f concat -safe 0 -i $D/list.txt -c copy -video_track_timescale 15360 video/s4r4/S4-r4.mp4
