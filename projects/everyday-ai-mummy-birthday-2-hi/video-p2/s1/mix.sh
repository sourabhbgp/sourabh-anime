#!/bin/zsh
# Part 2 S1 mix: approved voice + the narrator, foley.txt cues, then the music bed (music.py).
# Static gain to I=-14 LUFS, then a 4x oversampled true-peak limiter (part 1 video-v8/mix/mix.sh method) so TP <= -1.5 dBTP.
# Stems kept for the reel-wide mix: voice.wav (voice + narrator), foley.wav (the cues at unity scene gain). mix.wav = scene preview.
# v12 HOOK REWORK (2026-10-07): times come from times.json (written by make_s1.py). voice.wav = TWO untouched slices of the
#   approved s1-audio.mp3, both edges inside digital zero (asserted, 50 ms each side): A = mp3 A0 to A1 at scene 0 (Neha 01,
#   Mummy 02), B = mp3 B0 to the end at scene B0 + OFF_B (Neha 04, Mummy 05). Dropped: 00-hello.wav and Mummy 03 "Subah
#   subah, sabse pehle." (the v12 block's cut list). The narrator (approved s1n narr.wav, -5 dB, about -27 LUFS) at NARR_AT.
#   No music in the hook: the bed starts after the title (music.py).
# Run from anywhere: zsh video-p2/s1/mix.sh   -> video-p2/s1/mix.wav (and render/assets/audio/mix.wav)
set -e
cd ${0:A:h}/../..          # P2 project root
W=video-p2/s1; P1=../everyday-ai-mummy-birthday-hi; NARR_DB=-5.0
DUR=$(python3 -c "import json;print(json.load(open('$W/times.json'))['DUR'])")
/Users/sourabh/Desktop/instagram-brand/.venv-voice/bin/python - $W $NARR_DB <<'PY2'
import sys, json, wave, subprocess, numpy as np
W, NDB = sys.argv[1], float(sys.argv[2]); T = json.load(open(f"{W}/times.json")); SR = 48000
def dec(f): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"], capture_output=True, check=True).stdout, "<i2").astype(np.int32)
x = dec("media/voice/s1/approved/s1-audio.mp3"); nar = dec("media/voice/s1n/approved/narr.wav")
S = lambda t: int(round(t * SR))
for e in (T["A0"], T["A1"], T["B0"]):
    assert not x[S(e) - 2400:S(e) + 2400].any(), f"slice edge {e} is not digital silence"
n = S(T["DUR"]); y = np.zeros(n + SR, np.float64)
a = x[S(T["A0"]):S(T["A1"])]; y[:len(a)] += a
b = x[S(T["B0"]):]; i0 = S(T["B0"] + T["OFF_B"]); y[i0:i0 + len(b)] += b
j0 = S(T["NARR_AT"]); y[j0:j0 + len(nar)] += nar * 10 ** (NDB / 20)
y = np.clip(np.round(y[:n]), -32768, 32767).astype("<i2")
with wave.open(f"{W}/voice.wav", "wb") as o: o.setnchannels(1); o.setsampwidth(2); o.setframerate(SR); o.writeframes(y.tobytes())
print("voice.wav: A %.2f s at 0, B %.2f s at %.2f, narrator at %.2f, %.2f s" % (len(a) / SR, len(b) / SR, i0 / SR, j0 / SR, n / SR))
PY2
python3 - "$P1" "$DUR" <<'PY'
import sys, subprocess
p1, total = sys.argv[1], sys.argv[2]; ins = []; fl = []; mix = []
for ln in open("video-p2/s1/foley.txt"):
    ln = ln.split("#")[0].split()
    if not ln: continue
    t, f, g = float(ln[0]), ln[1].replace("P1/", p1 + "/"), ln[2]; i = len(mix); ins += ["-i", f]
    chain = f"[{i}:a]aformat=sample_rates=48000:channel_layouts=stereo"
    if len(ln) >= 5:
        s, d = float(ln[3]), float(ln[4])
        chain += f",atrim={s}:{s+d},asetpts=PTS-STARTPTS,afade=t=in:d=0.004,afade=t=out:st={d-0.12:.2f}:d=0.12"
    if len(ln) >= 6:
        chain += f",lowpass=f={ln[5]}:p=2"
    ms = int(round(t * 1000))
    chain += f",volume={g},adelay={ms}|{ms}[f{i}]"; fl.append(chain); mix.append(f"[f{i}]")
fl.insert(0, f"anullsrc=r=48000:cl=stereo:d={total}[z]"); mix.insert(0, "[z]")   # anchor at 0 (ffmpeg 8 amix otherwise starts at the first cue)
graph = ";".join(fl) + ";" + "".join(mix) + f"amix=inputs={len(mix)}:normalize=0:duration=longest,apad,atrim=0:{total}[o]"
subprocess.run(["ffmpeg", "-y", "-v", "error"] + ins + ["-filter_complex", graph, "-map", "[o]", "-ar", "48000", "video-p2/s1/foley.wav"], check=True)
print("foley.wav built,", len(mix), "cues")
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
mv $W/mix.wav $W/mix-nomusic.wav   # stem: the scene without music (voice + foley, -14 LUFS)
# MUSIC (Sourabh, 2026-10-05; v12 none in the hook): music.wav at final levels (video-p2/s1/music.py), added after the voice+foley gain, then the limiter
/Users/sourabh/Desktop/instagram-brand/.venv-voice/bin/python $W/music.py $DUR
for pass in 1 2 3 4; do
  ffmpeg -y -v error -i $W/pre.wav -i $W/music.wav -filter_complex "[0:a]volume=${G}dB[a];[1:a]aformat=sample_rates=48000:channel_layouts=stereo[m];[a][m]amix=inputs=2:normalize=0:duration=first,aresample=192000,alimiter=limit=$(python3 -c "print(round(10**($LIM/20),4))"):attack=2:release=60:level=0,aresample=48000" -c:a pcm_s16le $W/mix.wav
  I=$(mI $W/mix.wav); TP=$(mTP $W/mix.wav); echo "music pass $pass: gain $G dB, limit $LIM dB -> I $I LUFS, TP $TP dBTP"
  python3 -c "import sys; sys.exit(0 if abs($I+14)<=0.15 and $TP<=-1.5 else 1)" && break
  G=$(python3 -c "print(round($G+(-14-($I)),2))"); python3 -c "import sys; sys.exit(0 if $TP>-1.5 else 1)" && LIM=$(python3 -c "print(round($LIM-($TP+1.5)-0.1,2))") || true
done
rm -f $W/pre.wav
ffprobe -v error -show_entries format=duration -of csv=p=0 $W/mix.wav
mkdir -p $W/render/assets/audio && cp $W/mix.wav $W/render/assets/audio/mix.wav
