#!/bin/sh
# Build ../../music/music-kuchbhi.mp3: exactly T s (79.733 since the v3/v4 opening; was 71.46), one file for build_mix.py --music.
# A = "Pixel Peeker Polka - faster", B = "Easy Lemon" (Kevin MacLeod, incompetech.com, CC BY 4.0).
# Expects the two incompetech MP3s in ../../music/src/ (not kept in git; URLs in CREDITS.md).
# A from its first note (0.029 s, on the attack) for 45.10 s; B from 2.67 s (the start of its
# second phrase, so that note lands on 44.80, Mummy's "Waah") for 26.96 s; acrossfade 0.6 s
# (qsin) centred on 44.80. 45.10 + 26.96 - 0.6 = 71.46.
# Each half is matched to -16 LUFS with a static gain (measured: A -12.5, B -16.2 LUFS; no
# loudnorm, its ramp-in would put silence at the head), limiter at -1 dBFS.
# The end: a 1.5 s fade down by 6 dB, NOT to silence. build_mix.py's prepare_music cuts the head
# below -50 dB and the tail below -28 dBFS; if that shortens the file at all, the mixer loops it
# and skips from the front (every music-drop would shift). The mixer adds its own 3 s fade to
# silence at the end. The last lines check the file survives that trim at full length.
set -e
cd "$(dirname "$0")/../../music"
T=79.733
SW=53.12       # Mummy's "Waah" (beat 11-hotel start); was 44.80
A=$(python3 -c "print(round($SW+0.3,3))")
B=$(python3 -c "print(round($T-$SW-0.3+0.6,3))")
for f in Pixel_Peeker_Polka_-_faster Easy_Lemon; do
  ffmpeg -v error -y -i src/$f.mp3 -ar 48000 -ac 2 src/$f.wav
done
ffmpeg -v error -y -i src/Pixel_Peeker_Polka_-_faster.wav -i src/Easy_Lemon.wav -filter_complex \
  "[0:a]atrim=start=0.029:duration=$A,asetpts=PTS-STARTPTS,volume=-3.5dB[a];\
[1:a]atrim=start=2.67:duration=$B,asetpts=PTS-STARTPTS,volume=0.2dB[b];\
[a][b]acrossfade=d=0.6:c1=qsin:c2=qsin,volume='if(gt(t,$T-1.5),pow(10,-0.3*(t-($T-1.5))/1.5),1)':eval=frame,\
alimiter=limit=0.89:level=false:attack=1,atrim=0:$T[m]" \
  -map "[m]" -ar 48000 -ac 2 src/music.wav
ffmpeg -v error -y -i src/music.wav -c:a libmp3lame -b:a 192k -t $T music-kuchbhi.mp3
for f in src/music.wav music-kuchbhi.mp3; do ffprobe -v error -show_entries format=duration -of csv=p=0 $f; done
ffmpeg -v error -y -i music-kuchbhi.mp3 -af "silenceremove=start_periods=1:start_threshold=-50dB,areverse,silenceremove=start_periods=1:start_threshold=-28dB,areverse" -ar 48000 -ac 2 src/trimcheck.wav
echo "after build_mix's silence trim: $(ffprobe -v error -show_entries format=duration -of csv=p=0 src/trimcheck.wav) (must be $T)"
