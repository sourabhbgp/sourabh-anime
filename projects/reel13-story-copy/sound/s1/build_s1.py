"""Reel 13 "Poora", Scene 1 sound (0:00 to 0:28): voices, classroom in the rain, tiffin, laughter, placeholder music.

Writes media/s1/S1-mix.wav (48 kHz stereo), S1-mix.mp3, S1-cues.json and stems in media/s1/stems/.
Timing copies the reference (ref cuts 1.7, 5.53, 11.77, 15.47, 19.93, 22.83, 27.9 s; ref line onsets measured on
ref/stems/htdemucs/audio44/vocals.wav: bully 3.4, son 8.0 and 10.4, bully 12.3, laugh 15.7, class laugh 17.1 to 20.4,
far group 24.6 to 28).
Run from the repo root: .venv-voice/bin/python projects/reel13-story-copy/sound/s1/build_s1.py
"""
import json, subprocess, tempfile
from pathlib import Path
import numpy as np
import soundfile as sf
from scipy.signal import lfilter, butter, sosfilt, fftconvolve

P = Path("projects/reel13-story-copy")
OUT = P / "media/s1"; ST = OUT / "stems"; ST.mkdir(parents=True, exist_ok=True)
FS = P / "media/s1/src/freesound"; MU = P / "media/s1/src/music"
SR = 48000; DUR = 28.0; N = int(SR * DUR)
SPEECH = -20.0          # every spoken line levelled to this (K-weighted, LUFS-style) before the master gain
HIT_PEAK = -2.5         # dBFS after the master gain, for tiffin hits (pre-limiter peak rule)
SPEECH_OUT = -11.2      # speech loudness after the master gain (whole-reel -14 integrated is set when scenes join)


# ---------- helpers ----------
def load(f, ss=0.0, t=None, ch=2):
    cmd = ["ffmpeg", "-v", "error", "-ss", f"{ss:.4f}"] + (["-t", f"{t:.4f}"] if t else []) + \
          ["-i", str(f), "-ac", str(ch), "-ar", str(SR), "-f", "f32le", "-"]
    x = np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.float32).astype(np.float64)
    return x.reshape(-1, ch)


def ff(x, chain):
    with tempfile.TemporaryDirectory() as d:
        sf.write(f"{d}/i.wav", x, SR, subtype="FLOAT")
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", f"{d}/i.wav", "-af", chain, "-ar", str(SR),
                        "-c:a", "pcm_f32le", f"{d}/o.wav"], check=True)
        y, _ = sf.read(f"{d}/o.wav", always_2d=True)
    y = y[:len(x)]
    return np.pad(y, ((0, len(x) - len(y)), (0, 0)))


def kw(x):  # BS.1770 K-weighting at 48 kHz
    b1, a1 = [1.53512485958697, -2.69169618940638, 1.19839281085285], [1.0, -1.69065929318241, 0.73248077421585]
    b2, a2 = [1.0, -2.0, 1.0], [1.0, -1.99004745483398, 0.99007225036621]
    return lfilter(b2, a2, lfilter(b1, a1, x, axis=0), axis=0)


def lufs(x, gated=True):
    y = kw(x); blk, hop = int(0.4 * SR), int(0.1 * SR)
    ms = np.array([(y[i:i + blk] ** 2).mean(0).sum() for i in range(0, max(1, len(y) - blk + 1), hop)])
    l = -0.691 + 10 * np.log10(ms + 1e-12)
    if not gated: return float(-0.691 + 10 * np.log10(ms.mean() + 1e-12))
    ms = ms[l > -70]
    if not len(ms): return -99.0
    rel = -0.691 + 10 * np.log10(ms.mean()) - 10
    ms2 = ms[(-0.691 + 10 * np.log10(ms)) > rel]
    return float(-0.691 + 10 * np.log10(ms2.mean()))


def peak_t(x):  # time of the strongest 5 ms window (the transient)
    m = np.abs(x).max(1); w = int(0.005 * SR)
    e = np.convolve(m ** 2, np.ones(w), "same")
    return int(np.argmax(e))


def onset(x, thr_db=-40):
    m = np.abs(x).max(1); thr = 10 ** (thr_db / 20)
    i = np.argmax(m > thr)
    return int(i)


