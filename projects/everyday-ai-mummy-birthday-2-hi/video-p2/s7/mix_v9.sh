#!/bin/zsh
# Part 2 S7 v8 mix (the card section; voice inserts from make_s7v9.py --ins). Was: Part 2 S7 v7 mix (make_s7v9.py: the holds INS are inserted into the voice as silence, in voice time, after the gain
# windows; voice at LEAD 5.29). Stems voice-v7 / foley-v7 / music-v7, mix-v7.wav. Was: Part 2 S7 v6 mix (make_s7v9.py: the new opening, then v5 minus 3.50; voice at LEAD 6.09, same voice-time gain windows).
# Stems voice-v6 / foley-v6 / music-v6, mix-v6.wav; v5's files untouched. Was: Part 2 S7 v3 mix: the APPROVED voice (voice-src.wav = assemble_voice.py: s7-audio.mp3 beats 01 to 05 + 06-hb-cut.wav
# + 07-reply.wav, laid at LEAD 9.59, never re-cut) + foley + the bed S5 ends on, carried on (music.py, STORYBOARD-v3 table).
# The voice gain VG is measured on s7-audio.mp3 exactly as v2, so beats 01 to 05 sit at their approved v2 level; beat
# 06's -4 dB is baked in 06-hb-cut.wav (NOT applied again here); the reply as approved (gain only, none added).
# Levels as S1: the voice is matched to S1's voice stem loudness (-27.2 LUFS gated, measured), then voice + foley get
# S1's static gain G (recovered from S1's stems, as ../mix_silent.sh), the music is added at final level, then S1's 4x
# oversampled limiter. So the dialogue sits at S1's speech level when the scenes join.
# v2 (review 1): beats 02 and 03 (his "Abhi... nahi..." and "Mummy, woh... shaam ko... main...", file 2.288 to 9.950 s,
# both edges in silence) -3 dB, so his nervous half-whisper no longer sits over her kind lines. Gain only, no re-cut.
# v5 (STORYBOARD-v4, review-3 #5): her reply (beat 07, scene 34.61 to 37.38 = voice-src 25.02 to 27.79) -2 dB, gain only.
# The clock +3 dB 36.35 to 39.35 is in make_s7.py write_foley (CLOCK_UP).
# Run from anywhere: zsh video-p2/s7/mix.sh -> voice.wav, foley.wav, music.wav (stems), mix-nomusic.wav, mix.wav
set -e
cd ${0:A:h}/../..          # P2 project root
W=video-p2/s7; S1=video-p2/s1; P1=../everyday-ai-mummy-birthday-hi
[[ -n $SKIP_ART ]] || /Users/sourabh/Desktop/instagram-brand/.venv-parler/bin/python $W/make_art.py >/dev/null; /Users/sourabh/Desktop/instagram-brand/.venv-voice/bin/python $W/sfx/make_sfx.py >/dev/null; /Users/sourabh/Desktop/instagram-brand/.venv-voice/bin/python $W/assemble_voice.py >/dev/null; /Users/sourabh/Desktop/instagram-brand/.venv-voice/bin/python video-p2/s6/sfx/make_sfx.py >/dev/null; python3 $W/make_s7v9.py >/dev/null
DUR=$(python3 $W/make_s7v9.py --dur)
VOICE_AT=$(python3 $W/make_s7v9.py --lead)   # the approved mp3 from 0.00 at LEAD (its first sound 0.26 s in)
mI() { ffmpeg -hide_banner -i "$1" -af ebur128=peak=true -f null - 2>&1 | grep -A1 "Integrated" | grep "I:" | awk '{print $2}'; }
mTP() { ffmpeg -hide_banner -i "$1" -af ebur128=peak=true -f null - 2>&1 | grep -A1 "True peak" | grep "Peak:" | awk '{print $2}'; }
SRC=media/voice/s7/approved/s7-audio.mp3
VG=$(python3 -c "print(round(-27.2-($(mI $SRC)),2))")
ms=$(python3 -c "print(int(round($VOICE_AT*1000)))")
ffmpeg -y -v error -i $W/voice-src.wav -af "aresample=48000,aformat=channel_layouts=mono,volume=-3dB:enable='between(t,2.288,9.950)',volume=-2dB:enable='between(t,25.02,27.80)',volume=+7.4dB:enable='between(t,2.35,3.12)',volume=${VG}dB" -ar 48000 -ac 1 -c:a pcm_s16le $W/_vg.wav   # review v3 (c): his "Abhi" (voice 2.38 to 3.00) +7.4 dB to meet "nahi"
/Users/sourabh/Desktop/instagram-brand/.venv-voice/bin/python - $W/_vg.wav $W/_vi.wav "$(python3 $W/make_s7v9.py --ins)" <<'PY'
import sys, wave, numpy as np
r = wave.open(sys.argv[1]); x = np.frombuffer(r.readframes(r.getnframes()), "<i2"); sr = r.getframerate()
# review v3 (d): "Happy birthday... Mummy." (voice 22.90 to 24.15) peaks about 6 dB over the rest of the dialogue and hit
# the reel limiter by 11.7 dB: a gentle compressor on THIS LINE only (threshold -21 dBFS, 4:1, 2 ms look-ahead, attack 1 ms,
# release 60 ms) with 2.5 dB make-up; everything else untouched
xf = x.astype(float) / 32768; a0, a1 = int(22.90 * sr), int(24.15 * sr); seg = xf[a0:a1]
la = int(0.002 * sr); pk = np.maximum.accumulate if False else None
lev = np.abs(np.concatenate([seg[la:], np.zeros(la)]))
env = np.zeros_like(lev); e = 0.0; ca, cr = np.exp(-1 / (0.001 * sr)), np.exp(-1 / (0.060 * sr))
for i, v in enumerate(lev):
    e = v if v > e else cr * e + (1 - cr) * v; env[i] = e
