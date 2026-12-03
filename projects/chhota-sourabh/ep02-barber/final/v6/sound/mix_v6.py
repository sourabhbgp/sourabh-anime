#!/usr/bin/env python3
"""Ep 02 v6 sound (final/v6/sound/BRIEF.md). One command builds both files:

  out/final-v6-nomusic-clean.mp4   picture + foley only (the Edits base, no song)
  out/preview-sarjo-v6.mp4         PRIVATE preview: the same foley + "Sar Jo Tera Chakraye" from the pickup cut

Run (from ep02-barber/):
  ../../../.venv-voice/bin/python final/v6/sound/mix_v6.py [timing.json] [timing-open6.json]
Default timing: final/timing.json once it is the v6 one (has "silence"), else final/v6/sound/timing-standin.json.
Opening cues = the timing's sfx rows before the end of shot "open"; the zero beat = "silence"; P = "P". Every opening snip is
close (the barber-face insert shows the scissors big). After the opening, "blow", "flutter" and the
"tuft_back" tick = the ending's repeat of the gag: pff 4 dB, flutter and tick 3 dB under the opening ones. Picture: final/out/final-v6-nomusic.mp4 (silent); without it only the wavs are written.

Opening (frame 0 to the brush insert): NO bed, NO song. Close, dry, bright snips at his ear (blade slide then click),
a dry tick per featured landing (forehead, eyelid, nose tuft: the tuft clearest), sniff on the twitch, cloth rustle
when his hand pushes under the cape, breath in and out on the nose close-up, the "pff" + a tiny flutter on the hop and
a tick when it lands back, one soft thump for the barber's palm, then ONE beat of digital zero (giveup .. giveup_end): every tail is cut before it. After it, 03W/03c soft
snips, the pickup grip, the 3 strokes, the set-down knock + bounce and the cold snip: v4/v5 sources and levels.

Song: source 64.86 (measured "aaja" onset; 64.53 is the bar line) lands on P (the pickup cut). The song starts at the
bar line 64.53 (P - 0.33 s) under a 0.35 s qsin fade-in, rides 3 dB under the strokes and under the knock (120 ms
linear ramps, merged windows), fades out qsin over the held last "ghabraaye" (from its start, source 72.09) to silence 0.25 s
before the end, the cold snip and the ending's pff over the fading note; the interlude hit (75.05) is never reached.
Preview: foley +2 dB, the song's gain sets -15 LUFS, limiter -3 dBFS 4x OS.

Sounds (CC0): Freesound ids in ../../../step1/sfx/src/sources.json; cloth = Kenney RPG Audio cloth1-4 (CC0,
src/kenney-License.txt).
"""
import json, re, subprocess, sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
FINAL = HERE.parents[1]
SRC = FINAL / "../step1/sfx/src"
SR = 48000
SONG = FINAL / "music/preview/sarjo.wav"
OUTD = FINAL / "out"

# ---------------------------------------------------------------- timing
args = [a for a in sys.argv[1:] if not a.startswith("-")]
tpath = Path(args[0]) if args else None
if tpath is None:
    tj = FINAL / "timing.json"
    tpath = tj if "silence" in json.loads(tj.read_text()) else HERE / "timing-standin.json"   # v6 timing has "silence"
T = json.loads(tpath.read_text())
opath = Path(args[1]) if len(args) > 1 else FINAL / "v6/open/timing-open6.json"
O = T.get("open") if isinstance(T.get("open"), dict) else None
if O is None:
    O = json.loads(opath.read_text()) if opath.exists() else {}
FPS = T["fps"]; NF = T["total_frames"]; TOTAL = NF / FPS; N = int(round(TOTAL * SR))
shots = {s["id"]: s for s in T["shots"]}
P_F = T.get("P") or shots.get("A", shots.get("betrayal-A", shots.get("betrayal")))["start_frame"]
P = P_F / FPS
OPEN_END = shots["open"]["end_frame"]
print(f"timing {tpath} | "
      f"{NF} frames {TOTAL:.3f} s | opening 0..{OPEN_END} | P frame {P_F} = {P:.3f} s")


def fr(k, default=None):
    v = O.get(k, default)
    return v