def fades(x, fin, fout):
    x = x.copy(); a, b = int(fin * SR), int(fout * SR)
    if a: x[:a] *= np.sin(np.linspace(0, np.pi / 2, a))[:, None] ** 2
    if b: x[-b:] *= np.cos(np.linspace(0, np.pi / 2, b))[:, None] ** 2
    return x


def make_ir(rt, pre_ms, seed):  # recipe from mummy-birthday-2 sound-v3 build.py
    n = int(SR * (pre_ms / 1000 + rt * 1.2)); t = np.arange(n) / SR; rng = np.random.default_rng(seed)
    tail = np.convolve(rng.standard_normal(n) * 10 ** (-3 * t / rt), np.ones(4) / 4, "same")
    ir = np.zeros(n); p = int(pre_ms / 1000 * SR); ir[p:] = tail[:n - p] * 0.35
    for d, g in [(0.007, .5), (0.011, .4), (0.017, .3), (0.023, .25)]: ir[p + int(d * SR)] += g
    return ir / np.abs(ir).max() * 0.9


# classroom: bare walls, concrete floor, tin roof, RT60 about 0.65 s
IR = np.stack([make_ir(0.65, 7, 3), make_ir(0.65, 7, 5)], 1)


def room(x, under_db):  # add the classroom wet `under_db` below the dry
    m = x.mean(1)
    wet = np.stack([fftconvolve(m, IR[:, 0])[:len(m)], fftconvolve(m, IR[:, 1])[:len(m)]], 1)
    g = 10 ** ((lufs(x, False) - under_db - lufs(wet, False)) / 20) if np.abs(wet).max() > 0 else 0
    return x + wet * g


def pan(x, p):  # p -1..1, equal power, input mono-ised
    m = x.mean(1); a = (p + 1) * np.pi / 4
    return np.stack([m * np.cos(a), m * np.sin(a)], 1) * np.sqrt(2)


def width(x, w):  # 0 = mono, 1 = as is
    mid = x.mean(1, keepdims=True); return mid + (x - mid) * w


def env_from(points):  # [(t, dB), ...] linear in dB between points
    t = np.arange(N) / SR; ts, ds = zip(*points)
    return 10 ** (np.interp(t, ts, ds) / 20)[:, None]


bus = {k: np.zeros((N, 2)) for k in ["voice", "fx", "amb", "music"]}
cues = []


def place(stem, x, t0, cue):
    a = int(round(t0 * SR)); b = min(N, a + len(x))
    if a < 0: x = x[-a:]; a = 0; b = min(N, len(x))
    bus[stem][a:b] += x[:b - a]
    cue.update(stem=stem, start=round(a / SR, 3), end=round(b / SR, 3)); cues.append(cue)


# ---------- 1. voices ----------
V = P / "voice/s1"
b1 = load(V / "bully-1.mp3", ch=1); son = load(V / "son.mp3", ch=1)


def vline(x, s0, s1, fin=0.01, fout=0.06):
    seg = x[int(s0 * SR):int(s1 * SR)]
    return fades(np.repeat(seg, 2, 1), fin, fout)


def phrase_ride(x, tol=1.5, maxc=4.0):
    # split the line at pauses of 0.15 s or more (-40 dB) and ride each phrase toward the line's level, within tol LU
    m = np.abs(x).max(1); act = np.convolve(m > 10 ** (-40 / 20), np.ones(int(0.15 * SR)), "same") > 0
    edges = np.flatnonzero(np.diff(np.r_[0, act.astype(int), 0])); ph = list(zip(edges[::2], edges[1::2]))
    ph = [(a, b) for a, b in ph if b - a > 0.25 * SR]
    if len(ph) < 2: return x, []
    lv = [lufs(x[a:b], False) for a, b in ph]; ref = float(np.median(lv)); envg = np.ones(len(x)); out = []
    for (a, b), l in zip(ph, lv):
        d = l - ref; c = float(np.clip(-(d - np.sign(d) * tol), -maxc, maxc)) if abs(d) > tol else 0.0
        out.append((round(a / SR, 2), round(b / SR, 2), round(l, 1), round(c, 1)))
        if c:
            r = int(0.025 * SR); g = 10 ** (c / 20); envg[a:b] = g
            envg[max(0, a - r):a] = np.linspace(1, g, a - max(0, a - r)); envg[b:b + r] = np.linspace(g, 1, len(envg[b:b + r]))
    return x * envg[:, None], out


