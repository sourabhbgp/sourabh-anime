"""Reel six, S1 hook mix (the call she does not pick up), draft 1, 2026-10-21.
Scene clock 0.00 to 8.95 s (STORYBOARD-S1.md, final). No music (hook, sad quiet mode). Real CC0 recordings
(Freesound HQ previews, src/freesound/) plus two synthesized phone-network sounds (the ringback tone is a tone in
real life too). Sources, licences, times and levels: media/sound/s1/SOUND-S1.md and media/sfx/CREDITS.md.
Usage: .venv-parler/bin/python media/sfx/make/s1_mix.py   (from the reel folder or anywhere)
Writes media/sound/s1/: s1-mix.wav (final, limited), s1-premix.wav, stems/*.wav (pre-limiter, same gain),
s1-phone.wav (phone sim), s1-mono.wav, levels.json."""
import json, subprocess, wave
from pathlib import Path
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve, lfilter

M = Path(__file__).resolve().parent; SFX = M.parent; MEDIA = SFX.parent; FS = SFX / "src/freesound"
VOICE = MEDIA / "voice/s1"; OUT = MEDIA / "sound/s1"
SR = 48000; T = 8.95; N = int(round(T * SR))          # exactly 429600 samples

# ---------- helpers (pattern of reel five media/sfx/make/*.py) ----------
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
def lufs(x):                                         # ungated K-weighted loudness of a stretch
    x = x if x.ndim == 2 else x[:, None]; k = lfilter(_B2, _A2, lfilter(_B1, _A1, x, axis=0), axis=0)
    return -0.691 + 10 * np.log10((k ** 2).mean(axis=0).sum() + 1e-20)
def at(x, target): return x * 10 ** ((target - lufs(x)) / 20)
def mono(x): return x.mean(1) if x.ndim == 2 else x
def pan(x, p):                                       # p 0 = left, 0.5 = centre, 1 = right (equal power)
    x = mono(x); return np.stack([x * np.sqrt(1 - p), x * np.sqrt(p)], 1) * np.sqrt(2)
def fades(x, fi=0.005, fo=0.03):
    x = x.copy(); a, b = int(fi * SR), int(fo * SR)
    if a: x[:a] *= (np.sin(np.linspace(0, np.pi / 2, a)) ** 2)[:, None]
    if b: x[-b:] *= (np.cos(np.linspace(0, np.pi / 2, b)) ** 2)[:, None]
    return x
def place(dst, x, t):
    a = int(round(t * SR)); x = x if x.ndim == 2 else pan(x, 0.5)
    s = max(0, -a); a = max(0, a); b = min(len(dst), a + len(x) - s)
    if b > a: dst[a:b] += x[s:s + b - a]
def env(points):                                     # cosine-eased dB envelope over the scene clock
    t = np.arange(N) / SR; ts = [p[0] for p in points]; ds = [p[1] for p in points]
    out = np.empty(N); out[:] = ds[0]
    for (t0, d0), (t1, d1) in zip(points, points[1:]):
        m = (t >= t0) & (t < t1)
        if t1 > t0: u = (t[m] - t0) / (t1 - t0); out[m] = d0 + (d1 - d0) * (1 - np.cos(np.pi * u)) / 2
    out[t >= ts[-1]] = ds[-1]
    return (10 ** (out / 20))[:, None]
def room(x, rt=0.25, wet=0.12, lo=250, hi=5000, seed=7):   # short open-air tile/wall reflection, no aecho
    n = int(rt * SR); rng = np.random.default_rng(seed)
    ir = rng.standard_normal((n, 2)) * np.exp(-6.9 * np.arange(n) / n)[:, None]
    ir = band(ir, lo, hi); ir /= np.sqrt((ir ** 2).sum(0)); x = x if x.ndim == 2 else pan(x, 0.5)
    w = np.stack([fftconvolve(x[:, c], ir[:, c])[:len(x)] for c in range(2)], 1)
    return (1 - wet) * x + wet * w

