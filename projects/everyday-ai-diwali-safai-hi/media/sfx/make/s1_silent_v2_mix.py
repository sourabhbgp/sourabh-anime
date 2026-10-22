"""Reel six, S1 SILENT hook mix v2 (the call she lets ring), 2026-10-22: the 18.30 s re-cut (storyboard revision 3).
Scene clock 0.00 to 18.30 s (STORYBOARD-S1-silent.md). v1 (26.2 s) is s1_silent_mix.py. No voice, no music. One call heard from both ends: her phone
buzzing on stone (balcony), the ringback in Nani's earpiece (courtyard). Real CC0 recordings (Freesound HQ previews in
src/freesound/) plus the synthesized ringback. Sheet: media/sound/s1-silent/SOUND-S1-silent.md; licences:
media/sfx/CREDITS.md.  Usage: .venv-parler/bin/python media/sfx/make/s1_silent_mix.py
Writes media/sound/s1-silent/: s1-silent-mix-v2.wav (final), s1-silent-premix-v2.wav, stems-v2/*.wav (pre-limiter,
same bus gain), s1-silent-phone-v2.wav, s1-silent-mono-v2.wav, levels-v2.json."""
import json, subprocess, wave
from pathlib import Path
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve, lfilter

M = Path(__file__).resolve().parent; SFX = M.parent; MEDIA = SFX.parent; FS = SFX / "src/freesound"
OUT = MEDIA / "sound/s1-silent"
SR = 48000; T = 18.3; N = int(round(T * SR))         # exactly 878400 samples
CUTS = [1.60, 5.80, 7.80, 9.30, 11.60, 14.70, 16.30]   # shots 1 f0, 2 F, 3 F3, 4 W1, 5 m2 wide, 6 m2 medium, 7 p4, 8 p5

