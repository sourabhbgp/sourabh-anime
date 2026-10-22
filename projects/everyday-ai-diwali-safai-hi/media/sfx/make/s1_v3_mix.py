"""Reel six, S1 hook mix v3 (the call she lets ring), 2026-10-22: 16.10 s (STORYBOARD-S1-v3.md), Nani line at 9.93.
Sources as s1_silent_v2_mix.py (CC0 Freesound previews in src/freesound/, synthesized ringback and nasal exhale).
Usage: .venv-parler/bin/python media/sfx/make/s1_v3_mix.py
Writes media/sound/s1-v3/: s1-v3-mix.wav (final), s1-v3-premix.wav, stems/*.wav, s1-v3-phone.wav, s1-v3-mono.wav, levels.json."""
import json, subprocess, wave
from pathlib import Path
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve, lfilter

M = Path(__file__).resolve().parent; SFX = M.parent; MEDIA = SFX.parent; FS = SFX / "src/freesound"
OUT = MEDIA / "sound/s1-v3"
SR = 48000; T = 16.1; N = int(round(T * SR))          # exactly 772800 samples
CUTS = [4.20, 5.40, 9.80, 13.90]   # shot 1 fc (no cut), 2 medium, 3 wide push, 4 p4 (the line), 5 p5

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


REF = -23.0
lv = {}
def L(name, x, rel): lv[name] = rel; return at(x, REF + rel)
stems = {k: np.zeros((N, 2)) for k in ("phone", "earpiece", "foley", "balcony", "courtyard", "voice")}
def sq(x, t, v=1.0):                                 # multiply by a ramp-free window: digital zero from t on
    x = x.copy(); x[int(t * SR):] *= 0; return x

# ---------- Mummy's phone: 3 buzzes (0.85 s) on the tiles, perspective "F" (small, picture-left) ----------
src_b = mono(rd(FS / "fs-537738_11976230.mp3", 2.93, 0.95, ch=1))
def buzz(semis, persp):
    x = src_b
    if semis: idx = np.arange(0, len(x) - 1, 2 ** (semis / 12)); x = np.interp(idx, np.arange(len(x)), x)
    x = x[:int(0.85 * SR)]
    sat = band(np.tanh(6 * x / (np.abs(x).max() + 1e-9)), 1000, 4000)
    x = x / (np.abs(x).max() + 1e-9) + 0.25 * sat / (np.abs(sat).max() + 1e-9)
    p, g, wet = {"F": (0.32, -1.5, 0.10), "F2": (0.32, 0.5, 0.05)}[persp]   # F2: the camera has arrived (+2 dB, drier)
    return fades(room(pan(x, p), 0.25, wet), 0.006, 0.05) * 10 ** (g / 20)
BUZZ = [(0.00, 0.0, 0.0, "F"), (1.20, 0.3, -1.0, "F"), (2.45, -0.2, 0.0, "F2")]
ref_b = buzz(0.0, "F"); gb = 10 ** ((REF - lufs(ref_b)) / 20); lv["buzz (close, F)"] = 0
for k, (t, semis, dg, persp) in enumerate(BUZZ):
    place(stems["phone"], buzz(semis, persp) * gb * 10 ** (dg / 20), t)
    lv[f"buzz {k + 1} ({t:.2f}, {persp})"] = round(dg + {"F": -1.5, "F2": 0.5}[persp], 1)

