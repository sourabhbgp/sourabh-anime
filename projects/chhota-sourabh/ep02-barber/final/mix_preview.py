"""Ep 02: PRIVATE listening preview with "Sar Jo Tera Chakraye" (Pyaasa, 1957). Never posted (licensed song).

Preview v3 (AUDIO-PREVIEW-FIX2.md): ONE contiguous stretch of the song, no internal edit: the fill bar before the
second mukhda through its held last "ghabraaye" ("Sar jo tera chakraaye ... aaja pyaare paas hamaare, kaahe ghabraaye,
kaahe ghabraaye"). Under it only the CLEAN action sounds (out/mix-clean.wav from mix_clean.py: snips + brush, no bed).
The song is in from frame 0 (0.4 s fade-in) and the fill bar's downbeat lands ON the first snip; the held note fades
over about 2.4 s and is silent just before the interlude downbeat (never heard). Bars: MUSIC-PREVIEW.md (91 BPM, 4/4).
Smooth rides (120 ms ramps) under the snips, the strokes and the set-down knock; no per-hit pumping.
Two-pass loudnorm to -15 LUFS.

Run: .venv-voice/bin/python projects/chhota-sourabh/ep02-barber/final/mix_preview.py <in-version> <out-name> [gain dB]
     e.g. v3 v3c   |   v4 v4   |   v5 v5
v5 (V5-SOUND-BRIEF.md): under the song goes out/mix-clean-v5.wav (mix_clean.py v5, the Edits base: the opening's irritation
sounds kept), the rides read the v5 cues (v5/sound/v5cues.py), and the song dips 4.5 dB for about 0.3 s around the sniff and
the blow (merged into one dip when they sit closer than 0.3 s), plus 3 dB for about 0.15 s around each tick the song
buries (song louder there than its opening median: ticks 22 and 150 on 2026-11-28). Alignment, fades and ending as v3c. If
out/final-v5-nomusic.mp4 does not exist yet, only the wav is written (music/preview/mix-v5.wav).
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

# Song bar lines (source seconds, this upload): bar 1 of mukhda 2 ("Sar") = 59.26. Preview v3 (FIX2):
# the fill bar's downbeat 56.63 lands ON the first snip (reel FIRST_SNIP), the song is already in from frame 0
# (0.4 s fade-in over the last 0.27 s of the bar before); the held last "ghabraaye" (bar 72.38) is faded over 2.4 s
# so the song is gone just before the interlude downbeat 75.05, which is never heard.
BAR_SNIP = 56.63        # downbeat placed on the first snip
if V == "v5" and json.loads((D / "open/timing-open5.json").read_text())["frames"] == 136:
    # V5-BRIEF: the opening is 40 frames (1.333 s) shorter = two beats of the fill bar (bar 2.63 s, beat 0.6575 s). The first
    # snip now lands on BEAT 3 of the fill bar, so every sung line lands on the same picture event as in v3c/v4 (18 ms early).
    BAR_SNIP = 56.63 + 2 * (59.26 - 56.63) / 4
BAR_HELD = 72.38        # last bar of mukhda 2: the held "ghabraaye"
BAR_NEXT = 75.05        # interlude downbeat: the song must be silent by here
FADE_IN = 0.4
CLEAN = D / ("out/mix-clean-v5.wav" if V == "v5" else "out/mix-clean.wav")   # action sounds only, no bed (mix_clean.py)
TARGET, TP = -15.0, -2.0


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True, check=True)


t = json.loads(TIMING.read_text())
DIPS = []
if V == "v5":
    sys.path.insert(0, str(D / "v5/sound"))
    import v5cues
    t, sfx5, op5 = v5cues.load_cues(TIMING)
    t = dict(t, sfx=sfx5)
    song_at = v5cues.song_level(SONG, BAR_SNIP - min(c["t"] for c in sfx5 if c["sound"] == "snip"))
    DIPS = v5cues.dips(sfx5, song_at)
    print("ticks, song over median (dB):", [(c["frame"], c.get("song_over_median")) for c in sfx5 if c["sound"] == "tick"])
    print("v5 opening cues:", op5.name, "| dips", [tuple(round(x, 2) for x in d) for d in DIPS])
HAVE_VID = NOMUSIC.exists()
T = (float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(NOMUSIC)]).stdout)
     if HAVE_VID else t["total_frames"] / t["fps"])
FIRST_SNIP = min(c["t"] for c in t["sfx"] if c["sound"] == "snip")
S = BAR_SNIP - FIRST_SNIP            # source time at reel 0
BAR_IN = S
r_in = 0.0
src_end = min(BAR_NEXT - 0.07, S + T)
fo_st = BAR_HELD + 0.2 - BAR_IN      # fade starts just after the held note is sung in
FADE_OUT = src_end - BAR_HELD - 0.2
dur = src_end - BAR_IN
print(f"{V}->{NAME}: reel {T:.3f} s, timing {TIMING.name} | song src {BAR_IN:.2f}-{src_end:.2f} at reel {r_in:.2f}-{src_end - S:.2f}"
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
win += DIPS                    # v5: sniff / blow dips (multiply with the snip ride where they overlap)
R = 0.12
fac = []
for w in win:
    a, b, db = w[:3]; r = w[3] if len(w) > 3 else R      # v5 dips carry their own (shorter) ramp
    g = 10 ** (db / 20)
    env = f"clip(min((t-{a - r:.3f})/{r},({b + r:.3f}-t)/{r}),0,1)"
    fac.append(f"(1-{1 - g:.4f}*{env})")
vol = "*".join(fac)

song = (f"[1:a]atrim=start={BAR_IN:.3f}:end={src_end:.3f},asetpts=PTS-STARTPTS,aresample=48000,"
        f"aformat=channel_layouts=stereo,afade=t=in:d={FADE_IN}:curve=qsin,"
        f"afade=t=out:st={fo_st:.3f}:d={FADE_OUT:.3f}:curve=qsin,volume={GAIN}dB,"
        f"apad=whole_dur={T},volume='{vol}':eval=frame[s]")
bed = "[0:a]aresample=48000,aformat=channel_layouts=stereo[b]"
run(["ffmpeg", "-v", "error", "-y", "-i", str(CLEAN), "-i", str(SONG), "-filter_complex",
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
if V == "v5":   # proof stem for v5/sound/check.py: the song alone, same filters and the same (linear) loudnorm gain
    run(["ffmpeg", "-v", "error", "-y", "-i", str(CLEAN), "-i", str(SONG), "-filter_complex",
         f"{song};[s]{ln},aresample=192000,alimiter=limit=0.708:attack=1:release=150:level=false,aresample=48000[o]",
         "-map", "[o]", "-t", str(T), "-c:a", "pcm_f32le", str(TMP) + ".song.wav"])
Path(str(TMP) + ".pre.wav").unlink()
if not HAVE_VID:
    print(f"no {NOMUSIC.name} yet: wrote {TMP} only"); sys.exit(0)
run(["ffmpeg", "-v", "error", "-y", "-i", str(NOMUSIC), "-i", str(TMP), "-map", "0:v", "-map", "1:a",
     "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-shortest", str(OUT)])
print("out", OUT)