# ---------- helpers (as s1_mix.py) ----------
def rd(f, a=0.0, d=None, ch=2):
    cmd = ["ffmpeg", "-v", "error", "-ss", str(a)] + (["-t", str(d)] if d else []) + ["-i", str(f), "-ac", str(ch), "-ar", str(SR), "-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, "<f4").reshape(-1, ch).astype(np.float64)
def wr(f, x):
    x = x if x.ndim == 2 else x[:, None]
    with wave.open(str(f), "wb") as o:
        o.setnchannels(x.shape[1]); o.setframerate(SR); o.setsampwidth(2)
        o.writeframes((np.clip(x, -1, 1) * 32767).astype("<i2").tobytes())
def band(x, lo, hi, order=2):
    sos = []
    if lo: sos.append(butter(order, lo, "highpass", fs=SR, output="sos"))
    if hi: sos.append(butter(order, hi, "lowpass", fs=SR, output="sos"))
    return sosfilt(np.vstack(sos), x, axis=0)
_B1, _A1 = [1.53512485958697, -2.69169618940638, 1.19839281085285], [1.0, -1.69065929318241, 0.73248077421585]
_B2, _A2 = [1.0, -2.0, 1.0], [1.0, -1.99004745483398, 0.99007225036621]
def lufs(x):
    x = x if x.ndim == 2 else x[:, None]; k = lfilter(_B2, _A2, lfilter(_B1, _A1, x, axis=0), axis=0)
    return -0.691 + 10 * np.log10((k ** 2).mean(axis=0).sum() + 1e-20)
def at(x, target): return x * 10 ** ((target - lufs(x)) / 20)
def mono(x): return x.mean(1) if x.ndim == 2 else x
def pan(x, p):
    x = mono(x); return np.stack([x * np.sqrt(1 - p), x * np.sqrt(p)], 1) * np.sqrt(2)
def balance(x, p):                                   # keep a stereo bed stereo, lean it toward p
    return np.stack([x[:, 0] * np.sqrt(2 * (1 - p)), x[:, 1] * np.sqrt(2 * p)], 1)
def fades(x, fi=0.005, fo=0.03):
    x = x.copy(); a, b = int(fi * SR), int(fo * SR)
    if a: x[:a] *= (np.sin(np.linspace(0, np.pi / 2, a)) ** 2)[:, None]
    if b: x[-b:] *= (np.cos(np.linspace(0, np.pi / 2, b)) ** 2)[:, None]
    return x
def place(dst, x, t):
    a = int(round(t * SR)); x = x if x.ndim == 2 else pan(x, 0.5)
    s = max(0, -a); a = max(0, a); b = min(len(dst), a + len(x) - s)
    if b > a: dst[a:b] += x[s:s + b - a]
def env(points, n=N, t0=0.0):                        # cosine-eased dB envelope
    t = t0 + np.arange(n) / SR; out = np.full(n, float(points[0][1]))
    for (ta, da), (tb, db) in zip(points, points[1:]):
        m = (t >= ta) & (t < tb)
        if tb > ta: u = (t[m] - ta) / (tb - ta); out[m] = da + (db - da) * (1 - np.cos(np.pi * u)) / 2
    out[t >= points[-1][0]] = points[-1][1]
    return (10 ** (out / 20))[:, None]
def steps(levels, glide=0.066):                      # per-shot level, a 2-frame glide centred on each cut
    pts = [(0.0, levels[0])]
    for c, (l0, l1) in zip(CUTS, zip(levels, levels[1:])):
        pts += [(c - glide / 2, l0), (c + glide / 2, l1)]
    return pts
def room(x, rt=0.25, wet=0.12, lo=250, hi=5000, seed=7):
    n = int(rt * SR); rng = np.random.default_rng(seed)
    ir = rng.standard_normal((n, 2)) * np.exp(-6.9 * np.arange(n) / n)[:, None]
    ir = band(ir, lo, hi); ir /= np.sqrt((ir ** 2).sum(0)); x = x if x.ndim == 2 else pan(x, 0.5)
    w = np.stack([fftconvolve(x[:, c], ir[:, c])[:len(x)] for c in range(2)], 1)
    return (1 - wet) * x + wet * w
def xfade_window(a, b, n=N, out=True):               # equal-power fade between a and b (scene seconds)
    w = np.zeros(n); ia, ib = int(a * SR), int(b * SR)
    if out: w[:ia] = 1; w[ia:ib] = np.cos(np.linspace(0, np.pi / 2, ib - ia))
    else: w[ia:ib] = np.sin(np.linspace(0, np.pi / 2, ib - ia)); w[ib:] = 1
    return w[:, None]

REF = -23.0                                          # the close buzz; the bus gain sets the final loudness
lv = {}
def L(name, x, rel): lv[name] = rel; return at(x, REF + rel)
stems = {k: np.zeros((N, 2)) for k in ("phone", "earpiece", "foley", "balcony", "courtyard")}

# ---------- Mummy's phone: 8 buzzes of 0.9 s on the tiles ----------
# Freesound 537738 (steeltowngaming, "iPhone Vibrate on Wood Table", CC0): its long pulse, file 2.93 to 3.83 s, plus a
# 25 % tanh copy band-passed 1 to 4 kHz (the hard tile rattle, and it keeps the buzz on a phone speaker).
# Each repeat varies pitch and level (no identical repeats). Perspective follows the shot:
#   f0 (shot 1a): the phone LARGE in the foreground, closest.  F (shots 1b, 3): small, lower-left, close.  H1 (shot 2): her POV, centre, close.
#   F3 (shot 4): picture-left edge, a little further.  W1 (shot 5): far side of the balcony, picture-left, from the door.
src_b = mono(rd(FS / "fs-537738_11976230.mp3", 2.93, 0.95, ch=1))
def buzz(semis, persp):
    x = src_b
    if semis: idx = np.arange(0, len(x) - 1, 2 ** (semis / 12)); x = np.interp(idx, np.arange(len(x)), x)
    x = x[:int(0.9 * SR)]
    sat = band(np.tanh(6 * x / (np.abs(x).max() + 1e-9)), 1000, 4000)
    x = x / (np.abs(x).max() + 1e-9) + 0.25 * sat / (np.abs(sat).max() + 1e-9)
    p, g, hi, wet = {"f0": (0.44, 1, None, 0.06), "F": (0.32, -1.5, None, 0.10), "H1": (0.50, 0, None, 0.08),
                     "F3": (0.22, -4, 5000, 0.16), "W1": (0.30, -10, 3200, 0.25)}[persp]
    if hi: x = band(x, None, hi)
    return fades(room(pan(x, p), 0.25, wet), 0.006, 0.05) * 10 ** (g / 20)
BUZZ = [(0.00, 0.0, 0.0, "f0"), (1.65, 0.3, -1.0, "F"), (3.30, -0.2, 0.5, "F"), (4.95, 0.2, -0.5, "F"),
        (6.60, -0.3, 0.0, "F3"), (8.25, 0.25, 0.0, "W1")]
ref_b = buzz(0.0, "F"); gb = 10 ** ((REF - lufs(ref_b)) / 20); lv["buzz (close, F)"] = 0
for k, (t, semis, dg, persp) in enumerate(BUZZ):
    x = buzz(semis, persp) * gb * 10 ** (dg / 20)
    if False:                                        # (v1: a buzz crossed a cut; none does in v2)
        y = buzz(semis, "W1") * gb * 10 ** (dg / 20); c = int((11.40 - t) * SR); w = int(0.033 * SR)
        m = np.ones(len(x)); m[c + w:] = 0; m[c - w:c + w] = np.cos(np.linspace(0, np.pi / 2, 2 * w)) ** 2
        x = x * m[:, None] + y * (1 - m[:, None])
    place(stems["phone"], x, t)
    lv[f"buzz {k + 1} ({t:.2f}, {persp})"] = round(dg + {"f0": 1, "F": -1.5, "H1": 0, "F3": -4, "W1": -10}[persp], 1)

# ---------- balcony foley ----------
fol_bal = np.zeros((N, 2))
# lapping 0 to 9.45: Freesound 431627 (Daen23, "Water, Gentle Movement", CC0), file 3.0 s on, top cut 3.5 kHz
lap = rd(FS / "fs-431627_2363418.mp3", 3.0, 9.6, ch=1)
lap = L("bucket lapping", room(pan(band(lap, 150, 3500), 0.62), 0.25, 0.12), -19)
place(fol_bal, fades(lap, 0.02, 0.15), 0.0)
# drips from her hand at 1.0, 3.9, 4.3: Freesound 845132 (AardsReal, "4 Small Splashes", CC0), three different events
for k, (a, d, t, p) in enumerate([(0.90, 0.40, 1.00, 0.60), (5.64, 0.26, 2.30, 0.55), (7.50, 0.32, 4.60, 0.58)]):
    dr = band(rd(FS / "fs-845132_13307919.mp3", a, d), 400, 9000)
    place(fol_bal, L(f"drip {k + 1} ({t})", fades(room(pan(dr, p), 0.2, 0.12), 0.002, 0.06), -17), t - 0.025)
# her wet hand wiped on the dupatta 3.6 to 4.6: Freesound 850704 (IENBA, "Soft Fabric Rustle 2", CC0), file 0.3 to 1.3 s (AST Rub 0.35)
wp = band(rd(FS / "fs-850704_9616576.mp3", 0.3, 0.75), 150, 3500, 4)
place(fol_bal, L("dupatta rub (3.5 to 4.2)", fades(room(pan(mono(wp), 0.56), 0.2, 0.1), 0.08, 0.18), -15), 3.50)
# both hands back into the bucket 9.05: Freesound 488507 (03Thib, "splash.wav", CC0)
sp = band(rd(FS / "fs-488507_9195864.mp3", 0.0, 0.66, ch=1), 120, None)
place(fol_bal, L("small splash (5.85)", fades(room(pan(sp, 0.62), 0.25, 0.14), 0.002, 0.12), -10), 5.85)
# scrubbing a diya under the water: Freesound 810878 (Vrymaa, "Laundry - Handwash", CC0): rub file 19.7 s (close, shot 4,
# AST Rub 0.51) and 22.4 s (distant, shot 5), each with that file's own water movement (26.0 s) under it
s1 = band(rd(FS / "fs-810878_13973196.mp3", 19.7, 1.95), 150, 6000)
place(fol_bal, L("scrub, close (6.0 to 7.9)", fades(room(balance(s1, 0.62), 0.25, 0.14), 0.15, 0.15), -15), 6.00)
s2 = band(rd(FS / "fs-810878_13973196.mp3", 22.4, 1.7), 150, 3500)
place(fol_bal, L("scrub, distant (7.75 to 9.45; net -25 after the wide step)", fades(room(balance(s2, 0.58), 0.3, 0.3), 0.12, 0.3), -17), 7.75)
# perspective by shot on the close foley (lapping, drips): 1a f0 -1 (phone nearer than the bucket), 1b F 0, 2 H1 -1,
# 3 F 0, 4 F3 +1 (over the bucket), 5 W1 distant (-8)
fol_bal *= env(steps([-1, 0, 1, -8, -8, -8, -8, -8]))   # 1 f0 -1, 2 F 0, 3 F3 +1, 4 W1 distant -8
fol_bal *= xfade_window(9.15, 9.45)
stems["foley"] += fol_bal

# ---------- balcony bed: far city, Diwali week afternoon ----------
# Freesound 585731 (seventhsamurai, "Ext Mumbai City Traffic Ambience", CC0): file 108.0 s on for shots 1 to 4,
# file 86.0 s on for the wide (a new stretch at the 11.40 cut: a different listening place, the balcony door).
bA = L("city traffic, shots 1 to 3", band(rd(FS / "fs-585731_3288322.mp3", 108.0, 8.0), 120, 5000), -16)
bB = L("city traffic, wide (shot 4)", band(rd(FS / "fs-585731_3288322.mp3", 86.0, 1.8), 110, 6500), -15)
bal = np.zeros((N, 2)); place(bal, bA * xfade_window(7.75, 7.85, len(bA)), 0.0)
tmp = np.zeros((N, 2)); place(tmp, bB, 7.75); bal += tmp * xfade_window(7.75, 7.85, N, out=False)
# specifics, each in its own moment, all far: pigeons on the railing (2.4, 12.0), one far pressure horn (7.0),
# a far cracker (8.6)
pg = rd(FS / "fs-795558_14886990.mp3", 2.55, 0.6); pg2 = rd(FS / "fs-795558_14886990.mp3", 7.20, 0.7)   # Freesound 795558 (Fsu2001, "Pigeon cooing", CC0)
place(bal, L("pigeon coo (1.2)", fades(band(balance(pg, 0.70), 200, 6000), 0.05, 0.12), -20), 1.20)
hn = band(rd(FS / "fs-585731_3288322.mp3", 57.15, 0.5), 300, 3000)                                     # the same Mumbai file's own horn
place(bal, L("far pressure horn (7.0)", fades(room(balance(hn, 0.66), 0.6, 0.3, 200, 3000, 3), 0.06, 0.2), -16), 7.00)
ck_ = band(rd(FS / "fs-414515_2247456.mp3", 0.0, 1.4), 60, 1500)                                       # Freesound 414515 (Kinoton, "Big Firecracker", CC0), made far
place(bal, L("far cracker (8.6)", fades(room(balance(ck_, 0.30), 1.2, 0.45, 80, 1500, 5), 0.01, 0.4), -19), 8.60 - 0.02)
# per shot: 1 F 0, 2 H1 -1, 3 F -3 (her focus: the dip 5.5 to 9.0, eased), 4 F3 0, 5 wide +2 (more city from the door)
bal *= env([(0, 0), (1.567, 0), (1.633, -1), (3.1, -1), (3.6, -3), (5.5, -3), (5.8, 0), (7.767, 0), (7.833, 2), (9.5, 2)])   # 2: dip 3 dB 3.1 to 5.8
bal *= xfade_window(9.15, 9.45)
stems["balcony"] += bal

# ---------- Nani's earpiece: ringback twice, then the line goes dead ----------
# Synthesized: Indian ringback 400 Hz x 25 Hz, 0.4 on, 0.2 off, 0.4 on, 2.0 off; a small earpiece (band 350 Hz to
# 3.4 kHz, light tanh) a touch of courtyard air, picture-left of her face (her right ear).
def ring(var=0.0):
    d = 1.3; t = np.arange(int(d * SR)) / SR                 # 0.3 s of tail after the second tring
    on = ((t < 0.4) | ((t >= 0.6) & (t < 1.0))).astype(float)
    h = np.hanning(int(0.012 * SR)); e = np.convolve(on, h / h.sum(), "same")
    x = np.sin(2 * np.pi * (400 + var) * t) * (0.55 + 0.45 * np.sin(2 * np.pi * 25 * t)) * e
    x = np.tanh(2.2 * x) + 0.08 * np.tanh(2.2 * x) ** 2
    x = band(band(x, 350, 3400, 4), 600, None, 1) * 0.6 + band(x, 350, 3400, 4) * 0.4
    return room(pan(x, 0.40), 0.3, 0.10, 300, 4000, 11)
place(stems["earpiece"], L("ringback 1 (9.15, wide)", ring(), -4), 9.15)
place(stems["earpiece"], L("ringback 2 (12.15, medium)", ring(0.5), -3.5), 12.15)
# call-dead click 13.20: Freesound 498823 (dkcu, "phone call click off", CC0), earpiece band
ck = band(mono(rd(FS / "fs-498823_2769056.mp3", 0.17, 0.12, ch=1)), 500, 3400, 2)
place(stems["earpiece"], L("call-dead click (13.20)", fades(pan(ck, 0.40), 0.003, 0.03), -10), 13.20 - 0.03)

# ---------- courtyard bed (14.25 to the end) ----------
T0 = 9.15; NC = N - int(T0 * SR)
# base: Freesound 553079 (kalhan, "Raigarh Village Early Afternoon", CC0), file 457.0 to 469.0 s (birds, no speech)
cy = L("village base (Raigarh)", band(rd(FS / "fs-553079_2161107.mp3", 457.0, 9.3), 90, 9000)[:NC], -14)
# breeze in the neem, picture-right: Freesound 865353 (Valerie-Vivegnis, "Wind in Tree Leaves", CC0), all 10 s,
# out before the insert
wn = band(rd(FS / "fs-865353_15375955.mp3", 0.0, 9.2), 300, 7000)
wn = L("breeze in the neem", np.stack([wn[:, 0] * 0.6, wn[:, 1]], 1), -20)
wn = np.vstack([wn, np.zeros((max(0, NC - len(wn)), 2))])[:NC] * env([(T0, 0), (15.8, 0), (16.5, -40)], NC, T0)
# far tractor, picture-left, 14.6 to 17.6 fading out: Freesound 488011 (BenDrain, "Tractor_Drive_Distant_01", CC0)
tr = band(rd(FS / "fs-488011_4763661.mp3", 2.0, 3.2), 80, 1200)
tr = L("far tractor", np.stack([tr[:, 0], tr[:, 1] * 0.55], 1), -22)
tr = np.vstack([tr, np.zeros((NC - len(tr), 2))]) * env([(T0, 0), (9.6, 0), (12.0, -40)], NC, T0)
bed = (cy + wn + tr) * xfade_window(9.15, 9.45, NC + int(T0 * SR), out=False)[int(T0 * SR):]
# per shot: 5 wide 0; 6 medium -1 (closer to her, the air thins) and +2 after the dead line (birds lift, 13.25 to 13.75);
# 7 other side: the bed leans the other way; 8 insert -3
bed *= env([(T0, 0), (11.567, 0), (11.633, -1), (13.25, -1), (13.75, 1), (14.667, 1), (14.733, 0), (16.267, 0), (16.333, -3), (18.3, -3)], NC, T0)
side = env([(T0, 0), (14.667, 0), (14.733, -2.5), (18.3, -2.5)], NC, T0)[:, 0]   # shots 7/8: left side 2.5 dB down
bed[:, 0] *= side
place(stems["courtyard"], bed, T0)
# sparrow chirps, only in shots 5 and 7 (nothing new in 13.20 to 14.70): Freesound 628949 (Kimskell, "Sparrows01", CC0)
for a, t, p in [(1.68, 10.30, 0.70), (3.20, 15.55, 0.64)]:     # shots 5 and 7 only (nothing new 13.20 to 14.70)
    ch_ = band(rd(FS / "fs-628949_3311539.mp3", a, 0.16), 1500, 10000)
    place(stems["courtyard"], L(f"sparrow ({t})", fades(pan(ch_, p), 0.01, 0.05), -13), t)

# ---------- courtyard foley ----------
# jute creak as she settles 14.75: Freesound 517849 (mf_gloom, "TELV 152 Burlap Bag Rustles", CC0), 2.1 s on
ju = band(rd(FS / "fs-517849_11074083.mp3", 2.1, 0.5), 200, 6000)
place(stems["foley"], L("jute creak (14.75)", fades(pan(mono(ju), 0.45), 0.03, 0.18), -9), 14.75)
# slow wet clay press 16.35, about 0.6 s, two layers, each its own job:
#   contact: Freesound 696021 (Funky_Audio, "clay subtle movements and plops", CC0), file 5.895 to 6.46 s (the press,
#            the give, the settle), its 20 ms plop softened with a 30 ms attack ramp, top cut 2.8 kHz;
#   wet give: Freesound 575333 (breadparticles, "squishing gel between hands", CC0), file 11.60 to 12.30 s (before its
#            12.35 s spike), top cut 3 kHz, 8 dB under the contact.
cl = band(rd(FS / "fs-696021_14953219.mp3", 5.895, 0.565, ch=1), 90, 2800, 4)
r = int(0.03 * SR); cl[:r] *= np.linspace(0, 1, r)[:, None] ** 2
gv = band(rd(FS / "fs-575333_9246516.mp3", 11.60, 0.70, ch=1), 120, 3000, 4)
press = np.zeros((int(0.75 * SR), 1)); press[:len(cl)] += cl / np.abs(cl).max()
press[int(0.04 * SR):int(0.04 * SR) + len(gv)] += 10 ** (-8 / 20) * gv / np.abs(gv).max()
place(stems["foley"], L("wet clay press (16.35, slow)", fades(pan(press, 0.5), 0.005, 0.15), -8), 16.35 - 0.015)
# ---------- bus ----------
pre = sum(stems.values())
pre[-int(0.02 * SR):] *= (np.cos(np.linspace(0, np.pi / 2, int(0.02 * SR))) ** 2)[:, None]   # hard stop 18.30
OUT.mkdir(parents=True, exist_ok=True); (OUT / "stems-v2").mkdir(exist_ok=True)
def measure(path):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(path), "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    s = r[r.rfind("Summary:"):]
    return float(s.split("I:")[1].split("LUFS")[0]), float(s.split("Peak:")[1].split("dBFS")[0]), float(s.split("LRA:")[1].split("LU")[0])
def limit(src, dst):                                 # ceiling -1.5 dBFS (true peak target at most -1)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-af",
                    "aresample=192000,alimiter=limit=0.8414:attack=1:release=150:asc=1:level=0:latency=1,aresample=48000",
                    "-ar", "48000", "-c:a", "pcm_s16le", str(dst)], check=True)
