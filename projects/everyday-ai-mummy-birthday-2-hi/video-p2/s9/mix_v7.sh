#!/bin/zsh
# S9 v7 mix (FINAL card plan; + her "Khaana kha lo, beta." at 4.80, unity gain; LEAD 14.00; voice-v7 / foley-v7 / music-v7, mix-v7, render-v7). Was: S9 v6 mix (card section; LEAD 5.80, NARR 22.45; voice-v6 / foley-v7 / music-v6, mix-v6, render-v7). Was: S9 v5 mix (the song re-cut, make_s9v7.py): v3's voice (rebuilt, identical), foley-v5 (the knee on the new cut), music_v4.py
# (the audio timing is unchanged); mix-v5.wav, render-v5 host. v4's files untouched.
# Part 2 S9 mix (v3: the fast march take, 17.01 s; NARR_AT 19.55): the APPROVED song (s9-audio.mp3, "Short 1", laid at LEAD 2.90, never re-cut, NO gain change inside it)
# + the APPROVED S11 narrator close (s11-audio.mp3 to 9.43 s as approved, laid at NARR_AT over the ear pull) + foley +
# music (music.py: S7's bed out by 2.20, the bright cue from her laugh). Each voice file gets ONE static gain matching it
# to S1's voice stem loudness (-27.2 LUFS gated), as S7 did with its approved mp3; then voice + foley get S1's static
# gain G (recovered from S1's stems), the music is added at final level, then S1's 4x oversampled limiter.
# Run from anywhere: zsh video-p2/s9/mix.sh -> voice.wav, foley.wav, music.wav (stems), mix-nomusic.wav, mix.wav
set -e
cd ${0:A:h}/../..          # P2 project root
W=video-p2/s9; S1=video-p2/s1; P1=../everyday-ai-mummy-birthday-hi; PY=/Users/sourabh/Desktop/instagram-brand/.venv-voice/bin/python
[[ -n $SKIP_ART ]] || S9_MAKE=make_s9v7.py /Users/sourabh/Desktop/instagram-brand/.venv-parler/bin/python $W/make_art.py >/dev/null; $PY $W/sfx/make_sfx.py >/dev/null; $PY $W/flap_states.py >/dev/null; python3 $W/make_s9v7.py >/dev/null
DUR=$(python3 $W/make_s9v7.py --dur); VOICE_AT=$(python3 $W/make_s9v7.py --lead); NARR_AT=$(python3 $W/make_s9v7.py --narr)
mI() { ffmpeg -hide_banner -i "$1" -af ebur128=peak=true -f null - 2>&1 | grep -A1 "Integrated" | grep "I:" | awk '{print $2}'; }
mTP() { ffmpeg -hide_banner -i "$1" -af ebur128=peak=true -f null - 2>&1 | grep -A1 "True peak" | grep "Peak:" | awk '{print $2}'; }
SRC=media/voice/s9/approved/s9-audio.mp3; NAR=media/voice/s11/approved/s11-audio.mp3; NUSE=9.43
ffmpeg -y -v error -i $NAR -t $NUSE -ar 48000 -ac 1 -c:a pcm_s16le $W/_nar.wav
VG=$(python3 -c "print(round(-27.2-($(mI $SRC)),2))"); NG=$(python3 -c "print(round(-27.2-($(mI $W/_nar.wav)),2))")
ms=$(python3 -c "print(int(round($VOICE_AT*1000)))"); mn=$(python3 -c "print(int(round($NARR_AT*1000)))")
mk=$(python3 -c "print(max(0, int(round($(python3 $W/make_s9v7.py --khaana)*1000))))")   # v7: her approved line, unity gain (-27.5 LUFS, the target is -27.2)
TH=$(python3 $W/make_s9v7.py --thought)
if [[ $TH != "-1" ]]; then   # V3 (2026-10-08): his inner voice instead of her line; S2/S4 thought treatment (dry, HP 80 Hz, +1.5 dB at 220 Hz), matched to S1's voice level (-27.2 LUFS) as S4
  TSRC=media/voice/s9i/approved/thought.wav; TG=$(python3 -c "print(round(-27.2-($(mI $TSRC)),2))"); mt=$(python3 -c "print(int(round($TH*1000)))")
  K_IN=$TSRC; K_CH="[2:a]aresample=48000,aformat=channel_layouts=mono,highpass=f=80,bass=g=1.5:f=220:t=s:w=0.8,volume=${TG}dB,adelay=${mt}:all=1[k];"; echo "thought: gain $TG dB at $TH s"
