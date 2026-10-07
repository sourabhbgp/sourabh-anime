#!/bin/zsh
# FULL part 2 reel (v1, 2026-10-07): S1 v12 (29.70), S2 v6 (11.90), S3 v6 (11.20), S4 v5 (23.30), S5 v2 (617/30),
# S7 v5 (1544/30) and S9 v3 (895/30, 29.8333: the song, the S11 narrator close and the end card). S6, S8, S10 do not exist.
# Same method as join_s1_s7.sh, one scene longer: video stream-copied frame-exact; audio rebuilt from the stems so the
# music is ONE continuous piece (s9/music.py continues S7's bed at S1..S7's summed render lengths, then its bright cue).
# Music joins at S5/S7 and S7/S9: a 5 ms equal-power crossfade into the next scene's 5 ms pre-roll (JOIN=1), total
# length unchanged. One static gain on voice + foley (S1's approved G1), X moves the whole clip to -14 LUFS, then the
# 4x oversampled limiter. Output: out/p2-full-v1.mp4 (+ -mix.wav).
set -e
cd ${0:A:h}/..             # P2 project root
V=video-p2; O=out; T=$O/join-tmp; mkdir -p $T; OUT=$O/p2-full-v1
D2=$(python3 -c "import re;print(re.search(r'DUR = \"s2\", ([0-9.]+)', open('$V/s2/make_s2.py').read()).group(1))")
D3=$(python3 $V/s3/make_s3.py --dur)
D4=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $V/s4/render/s4-v5.mp4)   # 23.30 (699 frames)
D5V=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $V/s5/render/s5-v2.mp4)   # 20.5667 (617 frames): the stems are padded to it
D7V=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $V/s7/render/s7-v5.mp4)   # 51.4667 (1544 frames)
D9V=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $V/s9/render/s9-v3.mp4)   # 29.8333 (895 frames)
NOFADE=1 /Users/sourabh/Desktop/instagram-brand/.venv-voice/bin/python $V/s1/music.py 29.70 > /dev/null
JOIN=1 /Users/sourabh/Desktop/instagram-brand/.venv-voice/bin/python $V/s2/music.py $D2 > /dev/null   # music-join.wav: no end guard
JOIN=1 /Users/sourabh/Desktop/instagram-brand/.venv-voice/bin/python $V/s3/music.py $D3 > /dev/null
JOIN=1 /Users/sourabh/Desktop/instagram-brand/.venv-voice/bin/python $V/s4/music.py $D4 > /dev/null
JOIN=1 /Users/sourabh/Desktop/instagram-brand/.venv-voice/bin/python $V/s5/music.py $D5V > /dev/null
JOIN=1 /Users/sourabh/Desktop/instagram-brand/.venv-voice/bin/python $V/s7/music.py $D7V > /dev/null
JOIN=1 /Users/sourabh/Desktop/instagram-brand/.venv-voice/bin/python $V/s9/music.py $D9V > /dev/null
/Users/sourabh/Desktop/instagram-brand/.venv-voice/bin/python - $D2 $D3 $D4 $D5V $D7V $D9V <<'PY'
import subprocess, sys, wave, numpy as np
SR = 48000
def rd(f, n):
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, "<f4").reshape(-1, 2).astype(np.float64)
    y = np.zeros((n, 2)); y[:min(n, len(x))] = x[:n]; return y
def wr(f, x):
    with wave.open(f, "wb") as o: o.setnchannels(2); o.setsampwidth(4); o.setframerate(SR); o.writeframes((np.clip(x, -1, 1) * 2147483647).astype("<i4").tobytes())