VCHAIN = ("highpass=f=80,acompressor=threshold=0.1:ratio=2.5:attack=2:release=80:knee=6:makeup=1")
voice_lines = [
    # id, source, src in, src out, speech onset at (reel s), level offset dB, note
    ("bully_L1", b1, 0.00, 2.98, 3.30, 0.0, "Abey... tera khaana jala hua kyun hai? (ref bully line 1 onset 3.4)"),
    ("son_L1", son, 0.00, 1.62, 8.00, -1.0, "Mummy ne banaya hai. (ref 8.0)"),
    ("son_L2", son, 1.95, 3.45, 10.40, -1.0, "Sach mein achha hai. (ref 10.4)"),
    ("bully_L2", b1, 3.30, 6.78, 12.30, 0.0, "Toh teri mummy ka khaana... bahut bekaar hoga. (ref 12.3)"),
    ("bully_laugh", b1, 6.78, 8.45, None, 0.0, "his laugh, kept in the take's own timing after L2"),
]
srcfile = {"bully_L1": "voice/s1/bully-1.mp3", "bully_L2": "voice/s1/bully-1.mp3", "bully_laugh": "voice/s1/bully-1.mp3",
           "son_L1": "voice/s1/son.mp3", "son_L2": "voice/s1/son.mp3"}
speech_regions = []; l2_shift = None
for vid, src, s0, s1, at, off, note in voice_lines:
    seg = vline(src, s0, s1, fin=0.01 if vid != "bully_laugh" else 0.0, fout=0.08 if vid != "bully_L2" else 0.0)
    if vid == "bully_L2": seg = fades(seg, 0.01, 0.0)
    on = onset(seg, -40) / SR
    if vid == "bully_laugh":
        t0 = l2_shift + s0                       # continuous with L2: same take timing
    else:
        t0 = at - on
    if vid == "bully_L2": l2_shift = t0 - s0
    seg = ff(seg, VCHAIN)
    if vid != "bully_laugh": seg, rides = phrase_ride(seg)
    else: rides = []
    if vid != "bully_laugh":
        g = SPEECH + off - lufs(seg); seg *= 10 ** (g / 20)
        if vid == "bully_L2": lg = g
    else:
        seg *= 10 ** (lg / 20)                   # laugh keeps its natural level relative to his line
    seg = room(seg, 19)                          # close, same classroom, wet 19 dB under
    seg = fades(seg, 0.0, 0.05)
    place("voice", seg, t0, dict(id=vid, file=srcfile[vid], src_in=s0, src_out=s1, gain_db=round(float(g if vid != "bully_laugh" else lg), 2),
                                 chain=VCHAIN + ", classroom IR wet -19 dB", phrase_rides=rides, note=note))
    a = t0 + on; e = t0 + len(seg) / SR
    speech_regions.append((a, e))

# measured speech level of the placed voice stem (used for every relative level below)
S = lufs(bus["voice"])

# ---------- 2. tiffin (shot 1, 0.0 to 1.7) and the burnt-part push (shot 6) ----------
TIF = FS / "fs-739413_6617261-hq.mp3"


def tiffin_hit(cid, w0, w1, at, rel_db, chain, note, fin=0.004, fout=0.12, src=TIF):
    x = load(src, w0, w1 - w0)
    x = ff(x, chain)
    pk = peak_t(x) / SR
    x = fades(x, fin, fout)
    x = width(x, 0.4)
    x = ff(x, "acompressor=threshold=0.03:ratio=6:attack=0.2:release=80:knee=4:detection=peak:makeup=1")  # tame the strike on its own stem
    g = S + rel_db - lufs(x, False)
    cap = HIT_PEAK - (SPEECH_OUT - S) - 20 * np.log10(np.abs(x).max())     # peak after the master gain <= HIT_PEAK
    g = min(g, cap); x *= 10 ** (g / 20)
    x = room(x, 16)
    place("fx", x, at - pk, dict(id=cid, file=str(src.relative_to(P)), src_in=w0, src_out=w1, gain_db=round(float(g), 2),
                                 chain=chain + ", classroom IR -16 dB", note=note))