ldb = 20 * np.log10(env + 1e-9); gr = np.maximum(0, ldb + 21.0) * 0.75
g = np.zeros_like(gr); s_ = 0.0
for i, v in enumerate(gr):
    s_ = ca * s_ + (1 - ca) * v if v > s_ else cr * s_ + (1 - cr) * v; g[i] = s_
MAKEUP = 2.5   # dB: keeps the line near her "Thank you" (-29.5 LUFS stem) after the compression
before = 20 * np.log10(np.abs(seg).max()); seg = seg * 10 ** ((MAKEUP - g) / 20); xf[a0:a1] = seg
print(f"Happy birthday line: peak {before:.1f} -> {20 * np.log10(np.abs(seg).max()):.1f} dBFS (max reduction {g.max():.1f} dB)")
x = np.clip(np.round(xf * 32768), -32768, 32767).astype("<i2")
parts, last = [], 0
for item in sys.argv[3].split():
    t, d = (float(v) for v in item.split(":")); k = int(round(t * sr))
    seg = x[last:k]; print(f"hold {d:.2f} s at voice {t:.3f}: |max| around the cut {np.abs(x[max(k-480,0):k+480]).max() / 32768:.4f}")
    if d < 0:   # V3B: a cut in true silence (the samples from t for -d s are removed; |max| printed at both edges)
        e = k + int(round(-d * sr)); print(f"   cut to {t - d:.3f}: |max| at the far edge {np.abs(x[max(e-480,0):e+480]).max() / 32768:.4f}")
        parts.append(seg); last = e; continue
    parts += [seg, np.zeros(int(round(d * sr)), "<i2")]; last = k
parts.append(x[last:]); y = np.concatenate(parts)
w = wave.open(sys.argv[2], "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(y.tobytes())
PY
ffmpeg -y -v error -i $W/_vi.wav -af "adelay=${ms}:all=1,apad=whole_dur=$DUR" -t $DUR -ar 48000 -ac 1 -c:a pcm_s16le $W/voice-v9.wav; rm -f $W/_vg.wav $W/_vi.wav
echo "voice: gain $VG dB at $VOICE_AT s -> $(mI $W/voice-v9.wav) LUFS"
# foley stem (the cue parser of ../mix_silent.sh, kept in one place): build foley.wav only
python3 - "$P1" "$DUR" "$W" <<'PY'
import sys, subprocess
p1, total, w = sys.argv[1], sys.argv[2], sys.argv[3]; ins = []; fl = []; mix = []
for ln in open(f"{w}/foley-v9.txt"):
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
subprocess.run(["ffmpeg", "-y", "-v", "error"] + ins + ["-filter_complex", graph, "-map", "[o]", "-ar", "48000", f"{w}/foley-v9.wav"], check=True)
print("foley.wav built,", len(mix) - 1, "cues")
PY
/Users/sourabh/Desktop/instagram-brand/.venv-voice/bin/python $W/music_v9.py $DUR
if [[ -f $S1/voice.wav && -f $S1/foley.wav ]]; then
  ffmpeg -y -v error -i $S1/voice.wav -i $S1/foley.wav -filter_complex "[0:a]aformat=sample_rates=48000:channel_layouts=stereo[v];[1:a]aformat=sample_rates=48000:channel_layouts=stereo[f];[v][f]amix=inputs=2:normalize=0:duration=first" -ar 48000 $W/s1pre.wav
  G=$(python3 -c "print(round(-14-($(mI $W/s1pre.wav)),2))"); rm -f $W/s1pre.wav
else G=13.2; fi
LIMF="aresample=192000,alimiter=limit=$(python3 -c "print(round(10**(-1.9/20),4))"):attack=2:release=60:level=0,aresample=48000"
VF="[0:a]aformat=sample_rates=48000:channel_layouts=stereo[v];[1:a]aformat=sample_rates=48000:channel_layouts=stereo[f];[v][f]amix=inputs=2:normalize=0:duration=first,volume=${G}dB"
ffmpeg -y -v error -i $W/voice-v9.wav -i $W/foley-v9.wav -filter_complex "$VF,$LIMF" -c:a pcm_s16le $W/mix-nomusic-v9.wav
ffmpeg -y -v error -i $W/voice-v9.wav -i $W/foley-v9.wav -i $W/music-v9.wav -filter_complex "${VF}[a];[2:a]aformat=sample_rates=48000:channel_layouts=stereo[m];[a][m]amix=inputs=2:normalize=0:duration=first,$LIMF" -c:a pcm_s16le $W/mix-v9.wav
echo "s7 mix: S1 gain $G dB -> I $(mI $W/mix-v9.wav) LUFS, TP $(mTP $W/mix-v9.wav) dBTP"
ffprobe -v error -show_entries format=duration -of csv=p=0 $W/mix-v9.wav
mkdir -p $W/render-v9/assets/audio && cp $W/mix-v9.wav $W/render-v9/assets/audio/mix.wav