# ---------- voices: the scene reference is Nani's speech ----------
REF = -23.0                                          # working level; the bus gain sets the final loudness
mummy = band(rd(VOICE / "mummy.wav", ch=1), 80, None)
nani = band(rd(VOICE / "nani.wav", ch=1), 80, None)
def speech(x, a, b): return x[int(a * SR):int(b * SR)]
nani_sp = np.concatenate([speech(nani, 0.15, 1.45), speech(nani, 1.85, 3.60)])
mummy_sp = speech(mummy, 0.05, 1.60)
g_n = 10 ** ((REF - lufs(nani_sp)) / 20); g_m = 10 ** ((REF - 1.5 - lufs(mummy_sp)) / 20)   # Mummy 1.5 LU under
stems = {k: np.zeros((N, 2)) for k in ("voice", "phone", "foley", "balcony", "courtyard")}
place(stems["voice"], fades(pan(mummy * g_m, 0.5), 0.005, 0.02), 0.20)    # close, dry, centre; 0.20 to 2.05
place(stems["voice"], fades(pan(nani * g_n, 0.5), 0.005, 0.02), 4.20)     # close, warm, dry, centre; 4.20 to 7.96
lv = {}
def L(name, x, rel):                                 # level x so its own loudness is REF + rel, note it
    lv[name] = rel; return at(x, REF + rel)

# ---------- phone (Mummy's smartphone on the tiles) ----------
# Freesound 537738 (steeltowngaming, "iPhone Vibrate on Wood Table", CC0): 0.5 s pulses at 1.00, 1.95, 2.92 s.
# A 25 % parallel tanh copy band-passed 1 to 4 kHz gives the hard-tile rattle and lets a phone speaker play it.
def buzz(a, d, semis, seed):
    x = mono(rd(FS / "fs-537738_11976230.mp3", a, d + 0.05, ch=1))
    if semis: idx = np.arange(0, len(x) - 1, 2 ** (semis / 12)); x = np.interp(idx, np.arange(len(x)), x)
    x = x[:int(d * SR)]
    sat = band(np.tanh(6 * x / (np.abs(x).max() + 1e-9)), 1000, 4000)
    x = x / (np.abs(x).max() + 1e-9) + 0.25 * sat / (np.abs(sat).max() + 1e-9)
    return fades(room(pan(x, 0.52), 0.2, 0.10), 0.004, 0.04)
b1 = L("buzz 1 (0.00)", buzz(0.98, 0.55, 0.0, 1), -7)
b2 = L("buzz 2 (1.10, under her line)", buzz(1.93, 0.55, 0.3, 2), -7)
b3 = L("buzz 3 (2.15, in the gap)", buzz(2.91, 0.35, -0.2, 3), -7)
place(stems["phone"], b1 * env([(0, 0), (0.18, 0), (0.30, -6), (1, -6)])[:len(b1)], 0.00)   # ducked 6 dB under Mummy from 0.20
place(stems["phone"], b2 * 10 ** (-6 / 20), 1.10)
place(stems["phone"], b3, 2.15)

# Nani's side: the ringback heard from her keypad phone's earpiece at her right ear (slightly picture-left).
# Synthesized: the Indian ringback is 400 Hz modulated by 25 Hz, 0.4 on, 0.2 off, 0.4 on. Earpiece: a small
# band-passed speaker with a little distortion (harmonics so a phone speaker keeps it), a touch of courtyard air.
def ring():
    d = 1.0; t = np.arange(int(d * SR)) / SR
    on = ((t < 0.4) | ((t >= 0.6) & (t < 1.0))).astype(float)
    e = np.convolve(on, np.hanning(int(0.012 * SR)) / (np.hanning(int(0.012 * SR)).sum()), "same")
    x = np.sin(2 * np.pi * 400 * t) * (0.55 + 0.45 * np.sin(2 * np.pi * 25 * t)) * e
    x = np.tanh(2.2 * x) + 0.08 * np.tanh(2.2 * x) ** 2
    x = band(band(x, 350, 3400, 4), 600, None, 1) * 0.6 + band(x, 350, 3400, 4) * 0.4
    return room(pan(x, 0.42), 0.18, 0.08, 300, 4000, 11)
rg = L("ringback (2.50 to 2.90, 3.10 to 3.50)", ring(), -19)
place(stems["phone"], rg, 2.50)
# call-end click from the same earpiece: Freesound 498823 (dkcu, "phone call click off", CC0), event 0.18 to 0.27 s
ck = mono(rd(FS / "fs-498823_2769056.mp3", 0.17, 0.12, ch=1)); ck = band(ck, 500, 3400, 2)
place(stems["phone"], L("call-end click (3.80)", fades(pan(ck, 0.42), 0.003, 0.03), -24), 3.80 - 0.03)