tiffin_hit("clip_left", 4.02, 4.55, 0.18, -7, "highpass=f=180,lowpass=f=12000", "left side clip flicks open (transient on 0.18)")
tiffin_hit("clip_right", 10.36, 10.78, 0.55, -8, "highpass=f=180,lowpass=f=12000", "right side clip flicks open (0.55)")
tiffin_hit("lid_lift", 5.90, 6.45, 1.13, -3, "highpass=f=150,lowpass=f=13000",
           "steel lid lifts off (transient 1.13 on the picture), tail faded before 1.6", fout=0.25)
RUB = FS / "fs-739264_5287430-hq.mp3"   # finger rubbing along a steel can (AST: Filing 0.48, Rub 0.39)
tiffin_hit("push_burnt_1", 0.05, 0.75, 20.75, -13, "highpass=f=300,lowpass=f=6000,equalizer=f=3200:t=q:w=1:g=3",
           "fingertips push the burnt part across the steel (insert, shot 6)", fin=0.08, fout=0.2, src=RUB)
tiffin_hit("push_burnt_2", 0.80, 1.30, 21.85, -16, "highpass=f=300,lowpass=f=6000,equalizer=f=3200:t=q:w=1:g=3",
           "a second, smaller push", fin=0.06, fout=0.15, src=RUB)

# ---------- 3. ambience: rain (window, roof), murmur, room glue ----------
t = np.arange(N) / SR
# rain on the windows (mono source, interior perspective), slightly left where the windows are
rw = load(FS / "fs-810879_13973196-hq.mp3", 6.0, DUR, ch=1)
rw = ff(np.repeat(rw, 2, 1), "highpass=f=200,lowpass=f=9000,equalizer=f=2500:t=q:w=1.5:g=-3")
rw = pan(rw, -0.35) * 0.9 + rw * 0.1
# rain on the tin roof (stereo, darker, overhead)
rr = load(FS / "fs-451152_612689-hq.mp3", 3.0, DUR, ch=2)
rr = ff(rr, "highpass=f=120,lowpass=f=5000")
# far classroom murmur: primary-school canteen hubbub (children eating), a clean stretch, far and dark
mm = load(FS / "fs-684933_1661766-hq.mp3", 150.0, DUR, ch=2)
mm = ff(mm, "highpass=f=180,lowpass=f=2200,equalizer=f=1800:t=q:w=1.5:g=-3")
mm = width(mm, 0.7)
# glue: faint seeded brown-pink noise, slow drift, never a steady hum
rng = np.random.default_rng(13)
g0 = np.cumsum(rng.standard_normal((N, 2)), 0); g0 -= np.convolve(g0[:, 0], np.ones(4800) / 4800, "same")[:, None]
g0 = sosfilt(butter(2, [60, 900], "bandpass", fs=SR, output="sos"), g0, axis=0)
drift = 10 ** ((np.convolve(rng.standard_normal(N), np.ones(SR) / SR, "same") * 40) / 20)[:, None]
gl = g0 * drift

# levels relative to speech S, by section (dB). Lines: beds down; wides/gaps: beds up. Glides, never steps.
# shots: 1 tiffin 0-1.7 | 2 wide 1.7-5.53 | 3 close 5.53-11.77 | 4 reverse 11.77-15.47 | 5 wide 15.47-19.93 | 6 insert 19.93-22.83 | 7 wide 22.83-28
bed_shape = {
    "rain_window": [(0, -21), (1.5, -19), (2.0, -17), (2.8, -17), (3.25, -25), (6.4, -25), (7.6, -23), (7.9, -26), (11.6, -26), (12.1, -26),
                    (15.6, -26), (16.6, -22), (19.0, -22), (19.9, -28), (22.4, -28), (22.9, -24), (28, -24)],
    "rain_roof": [(0, -26), (2.0, -23), (2.8, -23), (3.25, -30), (15.6, -30), (16.6, -26), (19.0, -27), (19.9, -33), (22.4, -33), (22.9, -29), (28, -29)],
    "murmur": [(0, -27), (2.0, -23), (2.8, -23), (3.25, -30), (15.6, -30), (16.6, -27), (20.0, -30), (22.8, -31), (28, -31)],
    "room_glue": [(0, -40), (28, -40)],
}
for cid, x, src, chain in [("rain_window", rw, "fs-810879_13973196-hq.mp3 @6.0", "hp200 lp9000 eq -3 dB 2.5 kHz, pan -0.35"),
                           ("rain_roof", rr, "fs-451152_612689-hq.mp3 @3.0", "hp120 lp5000"),
                           ("murmur", mm, "fs-684933_1661766-hq.mp3 @150.0", "hp180 lp2200 eq -3 dB 1.8 kHz, width 0.7"),
                           ("room_glue", gl, "synthesized (seeded noise, band 60-900 Hz, slow drift)", "")]:
    ref = lufs(x, False); x = x * 10 ** ((S - ref) / 20) * env_from(bed_shape[cid])
    x = fades(x, 0.0, 0.0)
    place("amb", x, 0.0, dict(id=cid, file=src if src.startswith("synth") else "media/s1/src/freesound/" + src.split(" @")[0],
                              src_in=float(src.split("@")[1]) if "@" in src else 0.0, src_out=None,
                              gain_db=None, level_vs_speech_db=bed_shape[cid], chain=chain))