def load(sid, a, b, filt="anull"):
    p = (SRC / f"fs-{sid}.wav") if isinstance(sid, int) else (HERE / "src" / sid)
    x = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(a), "-t", str(b - a), "-i", str(p),
                        "-af", filt, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(x, np.float32).astype(np.float64).copy()


def fade(x, fi=0.004, fo=0.06):
    i, o = int(fi * SR), min(int(fo * SR), len(x) // 2)
    if i: x[:i] *= np.linspace(0, 1, i)
    if o: x[-o:] *= np.linspace(1, 0, o) ** 2
    return x


def lvl(x, db):
    return x * 10 ** (db / 20) / (np.max(np.abs(x)) + 1e-12)


def ps(st):
    r = 2 ** (st / 12)
    return f"asetrate={SR * r:.1f},aresample={SR}"


# ---------------------------------------------------------------- opening cues (stereo: L, R)
# Levels are peaks before the stem gain. The loudest opening sound (the last ear snip) is set to -2.5 dBFS.
SNIP_ON = [0.6965, 3.2974, 5.7339, 8.0337, 9.3809, 10.2106, 12.2557]      # click onsets in 792726
EAR_DB = (-12.0, -10.5)        # first -> last ear snip (v5: -13.5 -> -11, and duller)
EAR_ST = (0.0, 1.5)
EAR_PAN = 0.0                   # centred: phones play mono, a pan only cost level there
FAR_DB, FAR_ST = -21.0, -0.5    # snips during the barber's face insert: further off, darker
TICK_DB, TICK_ST = -18.5, 5.0   # forehead / eyelid landings (v5 -22: buried on the phone)
TUFT_DB, TUFT_ST = -14.5, 3.0   # nose-tuft landing: clearest
BACK_DB = -16.0                 # the tuft landing back after the hop
SNIFF_DB, RUSTLE_DB = -15.5, -20.0
BIN_DB, BOUT_DB = -21.0, -20.0  # breath in / out on the nose close-up
BLOW_DB, FLUTTER_DB = -13.0, -24.0
BLOW_SOFT = 4.0                 # the ending's pff, under the opening one
LATE_SOFT = 3.0                 # the ending's flutter and tuft-back tick
THUMP_DB = -15.0
EXHALE_DB = -20.0

events = []      # (time s, kind, extra)


def ev(kind, f, **kw):
    if f is None:
        return
    for x in (f if isinstance(f, (list, tuple)) else [f]):
        events.append(dict(kind=kind, f=int(x), t=int(x) / FPS, **kw))


OPEN_SND = {"snip", "tick", "sniff", "thump", "rustle", "breath_in", "breath_out", "blow", "flutter", "exhale"}
for c in T["sfx"]:
    if c["frame"] >= OPEN_END and (c["sound"] in ("blow", "flutter") or (c["sound"] == "tick" and c.get("where") == "tuft_back")):
        # the ending's button repeats the opening gag: pff 4 dB softer, flutter and tuft-back tick 3 dB softer
        k = "tick_back" if c["sound"] == "tick" else c["sound"]
        ev(k, c["frame"], soft=BLOW_SOFT if k == "blow" else LATE_SOFT); continue
    if c["frame"] >= OPEN_END or c["sound"] not in OPEN_SND:
        continue
    k, w = c["sound"], c.get("where", "")
    if k == "tick" and w == "tuft_back":
        k = "tick_back"
    ev(k, c["frame"], which=w, tuft=(k == "tick" and ("tuft" in w or "nose" in w)))
GIVEUP = tuple(T.get("silence") or (fr("giveup"), fr("giveup_end")))
ins = fr("snips_far_window")   # v6 final: none. The barber-face insert snip is CLOSE (big scissors in shot, ep02-v6)
if ins:
    for e in events:
        if e["kind"] == "snip" and ins[0] <= e["f"] < ins[1]:
            e["kind"] = "snip_far"
events.sort(key=lambda e: e["f"])
ear = [e for e in events if e["kind"] == "snip" and e["f"] < OPEN_END]
for i, e in enumerate(ear):
    e["n"], e["of"] = i, len(ear)


def stereo(x, pan=0.0):
    """pan -1 (L) .. +1 (R), equal-power."""
    a = (pan + 1) * np.pi / 4
    return np.stack([x * np.cos(a), x * np.sin(a)], 1) * np.sqrt(2)     # centre: L = R = x


def render_open(e, put):
    k, t = e["kind"], e["t"]
    if k in ("snip", "snip_far"):
        far = k == "snip_far"
        if far:
            db, st, i = FAR_DB, FAR_ST, 3
        else:
            q = e["n"] / max(1, e["of"] - 1)
            db = EAR_DB[0] + q * (EAR_DB[1] - EAR_DB[0]); st = EAR_ST[0] + q * (EAR_ST[1] - EAR_ST[0]); i = e["n"]
        a = SNIP_ON[i % len(SNIP_ON)]
        f_click = ps(st) + (",lowpass=f=3200,highpass=f=200" if far else ",highpass=f=400,treble=g=5:f=6000:t=s")
        click = load(792726, a - 0.008, a + 0.22, f_click)
        click = fade(click, 0.002, 0.11 if not far else 0.12)
        if not far:   # denser and drier: soft-clip the click body (louder at the same peak) = right at the ear
            click = np.tanh(6.0 * click / (np.max(np.abs(click)) + 1e-12))
        click = lvl(click, db)
        # blade slide ("shh") from 393059 up to just before its own click, ends ON our click
        sl = load(393059, 0.290, 0.372, "highpass=f=1500," + ps(st) + (",lowpass=f=3500" if far else ""))
        sl = np.tanh(3.0 * sl / (np.max(np.abs(sl)) + 1e-12))
        sl = lvl(fade(sl, 0.025, 0.003), db - (1.0 if not far else 3.0))
        pan = 0.0 if far else EAR_PAN * (1 if e["n"] % 2 == 0 else 0.8)
        put(stereo(sl, pan), t - len(sl) / SR - 0.001 - 0.008)
        put(stereo(click, pan), t - 0.008)
    elif k in ("tick", "tick_back"):
        if k == "tick_back":
            db, st = BACK_DB, 4.0
        elif e.get("tuft"):
            db, st = TUFT_DB, TUFT_ST
        else:
            db, st = TICK_DB - (e["f"] % 3) * 0.6, TICK_ST + (e["f"] % 2)
        x = load(623624, 0.0, 0.12, f"highpass=f=350,{ps(st)},highpass=f=600,equalizer=f=2500:t=q:w=1:g=4")
        put(stereo(lvl(fade(x, 0.001, 0.035), db - e.get("soft", 0))), t - 0.003)
    elif k == "sniff":
        put(stereo(lvl(fade(load(67167, 1.44, 1.72, "highpass=f=300,equalizer=f=2500:t=q:w=1:g=3"), 0.015, 0.06),
                       SNIFF_DB)), t - 0.03)
    elif k == "rustle":     # cape cloth: Kenney cloth, short, high-passed (small, close)
        j = e["f"] % 4 + 1
        x = load(f"kenney-cloth{j}.wav", 0.0, 0.32, "highpass=f=500,lowpass=f=9000")
        put(stereo(lvl(fade(x, 0.01, 0.12), RUSTLE_DB - (e["f"] % 2))), t - 0.01)
    elif k == "breath_in":  # a slow, soft nasal inhale (the long 4th sniff of 67167, darker)
        x = load(67167, 3.70, 4.30, "highpass=f=250,lowpass=f=5000")
        put(stereo(lvl(fade(x, 0.12, 0.15), BIN_DB)), t - 0.05)
    elif k == "breath_out":  # soft nose/mouth air out (432170 puff at 4.48, low-passed, slow in)
        x = load(432170, 4.48, 4.86, "highpass=f=200,lowpass=f=3000")
        put(stereo(lvl(fade(x, 0.08, 0.18), BOUT_DB)), t - 0.03)
    elif k == "blow":
        put(stereo(lvl(fade(load(432170, 8.40, 8.72, "highpass=f=150,equalizer=f=2000:t=q:w=1:g=3"), 0.004, 0.10),
                       BLOW_DB - e.get("soft", 0))), t - 0.02)
    elif k == "exhale":     # shoulders drop: a small sigh out, ending before the zero beat
        end = (GIVEUP[0] / FPS - 0.02) if GIVEUP[0] is not None else t + 0.36
        x = load(432170, 4.48, 4.48 + max(0.12, min(0.36, end - t + 0.03)), "highpass=f=200,lowpass=f=2600")
        put(stereo(lvl(fade(x, 0.05, min(0.15, len(x) / SR / 2)), EXHALE_DB)), t - 0.03)
    elif k == "flutter":
        put(stereo(lvl(fade(load(569258, 0.16, 0.42, "highpass=f=900,lowpass=f=8000"), 0.03, 0.10), FLUTTER_DB - e.get("soft", 0))), t - 0.01)
    elif k == "thump":      # the barber's palm on his head: a soft low tap with a 1-2 kHz body, no tail
        x = load(623624, 0.0, 0.117, f"{ps(-9)},lowpass=f=2600,highpass=f=90")
        x2 = load(637747, 0.47, 0.62, "lowpass=f=1800,highpass=f=80")
        y = np.zeros(max(len(x), len(x2))); y[:len(x)] += lvl(x, 0); y[:len(x2)] += lvl(x2, -6)
        put(stereo(lvl(fade(y, 0.002, 0.05), THUMP_DB)), t - 0.004)


# ---------------------------------------------------------------- later cues (v4/v5 sources and levels)
LATE = {"snip_soft", "pickup", "stroke", "setdown", "setdown_bounce"}
STROKES = [1.54, 15.44, 9.14]


def render_late(c, put):
    s, t = c["sound"], c["t"]
    if s == "snip_soft":
        k = c.get("_i", 0); a = SNIP_ON[(4 + k) % len(SNIP_ON)]
        put(stereo(fade(lvl(load(792726, a - 0.01, a + 0.30), -19), 0.003, 0.12)), t - 0.01)
    elif s == "pickup":
        put(stereo(fade(lvl(load(123011, 0.07, 0.50), -20))), t - 0.01)
    elif s == "stroke":
        i = (c.get("n", 1) - 1) % 3; a = STROKES[i]
        put(stereo(fade(lvl(load(575858, a, a + 0.44, "highpass=f=300"), [-13, -14, -15][i]))), t - 0.01)
    elif s == "setdown":
        put(stereo(fade(lvl(load(637747, 0.47, 1.00), -15))), t - 0.01)
    elif s == "setdown_bounce":
        put(stereo(fade(lvl(load(637747, 0.47, 0.70), -27), fo=0.03)), t - 0.01)


def stem(render, items):
    a = np.zeros((N, 2))

    def put(x, t):
        on = int(round(t * SR))
        if on < 0:
            x, on = x[-on:], 0
        seg = x[: max(0, min(len(x), N - on))]
        a[on:on + len(seg)] += seg
    for it in items:
        render(it, put)
    return a


late_cues = sorted([dict(c) for c in T["sfx"] if c["sound"] in LATE and c["frame"] >= OPEN_END],
                   key=lambda c: c["frame"])
for i, c in enumerate([c for c in late_cues if c["sound"] == "snip_soft"]):
    c["_i"] = i
a_open = stem(render_open, events)
a_late = stem(render_late, late_cues)

# later sounds: v4's gain (the bed-mix gain mix.py applied: snips/brush at the level of the approved v4 file)
G4 = 14.24       # v4's gain: mix_clean.py ref_gain() on the v4 cue set (the same number v5's stem used)
# the ear snips set the opening gain: their loudest click peaks at SNIP_PEAK before the limiter, every other opening cue sits by its own
# dB offset under them (v5 let the loudest of any cue set it, so the snips ended up 4 dB under v5)
SNIP_PEAK = 0.5   # pre-limiter: 2.5 dB into the -2 dBFS stem limiter (rule: at most 3 dB): denser, about 4 dB over v5
a_snips = stem(render_open, [e for e in events if e["kind"] == "snip"])
g_open = SNIP_PEAK - 20 * np.log10(np.max(np.abs(a_snips)) + 1e-12)
mix = a_open * 10 ** (g_open / 20) + a_late * 10 ** (G4 / 20)


def zero_window(x):
    """Digital zero over the give-up hold; any tail crossing into it is faded out over 6 ms just before it."""
    if GIVEUP[0] is None:
        return x
    # zero starts 12 ms early: AAC's frame overlap then leaves no residue inside the beat itself
    a, b = int(round((GIVEUP[0] / FPS - 0.012) * SR)), int(round(GIVEUP[1] / FPS * SR))
    r = int(0.008 * SR)
    x[a - r:a] *= np.linspace(1, 0, r)[:, None]
    x[a:b] = 0.0
    return x


def wav(x, p, fmt="pcm_f32le"):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f64le", "-ar", str(SR), "-ac", "2", "-i", "-",
                    "-c:a", fmt, str(p)], input=np.ascontiguousarray(x).astype(np.float64).tobytes(), check=True)


