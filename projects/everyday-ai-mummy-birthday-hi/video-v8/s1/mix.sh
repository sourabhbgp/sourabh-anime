#!/bin/zsh
# S1 mix: voice + Hand Trolley piano from 0 (volume envelope keyed on the voice, see duck_expr.py) + saree swish + very low game blips.
# No room tone, no hum. Music: gaps about 8 dB under the voice, speech about 16.5 dB under, ramps 0.5 s.
set -e
cd ${0:A:h}/../..
D=19.17
GAP=${GAP:--3.6}; SP=${SP:--13.6}
E=$(python3 video-v8/duck_expr.py video-v8/s1/voice.wav $GAP $SP)
B=media/sfx/game-blips.mp3

F="[1:a]volume='$E':eval=frame,aformat=channel_layouts=stereo[mus];
[2:a]adelay=6300|6300,volume=0.45,aformat=channel_layouts=stereo[sw];
[3:a]atrim=2:2.5,asetpts=PTS-STARTPTS,afade=t=in:d=0.08,afade=t=out:st=0.38:d=0.12,volume=0.12,adelay=3100|3100,aformat=channel_layouts=stereo[b1];
[3:a]atrim=5:5.5,asetpts=PTS-STARTPTS,afade=t=in:d=0.08,afade=t=out:st=0.38:d=0.12,volume=0.12,adelay=4500|4500,aformat=channel_layouts=stereo[b2];
[3:a]atrim=8:8.5,asetpts=PTS-STARTPTS,afade=t=in:d=0.08,afade=t=out:st=0.38:d=0.12,volume=0.12,adelay=9850|9850,aformat=channel_layouts=stereo[b3];
[3:a]atrim=11:11.5,asetpts=PTS-STARTPTS,afade=t=in:d=0.08,afade=t=out:st=0.38:d=0.12,volume=0.12,adelay=11000|11000,aformat=channel_layouts=stereo[b4];
[0:a]aformat=channel_layouts=stereo[v];
[v][mus][sw][b1][b2][b3][b4]amix=inputs=7:normalize=0:duration=first"
IN=(-i video-v8/s1/voice.wav -ss 0 -t $D -i media/music/hand-trolley.mp3 -i media/sfx/saree-swish.mp3 -i $B)
ffmpeg -y -v error ${IN[@]} -filter_complex "$F,atrim=0:${D}[pre]" -map "[pre]" -ar 48000 video-v8/s1/pre.wav
J=$(ffmpeg -hide_banner -i video-v8/s1/pre.wav -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null - 2>&1 | sed -n '/^{/,/^}/p')
g() { echo $J | python3 -c "import json,sys;print(json.load(sys.stdin)['$1'])"; }
ffmpeg -y -v error -i video-v8/s1/pre.wav -af "loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=$(g input_i):measured_TP=$(g input_tp):measured_LRA=$(g input_lra):measured_thresh=$(g input_thresh):offset=$(g target_offset):linear=true" -t $D -ar 48000 video-v8/s1/mix.wav
ffmpeg -y -v error -i video-v8/s1/mix.wav -af apad -t $D video-v8/s1/mix2.wav && mv video-v8/s1/mix2.wav video-v8/s1/mix.wav
ffmpeg -hide_banner -i video-v8/s1/mix.wav -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2
ffprobe -v error -show_entries format=duration -of csv=p=0 video-v8/s1/mix.wav
rm -f video-v8/s1/pre.wav
