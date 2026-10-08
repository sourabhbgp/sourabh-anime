#!/bin/zsh
# Part 2 S5 v3 mix (v2: mix.sh, unchanged). Same method as v2: the APPROVED voice (his whisper, then ChatGPT in his headphones, already filtered: NOT re-filtered)
# + foley + the bed S4 ends on, carried on (music.py: ducked under the whisper and the answer, lifted for the montage).
# Levels as S1: the voice is matched to S1's voice stem loudness (-27.2 LUFS gated, measured), then voice + foley get
# S1's static gain G (recovered from S1's stems, as ../mix_silent.sh), the music is added at final level, then S1's 4x
# oversampled limiter. So his thought sits at S1's speech level when the scenes join.
# Inner voice: dry and close, not phone-filtered: high-pass 80 Hz, +1.5 dB warmth shelf at 220 Hz, no reverb.
# Run from anywhere: zsh video-p2/s5/mix_v3.sh -> voice-v3.wav, foley-v3.wav, music-v3.wav (stems), mix-nomusic-v3.wav, mix-v3.wav
set -e
cd ${0:A:h}/../..          # P2 project root
W=video-p2/s5; S1=video-p2/s1; P1=../everyday-ai-mummy-birthday-hi
/Users/sourabh/Desktop/instagram-brand/.venv-parler/bin/python $W/make_art_v3.py >/dev/null; python3 $W/make_s5v3.py >/dev/null
DUR=$(python3 $W/make_s5v3.py --dur)
VOICE_AT=$(python3 $W/make_s5v3.py --lead)   # the approved mp3 from 0.00 at LEAD (its own speech onset 0.26 s)
mI() { ffmpeg -hide_banner -i "$1" -af ebur128=peak=true -f null - 2>&1 | grep -A1 "Integrated" | grep "I:" | awk '{print $2}'; }
mTP() { ffmpeg -hide_banner -i "$1" -af ebur128=peak=true -f null - 2>&1 | grep -A1 "True peak" | grep "Peak:" | awk '{print $2}'; }
/Users/sourabh/Desktop/instagram-brand/.venv-voice/bin/python $W/splice_voice_v3b.py >/dev/null
SRC=media/voice/s5/v2/approved/s5-audio-v3b.wav   # v3b: "wahi is card ki jaan hogi" removed (splice_voice_v3b.py)
if [[ $V3B == 1 && $V3 == 1 && $FILLER == 1 ]]; then /Users/sourabh/Desktop/instagram-brand/.venv-voice/bin/python $W/cut_voice_v3.py; SRC=$W/s5-audio-v3-noperfect.wav; fi   # V3: "Perfect nahi chahiye..." removed
VG=$(python3 -c "print(round(-27.2-($(mI media/voice/s5/v2/approved/s5-audio.mp3)),2))")   # gain from the full approved take: v3b keeps v3 levels
ms=$(python3 -c "print(int(round($VOICE_AT*1000)))")
ffmpeg -y -v error -i $SRC -af "aresample=48000,aformat=channel_layouts=mono,volume=${VG}dB,adelay=${ms}:all=1,apad=whole_dur=$DUR" -t $DUR -ar 48000 -ac 1 -c:a pcm_s16le $W/voice-v3.wav
echo "voice: gain $VG dB at $VOICE_AT s -> $(mI $W/voice-v3.wav) LUFS"
# foley stem (the cue parser of ../mix_silent.sh, kept in one place): build foley.wav only
python3 - "$P1" "$DUR" "$W" <<'PY'
import sys, subprocess
p1, total, w = sys.argv[1], sys.argv[2], sys.argv[3]; ins = []; fl = []; mix = []
for ln in open(f"{w}/foley-v3.txt"):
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
fl.insert(0, f"anullsrc=r=48000:cl=stereo:d={total}[z]"); mix.insert(0, "[z]")
graph = ";".join(fl) + ";" + "".join(mix) + f"amix=inputs={len(mix)}:normalize=0:duration=longest,atrim=0:{total}[o]"
subprocess.run(["ffmpeg", "-y", "-v", "error"] + ins + ["-filter_complex", graph, "-map", "[o]", "-ar", "48000", f"{w}/foley-v3.wav"], check=True)
print("foley.wav built,", len(mix) - 1, "cues")
PY
/Users/sourabh/Desktop/instagram-brand/.venv-voice/bin/python $W/music_v3.py $DUR
if [[ -f $S1/voice.wav && -f $S1/foley.wav ]]; then
  ffmpeg -y -v error -i $S1/voice.wav -i $S1/foley.wav -filter_complex "[0:a]aformat=sample_rates=48000:channel_layouts=stereo[v];[1:a]aformat=sample_rates=48000:channel_layouts=stereo[f];[v][f]amix=inputs=2:normalize=0:duration=first" -ar 48000 $W/s1pre.wav
  G=$(python3 -c "print(round(-14-($(mI $W/s1pre.wav)),2))"); rm -f $W/s1pre.wav
else G=13.2; fi
LIMF="aresample=192000,alimiter=limit=$(python3 -c "print(round(10**(-1.9/20),4))"):attack=2:release=60:level=0,aresample=48000"
VF="[0:a]aformat=sample_rates=48000:channel_layouts=stereo[v];[1:a]aformat=sample_rates=48000:channel_layouts=stereo[f];[v][f]amix=inputs=2:normalize=0:duration=first,volume=${G}dB"
ffmpeg -y -v error -i $W/voice-v3.wav -i $W/foley-v3.wav -filter_complex "$VF,$LIMF" -c:a pcm_s16le $W/mix-nomusic-v3.wav
ffmpeg -y -v error -i $W/voice-v3.wav -i $W/foley-v3.wav -i $W/music-v3.wav -filter_complex "${VF}[a];[2:a]aformat=sample_rates=48000:channel_layouts=stereo[m];[a][m]amix=inputs=2:normalize=0:duration=first,$LIMF" -c:a pcm_s16le $W/mix-v3.wav
echo "s5 mix: S1 gain $G dB -> I $(mI $W/mix-v3.wav) LUFS, TP $(mTP $W/mix-v3.wav) dBTP"
ffprobe -v error -show_entries format=duration -of csv=p=0 $W/mix-v3.wav
mkdir -p $W/render/assets/audio && cp $W/mix-v3.wav $W/render/assets/audio/mix.wav