def read(p):
    x = subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-ac", "2", "-ar", str(SR), "-f", "f64le", "-"],
                       capture_output=True, check=True).stdout
    return np.frombuffer(x, np.float64).reshape(-1, 2).copy()


LIM = "aresample=192000,alimiter=limit=0.794:attack=1:release=150:level=false,aresample=48000"
pre = OUTD / "mix-v6-pre.wav"; clean = OUTD / "mix-clean-v6.wav"
wav(zero_window(mix.copy()), pre)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(pre), "-af", LIM, "-c:a", "pcm_f32le", str(clean)], check=True)
y = read(clean)[:N]
y = np.pad(y, ((0, N - len(y)), (0, 0)))
wav(zero_window(y), clean)            # the limiter's resampling leaves no residue in the zero beat
pre.unlink()
print(f"gains: opening {g_open:+.1f} dB, later {G4:+.1f} dB -> {clean.name}")

# ---------------------------------------------------------------- song (preview)
AAJA = 64.86          # measured: vocal band (500-2500 Hz) rises from -38 to -16 dB at 64.85..64.89
BAR_IN = 64.53        # bar line before "aaja": song starts here, under the fade-in
FADE_IN = 0.35
HELD = 72.09          # held last syllable "-ye" of "ghabraaye" (measured: vocal band -31 -> -16 dB at 72.06..72.18)
BAR_NEXT = 75.05      # interlude hit: never heard
S = AAJA - P          # song source time at reel 0
r_in = BAR_IN - S     # reel time the song starts
# fade: equal-power over the held note, from its start to 0.25 s before the end; the cold snip and the last pff sit
# over the fading note
fo_end = min(BAR_NEXT - 0.10 - S, TOTAL - 0.25)
fo_st = HELD - S
src_end = fo_end + S
dur = src_end - BAR_IN
print(f"song src {BAR_IN:.2f}-{src_end:.2f} at reel {r_in:.3f}-{fo_end:.3f} | aaja {AAJA - S:.3f} (P {P:.3f}) | "
      f"paas ~{67.46 - S:.3f} | kaahe {68.43 - S:.3f} / {70.82 - S:.3f} | fade {fo_st:.3f}-{fo_end:.3f}")