# ---------- balcony foley (close, a short tile reflection) ----------
# lapping: Freesound 431627 (Daen23, "Water, Gentle Movement", CC0), file 3.0 s on; top cut 3.5 kHz so its small
# plops stay soft under her line (draft 1 used the bowl file 842637 here: drip transients read as clicks)
lap = rd(FS / "fs-431627_2363418.mp3", 3.0, 2.75, ch=1)
lap = L("bucket lapping, small", room(pan(band(lap, 150, 3500), 0.32), 0.25, 0.12), -29)
place(stems["foley"], fades(lap, 0.02, 0.08) * env([(0, 0), (2.05, 0), (2.15, -3), (2.75, -3)])[:len(lap)], 0.0)
# drips on the tile beside the phone: Freesound 845132 (AardsReal, "4 Small Splashes", CC0), two smallest events
for k, (a, d, t) in enumerate([(0.90, 0.40, 0.62), (3.35, 0.30, 1.42)]):
    dr = band(rd(FS / "fs-845132_13307919.mp3", a, d), 400, 10000)
    place(stems["foley"], L(f"drip {k + 1} ({t})", fades(room(pan(dr, 0.5 + 0.03 * k), 0.2, 0.12), 0.002, 0.06), -24), t - 0.025)
# hands into the bucket: Freesound 488507 (03Thib, "splash.wav", CC0), whole file 0.66 s, picture-left
sp = band(rd(FS / "fs-488507_9195864.mp3", 0.0, 0.66, ch=1), 120, None)
place(stems["foley"], L("hands into water (2.12)", fades(room(pan(sp, 0.32), 0.25, 0.12), 0.002, 0.12), -12), 2.12)
# hands moving under the water after the splash (same bowl file, 8.0 s on), to the cut
hw = rd(FS / "fs-842637_6775466.mp3", 8.0, 0.55, ch=1)
place(stems["foley"], L("hands under water (2.20 to 2.70)", fades(room(pan(band(hw, 150, 9000), 0.33), 0.25, 0.12), 0.06, 0.10), -22), 2.20)

# ---------- balcony bed: far city traffic (Freesound 585731 seventhsamurai "Ext Mumbai City Traffic Ambience", CC0) ----
# file 112.0 s on (AST 3 s window: traffic 0.42, horn, beep, speech, music all at most 0.03), top cut 5 kHz (far, high floor), runs to 2.85 (crossfade)
bal = band(rd(FS / "fs-585731_3288322.mp3", 112.0, 2.9), 120, 5000)
bal = L("balcony traffic wash", bal, -31)
bal = bal * env([(0, 0), (2.05, 0), (2.35, 5), (2.9, 5)])[:len(bal)]             # opens 5 dB on the wide (2.10)
xo = np.zeros(N); a, b = int(2.45 * SR), int(2.85 * SR); xo[:a] = 1; xo[a:b] = np.cos(np.linspace(0, np.pi / 2, b - a))
place(stems["balcony"], bal * xo[:len(bal), None], 0.0)

# ---------- courtyard bed (Nani's village, early afternoon) ----------
xi = np.zeros(N); xi[a:b] = np.sin(np.linspace(0, np.pi / 2, b - a)); xi[b:] = 1    # equal power across the cut
cy_env = env([(2.45, 0), (3.80, 0), (4.05, 2), (4.15, 2), (4.32, -3), (7.96, -3), (8.25, 0), (8.95, 0)])
# base: Freesound 553079 (kalhan, "Raigarh Village Early Afternoon", CC0), file 457.0 s on (birds, no speech by AST)
NC = N - int(2.45 * SR)                              # courtyard samples, 2.45 to the end
cy = band(rd(FS / "fs-553079_2161107.mp3", 457.0, 6.6), 90, 9000)[:NC]
cy = L("village afternoon base (Raigarh)", cy, -27)
# wind in the neem (picture-right): Freesound 865353 (Valerie-Vivegnis, "Wind in Tree Leaves", CC0), file 0.0 s on
wn = band(rd(FS / "fs-865353_15375955.mp3", 0.0, 6.6), 300, 7000)[:NC]
wn = L("wind in neem leaves", np.stack([wn[:, 0] * 0.6, wn[:, 1] * 1.0], 1), -33)
# far tractor, picture-left, fading out from 2.9: Freesound 488011 (BenDrain, "Tractor_Drive_Distant_01", CC0), 2.0 s on
tr = band(rd(FS / "fs-488011_4763661.mp3", 2.0, 6.6), 80, 1200)[:NC]
tr = L("far tractor", np.stack([tr[:, 0], tr[:, 1] * 0.55], 1), -34)
tr *= env([(2.45, 0), (2.9, 0), (5.2, -40)])[int(2.45 * SR):int(2.45 * SR) + len(tr)]
bed = cy + wn + tr
place(stems["courtyard"], bed * cy_env[int(2.45 * SR):int(2.45 * SR) + len(bed)] * xi[int(2.45 * SR):int(2.45 * SR) + len(bed), None], 2.45)
# one sparrow chirp in Nani's pause (her file 1.45 to 1.85 = scene 5.65 to 6.05), picture-right:
# Freesound 628949 (Kimskell, "Sparrows01.wav", CC0), one chirp file 5.90 to 6.06 s
ch_ = band(rd(FS / "fs-628949_3311539.mp3", 5.90, 0.17), 1500, 10000)
place(stems["courtyard"], L("sparrow chirp (pause, about 5.8)", fades(pan(ch_, 0.66), 0.01, 0.05), -24), 5.76)

