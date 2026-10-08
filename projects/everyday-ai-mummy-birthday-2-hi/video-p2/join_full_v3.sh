#!/bin/zsh
# FULL part 2 reel, SOUND v3 (2026-10-07): the same picture as join_full_v2.sh (same renders, same video re-encode), with
# the audio rebuilt by video-p2/sound-v3/ (see sound-v3/NOTES.md). NON-DESTRUCTIVE: nothing in a scene folder is written.
# Unlike v2 it does NOT re-run the scenes' music.py in JOIN mode (that writes into the scene folders); it reads the
# music-join stems the last v2 join left there and refuses to run if their lengths no longer match the renders
# (then run join_full_v2.sh once first).
# Chain: dialogue ride + light compression + perspective + dialogue peak control (sound-v3/build.py), foley (clang
# shaping), the room-sound TRIAL (sound-v3/room.py), the v2 music chain + 3 envelope fixes; one static gain G1 on
# voice + foley + room, X to -14 LUFS, 4x oversampled limiter (1 ms attack, 150 ms release, linked), ceiling LIM;
# its 1 ms (48 sample) lookahead delay is trimmed so the audio sits sample-exact on the picture (v2 ran 2 ms late).
# Env: G1 (14.9), LIM (-2.0 dBFS), S1DIR, S1V..S9V as v2; ROOM=0 builds without the room trial (for an A/B).
# Output: out/p2-full-v3.mp4 (+ -mix.wav, -phone.wav = mono band-limited phone check copy).
set -e
cd ${0:A:h}/..             # P2 project root
V=video-p2; O=out; T=${JT:-$O/join-tmp-v3}; mkdir -p $T; OUT=${OUT:-$O/p2-full-v3}; export JT=$T OUT   # JT / OUT env (2026-10-08): build a new name without touching p2-full-v3
VPY=/Users/sourabh/Desktop/instagram-brand/.venv-voice/bin/python
pick() { for f in "$@"; do [[ -f $f ]] && { echo $f; return; }; done; echo $1; }
S1DIR=${S1DIR:-$V/s1v13}
S1V=${S1V:-$(pick $S1DIR/render/s1v13.mp4 $S1DIR/render/s1-v13.mp4 $(ls -t $S1DIR/render/*.mp4 2>/dev/null | head -1))}
S2V=${S2V:-$V/s2/render/s2-v8d.mp4};   # S2 v8d (reflection-only; dark glass, lifted reflection, no pale flash); stems voice-v8 / foley-v8 (sound-v3/build.py), music-join-v7 (same length)
S3V=${S3V:-$V/s3/render/s3-v7c.mp4}; S4V=${S4V:-$V/s4/render/s4-v5c.mp4}; S5V=${S5V:-$V/s5/render/s5-v3c.mp4}
S6V=${S6V:-$(pick $V/s6/render/s6.mp4 $(ls -t $V/s6/render/s6-*.mp4 2>/dev/null | head -1))}
S7V=${S7V:-$(pick $V/s7/render/s7-v9.mp4 $(ls -t $V/s7/render/s7-v9-*.mp4 2>/dev/null | head -1))}   # S7 v9 (FINAL card section)
S8V=${S8V:-$(pick $V/s8v2/render/s8v2.mp4 $(ls -t $V/s8v2/render/s8v2-*.mp4 2>/dev/null | head -1))}   # S8 v2
S9V=${S9V:-$(pick $V/s9/render/s9-v7.mp4 $(ls -t $V/s9/render/s9-v7-*.mp4 2>/dev/null | head -1))}   # S9 v5 (the song re-cut; foley-v5 in sound-v3/build.py)
for f in $S1V $S2V $S3V $S4V $S5V $S6V $S7V $S8V $S9V; do [[ -f $f ]] || { echo "missing render: $f"; exit 1; }; done
vd() { ffprobe -v error -select_streams v:0 -show_entries stream=nb_frames -of csv=p=0 "$1" | python3 -c "import sys; print(int(sys.stdin.read().strip()) / 30)"; }
D1=$(vd $S1V); D2=$(vd $S2V); D3=$(vd $S3V); D4=$(vd $S4V); D5=$(vd $S5V); D6=$(vd $S6V); D7=$(vd $S7V); D8=$(vd $S8V); D9=$(vd $S9V)
echo "scenes (s): S1 $D1 | S2 $D2 | S3 $D3 | S4 $D4 | S5 $D5 | S6 $D6 | S7 $D7 | S8 $D8 | S9 $D9"
# guard: the music-join stems must belong to these renders (each is D or D + 5 ms pre-roll)
python3 - $D2 $D3 $D4 $D5 $D6 $D7 $D8 $D9 <<'PY'
import sys, subprocess
st = ["video-p2/s2/music-join-v7.wav", "video-p2/s3/music-join.wav", "video-p2/s4/music-join.wav", "video-p2/s5/music-join-v3.wav",
      "video-p2/s6/music-join.wav", "video-p2/s7/music-join-v9.wav", "video-p2/s8v2/music-join.wav", "video-p2/s9/music-join-v7.wav"]
bad = []
for f, d in zip(st, sys.argv[1:]):
    l = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f], capture_output=True, text=True).stdout)
    if not (-0.02 < l - float(d) < 0.03): bad.append(f"{f}: {l:.3f} s vs render {float(d):.3f} s")
if bad: print("music-join stems do not match the renders; run join_full_v2.sh once first:\n  " + "\n  ".join(bad)); sys.exit(1)
PY
G1=${G1:-14.9}; LIM=${LIM:--2.0}; X=${XEST:-1.5}
export G1 LIM
mI() { ffmpeg -hide_banner -i "$1" -af ebur128=peak=true -f null - 2>&1 | grep -A1 "Integrated" | grep "I:" | awk '{print $2}'; }
mTP() { ffmpeg -hide_banner -i "$1" -af ebur128=peak=true -f null - 2>&1 | grep -A1 "True peak" | grep "Peak:" | awk '{print $2}'; }
for build in 1 2; do
  $VPY $V/sound-v3/build.py $S1DIR $D1 $D2 $D3 $D4 $D5 $D6 $D7 $D8 $D9 $X
  ROOMW=$([[ ${ROOM:-1} == 0 ]] && echo 0 || echo 1)
  for pass in 1 2 3 4 5 6; do
    LIMLIN=$(python3 -c "print(round(10**($LIM/20),4))")
    ffmpeg -y -v error -i $T/voice.wav -i $T/foley.wav -i $T/room.wav -i $T/music.wav -filter_complex \
      "[2:a]volume=${ROOMW}[r];[0:a][1:a][r]amix=inputs=3:normalize=0:duration=first,volume=${G1}dB[a];[a][3:a]amix=inputs=2:normalize=0:duration=first,volume=${X}dB,asplit[p][l];[p]aformat=sample_fmts=flt[pre];[l]aresample=192000,alimiter=limit=${LIMLIN}:attack=1:release=150:asc=1:level=0,aresample=48000,atrim=start_sample=48,apad=pad_len=48[out]" \
      -map "[pre]" -c:a pcm_f32le $T/prelim.wav -map "[out]" -c:a pcm_s16le $T/mix.wav
    I=$(mI $T/mix.wav); TP=$(mTP $T/mix.wav); echo "pass $pass: G1 $G1 dB, X $X dB, LIM $LIM -> I $I LUFS, TP $TP dBTP"
    python3 -c "import sys; sys.exit(0 if abs($I+14)<=0.15 and $TP<=-1.5 else 1)" && break
    X=$(python3 -c "print(round($X+(-14-($I)),2))")
  done
  python3 -c "import sys; sys.exit(0 if abs($X-${XLAST:-1.5})<=0.4 else 1)" && break   # the voice peak cap assumed X; rebuild once if it moved
  XLAST=$X; echo "X moved to $X dB: rebuilding the voice stem with that estimate"
done
printf "file '%s'\n" ${S1V:A} ${S2V:A} ${S3V:A} ${S4V:A} ${S5V:A} ${S6V:A} ${S7V:A} ${S8V:A} ${S9V:A} > $T/list.txt
ffmpeg -y -v error -f concat -safe 0 -i $T/list.txt -an -c:v libx264 -preset ${VPRESET:-medium} -crf ${VCRF:-16} -pix_fmt yuv420p -profile:v high -fps_mode passthrough -video_track_timescale 15360 $T/video.mp4   # exactly as v2 (VCRF / VPRESET env, 2026-10-08: the final HQ join uses a lower CRF)
for try in 1 2 3; do
  ffmpeg -y -v error -i $T/video.mp4 -i $T/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest $OUT.mp4
  ATP=$(mTP $OUT.mp4); AI=$(mI $OUT.mp4); echo "after AAC: I $AI LUFS, TP $ATP dBTP"
  python3 -c "import sys; sys.exit(0 if $ATP<-1.5 else 1)" && break
  LIM=$(python3 -c "print(round($LIM-0.3,2))"); X=$(python3 -c "print(round($X-0.1,2))"); echo "AAC overs: LIM -> $LIM"
  LIMLIN=$(python3 -c "print(round(10**($LIM/20),4))")
  ffmpeg -y -v error -i $T/prelim.wav -af "aresample=192000,alimiter=limit=${LIMLIN}:attack=1:release=150:asc=1:level=0,aresample=48000,atrim=start_sample=48,apad=pad_len=48" -c:a pcm_s16le $T/mix.wav
done
cp $T/mix.wav $OUT-mix.wav
ffmpeg -y -v error -i $OUT-mix.wav -af "pan=mono|c0=0.5*c0+0.5*c1,highpass=f=500:p=2,lowpass=f=8000:p=2,equalizer=f=6000:t=q:w=1.5:g=4" $OUT-phone.wav
echo "FINAL X $X LIM $LIM" > $T/final.txt
echo "OUTPUT $OUT.mp4: video $(ffprobe -v error -select_streams v:0 -show_entries stream=duration -of csv=p=0 $OUT.mp4) s, audio $(ffprobe -v error -select_streams a:0 -show_entries stream=duration -of csv=p=0 $OUT.mp4) s, v2 $(ffprobe -v error -show_entries format=duration -of csv=p=0 $O/p2-full-v2.mp4) s"
$VPY $V/sound-v3/measure.py $X $LIM
