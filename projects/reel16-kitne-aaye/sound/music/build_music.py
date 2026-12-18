"""Reel 16, hook + scene 1: background music, three options. Run from sound/music:
uv run --no-project --python 3.12 --with numpy,scipy,soundfile,pyloudnorm,pedalboard python build_music.py [1 2 3] [--test-shift 1.0 (writes to --out, default .)] [--out DIR]
Reads cues.json only. Voices, effects and room are the round 2/3 stems; the old piano stem is left out. The hook (0 to 4.00) is copied bit for bit."""
import json, subprocess, sys, os
import numpy as np, soundfile as sf, pyloudnorm as pl
from scipy.signal import butter, sosfilt, sosfiltfilt, fftconvolve
from scipy.ndimage import gaussian_filter1d
SR = 48000; CEIL = -1.9; db = lambda g: 10 ** (np.asarray(g) / 20); R2, R3 = "../s1/stems-r2/", "../s1/stems-r3/"
A = sys.argv[1:]; opt = lambda k, d: A[A.index(k) + 1] if k in A else d
C = json.load(open("cues.json")); S = float(opt("--test-shift", C["shift_s"])); OUT = opt("--out", "."); AT, T0 = C["shift_at"], C["scene_start"]
END = C["scene_end"] + S; TAIL = C["music_tail_s"]; NE = round((END - T0) * SR); NT = round((END + TAIL - T0) * SR)
mv = lambda t: t + S if t > AT else t; smp = lambda t: int(round((t - T0) * SR))           # film time of r4 -> film time now
rd = lambda p: sf.read(p, always_2d=True)[0]
def fit(x, n): return np.vstack([x[:n], np.zeros((max(0, n - len(x)), x.shape[1]))])
def moved(x, n):                                            # an event stem: silence of S seconds goes in at shift_at
    k = smp(AT); return fit(np.vstack([x[:k], np.zeros((round(S * SR), 2)), x[k:]]) if S else x, n)
# ---- everything but the music, exactly as in round 3
def rest(n=NE):
    ev = [f[:-4] for f in sorted(os.listdir(R2)) if f.endswith(".wav") and f[:-4] not in ("piano", "hall", "street", "voice", "buzz-tail")]
    v = rd("src/voice-r2-float.wav"); k = smp(25.50); v[k:] = 0; v = v + rd(R3 + "last-1.wav")       # the float copy of round 2's voice (its 24-bit stem clips one peak at 15.6); his last line is round 3's take
    return moved(v, n), moved(sum(rd(R2 + e + ".wav") for e in ev), n) + fit(rd(R2 + "buzz-tail.wav"), n), fit(rd(R2 + "hall.wav") + rd(R2 + "street.wav"), n)
def limit(x):
    p = subprocess.run(["ffmpeg", "-v", "error", "-f", "f64le", "-ar", str(SR), "-ac", "2", "-i", "-", "-af", f"aresample=192000,alimiter=limit={db(CEIL)}:attack=1:release=150:asc=1:level=0:latency=1,aresample={SR}", "-f", "f64le", "-"], input=x.astype("<f8").tobytes(), capture_output=True, check=True).stdout
    return fit(np.frombuffer(p, "<f8").reshape(-1, 2), len(x))
# ---- loudness over time, K-weighted
def kw(x):
    y = x.copy()
    for f in pl.Meter(SR)._filters.values():
        from scipy.signal import lfilter; y = lfilter(f.b, f.a, y, axis=0) * f.passband_gain
    return y
def loud(x, sec):                                           # LUFS-like curve, 100 values a second, Gaussian window of about `sec`
    p = (kw(x) ** 2).sum(1); n = len(p) // 480; p = p[:n * 480].reshape(n, 480).mean(1); return -0.691 + 10 * np.log10(gaussian_filter1d(p, sec * 100 / 2.5, mode="nearest") + 1e-10)
up = lambda c, n: np.interp(np.arange(n) / SR, (np.arange(len(c)) + .5) / 100, c)
def hp(x, f): return sosfiltfilt(butter(2, f, "high", fs=SR, output="sos"), x, axis=0)
def src(f, a, b, tempo=1.0):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ss", f"{a:.5f}", "-to", f"{b:.5f}", "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    x = np.frombuffer(r, np.float32).reshape(-1, 2)
    if tempo != 1:                                          # Rubber Band, pitch kept; only used when shift_s is not 0
        from pedalboard import time_stretch; x = time_stretch(x.T.copy(), SR, stretch_factor=tempo, high_quality=True).T
    return x.astype(float)
def attack(f, t):                                           # exact start of the note near t
    x = src(f, t - .20, t + .25).mean(1); x = sosfilt(butter(2, 300, "high", fs=SR, output="sos"), x); e = np.convolve(x ** 2, np.ones(240) / 240, "same")[::48]
    d = np.log(e[10:] + 1e-9) - np.log(e[:-10] + 1e-9); w = np.exp(-.5 * ((np.arange(len(d)) / 1000 - .195) / .07) ** 2); return t - .20 + (int(np.argmax(np.maximum(d, 0) * w)) + 3) / 1000
