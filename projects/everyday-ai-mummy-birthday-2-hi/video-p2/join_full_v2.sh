#!/bin/zsh
# FULL part 2 reel, STORY v7 order (2026-10-07): S1 v13 (the hook), S2 v8 (the reflection through the whole thought, 8 face expressions, door shot removed; v7c audio; 7.47 s), S3 v7 (room search + hall; v6 = s3-v6.mp4), S4 v5c (thought levelled), S5 v3b (DOCTOR rebuild, "wahi is card ki jaan" removed, 21.10 s; music PINNED, video-p2/bedpos.py), S6, S7 v7, S8, S9 v4 (v4 = v3 picture with the ear pull held + the S8->S9 bed carried longer).
# Same method as join_full.sh: video stream-copied frame-exact (each scene's render); audio rebuilt from the stems so the
# music is ONE continuous piece:
#   - S1 v13: its own stems (the hook's Sad Trio stops dead on the clang; the title and narrator are dry).
#   - S2 v7 .. S5: the S1..S5 bed chain as before (S2 v7 fades it in from S1 v13's silence and ends where S3 continues).
#   - S6 continues S5 and stops dead on its clang (5.50); S7 v7 brings it back at 2.90; S8 holds S7's end level; S9 v4
#     carries it to 2.50 (0.40 s silence before the throat clear). Positions: video-p2/s6s8/bed.py. 5 ms equal-power crossfades into each pre-roll at S5/S6, S6/S7,
#     S7/S8, S8/S9 (length unchanged).
# One static gain G1 on voice + foley (S1's approved 14.9 dB), X moves the whole clip to -14 LUFS, 4x oversampled limiter.
# Variables (env): S1DIR (S1 v13 builder's folder, stems voice.wav foley.wav music-join.wav|music.wav), S1V (its render),
#   S6V, S7V, S8V (renders; default: the final name if it exists, else the latest draft). If S1V does not exist yet a
#   black placeholder of S1_PLAN s (the S1 v13 storyboard's 23.00) with silent stems stands in, and the output is named -noS1.
# Output: out/p2-full-v2.mp4 (+ -mix.wav). Prints the total and, if over 3:00, the TRIM-PLAN items that would fix it.
set -e
cd ${0:A:h}/..             # P2 project root
V=video-p2; O=out; T=$O/join-tmp-v2; mkdir -p $T; OUT=$O/p2-full-v2
VPY=/Users/sourabh/Desktop/instagram-brand/.venv-voice/bin/python
pick() { for f in "$@"; do [[ -f $f ]] && { echo $f; return; }; done; echo $1; }
S1DIR=${S1DIR:-$V/s1v13}
S1V=${S1V:-$(pick $S1DIR/render/s1v13.mp4 $S1DIR/render/s1-v13.mp4 $(ls -t $S1DIR/render/*.mp4 2>/dev/null | head -1))}
S2V=$V/s2/render/s2-v8.mp4; S3V=$V/s3/render/s3-v7c.mp4; S4V=$V/s4/render/s4-v5c.mp4; S5V=$V/s5/render/s5-v3b.mp4
S6V=${S6V:-$(pick $V/s6/render/s6.mp4 $(ls -t $V/s6/render/s6-*.mp4 2>/dev/null | head -1))}
S7V=${S7V:-$(pick $V/s7/render/s7-v7.mp4 $(ls -t $V/s7/render/s7-v7-*.mp4 2>/dev/null | head -1))}
S8V=${S8V:-$(pick $V/s8/render/s8.mp4 $(ls -t $V/s8/render/s8-*.mp4 2>/dev/null | head -1))}
S9V=${S9V:-$(pick $V/s9/render/s9-v4.mp4 $(ls -t $V/s9/render/s9-v4-*.mp4 2>/dev/null | head -1))}
S1_PLAN=${S1_PLAN:-23.00}
if [[ ! -f $S1V ]]; then
  echo "WARNING: no S1 v13 render ($S1V): a black ${S1_PLAN} s placeholder stands in"; OUT=$O/p2-full-v2-noS1
  S1V=$T/s1-placeholder.mp4
  ffmpeg -y -v error -f lavfi -i color=c=black:s=1080x1920:r=30:d=$S1_PLAN -c:v libx264 -pix_fmt yuv420p -profile:v high $S1V
fi
for f in $S2V $S3V $S4V $S5V $S6V $S7V $S8V $S9V; do [[ -f $f ]] || { echo "missing render: $f"; exit 1; }; done
vd() { ffprobe -v error -select_streams v:0 -show_entries stream=nb_frames -of csv=p=0 "$1" | python3 -c "import sys; print(int(sys.stdin.read().strip()) / 30)"; }
D1=$(vd $S1V); D2=$(vd $S2V); D3=$(vd $S3V); D4=$(vd $S4V); D5=$(vd $S5V); D6=$(vd $S6V); D7=$(vd $S7V); D8=$(vd $S8V); D9=$(vd $S9V)
echo "scenes (s): S1 $D1 | S2 $D2 | S3 $D3 | S4 $D4 | S5 $D5 | S6 $D6 | S7 $D7 | S8 $D8 | S9 $D9"
# ---- music stems in join mode (each continues the previous scene's file positions)
JOIN=1 $VPY $V/s2/music_v7.py $D2 > /dev/null
JOIN=1 $VPY $V/s3/music.py $D3 > /dev/null
JOIN=1 $VPY $V/s4/music.py $D4 > /dev/null
JOIN=1 $VPY $V/s5/music_v3.py $D5 > /dev/null   # v3 (writes s5-end-v3.json, which s6/music.py reads: keep this order)
JOIN=1 $VPY $V/s6/music.py $D6 > /dev/null
JOIN=1 $VPY $V/s7/music_v7.py $D7 > /dev/null
JOIN=1 $VPY $V/s8/music.py $D8 > /dev/null
JOIN=1 $VPY $V/s9/music_v4.py $D9 > /dev/null
$VPY - $S1DIR $D1 $D2 $D3 $D4 $D5 $D6 $D7 $D8 $D9 <<'PY'
import subprocess, sys, os, wave, numpy as np
SR = 48000; V = "video-p2"; s1 = sys.argv[1]; D = [float(x) for x in sys.argv[2:]]; L = [int(round(d * SR)) for d in D]
def rd(f, n):
    y = np.zeros((n, 2))
    if not f or not os.path.exists(f): return y
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, "<f4").reshape(-1, 2).astype(np.float64)
    y[:min(n, len(x))] = x[:n]; return y
def wr(f, x):
    with wave.open(f, "wb") as o: o.setnchannels(2); o.setsampwidth(4); o.setframerate(SR); o.writeframes((np.clip(x, -1, 1) * 2147483647).astype("<i4").tobytes())
s1m = f"{s1}/music-join.wav" if os.path.exists(f"{s1}/music-join.wav") else f"{s1}/music.wav"
if not os.path.exists(f"{s1}/voice.wav"): print("S1 v13 stems not found in", s1, ": silent S1 audio")
pre = [rd(f"{s1}/voice.wav", L[0]) + rd(f"{s1}/foley.wav", L[0]),
       rd(f"{V}/s2/voice-v8.wav", L[1]) + rd(f"{V}/s2/foley-v8.wav", L[1]),
       rd(f"{V}/s3/foley.wav", L[2]),
       rd(f"{V}/s4/voice.wav", L[3]) + rd(f"{V}/s4/foley.wav", L[3]),
       rd(f"{V}/s5/voice-v3.wav", L[4]) + rd(f"{V}/s5/foley-v3.wav", L[4]),
       rd(f"{V}/s6/voice.wav", L[5]) + rd(f"{V}/s6/foley.wav", L[5]),
       rd(f"{V}/s7/voice-v7.wav", L[6]) + rd(f"{V}/s7/foley-v7.wav", L[6]),
       rd(f"{V}/s8/foley.wav", L[7]),
       rd(f"{V}/s9/voice.wav", L[8]) + rd(f"{V}/s9/foley.wav", L[8])]
XF = int(0.005 * SR)
def xfade(ma, mb, name):                       # ma: scene A's bed; mb: B's bed with XF pre-roll -> (ma faded into B, mb body)
    z = 0
    while z < XF - 1 and not ma[-1 - z].any(): z += 1
    w = np.linspace(0, np.pi / 2, XF - z)[:, None]
    ma[-XF:len(ma) - z] = ma[-XF:len(ma) - z] * np.cos(w) + mb[:XF - z] * np.sin(w); ma[len(ma) - z:] = mb[XF - z:XF]
    print(name, "music crossfade: zero pad", z, "samples"); return ma, mb[XF:]
m = [rd(s1m, L[0]), rd(f"{V}/s2/music-join-v7.wav", L[1]), rd(f"{V}/s3/music-join.wav", L[2]), rd(f"{V}/s4/music-join.wav", L[3]),
     rd(f"{V}/s5/music-join-v3.wav", L[4])]
m6 = rd(f"{V}/s6/music-join.wav", L[5] + XF); m7 = rd(f"{V}/s7/music-join-v7.wav", L[6] + XF)
m8 = rd(f"{V}/s8/music-join.wav", L[7] + XF); m9 = rd(f"{V}/s9/music-join-v4.wav", L[8] + XF)
m[4], m6 = xfade(m[4], m6, "S5/S6"); m6, m7 = xfade(m6, m7, "S6/S7"); m7, m8 = xfade(m7, m8, "S7/S8"); m8, m9 = xfade(m8, m9, "S8/S9")
m += [m6, m7, m8, m9]
wr("out/join-tmp-v2/pre.wav", np.concatenate(pre)); wr("out/join-tmp-v2/music.wav", np.concatenate(m)); print("stems", sum(L) / SR, "s")
PY
mI() { ffmpeg -hide_banner -i "$1" -af ebur128=peak=true -f null - 2>&1 | grep -A1 "Integrated" | grep "I:" | awk '{print $2}'; }
mTP() { ffmpeg -hide_banner -i "$1" -af ebur128=peak=true -f null - 2>&1 | grep -A1 "True peak" | grep "Peak:" | awk '{print $2}'; }
G1=${G1:-14.9}; X=0; LIM=-2.3
for pass in 1 2 3 4 5; do
  ffmpeg -y -v error -i $T/pre.wav -i $T/music.wav -filter_complex "[0:a]volume=${G1}dB[a];[a][1:a]amix=inputs=2:normalize=0:duration=first,volume=${X}dB,aresample=192000,alimiter=limit=$(python3 -c "print(round(10**($LIM/20),4))"):attack=2:release=60:level=0,aresample=48000" -c:a pcm_s16le $T/mix.wav
  I=$(mI $T/mix.wav); TP=$(mTP $T/mix.wav); echo "pass $pass: G1 $G1 dB, X $X dB -> I $I LUFS, TP $TP dBTP"
  python3 -c "import sys; sys.exit(0 if abs($I+14)<=0.15 and $TP<=-1.5 else 1)" && break
  X=$(python3 -c "print(round($X+(-14-($I)),2))")
done
printf "file '%s'\n" ${S1V:A} ${S2V:A} ${S3V:A} ${S4V:A} ${S5V:A} ${S6V:A} ${S7V:A} ${S8V:A} ${S9V:A} > $T/list.txt
ffmpeg -y -v error -f concat -safe 0 -i $T/list.txt -an -c:v libx264 -preset medium -crf 16 -pix_fmt yuv420p -profile:v high -fps_mode passthrough -video_track_timescale 15360 $T/video.mp4   # re-encode: scenes come from draft/final renders with different h264 levels; stream copy froze QuickTime after S1
ffmpeg -y -v error -i $T/video.mp4 -i $T/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest $OUT.mp4
cp $T/mix.wav $OUT-mix.wav
TOT=$(python3 -c "print(round($D1+$D2+$D3+$D4+$D5+$D6+$D7+$D8+$D9, 3))")
echo "OUTPUT $OUT.mp4: $(ffprobe -v error -select_streams v:0 -show_entries stream=nb_frames -of csv=p=0 $OUT.mp4) frames; scene sum $TOT s ($(python3 -c "t=$TOT; print(f'{int(t//60)}:{t%60:05.2f}')"))"
python3 - $TOT <<'PY'
import sys
t = float(sys.argv[1]); over = t - 180.0
if over <= 0: print(f"under 3:00 by {-over:.2f} s"); sys.exit()
print(f"OVER 3:00 by {over:.2f} s. Trims that still apply in the v7 order (TRIM-PLAN.md numbers; NOT applied), least damaging first:")
items = [
         ("#3", "S5: last shot (two cards side by side) 2.20 to 1.40", 0.80), ("#6", "S4: shot 1 untie 1.80 to 1.40", 0.40),
         ("#9", "S4: shot 16 phone to silent 1.00 to 0.70", 0.30), ("#7", "S2: door tail after his last word 0.84 to 0.50", 0.34),
         ("#10", "S9: shot 1 (her eyes well) 1.10 to 0.80 (S9 is rendered: R now)", 0.30), ("#14", "S5: headphones-on 1.30 to 0.90", 0.40),
         ("#16", "S3: door ajar, closing, shut 2.60 to 2.00", 0.60), ("S6 trim order", "S6: insert 3 to 0.4, shot 1 to 0.7, shot 4 to 0.9", 0.90),
         ("#1", "S3: drop the gift-paper and polythene inserts", 1.20)]
run = 0
for k, what, s in items:
    run += s; print(f"  {k:<16} -{s:.2f}  {what}   (running -{run:.2f})")
    if run >= over: print(f"  -> enough: {t - run:.2f} s"); break
PY