# ---------- Mummy's side (0 to 4.35): bucket, drip, stir, scrub, exhale, far city ----------
fol = np.zeros((N, 2))
lap = rd(FS / "fs-431627_2363418.mp3", 3.0, 4.5, ch=1)
place(fol, fades(L("bucket lapping", room(pan(band(lap, 150, 3500), 0.62), 0.25, 0.12), -20), 0.02, 0.15), 0.0)
dr = band(rd(FS / "fs-845132_13307919.mp3", 0.90, 0.40), 400, 9000)                 # drip 0.60 (ripple 0.60)
place(fol, L("drip (0.60)", fades(room(pan(dr, 0.60), 0.2, 0.12), 0.002, 0.06), -17), 0.60 - 0.025)
sp = band(rd(FS / "fs-488507_9195864.mp3", 0.0, 0.66, ch=1), 120, 3000)              # water stir 1.40, 4 dB under v2's splash
spf = fades(room(pan(sp, 0.62), 0.25, 0.14), 0.02, 0.12)
place(fol, L("water stir (1.40, ripples 1.40 and 1.60)", spf, -14), 1.40)
s1 = band(rd(FS / "fs-810878_13973196.mp3", 19.7, 1.75), 150, 6000)                  # close scrub 1.55 to 3.30, fading as we leave her
s1 = fades(room(balance(s1, 0.62), 0.25, 0.14), 0.15, 0.05) * env([(0, 0), (0.75, 0), (1.75, -30)], len(s1))
place(fol, L("scrub, close (1.55 to 3.30, fading 2.3 to 3.3)", s1, -15), 1.55)
# soft nasal exhale 1.00: synthesized (no CC0 breath file on disk; no ElevenLabs): shaped noise through two nasal formants
rng = np.random.default_rng(21); nx = int(0.42 * SR); tt = np.arange(nx) / SR
ns = rng.standard_normal(nx)
ex = band(ns, 350, 4200, 2) * 0.5 + sosfilt(butter(2, [900, 1300], "bandpass", fs=SR, output="sos"), ns) * 1.2 \
     + sosfilt(butter(2, [2100, 2700], "bandpass", fs=SR, output="sos"), ns) * 0.7
ex *= (np.sin(np.pi * np.clip(tt / 0.42, 0, 1)) ** 1.6) * (1 - 0.35 * (tt / 0.42)) * (1 + 0.12 * np.sin(2 * np.pi * 9 * tt))
place(fol, L("nasal exhale (1.00)", fades(room(pan(ex, 0.55), 0.15, 0.06), 0.03, 0.08), -17), 1.00)
fol *= env([(0, 0), (1.5, 0), (3.6, -4), (10, -4)]) * xfade_window(4.05, 4.35)
stems["foley"] += fol
bA = L("city traffic, Mummy's side", band(rd(FS / "fs-585731_3288322.mp3", 108.0, 4.5), 120, 5000), -16)
bal = np.zeros((N, 2)); place(bal, bA, 0.0)
bal *= env([(0, 0), (1.5, 0), (3.6, -4), (10, -4)]) * xfade_window(4.05, 4.35)
stems["balcony"] += bal

# ---------- Nani's earpiece: ringback twice (0.40 on, 0.20 off, 0.40 on, 2.0 off), then the call-dead click ----------
def ring(var=0.0):
    d = 1.1; t = np.arange(int(d * SR)) / SR
    on = ((t < 0.4) | ((t >= 0.6) & (t < 1.0))).astype(float)
    h = np.hanning(int(0.003 * SR)); e = np.convolve(on, h / h.sum(), "same")       # 3 ms ramps
    x = np.sin(2 * np.pi * (400 + var) * t) * (0.55 + 0.45 * np.sin(2 * np.pi * 25 * t)) * e
    x = np.tanh(2.2 * x) + 0.08 * np.tanh(2.2 * x) ** 2
    x = band(band(x, 350, 3400, 4), 600, None, 1) * 0.6 + band(x, 350, 3400, 4) * 0.4
    return room(pan(x, 0.40), 0.12, 0.04, 300, 4000, 11)
place(stems["earpiece"], L("ringback 1 (3.95, J-cut under the Amma screen)", ring(), -4), 3.95)
place(stems["earpiece"], L("ringback 2 (6.95)", ring(0.5), -3.0), 6.95)             # +1 dB: she presses the phone closer
ck = band(mono(rd(FS / "fs-498823_2769056.mp3", 0.17, 0.12, ch=1)), 500, 3400, 2)
place(stems["earpiece"], L("call-dead click (8.00)", fades(pan(ck, 0.40), 0.003, 0.03), -10), 8.00 - 0.03)
stems["earpiece"] = sq(stems["earpiece"], 8.12)

