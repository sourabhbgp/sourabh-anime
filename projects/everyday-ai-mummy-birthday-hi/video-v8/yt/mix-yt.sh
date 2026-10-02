#!/bin/zsh
# YouTube copy of video-v8/mix/mix.sh: voice-full-yt + music + foley -> video-v8/yt/mix-full-yt.wav (TAG/VOICE/ASM env override) (static gain to I=-14, true-peak limit -1.5 dBTP).
set -e
cd ${0:A:h}/../..
export VOICE=${VOICE:-video-v8/yt/voice-full-yt.wav} ASM=${ASM:-video-v8/yt/assembly-yt.json} TAG=${TAG:-yt}
zsh video-v8/yt/music-yt.sh
zsh video-v8/yt/foley-yt.sh
W=video-v8/yt
ffmpeg -y -v error -i $VOICE -i $W/music-full-$TAG.wav -i $W/foley-full-$TAG.wav -filter_complex \
 "[0:a]aformat=sample_rates=48000:channel_layouts=stereo[v];[v][1:a][2:a]amix=inputs=3:normalize=0:duration=first" -ar 48000 $W/pre-$TAG.wav
# Loudness (2026-10-02, full review): one static gain to I=-14, then a true-peak limiter (4x oversampled alimiter, no auto
#   level) so the peaks sit at or under -1.5 dBTP. The old loudnorm pass fell back to its dynamic mode (the static gain would
#   have put the peaks at about +1.6 dBTP), which rides the level up and down; this keeps the mix's own balance.
#   Two passes: the limiter trims a little loudness, so the gain is corrected once and the limit tightened if needed.
mI() { ffmpeg -hide_banner -i "$1" -af ebur128=peak=true -f null - 2>&1 | grep -A1 "Integrated" | grep "I:" | awk '{print $2}'; }
mTP() { ffmpeg -hide_banner -i "$1" -af ebur128=peak=true -f null - 2>&1 | grep -A1 "True peak" | grep "Peak:" | awk '{print $2}'; }
G=$(python3 -c "print(round(-14-($(mI $W/pre-$TAG.wav)),2))"); LIM=${LIM:--1.9}
for pass in 1 2 3; do
  ffmpeg -y -v error -i $W/pre-$TAG.wav -af "volume=${G}dB,aresample=192000,alimiter=limit=$(python3 -c "print(round(10**($LIM/20),4))"):attack=2:release=60:level=0,aresample=48000" -c:a pcm_s16le $W/mix-full-$TAG.wav
  I=$(mI $W/mix-full-$TAG.wav); TP=$(mTP $W/mix-full-$TAG.wav); echo "pass $pass: gain $G dB, limit $LIM dB -> I $I LUFS, TP $TP dBTP"
  python3 -c "import sys; sys.exit(0 if abs($I+14)<=0.15 and $TP<=-1.5 else 1)" && break
  G=$(python3 -c "print(round($G+(-14-($I)),2))"); python3 -c "import sys; sys.exit(0 if $TP>-1.5 else 1)" && LIM=$(python3 -c "print(round($LIM-($TP+1.5)-0.1,2))") || true
done
rm -f $W/pre-$TAG.wav
ffmpeg -hide_banner -i $W/mix-full-$TAG.wav -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2
ffprobe -v error -show_entries format=duration -of csv=p=0 $W/mix-full-$TAG.wav