def music(o):
    f = o["file"]; G = o["segments"]; PRE = .012; y = np.zeros((NT + SR, 2)); log = []
    at = [attack(f, g["src"]) for g in G]
    for i, g in enumerate(G):
        st = mv(g["film"]) if i else g["film"]; last = i == len(G) - 1; en = END + TAIL + .5 if last else mv(G[i + 1]["film"]); want = en - st; xf = g["xf"]; nx = 0 if last else G[i + 1]["xf"]
        have = want - (S if i == 0 else 0); tempo = have / want                            # a longer opening is played slower, never looped
        a0 = at[i] - PRE - (xf if i else 0); x = src(f, a0, at[i] - PRE + (have if last else have), tempo)
        n = round((want + (xf if i else 0)) * SR); x = fit(x, n); k = max(int(xf * SR), 96); q = np.linspace(0, np.pi / 2, k)[:, None]; x[:k] *= np.sin(q) if i else np.linspace(0, 1, k)[:, None] ** .5
        if not last: k = int(nx * SR); q = np.linspace(0, np.pi / 2, k)[:, None]; x[-k:] *= np.cos(q)
        p = round((st - PRE - (xf if i else 0) - T0) * SR) if i else 0; y[p:p + n] += x[:len(y) - p]; log.append((round(at[i], 3), st, round(tempo, 3)))
    y = hp(y, o["highpass"]); h = sosfiltfilt(butter(1, 400, "high", fs=SR, output="sos"), y, axis=0); y = y + h * (db(o["tilt_dB"]) - 1)
    if o["comp"] > 1:                                       # soft, slow levelling of single loud notes
        L = loud(y, .12); m = np.median(L[:2500]); y = y * db(-np.maximum(up(gaussian_filter1d(L, 3), len(y)) - m, 0) * (1 - 1 / o["comp"]))[:, None]
    if o["reverb_dB"] is not None:
        t = np.arange(int(2.6 * SR)) / SR; r = np.random.default_rng(16).normal(0, 1, (len(t), 2)) * np.exp(-6.91 * t / 2.0)[:, None]; r[:int(.018 * SR)] = 0
        r = sosfilt(butter(1, 3800, "low", fs=SR, output="sos"), sosfilt(butter(2, 180, "high", fs=SR, output="sos"), r, axis=0), axis=0); r /= np.sqrt((r ** 2).sum(0))
        y = y + np.stack([fftconvolve(y[:, c], r[:, c])[:len(y)] for c in (0, 1)], 1) * db(o["reverb_dB"])
    return y[:NT], log
def ride(y, V, o):
    t, g = zip(*C["level"]); tg = np.interp(np.arange(NT // 480) / 100 + T0, [mv(a) for a in t], g); q = o["trim"] or [[0, 0]]; tg = tg + np.interp(np.arange(len(tg)) / 100 + T0, [mv(a) for a, _ in q], [w for _, w in q]); tg = gaussian_filter1d(tg, 25, mode="nearest")
    L = loud(y, o["level_s"])[:len(tg)]; z = y * db(up(V + tg - L, NT))[:, None]
    for _ in range(2):                                      # settle on the target with the curve the checks use (1.5 s)
        z = z * db(up(gaussian_filter1d((V + tg - loud(z, 1.5)[:len(tg)]), 90, mode="nearest") * .8, NT))[:, None]
    e = np.ones(NT); k = int(1.2 * SR); e[-k:] = np.cos(np.linspace(0, np.pi / 2, k)) ** 2; return z * e[:, None]
if __name__ == "__main__":
    v, fx, bed = rest(); V = pl.Meter(SR).integrated_loudness(v); hook = sf.read("../s1/hook-plus-s1-r3.wav", dtype="int32")[0][:round(T0 * SR)]
    if S == 0:                                              # proof that the rest is round 3: put the old piano back and compare
        d = limit(v + fx + bed + rd(R2 + "piano.wav")[:NE]) - rd("../s1/s1-r3.wav"); print("rest + old piano against round 3, largest difference %.1f dB" % (20 * np.log10(np.abs(d).max() + 1e-9)))
    print("voice level", round(V, 2), "LUFS"); os.makedirs(f"{OUT}/stems", exist_ok=True)
    sf.write(f"{OUT}/stems/voice.wav", v, SR, subtype="PCM_24"); sf.write(f"{OUT}/stems/effects.wav", fx, SR, subtype="PCM_24"); sf.write(f"{OUT}/stems/room.wav", bed, SR, subtype="PCM_24")
    for k in [a for a in A if a in C["options"]] or list(C["options"]):
        y, log = music(C["options"][k]); z = ride(y, V, C["options"][k]); mix = v + fx + bed + z[:NE]; out = limit(mix)
        print("option", k, "joins (file s, film s, tempo)", log, "| peak before limiter %.1f" % (20 * np.log10(np.abs(mix).max())))
        s = (np.round(np.clip(out, -1, 1 - 2 ** -23) * 2 ** 23) * 256).astype(np.int32)
        sf.write(f"{OUT}/opt-{k}.wav", np.vstack([hook, s]), SR, subtype="PCM_24"); sf.write(f"{OUT}/stems/music-{k}-with-tail.wav", z, SR, subtype="PCM_24")