GAIN = -1.0
sf = {}
for c in late_cues:
    sf.setdefault(c["sound"], []).append(c["t"])
win = []
if sf.get("stroke"):
    win.append((min(sf["stroke"]) - 0.1, max(sf["stroke"]) + 0.3, -3.0))
for x in sf.get("setdown", []):
    win.append((x - 0.1, x + 0.3, -3.0))
merged = []
for w in sorted(win):
    if merged and w[0] - merged[-1][1] < 0.3:
        merged[-1] = (merged[-1][0], max(w[1], merged[-1][1]), min(w[2], merged[-1][2]))
    else:
        merged.append(w)
R = 0.12
fac = ["1"]
for a, b, db in merged:
    g = 10 ** (db / 20)
    fac.append(f"(1-{1 - g:.4f}*clip(min((t-{a - R:.3f})/{R},({b + R:.3f}-t)/{R}),0,1))")
vol = "*".join(fac)
song = (f"[1:a]atrim=start={BAR_IN:.4f}:end={src_end:.4f},asetpts=PTS-STARTPTS,aresample=48000,"
        f"aformat=channel_layouts=stereo,afade=t=in:d={FADE_IN}:curve=qsin,"
        f"afade=t=out:st={fo_st - r_in:.4f}:d={fo_end - fo_st:.4f}:curve=qsin,volume={GAIN}dB,"
        f"adelay={int(round(r_in * 1000))}|{int(round(r_in * 1000))},"
        f"apad=whole_dur={TOTAL},volume='{vol}':eval=frame[s]")