L = [int(round(d * SR)) for d in (29.70, float(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5]), float(sys.argv[6]))]
V = "video-p2"
pre = np.concatenate([rd(f"{V}/s1/voice.wav", L[0]) + rd(f"{V}/s1/foley.wav", L[0]), rd(f"{V}/s2/voice.wav", L[1]) + rd(f"{V}/s2/foley.wav", L[1]), rd(f"{V}/s3/foley.wav", L[2]), rd(f"{V}/s4/voice.wav", L[3]) + rd(f"{V}/s4/foley.wav", L[3]), rd(f"{V}/s5/voice.wav", L[4]) + rd(f"{V}/s5/foley.wav", L[4]), rd(f"{V}/s7/voice.wav", L[5]) + rd(f"{V}/s7/foley.wav", L[5]), rd(f"{V}/s9/voice.wav", L[6]) + rd(f"{V}/s9/foley.wav", L[6])])
XF = int(0.005 * SR)                                                       # S5/S7 and S7/S9: 5 ms equal-power crossfade
def xfade(ma, mb, name):                                                   # ma: scene A's bed (its length); mb: B's bed with XF pre-roll
    z = 0                                                                  # A's zero pad at its end: the fade ends on A's last REAL
    while z < XF - 1 and not ma[-1 - z].any(): z += 1                      # sample, then B's pre-roll alone
    w = np.linspace(0, np.pi / 2, XF - z)[:, None]
    ma[-XF:len(ma) - z] = ma[-XF:len(ma) - z] * np.cos(w) + mb[:XF - z] * np.sin(w); ma[len(ma) - z:] = mb[XF - z:XF]
    print(name, "music crossfade: zero pad", z, "samples"); return ma, mb[XF:]
m5 = rd(f"{V}/s5/music-join.wav", L[4]); m7 = rd(f"{V}/s7/music-join.wav", L[5] + XF); m9 = rd(f"{V}/s9/music-join.wav", L[6] + XF)
m5, m7 = xfade(m5, m7, "S5/S7"); m7, m9 = xfade(m7, m9, "S7/S9")
mus = np.concatenate([rd(f"{V}/s1/music-join.wav", L[0]), rd(f"{V}/s2/music-join.wav", L[1]), rd(f"{V}/s3/music-join.wav", L[2]), rd(f"{V}/s4/music-join.wav", L[3]), m5, m7, m9])
wr("out/join-tmp/pre.wav", pre); wr("out/join-tmp/music.wav", mus); print("stems", len(pre) / SR, "s")
PY
mI() { ffmpeg -hide_banner -i "$1" -af ebur128=peak=true -f null - 2>&1 | grep -A1 "Integrated" | grep "I:" | awk '{print $2}'; }
mTP() { ffmpeg -hide_banner -i "$1" -af ebur128=peak=true -f null - 2>&1 | grep -A1 "True peak" | grep "Peak:" | awk '{print $2}'; }
# the voice/foley-to-music balance stays EXACTLY S1's approved one (S1 mix.sh landed on G1 = 14.9 dB); X then moves
# the whole clip (music included) to -14 LUFS, so the quiet silent scenes do not push the dialogue up against the bed
G1=${G1:-14.9}; X=0; LIM=-2.3   # -2.3 (was -1.9): AAC encoding adds about 0.5 dB of true peak (S1 to S5: -1.4 at -1.9)
for pass in 1 2 3 4 5; do
  ffmpeg -y -v error -i $T/pre.wav -i $T/music.wav -filter_complex "[0:a]volume=${G1}dB[a];[a][1:a]amix=inputs=2:normalize=0:duration=first,volume=${X}dB,aresample=192000,alimiter=limit=$(python3 -c "print(round(10**($LIM/20),4))"):attack=2:release=60:level=0,aresample=48000" -c:a pcm_s16le $T/mix.wav
  I=$(mI $T/mix.wav); TP=$(mTP $T/mix.wav); echo "pass $pass: G1 $G1 dB, X $X dB -> I $I LUFS, TP $TP dBTP"
  python3 -c "import sys; sys.exit(0 if abs($I+14)<=0.15 and $TP<=-1.5 else 1)" && break
  X=$(python3 -c "print(round($X+(-14-($I)),2))")
done
printf "file '%s'\n" ../../$V/s1/render/s1-v12.mp4 ../../$V/s2/render/s2-v6.mp4 ../../$V/s3/render/s3-v6.mp4 ../../$V/s4/render/s4-v5.mp4 ../../$V/s5/render/s5-v2.mp4 ../../$V/s7/render/s7-v5.mp4 ../../$V/s9/render/s9-v3.mp4 > $T/list.txt
ffmpeg -y -v error -f concat -safe 0 -i $T/list.txt -an -c:v copy $T/video.mp4
ffmpeg -y -v error -i $T/video.mp4 -i $T/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest $OUT.mp4
cp $T/mix.wav $OUT-mix.wav
ffprobe -v error -show_entries format=duration:stream=nb_frames -of csv=p=0 $OUT.mp4
