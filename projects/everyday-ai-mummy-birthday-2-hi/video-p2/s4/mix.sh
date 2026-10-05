#!/bin/zsh
# Part 2 S4 mix: foley at S1's foley gain (../mix_silent.sh) + the bed S3 ends on, carried on, the piano rising on the photo (music.py, final levels).
# make_s4.py writes foley.txt (cue times tied to the shots) and gives the scene length.
# Run from anywhere: zsh video-p2/s4/mix.sh -> video-p2/s4/foley.wav (stem), music.wav (stem), mix-nomusic.wav, mix.wav
set -e
cd ${0:A:h}/../..          # P2 project root
/Users/sourabh/Desktop/instagram-brand/.venv-parler/bin/python video-p2/s4/make_art.py >/dev/null; python3 video-p2/s4/make_s4.py >/dev/null
DUR=$(python3 video-p2/s4/make_s4.py --dur)
/Users/sourabh/Desktop/instagram-brand/.venv-voice/bin/python video-p2/s4/music.py $DUR
exec zsh video-p2/mix_silent.sh s4 $DUR
