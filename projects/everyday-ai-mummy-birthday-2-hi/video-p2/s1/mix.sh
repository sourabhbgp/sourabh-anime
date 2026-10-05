#!/bin/zsh
# Part 2 S1 mix: approved voice (padded to 30.30 s) + foley.txt cues, NO music.
# Static gain to I=-14 LUFS, then a 4x oversampled true-peak limiter (part 1 video-v8/mix/mix.sh method) so TP <= -1.5 dBTP.
# Stems kept for the reel-wide mix (Sourabh, 2026-10-05): voice.wav (approved mp3 + silence to 30.30) and foley.wav
#   (the cues below at unity scene gain, before the loudness pass). mix.wav is the scene preview only.
# MUSIC BED (laid later, reel-wide, like part 1 video-v8/mix): none under the hook (Neha's first line, 0.00 to about 4.95);
#   a soft sad bed enters around Mummy's "Haan... kiya na!" (beat 02, voice from 5.78) and runs through the recap cuts
#   (8.80 to 11.95) and on under the tail (24.45 to 30.30); track and exact entry chosen later by ear. The tail holds are
#   built to work with a quiet bed under them (the clock stays audible above it).
# Run from anywhere: zsh video-p2/s1/mix.sh   -> video-p2/s1/mix.wav (and render/assets/audio/mix.wav)
set -e
cd ${0:A:h}/../..          # P2 project root
W=video-p2/s1; P1=../everyday-ai-mummy-birthday-hi; DUR=49.20; LEAD_MS=15900; HELLO_MS=12200   # v7: the voice starts 15.90 s in; the hello line (approved 00-hello.wav) at 12.20
# voice.wav = approved mp3 untouched + silence to 30.30, except the baked part 1 shout (9.98 to 10.75, nobody else speaks
#   9.90 to 10.85) raised +7 dB with 0.05 s sine ramps (review 2: it sat about -37 dB mean, too quiet to land).
ffmpeg -y -v error -i media/voice/s1/approved/s1-audio.mp3 -i media/voice/s1/approved/00-hello.wav -filter_complex "[0:a]aresample=48000,aformat=channel_layouts=mono,adelay=${LEAD_MS}:all=1[v];[1:a]aresample=48000,aformat=channel_layouts=mono,adelay=${HELLO_MS}:all=1[h];[v][h]amix=inputs=2:normalize=0:duration=longest,apad=whole_dur=$DUR" -t $DUR -ar 48000 -ac 1 -c:a pcm_s16le $W/voice-raw.wav   # v6: + "Hello... haan beti, bolo." (approved/00-hello.wav, take 1)
/Users/sourabh/Desktop/instagram-brand/.venv-voice/bin/python - $W <<'PY'
import sys, wave, numpy as np
W = sys.argv[1]
with wave.open(f"{W}/voice-raw.wav") as r: n = r.getnframes(); sr = r.getframerate(); ch = r.getnchannels(); x = np.frombuffer(r.readframes(n), "<i2").astype(float)
t = np.arange(len(x) // ch).repeat(ch) / sr
a, b, ramp, gdb = 9.90 + 15.90, 10.85 + 15.90, 0.05, 7.0   # shifted by the opening LEAD
up = np.clip((t - a) / ramp, 0, 1); dn = np.clip((b - t) / ramp, 0, 1)
w = np.sin(np.minimum(up, dn) * np.pi / 2) ** 2
y = x * 10 ** (gdb * w / 20)
print("shout window peak after boost: %.1f dBFS" % (20 * np.log10(np.abs(y[(t > a) & (t < b)]).max() / 32768)))
assert np.abs(y).max() < 32767
with wave.open(f"{W}/voice.wav", "wb") as o: o.setnchannels(ch); o.setsampwidth(2); o.setframerate(sr); o.writeframes(y.astype("<i2").tobytes())
PY
rm -f $W/voice-raw.wav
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
# MUSIC (Sourabh, 2026-10-05): music.wav at final levels (video-p2/s1/music.py), added after the voice+foley gain, then the limiter
/Users/sourabh/Desktop/instagram-brand/.venv-voice/bin/python $W/music.py $DUR 15.90
for pass in 1 2 3 4; do
  ffmpeg -y -v error -i $W/pre.wav -i $W/music.wav -filter_complex "[0:a]volume=${G}dB[a];[1:a]aformat=sample_rates=48000:channel_layouts=stereo[m];[a][m]amix=inputs=2:normalize=0:duration=first,aresample=192000,alimiter=limit=$(python3 -c "print(round(10**($LIM/20),4))"):attack=2:release=60:level=0,aresample=48000" -c:a pcm_s16le $W/mix.wav
  I=$(mI $W/mix.wav); TP=$(mTP $W/mix.wav); echo "music pass $pass: gain $G dB, limit $LIM dB -> I $I LUFS, TP $TP dBTP"
  python3 -c "import sys; sys.exit(0 if abs($I+14)<=0.15 and $TP<=-1.5 else 1)" && break
  G=$(python3 -c "print(round($G+(-14-($I)),2))"); python3 -c "import sys; sys.exit(0 if $TP>-1.5 else 1)" && LIM=$(python3 -c "print(round($LIM-($TP+1.5)-0.1,2))") || true
done
rm -f $W/pre.wav
ffprobe -v error -show_entries format=duration -of csv=p=0 $W/mix.wav
mkdir -p $W/render/assets/audio && cp $W/mix.wav $W/render/assets/audio/mix.wav