TARGET = -15.0
PRE_TARGET = -14.4        # the limiter takes about 0.6 LU off the song peaks
# Foley keeps its Edits balance: one gain FOLEY_UP for the whole stem, capped so the loudest foley peak runs at most
# 3 dB into the -3 dBFS limiter (the opening has no song now: a whole-file loudnorm would lift it ~10 dB and crush the
# ear snips). The song's own gain then brings the file to TARGET (iterated, it dominates the loudness).
FOLEY_UP = 2.0
prew = OUTD / "mix-preview-v6.pre.wav"; prev = OUTD / "mix-preview-v6.wav"; songw = OUTD / "mix-preview-v6.song.wav"


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True, check=True)


def lufs(p):
    m = run(["ffmpeg", "-hide_banner", "-i", str(p), "-af", "ebur128", "-f", "null", "-"]).stderr
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", m)[-1])


def premix(sg):
    sgc = song.replace(f"volume={GAIN}dB", f"volume={sg:.2f}dB")
    run(["ffmpeg", "-v", "error", "-y", "-i", str(clean), "-i", str(SONG), "-filter_complex",
         f"{sgc};[0:a]aformat=channel_layouts=stereo,volume={FOLEY_UP}dB[b];[b][s]amix=inputs=2:normalize=0:duration=first[p]",
         "-map", "[p]", "-t", f"{TOTAL}", "-c:a", "pcm_f32le", str(prew)])
    return sgc