# ---------- 4. class laughter after the bully's line, the far group sharing food ----------
cl = load(FS / "fs-870614_18412227-hq.mp3", 0.0, 3.55, ch=2)
cl = ff(cl, "highpass=f=200,lowpass=f=7000")
cl = fades(cl, 0.25, 1.2); g = S - 10 - lufs(cl, False); cl *= 10 ** (g / 20)
cl = room(cl, 9); cl = width(cl, 0.9)
place("fx", cl, 16.55, dict(id="class_laugh", file="media/s1/src/freesound/fs-870614_18412227-hq.mp3", src_in=0.0, src_out=3.55,
                            gain_db=round(float(g), 2), chain="hp200 lp7000, fade in 0.25 out 1.4, classroom IR -9 dB",
                            note="the class joins the bully's laugh (ref 17.1 to 20.4); 10 dB under speech"))
fg = load(FS / "fs-480708_2524442-hq.mp3", 8.0, 5.6, ch=1)
fg = ff(np.repeat(fg, 2, 1), "highpass=f=250,lowpass=f=2800")
fg = fades(fg, 0.8, 1.2); g = S - 13 - lufs(fg, False); fg *= 10 ** (g / 20)
fg = room(fg, 6); fg = pan(fg, 0.45)
place("fx", fg, 22.4, dict(id="far_group_talk_laugh", file="media/s1/src/freesound/fs-480708_2524442-hq.mp3", src_in=8.0, src_out=13.6,
                           gain_db=round(float(g), 2), chain="hp250 lp2800 (words unreadable), classroom IR -6 dB, pan +0.45",
                           note="classmates at one desk, talking and laughing far off (ref 24.6 to 28)"))
fd = load(FS / "fs-684933_1661766-hq.mp3", 200.0, 5.4, ch=2)
fd = ff(fd, "highpass=f=300,lowpass=f=4000")
fd = fades(fd, 0.8, 0.8); g = S - 20 - lufs(fd, False); fd *= 10 ** (g / 20)
fd = room(fd, 6); fd = width(fd, 0.5); fd = pan(fd, 0.4) * 0.7 + fd * 0.3
place("fx", fd, 22.6, dict(id="far_group_tiffins", file="media/s1/src/freesound/fs-684933_1661766-hq.mp3", src_in=200.0, src_out=205.4,
                           gain_db=round(float(g), 2), chain="hp300 lp4000, IR -6 dB, pan +0.4",
                           note="their steel tiffins and spoons as they share food"))
fl = load(FS / "fs-675111_2524442-hq.mp3", 8.4, 1.6, ch=1)
fl = ff(np.repeat(fl, 2, 1), "highpass=f=250,lowpass=f=3000")
fl = fades(fl, 0.08, 0.6); g = S - 8 - lufs(fl, False); fl *= 10 ** (g / 20)
fl = room(fl, 6); fl = pan(fl, 0.5)
place("fx", fl, 25.15, dict(id="far_group_laugh_burst", file="media/s1/src/freesound/fs-675111_2524442-hq.mp3", src_in=8.4, src_out=10.0,
                            gain_db=round(float(g), 2), chain="hp250 lp3000, IR -6 dB, pan +0.5",
                            note="one bigger laugh at their desk (ref peak 25.3)"))