# ---------- courtyard bed from 3.95 (crossfade 4.05 to 4.35 with the dissolve) ----------
cyr = rd(FS / "fs-553079_2161107.mp3", 457.0, 12.3)
cy = L("village base (Raigarh)", band(cyr, 90, 9000), -14)
wn = band(rd(FS / "fs-865353_15375955.mp3", 0.0, 9.9), 300, 7000)
wn = L("breeze in the neem (4.05 to 13.90)", np.stack([wn[:, 0] * 0.6, wn[:, 1]], 1), -20)
wn = fades(wn, 0.3, 0.1) * env([(4.05, 0), (13.2, 0), (13.9, -40)], len(wn), 4.05)
tr = band(rd(FS / "fs-488011_4763661.mp3", 2.0, 2.7), 80, 1200)
tr = L("far tractor (4.30 to 6.90)", np.stack([tr[:, 0], tr[:, 1] * 0.55], 1), -22)
tr = fades(tr, 0.3, 0.1) * env([(4.30, 0), (5.0, 0), (6.9, -40)], len(tr), 4.30)
bed = np.zeros((N, 2)); place(bed, cy, 3.95); place(bed, wn, 4.05); place(bed, tr, 4.30)
bed = bed[:N] * xfade_window(4.05, 4.35, N, out=False)
bed *= env([(3.95, -1), (4.167, -1), (4.233, -1), (5.367, -1), (5.433, 0), (9.5, -1), (9.77, -1)] + [(10, -1)])   # medium -1; wide 0 easing to -1
bed *= env([(0, 0), (8.0, 0), (8.55, 2), (9.77, 2), (9.83, 0)])                                    # lifts 2 dB after the call dies
bed *= env([(0, 0), (9.9, 0), (10.1, -3), (13.3, -3), (13.6, 0)])                                  # ducks 3 dB under the line
bed *= env([(0, 0), (13.867, 0), (13.933, -3)])                                                    # p5 -3
bed[:, 0] *= env([(0, 0), (9.767, 0), (9.833, -2.5)])[:, 0]                                        # p4: leans right
stems["courtyard"] += bed
sparrow = band(rd(FS / "fs-628949_3311539.mp3", 1.68, 0.16), 1500, 10000)                 # one sparrow, 5.60, in the wide
place(stems["courtyard"], L("sparrow (5.60)", fades(pan(sparrow, 0.70), 0.01, 0.05), -13) * 1.0, 5.60)

# ---------- wet clay press 14.25 (a real thumb press in shot 5) ----------
cl = band(rd(FS / "fs-696021_14953219.mp3", 5.895, 0.565, ch=1), 90, 2800, 4)
r = int(0.03 * SR); cl[:r] *= np.linspace(0, 1, r)[:, None] ** 2
gv = band(rd(FS / "fs-575333_9246516.mp3", 11.60, 0.70, ch=1), 120, 3000, 4)
press = np.zeros((int(0.75 * SR), 1)); press[:len(cl)] += cl / np.abs(cl).max()
press[int(0.04 * SR):int(0.04 * SR) + len(gv)] += 10 ** (-8 / 20) * gv / np.abs(gv).max()
place(stems["foley"], L("wet clay press (14.25)", fades(pan(press, 0.5), 0.005, 0.15), -8), 14.25 - 0.015)

# ---------- bus ----------
def measure(path):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(path), "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    s = r[r.rfind("Summary:"):]
    return float(s.split("I:")[1].split("LUFS")[0]), float(s.split("Peak:")[1].split("dBFS")[0]), float(s.split("LRA:")[1].split("LU")[0])
def limit(src, dst):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-af",
                    "aresample=192000,alimiter=limit=0.8414:attack=1:release=150:asc=1:level=0:latency=1,aresample=48000",
                    "-ar", "48000", "-c:a", "pcm_s16le", str(dst)], check=True)