sg = GAIN
for _ in range(4):
    premix(sg); L = lufs(prew)
    if abs(L - PRE_TARGET) < 0.1:
        break
    sg += (PRE_TARGET - L) * 1.15
sgc = premix(sg); L = lufs(prew)
LIMP = "aresample=192000,alimiter=limit=0.708:attack=1:release=150:level=false,aresample=48000"
run(["ffmpeg", "-v", "error", "-y", "-i", str(prew), "-af", LIMP, "-c:a", "pcm_f32le", str(prev)])
y = read(prev)[:N]; y = np.pad(y, ((0, N - len(y)), (0, 0)))
wav(zero_window(y), prev)
run(["ffmpeg", "-v", "error", "-y", "-i", str(clean), "-i", str(SONG), "-filter_complex", f"{sgc}",
     "-map", "[s]", "-t", f"{TOTAL}", "-c:a", "pcm_f32le", str(songw)])     # proof stem: the song alone, same gain
prew.unlink()
SONG_GAIN = sg
print(f"preview: foley {FOLEY_UP:+.1f} dB, song {sg:+.2f} dB (source level), pre-limiter {L:.2f} LUFS")
json.dump(dict(timing=str(tpath), opening=str(opath), P=P, S=S, r_in=r_in, fo_st=fo_st, fo_end=fo_end,
               giveup=[None if g is None else g / FPS for g in GIVEUP], g_open=g_open, g4=G4, song_gain=SONG_GAIN, foley_up=FOLEY_UP,
               events=[{k: v for k, v in e.items()} for e in events],
               late=[{k: c[k] for k in ("sound", "frame", "t")} for c in late_cues]),
          open(HERE / "cues-v6.json", "w"), indent=1)

vid = OUTD / "final-v6-nomusic.mp4"
if not vid.exists():
    print("no", vid.name, "yet: wrote", clean.name, prev.name); sys.exit(0)
for a, o in ((clean, OUTD / "final-v6-nomusic-clean.mp4"), (prev, OUTD / "preview-sarjo-v6.mp4")):
    run(["ffmpeg", "-v", "error", "-y", "-i", str(vid), "-i", str(a), "-map", "0:v", "-map", "1:a",
         "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-t", f"{TOTAL}", str(o)])
    print("out", o)