# ---------- 5. music (placeholder): Kevin MacLeod "At Rest" ----------
MF = MU / "km-At Rest.mp3"
mus = load(MF, 0.70, DUR, ch=2)
# ride: 17 dB under speech under lines, up in gaps (cap 4 dB rise for gaps under 2 s), 13 dB under in the wordless end (ref about 13 to 15)
mus_shape = [(0, -60), (1.7, -40), (3.2, -17), (6.3, -17), (6.9, -14.5), (7.7, -17), (9.6, -17), (10.2, -17),
             (11.7, -17), (12.1, -17), (17.0, -17), (18.2, -15), (20.0, -13), (22.8, -13), (24.4, -14), (25.2, -16), (26.2, -14), (27.5, -13), (28.0, -15)]
ref = lufs(mus, False)
# flatten the track's own swells (2 s window, at most +-8 dB) so the ride below sets the real level under each line
yk = kw(mus); w = 2 * SR; pw = np.convolve((yk ** 2).sum(1), np.ones(w) / w, "same")
stl = -0.691 + 10 * np.log10(pw + 1e-12); flat = np.clip(ref - stl, -8, 8)
flat = np.convolve(flat, np.ones(SR) / SR, "same")
mus = mus * 10 ** (flat / 20)[:, None]
ref = lufs(mus, False)
mus = mus * 10 ** ((S - ref) / 20) * env_from(mus_shape)
mus = fades(mus, 0.0, 0.5)
place("music", mus, 0.0, dict(id="music_placeholder", file="media/s1/src/music/km-At Rest.mp3", src_in=0.70, src_out=0.70 + DUR,
                              gain_db=None, level_vs_speech_db=mus_shape,
                              note='PLACEHOLDER: "At Rest" by Kevin MacLeod (incompetech.com), CC BY 4.0. Enters on the cut to the wide (1.7), no music in the hook'))

# carve 2.5 dB at 1-4 kHz from music and beds while people speak (phone intelligibility)
carve = np.zeros(N)
for a, e in speech_regions: carve[int(max(0, a - 0.15) * SR):int(min(DUR, e + 0.2) * SR)] = 1
carve = np.convolve(carve, np.ones(int(0.1 * SR)) / int(0.1 * SR), "same")[:, None]
for k in ["music", "amb"]:
    x = bus[k]; band = sosfilt(butter(2, [1000, 4000], "bandpass", fs=SR, output="sos"), x, axis=0)
    bus[k] = x - band * (1 - 10 ** (-2.5 / 20)) * carve

# ---------- 6. master ----------
mix = sum(bus.values())
pre = 20 * np.log10(np.abs(mix).max())
I = lufs(mix); gain = SPEECH_OUT - S        # anchor on speech: the scene's long wordless end makes its integrated read low
mix_g = mix * 10 ** (gain / 20)
for k, x in bus.items(): sf.write(ST / f"S1-{k}.wav", x * 10 ** (gain / 20), SR, subtype="FLOAT")
sf.write(ST / "S1-premaster.wav", mix_g, SR, subtype="FLOAT")
LIM = "aresample=192000,alimiter=limit=0.8035:attack=1:release=150:asc=1:level=0,aresample=48000"
y = ff(mix_g, LIM)
lat = int(0.001 * SR)                                     # limiter lookahead: keep the picture sample exact
y = np.concatenate([y[lat:], np.zeros((lat, 2))])
sf.write(OUT / "S1-mix.wav", y, SR, subtype="PCM_24")
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(OUT / "S1-mix.wav"), "-c:a", "libmp3lame", "-b:a", "256k",
                str(OUT / "S1-mix.mp3")], check=True)

json.dump(dict(scene="S1", duration=DUR, sample_rate=SR, speech_level_lufs_premaster=round(S, 2),
               master_gain_db=round(gain, 2), premaster_peak_dbfs_after_gain=round(pre + gain, 2),
               limiter=LIM, cues=sorted(cues, key=lambda c: c["start"])),
          open(OUT / "S1-cues.json", "w"), indent=1)
for k, x in bus.items(): print(k, "peak after gain", round(20 * np.log10(np.abs(x).max() + 1e-12) + gain, 1))
print(f"speech {S:.1f}  mix I {I:.1f}  gain {gain:+.1f}  pre-limiter peak {pre + gain:+.1f} dBFS")
print("speech regions", [(round(a, 2), round(e, 2)) for a, e in speech_regions])
