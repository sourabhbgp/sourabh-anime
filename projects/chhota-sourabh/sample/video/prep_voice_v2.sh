#!/bin/bash
# v2 voice leveling: per-line gain (each cut sits in a silent gap), then one fixed gain to about -17 LUFS.
# Before: kid L1-2 -18.3, Mummy L3 -27.8, kid giggle -29.4, kid L4 -25.6, Mummy L5 -27.2 LUFS.
set -e
cd "$(dirname "$0")"
G="volume=6.8dB:enable='between(t,5.80,9.70)',volume=5.4dB:enable='between(t,9.70,11.38)',volume=3.8dB:enable='between(t,11.38,14.35)',volume=6.2dB:enable='between(t,14.35,17)'"
I=$(ffmpeg -hide_banner -i ../voice/take2-b.mp3 -af "$G,ebur128" -f null - 2>&1 | grep 'I:' | tail -1 | awk '{print $2}')
ADJ=$(python3 -c "print(round(-17-($I),2))")
echo "after line gains: $I LUFS, master gain $ADJ dB"
ffmpeg -y -v error -i ../voice/take2-b.mp3 -af "$G,volume=${ADJ}dB,aresample=48000,alimiter=limit=0.708:attack=3:release=60:level=disabled" -c:a pcm_s16le assets/voice.wav
for r in "0 5.8" "5.85 9.65" "9.7 11.33" "11.4 14.35" "14.4 16.96"; do
  set -- $r
  echo "$1-$2 $(ffmpeg -hide_banner -ss $1 -to $2 -i assets/voice.wav -af ebur128 -f null - 2>&1 | grep 'I:' | tail -1)"
done
ffmpeg -hide_banner -i assets/voice.wav -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2
