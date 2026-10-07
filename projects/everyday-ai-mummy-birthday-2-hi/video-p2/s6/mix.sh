#!/bin/zsh
# Part 2 S6 mix: her line through the door (voice.wav stem) + foley + music (S5's bed, stopped dead on the clang).
# Her line: media/voice/s1x/approved/beta-kya-hua.wav (take L, the hook's take, 1.29 s of speech) at make_s6.py --line,
# through a shut door: low-pass 1.2 kHz, high-pass 150 Hz, a short small-room echo, at S1's dialogue loudness -7 dB.
# Voice + foley get S1's static gain G (from S1's stems, as ../mix_silent.sh), music at final level, S1's limiter.
# Run from anywhere: zsh video-p2/s6/mix.sh -> voice.wav, foley.wav, music.wav (stems), mix-nomusic.wav, mix.wav
set -e
cd ${0:A:h}/../..          # P2 project root
W=video-p2/s6; S1=video-p2/s1; P1=../everyday-ai-mummy-birthday-hi; VPY=/Users/sourabh/Desktop/instagram-brand/.venv-voice/bin/python
$VPY $W/sfx/make_sfx.py >/dev/null; python3 $W/make_s6.py >/dev/null
DUR=$(python3 $W/make_s6.py --dur); AT=$(python3 $W/make_s6.py --line)
mI() { ffmpeg -hide_banner -i "$1" -af ebur128=peak=true -f null - 2>&1 | grep -A1 "Integrated" | grep "I:" | awk '{print $2}'; }
mTP() { ffmpeg -hide_banner -i "$1" -af ebur128=peak=true -f null - 2>&1 | grep -A1 "True peak" | grep "Peak:" | awk '{print $2}'; }
SRC=media/voice/s1x/approved/beta-kya-hua.wav
DOOR="aresample=48000,aformat=channel_layouts=mono,highpass=f=150,lowpass=f=1200:p=2,lowpass=f=1200:p=2,aecho=0.8:0.5:23|41:0.22|0.12"
ffmpeg -y -v error -i $SRC -af "$DOOR,apad=pad_dur=0.3" $W/line-door.wav
VG=$(python3 -c "print(round(-27.2-7-($(mI $W/line-door.wav)),2))")
ms=$(python3 -c "print(int(round($AT*1000)))")
ffmpeg -y -v error -i $W/line-door.wav -af "volume=${VG}dB,adelay=${ms}:all=1,apad=whole_dur=$DUR" -t $DUR -ar 48000 -ac 1 -c:a pcm_s16le $W/voice.wav; rm -f $W/line-door.wav
echo "her line through the door: gain $VG dB at $AT s -> $(mI $W/voice.wav) LUFS"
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
        chain += f",atrim={s}:{s+d},asetpts=PTS-STARTPTS,afade=t=in:d=0.004,afade=t=out:st={max(d-0.12, 0):.2f}:d={min(0.12, d):.2f}"
    if len(ln) >= 6:
        k = ln[5]
        chain += f",highpass=f={k[2:]}:p=2" if k.startswith("hp") else f",lowpass=f={k[2:] if k.startswith('lp') else k}:p=2"
    ms = int(round(t * 1000))
    chain += f",volume={g},adelay={ms}|{ms}[f{i}]"; fl.append(chain); mix.append(f"[f{i}]")
fl.insert(0, f"anullsrc=r=48000:cl=stereo:d={total}[z]"); mix.insert(0, "[z]")
graph = ";".join(fl) + ";" + "".join(mix) + f"amix=inputs={len(mix)}:normalize=0:duration=longest,atrim=0:{total}[o]"
subprocess.run(["ffmpeg", "-y", "-v", "error"] + ins + ["-filter_complex", graph, "-map", "[o]", "-ar", "48000", f"{w}/foley.wav"], check=True)
print("foley.wav built,", len(mix) - 1, "cues")
PY
$VPY $W/music.py $DUR
if [[ -f $S1/voice.wav && -f $S1/foley.wav ]]; then
  ffmpeg -y -v error -i $S1/voice.wav -i $S1/foley.wav -filter_complex "[0:a]aformat=sample_rates=48000:channel_layouts=stereo[v];[1:a]aformat=sample_rates=48000:channel_layouts=stereo[f];[v][f]amix=inputs=2:normalize=0:duration=first" -ar 48000 $W/s1pre.wav
  G=$(python3 -c "print(round(-14-($(mI $W/s1pre.wav)),2))"); rm -f $W/s1pre.wav
else G=13.2; fi
LIMF="aresample=192000,alimiter=limit=$(python3 -c "print(round(10**(-1.9/20),4))"):attack=2:release=60:level=0,aresample=48000"
VF="[0:a]aformat=sample_rates=48000:channel_layouts=stereo[v];[1:a]aformat=sample_rates=48000:channel_layouts=stereo[f];[v][f]amix=inputs=2:normalize=0:duration=first,volume=${G}dB"
ffmpeg -y -v error -i $W/voice.wav -i $W/foley.wav -filter_complex "$VF,$LIMF" -c:a pcm_s16le $W/mix-nomusic.wav
ffmpeg -y -v error -i $W/voice.wav -i $W/foley.wav -i $W/music.wav -filter_complex "${VF}[a];[2:a]aformat=sample_rates=48000:channel_layouts=stereo[m];[a][m]amix=inputs=2:normalize=0:duration=first,$LIMF" -c:a pcm_s16le $W/mix.wav
echo "s6 mix: S1 gain $G dB -> I $(mI $W/mix.wav) LUFS, TP $(mTP $W/mix.wav) dBTP"
ffprobe -v error -show_entries format=duration -of csv=p=0 $W/mix.wav
