#!/bin/zsh
# Part 2 S1 v13 mix (draft4: no scold, no flashback). voice.wav = her new take L (beta-kya-hua.wav) at HER_AT, the narrator (approved s1n narr.wav, -5 dB as v12) at NARR_AT.
# Levels: her take -8.1 dB (-20.0 -> -28.1 LUFS = S1's dialogue, her-only.wav); the scold gets the same -8.1 dB so it keeps
# its part 1 relation to her voice (both native ElevenLabs takes there). foley.wav from foley.txt. Then the S1 method:
# static gain to I = -14 LUFS, 4x oversampled true-peak limiter (TP <= -1.5), music.wav (music.py) added after the gain.
# Times from times.json (make_s1v13.py). Stems kept: voice.wav, foley.wav, mix-nomusic.wav, music.wav, mix.wav.
#   zsh video-p2/s1v13/mix.sh      (from anywhere)
set -e
cd ${0:A:h}/../..          # P2 project root
W=video-p2/s1v13; PY=/Users/sourabh/Desktop/instagram-brand/.venv-voice/bin/python
DUR=$(python3 -c "import json;print(json.load(open('$W/times.json'))['DUR'])")
$PY - $W <<'PY'
import sys, json, wave, subprocess, numpy as np
from pathlib import Path
W = sys.argv[1]; T = json.load(open(f"{W}/times.json")); SR = 48000; n = int(round(T["DUR"] * SR))
P1, AC = "../everyday-ai-mummy-birthday-hi", "../everyday-ai-ac-16-hi"
def dec(f, ss=None, d=None, af=None):
    cmd = ["ffmpeg", "-v", "error"] + (["-ss", str(ss)] if ss is not None else []) + (["-t", str(d)] if d is not None else []) + ["-i", f]
    cmd += (["-af", af] if af else []) + ["-ac", "1", "-ar", str(SR), "-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, "<f4").astype(np.float64)
def put(y, x, t):
    i = int(round(t * SR)); x = x[:max(0, len(y) - i)]; y[i:i + len(x)] += x
def wr(f, y):
    with wave.open(f, "wb") as o: o.setnchannels(1); o.setsampwidth(2); o.setframerate(SR); o.writeframes(np.clip(np.round(y * 32767), -32768, 32767).astype("<i2").tobytes())
db = lambda g: 10 ** (g / 20)
# ---- voice
v = np.zeros(n)
her = dec("media/voice/s1x/approved/beta-kya-hua.wav") * db(-4.1); put(v, her, T["HER_AT"])
# (draft6: a gasp slot was tried and REJECTED by the creator: no gasp in the hook)
put(v, dec(T["NARR_WAV"]) * db(-7.0), T["NARR_AT"])          # draft5: the short narrator line (s1n3/narr-short.wav)
put(v, dec(T["NARR2_WAV"]) * db(-7.0), T["NARR2_AT"])        # "Ek ghanta pehle..." (s1n2 take, NARR2_TAKE in make_s1v13.py)
print("narr:", T["NARR_WAV"], "at", T["NARR_AT"], "; narr2:", T["NARR2_WAV"], "at", T["NARR2_AT"], "(speech on", T["NARR2_ON"], ")")
wr(f"{W}/voice.wav", v)
# ---- foley
fo = np.zeros(n); real = Path("media/sfx/clang/clang-through-door.wav")
for ln in open(f"{W}/foley.txt"):
    ln = ln.split("#")[0].split()
    if not ln: continue
    t, src, g = (T["SIT"] - 0.12 if ln[0] == "RISE_RUSTLE" else float(ln[0])), ln[1], float(ln[2])   # the rise rustle lands on the cut to sitting
    if src == "CLANG":
        cf = str(real) if real.exists() else f"{W}/sfx/clang-placeholder.wav"
        x = dec(cf)
        on = int(np.argmax(np.abs(x) > db(-30) * np.abs(x).max())); x = x[on:]
        print("clang:", cf, f"(onset {on / SR:.3f} s in the file, {len(x) / SR:.2f} s used)")
        put(fo, x * g, t); continue
    src = src.replace("P1/", P1 + "/").replace("AC/", AC + "/")
    ss, d = (float(ln[3]), float(ln[4])) if len(ln) >= 5 else (None, None)
    af = f"lowpass=f={ln[5]}:p=2" if len(ln) >= 6 else None
    x = dec(src, ss, d, af)
    fi, fq = int(0.004 * SR), min(int(0.12 * SR), len(x) // 2)
    x[:fi] *= np.linspace(0, 1, fi); x[-fq:] *= np.linspace(1, 0, fq)
    put(fo, x * g, t)
wr(f"{W}/foley.wav", fo)
print("voice.wav + foley.wav built, %.2f s" % (n / SR))
PY
ffmpeg -y -v error -i $W/voice.wav -i $W/foley.wav -filter_complex \
 "[0:a]aformat=sample_rates=48000:channel_layouts=stereo[v];[1:a]aformat=sample_rates=48000:channel_layouts=stereo[f];[v][f]amix=inputs=2:normalize=0:duration=first,atrim=0:$DUR" -ar 48000 $W/pre.wav
mI() { ffmpeg -hide_banner -i "$1" -af ebur128=peak=true -f null - 2>&1 | grep -A1 "Integrated" | grep "I:" | awk '{print $2}'; }
mTP() { ffmpeg -hide_banner -i "$1" -af ebur128=peak=true -f null - 2>&1 | grep -A1 "True peak" | grep "Peak:" | awk '{print $2}'; }
G=$(python3 -c "print(round(-14-($(mI $W/pre.wav)),2))"); LIM=${LIM:--1.9}
for pass in 1 2 3 4; do
  ffmpeg -y -v error -i $W/pre.wav -af "volume=${G}dB,aresample=192000,alimiter=limit=$(python3 -c "print(round(10**($LIM/20),4))"):attack=2:release=60:level=0,aresample=48000" -c:a pcm_s16le $W/mix.wav
  I=$(mI $W/mix.wav); TP=$(mTP $W/mix.wav); echo "pass $pass: gain $G dB, limit $LIM dB -> I $I LUFS, TP $TP dBTP"
  python3 -c "import sys; sys.exit(0 if abs($I+14)<=0.15 and $TP<=-1.5 else 1)" && break
  G=$(python3 -c "print(round($G+(-14-($I)),2))"); python3 -c "import sys; sys.exit(0 if $TP>-1.5 else 1)" && LIM=$(python3 -c "print(round($LIM-($TP+1.5)-0.1,2))") || true
done
mv $W/mix.wav $W/mix-nomusic.wav
$PY $W/music.py
for pass in 1 2 3 4; do
  ffmpeg -y -v error -i $W/pre.wav -i $W/music.wav -filter_complex "[0:a]volume=${G}dB[a];[1:a]aformat=sample_rates=48000:channel_layouts=stereo[m];[a][m]amix=inputs=2:normalize=0:duration=first,aresample=192000,alimiter=limit=$(python3 -c "print(round(10**($LIM/20),4))"):attack=2:release=60:level=0,aresample=48000" -c:a pcm_s16le $W/mix.wav
  I=$(mI $W/mix.wav); TP=$(mTP $W/mix.wav); echo "music pass $pass: gain $G dB, limit $LIM dB -> I $I LUFS, TP $TP dBTP"
  python3 -c "import sys; sys.exit(0 if abs($I+14)<=0.15 and $TP<=-1.5 else 1)" && break
  G=$(python3 -c "print(round($G+(-14-($I)),2))"); python3 -c "import sys; sys.exit(0 if $TP>-1.5 else 1)" && LIM=$(python3 -c "print(round($LIM-($TP+1.5)-0.1,2))") || true
done
rm -f $W/pre.wav
ffprobe -v error -show_entries format=duration -of csv=p=0 $W/mix.wav
mkdir -p $W/render/assets/audio && cp $W/mix.wav $W/render/assets/audio/mix.wav
