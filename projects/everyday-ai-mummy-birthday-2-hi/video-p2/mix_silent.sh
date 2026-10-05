#!/bin/zsh
# Mix for a part 2 scene with NO voice (S2, S3): foley.txt cues, plus <scene>/music.wav if it exists (S2: S1's bed).
#   zsh video-p2/mix_silent.sh <scene> <duration>      e.g. zsh video-p2/mix_silent.sh s2 7.60
# Writes video-p2/<scene>/foley.wav (the stem, cues at unity scene gain, kept for the reel-wide mix) and mix.wav (the
# scene preview). NOT normalized to -14: with no dialogue that would push the foley far too loud. Instead the foley
# gets the SAME static gain S1's mix.sh gave S1's foley (G = -14 - I(S1 voice + foley), recovered from S1's stems),
# so it sits against S1's dialogue level as it will in the reel; then S1's 4x oversampled limiter as a TP guard.
set -e
cd ${0:A:h}/..             # P2 project root
S=$1; DUR=$2; W=video-p2/$S; P1=../everyday-ai-mummy-birthday-hi; S1=video-p2/s1
python3 - "$P1" "$DUR" "$W" <<'PY'
import sys, subprocess
p1, total, w = sys.argv[1], sys.argv[2], sys.argv[3]; ins = []; fl = []; mix = []
for ln in open(f"{w}/foley.txt"):
    ln = ln.split("#")[0].split()
    if not ln: continue
    t, f, g = float(ln[0]), ln[1].replace("P1/", p1 + "/"), ln[2]; i = len(ins) // 2; ins += ["-i", f]
    chain = f"[{i}:a]aformat=sample_rates=48000:channel_layouts=stereo"
    if len(ln) >= 5:
        s, d = float(ln[3]), float(ln[4])
        chain += f",atrim={s}:{s+d},asetpts=PTS-STARTPTS,afade=t=in:d=0.004,afade=t=out:st={d-0.12:.2f}:d=0.12"
    if len(ln) >= 6:
        k = ln[5]
        chain += f",highpass=f={k[2:]}:p=2" if k.startswith("hp") else f",lowpass=f={k[2:] if k.startswith('lp') else k}:p=2"
    ms = int(round(t * 1000))
    chain += f",volume={g},adelay={ms}|{ms}[f{i}]"; fl.append(chain); mix.append(f"[f{i}]")
# a full-length silent bed as the first amix input pins the timeline to 0: without it ffmpeg 8 starts the output at the
# first cue's adelay and every cue lands that much EARLY (found 2026-10-05: S2 0.95 s early)
fl.insert(0, f"anullsrc=r=48000:cl=stereo:d={total}[z]"); mix.insert(0, "[z]")
graph = ";".join(fl) + ";" + "".join(mix) + f"amix=inputs={len(mix)}:normalize=0:duration=longest,atrim=0:{total}[o]"
subprocess.run(["ffmpeg", "-y", "-v", "error"] + ins + ["-filter_complex", graph, "-map", "[o]", "-ar", "48000", f"{w}/foley.wav"], check=True)
print("foley.wav built,", len(mix) - 1, "cues")
PY
mI() { ffmpeg -hide_banner -i "$1" -af ebur128=peak=true -f null - 2>&1 | grep -A1 "Integrated" | grep "I:" | awk '{print $2}'; }
mTP() { ffmpeg -hide_banner -i "$1" -af ebur128=peak=true -f null - 2>&1 | grep -A1 "True peak" | grep "Peak:" | awk '{print $2}'; }
# S1's static gain, recovered from its stems (falls back to the value measured 2026-10-05 if they are missing)
if [[ -f $S1/voice.wav && -f $S1/foley.wav ]]; then
  ffmpeg -y -v error -i $S1/voice.wav -i $S1/foley.wav -filter_complex "[0:a]aformat=sample_rates=48000:channel_layouts=stereo[v];[1:a]aformat=sample_rates=48000:channel_layouts=stereo[f];[v][f]amix=inputs=2:normalize=0:duration=first" -ar 48000 $W/s1pre.wav
  G=$(python3 -c "print(round(-14-($(mI $W/s1pre.wav)),2))"); rm -f $W/s1pre.wav
else G=13.4; fi
LIM=-1.9
LIMF="aresample=192000,alimiter=limit=$(python3 -c "print(round(10**($LIM/20),4))"):attack=2:release=60:level=0,aresample=48000"
ffmpeg -y -v error -i $W/foley.wav -af "volume=${G}dB,$LIMF" -c:a pcm_s16le $W/mix.wav
# optional music bed ($W/music.wav, at FINAL levels as S1's music.py): added after the foley gain, before the limiter
if [[ -f $W/music.wav ]]; then
  mv $W/mix.wav $W/mix-nomusic.wav
  ffmpeg -y -v error -i $W/foley.wav -i $W/music.wav -filter_complex "[0:a]aformat=sample_rates=48000:channel_layouts=stereo,volume=${G}dB[a];[1:a]aformat=sample_rates=48000:channel_layouts=stereo[m];[a][m]amix=inputs=2:normalize=0:duration=first,$LIMF" -c:a pcm_s16le $W/mix.wav
fi
echo "$S mix: S1 foley gain $G dB -> I $(mI $W/mix.wav) LUFS, TP $(mTP $W/mix.wav) dBTP (foley stem I $(mI $W/foley.wav) LUFS)"
ffprobe -v error -show_entries format=duration -of csv=p=0 $W/mix.wav
mkdir -p $W/render/assets/audio && cp $W/mix.wav $W/render/assets/audio/mix.wav
