#!/bin/zsh
# Part 2 S3 mix: foley at S1's foley gain (../mix_silent.sh) + the bed S2 ends on, carried on (music.py, final levels).
# make_s3.py writes foley.txt (cue times tied to the shots) and gives the scene length.
# Run from anywhere: zsh video-p2/s3/mix.sh -> video-p2/s3/foley.wav (stem), music.wav (stem), mix-nomusic.wav, mix.wav
set -e
cd ${0:A:h}/../..          # P2 project root
python3 video-p2/s3/make_s3.py >/dev/null
DUR=$(python3 video-p2/s3/make_s3.py --dur)
/Users/sourabh/Desktop/instagram-brand/.venv-voice/bin/python video-p2/s3/music.py $DUR
exec zsh video-p2/mix_silent.sh s3 $DUR
