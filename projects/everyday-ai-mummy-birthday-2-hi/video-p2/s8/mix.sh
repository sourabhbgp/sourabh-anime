#!/bin/zsh
# Part 2 S8 mix (silent scene): foley.txt + music.wav (S7's end bed held) through ../mix_silent.sh (S1's foley gain, limiter).
set -e
cd ${0:A:h}/../..
python3 video-p2/s8/make_s8.py >/dev/null; DUR=$(python3 video-p2/s8/make_s8.py --dur)
/Users/sourabh/Desktop/instagram-brand/.venv-voice/bin/python video-p2/s8/music.py $DUR
zsh video-p2/mix_silent.sh s8 $DUR