else K_IN=media/voice/s8k/approved/khaana-kha-lo.wav; K_CH="[2:a]aresample=48000,aformat=channel_layouts=mono,adelay=${mk}:all=1[k];"; fi
ffmpeg -y -v error -i $SRC -i $W/_nar.wav -i $K_IN -filter_complex "${K_CH}[0:a]aresample=48000,aformat=channel_layouts=mono,volume=${VG}dB,adelay=${ms}:all=1[s];[1:a]aresample=48000,aformat=channel_layouts=mono,afade=t=out:st=$(python3 -c "print($NUSE-0.05)"):d=0.05,volume=${NG}dB,adelay=${mn}:all=1[n];[s][n][k]amix=inputs=3:normalize=0:duration=longest,apad=whole_dur=$DUR" -t $DUR -ar 48000 -ac 1 -c:a pcm_s16le $W/voice-v7.wav
rm -f $W/_nar.wav
echo "voice: song gain $VG dB at $VOICE_AT s, narrator gain $NG dB at $NARR_AT s -> $(mI $W/voice-v7.wav) LUFS"
python3 - "$P1" "$DUR" "$W" <<'PY'
import sys, subprocess
p1, total, w = sys.argv[1], sys.argv[2], sys.argv[3]; ins = []; fl = []; mix = []
for ln in open(f"{w}/foley-v7.txt"):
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
subprocess.run(["ffmpeg", "-y", "-v", "error"] + ins + ["-filter_complex", graph, "-map", "[o]", "-ar", "48000", f"{w}/foley-v7.wav"], check=True)
print("foley.wav built,", len(mix) - 1, "cues")
PY
$PY $W/music_v7.py $DUR
if [[ -f $S1/voice.wav && -f $S1/foley.wav ]]; then
  ffmpeg -y -v error -i $S1/voice.wav -i $S1/foley.wav -filter_complex "[0:a]aformat=sample_rates=48000:channel_layouts=stereo[v];[1:a]aformat=sample_rates=48000:channel_layouts=stereo[f];[v][f]amix=inputs=2:normalize=0:duration=first" -ar 48000 $W/s1pre.wav
  G=$(python3 -c "print(round(-14-($(mI $W/s1pre.wav)),2))"); rm -f $W/s1pre.wav
else G=13.2; fi
LIMF="aresample=192000,alimiter=limit=$(python3 -c "print(round(10**(-1.9/20),4))"):attack=2:release=60:level=0,aresample=48000"
VF="[0:a]aformat=sample_rates=48000:channel_layouts=stereo[v];[1:a]aformat=sample_rates=48000:channel_layouts=stereo[f];[v][f]amix=inputs=2:normalize=0:duration=first,volume=${G}dB"
ffmpeg -y -v error -i $W/voice-v7.wav -i $W/foley-v7.wav -filter_complex "$VF,$LIMF" -c:a pcm_s16le $W/mix-nomusic-v7.wav
ffmpeg -y -v error -i $W/voice-v7.wav -i $W/foley-v7.wav -i $W/music-v7.wav -filter_complex "${VF}[a];[2:a]aformat=sample_rates=48000:channel_layouts=stereo[m];[a][m]amix=inputs=2:normalize=0:duration=first,$LIMF" -c:a pcm_s16le $W/mix-v7.wav
echo "s9 mix: S1 gain $G dB -> I $(mI $W/mix-v7.wav) LUFS, TP $(mTP $W/mix-v7.wav) dBTP"
ffprobe -v error -show_entries format=duration -of csv=p=0 $W/mix-v7.wav
mkdir -p $W/render-v7/assets/audio && cp $W/mix-v7.wav $W/render-v7/assets/audio/mix.wav
