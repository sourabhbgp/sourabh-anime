#!/bin/zsh
# Part 2 S4 v5 mix: voice (his APPROVED inner voice + her reused soft laugh in the memory) + foley + the bed S3 ends
# on, carried on (music.py, the v5 table). S2's pattern: the voice matched to S1's voice stem loudness (-27.2 LUFS),
# voice + foley get S1's static gain G (recovered from S1's stems), the music added at final level, S1's limiter.
#  - thought: media/voice/s4i/approved/thought.wav, never cut, from LEAD (make_s4.py --lead); S2's thought EQ (dry and
#    close: high-pass 80 Hz, +1.5 dB at 220 Hz, no reverb)
#  - her laugh: media/voice/s7/approved/beats/05-peeche.wav file 1.79 to 2.50 (the soft laugh after "Achha...", both
#    edges in silence: -49 dB at 1.78, -56 dB at 2.50; the plan's 1.84 cut into its onset), at her S7 level (S7's VG,
#    measured on s7-audio.mp3) -3 dB, low-passed 4.5 kHz, a small room (12 ms pre-delay, about 0.5 s tail, about 18
#    percent wet), its first sound at scene 10.15
# Run from anywhere: zsh video-p2/s4/mix.sh -> voice.wav, foley.wav, music.wav (stems), mix-nomusic.wav, mix.wav
set -e
cd ${0:A:h}/../..          # P2 project root
W=video-p2/s4; S1=video-p2/s1; P1=../everyday-ai-mummy-birthday-hi
/Users/sourabh/Desktop/instagram-brand/.venv-parler/bin/python $W/make_art.py >/dev/null
/Users/sourabh/Desktop/instagram-brand/.venv-voice/bin/python $W/sfx/make_sfx.py >/dev/null
python3 $W/make_s4.py >/dev/null
DUR=$(python3 $W/make_s4.py --dur); LEAD=$(python3 $W/make_s4.py --lead)
mI() { ffmpeg -hide_banner -i "$1" -af ebur128=peak=true -f null - 2>&1 | grep -A1 "Integrated" | grep "I:" | awk '{print $2}'; }
mTP() { ffmpeg -hide_banner -i "$1" -af ebur128=peak=true -f null - 2>&1 | grep -A1 "True peak" | grep "Peak:" | awk '{print $2}'; }
# v5c (2026-10-07, full review v3 #9): "Mummy ne..." was 3 LU over the rest of the thought: per-phrase levelled
# (video-p2/phrase_level.py, cuts only (--maxup 0) so the [sighs] and the breaths are never lifted): -3.2 dB on "Mummy ne..."
/Users/sourabh/Desktop/instagram-brand/.venv-voice/bin/python video-p2/phrase_level.py media/voice/s4i/approved/thought.wav media/voice/s4i/approved/thought-levelled.wav --maxup 0 >/dev/null
SRC=media/voice/s4i/approved/thought-levelled.wav
VG=$(python3 -c "print(round(-27.2-($(mI $SRC)),2))")
VG7=$(python3 -c "print(round(-27.2-($(mI media/voice/s7/approved/s7-audio.mp3))-3,2))")
LA=media/voice/s7/approved/beats/05-peeche.wav; LS=1.79; LE=2.50; LAT=$(python3 $W/make_s4.py --lat)   # laugh onset is 0.01 s into the cut (v5 10.14; follows the ft shot)
ms=$(python3 -c "print(int(round($LEAD*1000)))"); lms=$(python3 -c "print(int(round($LAT*1000)))")
ffmpeg -y -v error -i $SRC -i $LA -filter_complex "\
[0:a]aresample=48000,aformat=channel_layouts=mono,highpass=f=80,bass=g=1.5:f=220:t=s:w=0.8,volume=${VG}dB,adelay=${ms}:all=1[t];\
[1:a]aresample=48000,aformat=channel_layouts=mono,atrim=$LS:$LE,asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st=$(python3 -c "print(round($LE-$LS-0.04,3))"):d=0.04,lowpass=f=4500,volume=${VG7}dB,apad=pad_dur=0.6,\
aecho=1.0:1.0:12|29|47|71|103|149|211:0.10|0.075|0.055|0.04|0.028|0.018|0.01,adelay=${lms}:all=1[l];\
[t][l]amix=inputs=2:normalize=0:duration=longest,apad=whole_dur=$DUR" -t $DUR -ar 48000 -ac 1 -c:a pcm_s16le $W/voice.wav
echo "voice: thought $VG dB at $LEAD s, laugh $VG7 dB at $LAT s -> $(mI $W/voice.wav) LUFS"
# foley stem (the cue parser of ../mix_silent.sh, kept in one place): build foley.wav only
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
/Users/sourabh/Desktop/instagram-brand/.venv-voice/bin/python $W/music.py $DUR
if [[ -f $S1/voice.wav && -f $S1/foley.wav ]]; then
  ffmpeg -y -v error -i $S1/voice.wav -i $S1/foley.wav -filter_complex "[0:a]aformat=sample_rates=48000:channel_layouts=stereo[v];[1:a]aformat=sample_rates=48000:channel_layouts=stereo[f];[v][f]amix=inputs=2:normalize=0:duration=first" -ar 48000 $W/s1pre.wav
  G=$(python3 -c "print(round(-14-($(mI $W/s1pre.wav)),2))"); rm -f $W/s1pre.wav
else G=13.2; fi
LIMF="aresample=192000,alimiter=limit=$(python3 -c "print(round(10**(-1.9/20),4))"):attack=2:release=60:level=0,aresample=48000"
VF="[0:a]aformat=sample_rates=48000:channel_layouts=stereo[v];[1:a]aformat=sample_rates=48000:channel_layouts=stereo[f];[v][f]amix=inputs=2:normalize=0:duration=first,volume=${G}dB"
ffmpeg -y -v error -i $W/voice.wav -i $W/foley.wav -filter_complex "$VF,$LIMF" -c:a pcm_s16le $W/mix-nomusic.wav
ffmpeg -y -v error -i $W/voice.wav -i $W/foley.wav -i $W/music.wav -filter_complex "${VF}[a];[2:a]aformat=sample_rates=48000:channel_layouts=stereo[m];[a][m]amix=inputs=2:normalize=0:duration=first,$LIMF" -c:a pcm_s16le $W/mix.wav
echo "s4 mix: S1 gain $G dB -> I $(mI $W/mix.wav) LUFS, TP $(mTP $W/mix.wav) dBTP"
ffprobe -v error -show_entries format=duration -of csv=p=0 $W/mix.wav
