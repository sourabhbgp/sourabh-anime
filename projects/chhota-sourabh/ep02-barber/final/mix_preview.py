"""Ep 02: PRIVATE listening preview with "Sar Jo Tera Chakraye" (Pyaasa, 1957). Never posted (licensed song).

Preview v2 (AUDIO-PREVIEW-FIX.md): ONE contiguous stretch of the song, no internal edit. It is the second mukhda
("Sar jo tera chakraaye ... aaja pyaare paas hamaare, kaahe ghabraaye, kaahe ghabraaye"), entered on the bar line before
it (fill bar) and ended on the held last "ghabraaye", faded so it is gone just before the next bar line, which falls
exactly on the loop frame. Bars from the beat analysis in MUSIC-PREVIEW.md (91 BPM, 4/4, bar 2.64 s).
Smooth rides (120 ms ramps) under the snips, the strokes and the set-down knock; no per-hit pumping.
Two-pass loudnorm to -15 LUFS.

Run: .venv-voice/bin/python projects/chhota-sourabh/ep02-barber/final/mix_preview.py <in-version> <out-name> [gain dB]
     e.g. v3 v3b   |   v4 v4
"""
import json, subprocess, sys
from pathlib import Path

D = Path(__file__).resolve().parent
V = sys.argv[1] if len(sys.argv) > 1 else "v3"
NAME = sys.argv[2] if len(sys.argv) > 2 else V
GAIN = float(sys.argv[3]) if len(sys.argv) > 3 else -1.0
NOMUSIC = D / f"out/final-{V}-nomusic.mp4"
TIMING = D / (f"timing-{V}.json" if (D / f"timing-{V}.json").exists() else "timing.json")
SONG = D / "music/preview/sarjo.wav"
OUT = D / f"out/preview-sarjo-{NAME}.mp4"
TMP = D / f"music/preview/mix-{NAME}.wav"

# Song bar lines (source seconds, this upload): bar 1 of mukhda 2 ("Sar") = 59.26
BAR_IN = 56.63          # fill bar before mukhda 2: the entry
BAR_NEXT = 75.05        # downbeat after the held "ghabraaye" (interlude starts): never heard, lands on the loop frame
FADE_IN = 0.5
FADE_OUT = 1.4          # on the held "ghabraaye"
TARGET, TP = -15.0, -2.0


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True, check=True)


t = json.loads(TIMING.read_text())
T = float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(NOMUSIC)]).stdout)
S = BAR_NEXT - T                     # source time at reel 0
r_in = BAR_IN - S                    # reel time of the entry bar
if r_in < 0:                         # a shorter cut: enter on the earliest bar line still inside the reel
    BAR_IN = next(b for b in (56.63, 59.26, 61.89) if b - S >= 0)
    r_in = BAR_IN - S
src_end = BAR_NEXT - 0.05
dur = src_end - BAR_IN
print(f"{V}->{NAME}: reel {T:.3f} s, timing {TIMING.name} | song src {BAR_IN:.2f}-{src_end:.2f} at reel {r_in:.2f}-{T - 0.05:.2f}"
      f" | Sar {59.26 - S:.2f}, aaja ~{64.9 - S:.2f}, kaahe {68.40 - S:.2f} / {70.82 - S:.2f}")

# rides: (start, end, dB) windows, merged so close hits share one dip; 120 ms linear ramps in and out
sfx = {s["sound"]: [] for s in t["sfx"]}
for s in t["sfx"]:
    sfx[s["sound"]].append(s["t"])
win = [(0.0, max(sfx.get("snip", [3.3])) + 0.25, -3.0)]                       # itch snips
if sfx.get("snip_soft"):
    early = [x for x in sfx["snip_soft"] if x < 10]
    if early:
        win.append((min(early) - 0.1, max(early) + 0.25, -2.0))
if sfx.get("stroke"):
    win.append((min(sfx["stroke"]) - 0.1, max(sfx["stroke"]) + 0.3, -3.0))
for k in ("setdown",):
    for x in sfx.get(k, []):
        win.append((x - 0.1, x + 0.3, -3.0))
R = 0.12
fac = []
for a, b, db in win:
    g = 10 ** (db / 20)
    env = f"clip(min((t-{a - R:.3f})/{R},({b + R:.3f}-t)/{R}),0,1)"
    fac.append(f"(1-{1 - g:.4f}*{env})")
vol = "*".join(fac)

song = (f"[1:a]atrim=start={BAR_IN:.3f}:end={src_end:.3f},asetpts=PTS-STARTPTS,aresample=48000,"
        f"aformat=channel_layouts=stereo,afade=t=in:d={FADE_IN}:curve=qsin,"
        f"afade=t=out:st={dur - FADE_OUT:.3f}:d={FADE_OUT}:curve=qsin,volume={GAIN}dB,"
        f"adelay={int(round(r_in * 1000))}:all=1,apad=whole_dur={T},volume='{vol}':eval=frame[s]")
bed = "[0:a]aresample=48000,aformat=channel_layouts=stereo[b]"
run(["ffmpeg", "-v", "error", "-y", "-i", str(NOMUSIC), "-i", str(SONG), "-filter_complex",
     f"{song};{bed};[b][s]amix=inputs=2:normalize=0:duration=first[pre]",
     "-map", "[pre]", "-t", str(T), "-c:a", "pcm_s24le", str(TMP) + ".pre.wav"])

m = run(["ffmpeg", "-hide_banner", "-i", str(TMP) + ".pre.wav", "-af",
         f"loudnorm=I={TARGET}:TP={TP}:LRA=11:print_format=json", "-f", "null", "-"]).stderr
j = json.loads(m[m.rindex("{"):m.rindex("}") + 1])
ln = (f"loudnorm=I={TARGET}:TP={TP}:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:"
      f"measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true")
run(["ffmpeg", "-v", "error", "-y", "-i", str(TMP) + ".pre.wav", "-af",
     ln + ",aresample=192000,alimiter=limit=0.708:attack=1:release=150:level=false,aresample=48000",
     "-c:a", "pcm_s24le", str(TMP)])
Path(str(TMP) + ".pre.wav").unlink()
run(["ffmpeg", "-v", "error", "-y", "-i", str(NOMUSIC), "-i", str(TMP), "-map", "0:v", "-map", "1:a",
     "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-shortest", str(OUT)])
print("out", OUT)