# ---------- courtyard foley: the thumb ----------
# wet clay press: Freesound 696021 (Funky_Audio, "clay subtle movements and plops", CC0), file 5.86 to 6.10 s
cl = band(rd(FS / "fs-696021_14953219.mp3", 5.86, 0.24, ch=1), 90, 4500)          # soft, gentle: top cut 4.5 kHz
place(stems["foley"], L("wet clay thumb press (8.00)", fades(pan(cl, 0.5), 0.01, 0.08), -14), 8.00 - 0.04)   # plop onset (file 5.90) on the cut
# jute sack rustle as her weight shifts: Freesound 517849 (mf_gloom, "TELV 152 Burlap Bag Rustles", CC0), 2.1 s on
ju = band(rd(FS / "fs-517849_11074083.mp3", 2.1, 0.45), 200, 6000)
place(stems["foley"], L("jute sack rustle (8.08)", fades(pan(mono(ju), 0.40), 0.03, 0.15), -26), 8.08)

# ---------- bus ----------
pre = sum(stems.values())
pre[-int(0.02 * SR):] *= (np.cos(np.linspace(0, np.pi / 2, int(0.02 * SR))) ** 2)[:, None]   # hard stop at 8.95 (20 ms)
OUT.mkdir(parents=True, exist_ok=True); (OUT / "stems").mkdir(exist_ok=True)
def integrated(path):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(path), "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    s = r[r.rfind("Summary:"):]
    I = float(s.split("I:")[1].split("LUFS")[0]); tp = float(s.split("Peak:")[1].split("dBFS")[0]); return I, tp
def limit(src, dst):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-af",
                    "aresample=192000,alimiter=limit=0.8035:attack=1:release=150:asc=1:level=0:latency=1,aresample=48000",
                    "-ar", "48000", "-c:a", "pcm_s16le", str(dst)], check=True)
gain = 0.0
for it in range(4):                                  # bus gain so the limited mix lands on -14 LUFS integrated
    g = 10 ** (gain / 20)
    wr(OUT / "s1-premix.wav", pre * g); limit(OUT / "s1-premix.wav", OUT / "s1-mix.wav")
    I, tp = integrated(OUT / "s1-mix.wav")
    if abs(I + 14.0) < 0.1: break
    gain += -14.0 - I
g = 10 ** (gain / 20)
for k, v in stems.items(): wr(OUT / "stems" / f"{k}.wav", v * g)
pk = 20 * np.log10(np.abs(pre * g).max())
for name, chain in (("s1-phone.wav", "pan=mono|c0=0.5*c0+0.5*c1,highpass=f=500:p=2,lowpass=f=8000:p=2,equalizer=f=6000:t=q:w=1.5:g=4"),
                    ("s1-mono.wav", "pan=mono|c0=0.5*c0+0.5*c1")):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(OUT / "s1-mix.wav"), "-af", chain, str(OUT / name)], check=True)
mix = rd(OUT / "s1-mix.wav")
info = {"samples": len(mix), "seconds": len(mix) / SR, "integrated_lufs": I, "true_peak_dbtp": tp,
        "prelimiter_peak_dbfs": round(pk, 2), "bus_gain_db": round(gain, 2),
        "levels_rel_nani_speech_lu": lv, "mummy_rel_nani_lu": -1.5}
(OUT / "levels.json").write_text(json.dumps(info, indent=1))
print(json.dumps(info, indent=1))
