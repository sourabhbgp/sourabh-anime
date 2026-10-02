#!/bin/zsh
# Reel-wide mix: voice + music-full + foley-full -> video-v8/mix/mix-full.wav (one loudnorm pass I=-14 TP=-1.5).
set -e
cd ${0:A:h}/../..
zsh video-v8/mix/music.sh
zsh video-v8/mix/foley.sh
W=video-v8/mix
ffmpeg -y -v error -i media/voice/part1/voice-full.wav -i $W/music-full.wav -i $W/foley-full.wav -filter_complex \
 "[0:a]aformat=sample_rates=48000:channel_layouts=stereo[v];[v][1:a][2:a]amix=inputs=3:normalize=0:duration=first" -ar 48000 $W/pre.wav
J=$(ffmpeg -hide_banner -i $W/pre.wav -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null - 2>&1 | sed -n '/^{/,/^}/p')
g() { echo $J | python3 -c "import json,sys;print(json.load(sys.stdin)['$1'])"; }
ffmpeg -y -v error -i $W/pre.wav -af "loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=$(g input_i):measured_TP=$(g input_tp):measured_LRA=$(g input_lra):measured_thresh=$(g input_thresh):offset=$(g target_offset):linear=true" -ar 48000 $W/mix-full.wav
rm -f $W/pre.wav
ffmpeg -hide_banner -i $W/mix-full.wav -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2
ffprobe -v error -show_entries format=duration -of csv=p=0 $W/mix-full.wav