BUZZ_TARGET = -16.0                                   # buzz 1 momentary (reel bus raised later); the line sits 2 LU under it
gain = BUZZ_TARGET - lufs(stems["phone"][int(0.05 * SR):int(0.80 * SR)])
g = 10 ** (gain / 20)
# Nani's line: close, dry, centre-left (pan 0.45), speech levelled to -18 LUFS on the bus. nani.wav is mono 44.1 kHz.
vo = rd(MEDIA / "voice/s1/nani.wav", ch=1)
vo = sosfilt(butter(2, 70, "highpass", fs=SR, output="sos"), vo, axis=0)
sp_ = np.vstack([vo[int(0.17 * SR):int(1.35 * SR)], vo[int(1.86 * SR):int(3.57 * SR)]])
vo *= 10 ** ((-18.0 - lufs(sp_)) / 20)
place(stems["voice"], pan(vo, 0.45), 9.93)
lv["Nani line (9.93, dry close, -18 LUFS speech)"] = -2
mix = sum(v * (1 if k == "voice" else g) for k, v in stems.items())
mix[-int(0.02 * SR):] *= (np.cos(np.linspace(0, np.pi / 2, int(0.02 * SR))) ** 2)[:, None]   # hard stop 16.10
OUT.mkdir(parents=True, exist_ok=True); (OUT / "stems").mkdir(exist_ok=True)
wr(OUT / "s1-v3-premix.wav", mix); limit(OUT / "s1-v3-premix.wav", OUT / "s1-v3-mix.wav")
I, tp, lra = measure(OUT / "s1-v3-mix.wav")
for k, v in stems.items(): wr(OUT / "stems" / f"{k}.wav", v * (1 if k == "voice" else g))
for name, chain in (("s1-v3-phone.wav", "pan=mono|c0=0.5*c0+0.5*c1,highpass=f=500:p=2,lowpass=f=8000:p=2,equalizer=f=6000:t=q:w=1.5:g=4"),
                    ("s1-v3-mono.wav", "pan=mono|c0=0.5*c0+0.5*c1")):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(OUT / "s1-v3-mix.wav"), "-af", chain, str(OUT / name)], check=True)
fin = rd(OUT / "s1-v3-mix.wav")
def ms(x, a, b): return round(lufs(x[int(a * SR):int(b * SR)]), 1)
others = sum(v * g for k, v in stems.items() if k != "voice")
voc = stems["voice"]
chk = {"voice_speech_lufs_10.10_11.28": ms(voc, 10.10, 11.28), "bed_lufs_same_window": ms(others, 10.10, 11.28),
       "bed_lufs_pause_11.28_11.79": ms(others, 11.28, 11.79), "buzz1_momentary_0.05_0.80": ms(stems["phone"] * g, 0.05, 0.80),
       "zero_8.12_10.10_phone_foley_balcony_max": float(max(np.abs((stems[k] * g)[int(8.12 * SR):int(10.10 * SR)]).max() for k in ("phone", "foley", "balcony", "earpiece")))}
ep = np.abs(stems["earpiece"][:, 0] + stems["earpiece"][:, 1]); k_ = int(0.003 * SR)
envp = np.convolve(ep, np.ones(k_) / k_, "same"); on = envp > envp.max() * 0.1
edges = np.flatnonzero(np.diff(on.astype(int))) / SR
info = {"samples": len(fin), "integrated_lufs": I, "true_peak_dbtp": tp, "lra_lu": lra, "bus_gain_db": round(gain, 2),
        "prelimiter_peak_dbfs": round(20 * np.log10(np.abs(mix).max()), 2), "checks": chk,
        "ringback_edges_at_-20dB_s": [round(float(e), 3) for e in edges], "levels_rel_close_buzz_lu": lv}
(OUT / "levels.json").write_text(json.dumps(info, indent=1)); print(json.dumps(info, indent=1))
