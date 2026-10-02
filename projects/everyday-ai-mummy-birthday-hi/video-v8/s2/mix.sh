#!/bin/zsh
# S2 mix: voice + Hand Trolley piano (continuous clock from reel 19.17, volume envelope keyed on the voice, see ../duck_expr.py: gap 8 dB under the voice, speech 16.5 dB under, ramps 0.5 s) + a few soft real sounds. No hum.
set -e
cd ${0:A:h}/../..
K=media/sfx/make/kenney
D=20.96
GAP=${GAP:--3.4}; SP=${SP:--12.5}
E=$(python3 video-v8/duck_expr.py video-v8/s2/voice.wav $GAP $SP)
F="[1:a]volume='$E':eval=frame,aformat=channel_layouts=stereo[duck];[0:a]aformat=channel_layouts=stereo[v1];
[2:a]adelay=170|170,volume=0.22[t1];[3:a]adelay=670|670,volume=0.22[t2];
[4:a]adelay=16900|16900,volume=0.35[cl];[5:a]adelay=17050|17050,volume=0.18[tk];
[6:a]adelay=19500|19500,volume=0.30[f1];[7:a]adelay=19950|19950,volume=0.30[f2];[8:a]adelay=20400|20400,volume=0.30[f3];
[v1][duck][t1][t2][cl][tk][f1][f2][f3]amix=inputs=9:normalize=0:duration=first"
IN=(-i video-v8/s2/voice.wav -ss 19.17 -t $D -i media/music/hand-trolley.mp3
 -i $K/kenney_interface-sounds/Audio/click_003.ogg -i $K/kenney_interface-sounds/Audio/click_003.ogg
 -i $K/kenney_rpg-audio/Audio/cloth1.ogg -i media/sfx/earring-tink.mp3
 -i $K/kenney_impact-sounds/Audio/footstep_concrete_000.ogg -i $K/kenney_impact-sounds/Audio/footstep_concrete_001.ogg -i $K/kenney_impact-sounds/Audio/footstep_concrete_002.ogg)
ffmpeg -y -v error ${IN[@]} -filter_complex "$F,atrim=0:${D}[pre]" -map "[pre]" -ar 48000 video-v8/s2/pre.wav
J=$(ffmpeg -hide_banner -i video-v8/s2/pre.wav -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null - 2>&1 | sed -n '/^{/,/^}/p')
g() { echo $J | python3 -c "import json,sys;print(json.load(sys.stdin)['$1'])"; }
ffmpeg -y -v error -i video-v8/s2/pre.wav -af "loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=$(g input_i):measured_TP=$(g input_tp):measured_LRA=$(g input_lra):measured_thresh=$(g input_thresh):offset=$(g target_offset):linear=true" -t $D -ar 48000 video-v8/s2/mix.wav
ffmpeg -y -v error -i video-v8/s2/mix.wav -af apad -t $D video-v8/s2/mix2.wav && mv video-v8/s2/mix2.wav video-v8/s2/mix.wav
ffmpeg -hide_banner -i video-v8/s2/mix.wav -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2
ffprobe -v error -show_entries format=duration -of csv=p=0 video-v8/s2/mix.wav
rm -f video-v8/s2/pre.wav