# The bus gain puts the close buzz (shot 1a) where a spoken hook line sits (-14 LUFS over the buzz). Normalizing the
# integrated to -14 instead put the buzz at -8 LUFS momentary, 6 dB louder than any line in the reel (draft 1 check).
BUZZ_TARGET = -12.0                                   # the hook's one sound, 2 LU over a spoken line
gain = BUZZ_TARGET - lufs(stems["phone"][int(0.05 * SR):int(0.85 * SR)])
wr(OUT / "s1-silent-premix-v2.wav", pre * 10 ** (gain / 20)); limit(OUT / "s1-silent-premix-v2.wav", OUT / "s1-silent-mix-v2.wav")
I, tp, lra = measure(OUT / "s1-silent-mix-v2.wav")

g = 10 ** (gain / 20)
for k, v in stems.items(): wr(OUT / "stems-v2" / f"{k}.wav", v * g)
for name, chain in (("s1-silent-phone-v2.wav", "pan=mono|c0=0.5*c0+0.5*c1,highpass=f=500:p=2,lowpass=f=8000:p=2,equalizer=f=6000:t=q:w=1.5:g=4"),
                    ("s1-silent-mono-v2.wav", "pan=mono|c0=0.5*c0+0.5*c1")):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(OUT / "s1-silent-mix-v2.wav"), "-af", chain, str(OUT / name)], check=True)
info = {"samples": len(rd(OUT / "s1-silent-mix-v2.wav")), "integrated_lufs": I, "true_peak_dbtp": tp, "lra_lu": lra,
        "prelimiter_peak_dbfs": round(20 * np.log10(np.abs(pre * g).max()), 2), "bus_gain_db": round(gain, 2),
        "levels_rel_close_buzz_lu": lv}
(OUT / "levels-v2.json").write_text(json.dumps(info, indent=1)); print(json.dumps(info, indent=1))
