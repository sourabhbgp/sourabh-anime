#!/usr/bin/env python3
"""Scene 4 peak audition (2026-11-05): an audio MOCK from the tablet at her lips to the end of Scene 4, one per music candidate
plus one with no music. NOT the final mix: no picture exists, nothing here is written into Scenes 1 and 2 files.

Same world as audio-s1-test/mix_s1test.py: helpers copied, A = -13.4, bedroom IR, Mummy's chain (hp 100, treble +2 at 1200, wet 16 under,
pan -0.1), music M/S width 0.7, 4x limiter at -2.4 dBFS. One difference on purpose: voices go in by FILE START at the director's time
(the word times in DIRECTOR-S4 are start + the offsets in media/voice/s4/NOTES.md), not by speech onset.
Writes media/voice/s4/audition/<letter>.m4a and audio-s4/audition-measures.json.
Run: .venv-voice/bin/python projects/everyday-ai-totli-zabaan-hi/audio-s4/mock_s4.py
"""
import json, os, re, subprocess, tempfile
import numpy as np, soundfile as sf
from scipy import signal

SR = 48000; A = -13.4
HERE = os.path.dirname(os.path.abspath(__file__)); PROJ = os.path.dirname(HERE)
OUT = os.path.join(PROJ, "media/voice/s4/audition"); os.makedirs(OUT, exist_ok=True)
T0, T1 = 70.90, 97.70            # film times of the mock
DUR = T1 - T0; N = int(round(DUR * SR)); T = np.arange(N) / SR + T0
V4 = "media/voice/s4/picks/"; V3 = "media/voice/s3/picks/"

# ---- times from DIRECTOR-S4 section 8 (film = 49.90 + t, director plan v3: Scene 4 ends 97.10)
LINES = [("cry1", V4 + "mummy-s4-cry1.wav", 75.80), ("cry2", V4 + "mummy-s4-cry2.wav", 81.95), ("word", V4 + "mummy-s4-word.wav", 86.51)]
# non-words: (id, file, file start, momentary max vs A). Which pick goes where is my call from NOTES.md; he hears and changes it.
BREATHS = [("swallow-a", V4 + "mummy-s4-swallow-4.wav", 73.00, -15), ("swallow-b", V4 + "mummy-s4-swallow-2.wav", 73.68, -19), ("swallow-c", V4 + "mummy-s4-swallow-3.wav", 73.92, -16),
           ("sob-a", V4 + "mummy-s4-sob-2.wav", 74.75, -12), ("sob-b", V4 + "mummy-s4-sob-4.wav", 75.35, -14),
           ("gather", V3 + "mummy-breath-2-inhale-K1.wav", 81.22, -12), ("onemore", V4 + "mummy-s4-sob-5.wav", 85.80, -13), ("smile", V4 + "mummy-s4-smile-breath-6.wav", 91.95, -17)]

CAND = {
 "A": dict(name="In This Moment, later part", by="Scott Buckley", file="media/music/candidates/in-this-moment.mp3", start=160.0,
           credit='Music: "In This Moment" by Scott Buckley, released under CC-BY 4.0. www.scottbuckley.com.au'),
 "B": dict(name="Wounded", by="Kevin MacLeod", file="music/tracks/main-wounded.m4a", start=119.0, ret_skip=1.4, ret_ceil=-20.5,   # the return skips 1.4 s inside the silence: a root C major sits at its start
           credit='Music: "Wounded" by Kevin MacLeod (incompetech.com). Licensed under Creative Commons: By Attribution 4.0 (creativecommons.org/licenses/by/4.0)'),
 "C": dict(name="Echoes", by="Scott Buckley", file="music/tracks/main-echoes.m4a", start=163.0,
           credit='Music: "Echoes" by Scott Buckley, released under CC-BY 4.0. www.scottbuckley.com.au'),
 "D": dict(name="She Moved Mountains", by="Scott Buckley", file="music/v3/tracks/sb-she-moved-mountains.mp3", start=158.0,
           credit='Music: "She Moved Mountains" by Scott Buckley, released under CC-BY 4.0. www.scottbuckley.com.au'),
}
CRY_TARGET = -19.0     # music under the cries, integrated, vs A: voice sits at A-2, so about 17 dB under
RET_TARGET = -19.0     # music on the smile, 93.4 to 95.6, vs A: soft, under what the reach reached in Scene 2 (A-9.5)
# drawn envelope in dB, shared by all four. "Ring out": the thinning starts under cry 2's last "bai" so the last note decays into the word.
ENV = [(74.59, -100), (74.60, -60), (76.10, -5), (77.5, 0), (84.1, 0), (85.7, -6), (86.25, -24), (86.5, -60), (86.51, -100),
       (91.39, -100), (91.40, -60), (93.40, 0), (95.6, 0), (97.0, -30), (97.1, -60), (97.11, -100)]

# ---- helpers (from mix_s1test.py)
def rd(path):
    x, sr = sf.read(os.path.join(PROJ, path), dtype="float64", always_2d=True); assert sr == SR, path; return x
def ff(x, chain):
    with tempfile.TemporaryDirectory() as d:
        sf.write(f"{d}/i.wav", x, SR, subtype="FLOAT")
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", f"{d}/i.wav", "-af", chain, "-c:a", "pcm_f32le", f"{d}/o.wav"], check=True)
        y, _ = sf.read(f"{d}/o.wav", dtype="float64", always_2d=True)
    y = y[:len(x)] if len(y) >= len(x) else np.pad(y, ((0, len(x) - len(y)), (0, 0)))
    return y[:, 0] if x.ndim == 1 else y
def butter(x, f, kind, order=2): return signal.sosfilt(signal.butter(order, f, kind, fs=SR, output="sos"), x, axis=0)
def make_ir(rt, pre_ms, seed):
    n = int(SR * (pre_ms / 1000 + rt * 1.2)); t = np.arange(n) / SR; rng = np.random.default_rng(seed)
    tail = np.convolve(rng.standard_normal(n) * 10 ** (-3 * t / rt), np.ones(4) / 4, "same")
    ir = np.zeros(n); p = int(pre_ms / 1000 * SR); ir[p:] = tail[:n - p] * 0.35
    for dd, g in [(0.007, .5), (0.011, .4), (0.017, .3), (0.023, .25)]: ir[p + int(dd * SR)] += g
    return ir / np.abs(ir).max() * 0.9
IR = np.stack([make_ir(0.4, 6, 7), make_ir(0.4, 6, 11)], 1)
def pan(m, p):
    th = (p + 1) * np.pi / 4; return np.stack([m * np.cos(th), m * np.sin(th)], 1)
def width(st, w):
    m = (st[:, 0] + st[:, 1]) / 2; s = (st[:, 0] - st[:, 1]) / 2 * w; return np.stack([m + s, m - s], 1)
def place(x, t):
    i = int(round((t - T0) * SR)); y = np.zeros((N,) + x.shape[1:]); a, b = max(i, 0), min(i + len(x), N)
    if b > a: y[a:b] = x[a - i:b - i]
    return y
def edge(x, f=0.005):
    x = x.copy(); a = int(f * SR); r = np.sin(np.linspace(0, np.pi / 2, a)) ** 2; x[:a] *= r; x[-a:] *= r[::-1]; return x
def env(knots):
    k = sorted(knots); y = np.full(N, float(k[0][1]))
    for (t0, d0), (t1, d1) in zip(k, k[1:]):
        m = (T >= t0) & (T < t1)
        if m.any(): y[m] = d0 + (d1 - d0) * (1 - np.cos(np.pi * (T[m] - t0) / (t1 - t0))) / 2
    y[T >= k[-1][0]] = k[-1][1]; return y
def db2(g): return 10 ** (np.asarray(g) / 20)
KB1, KA1 = [1.53512485958697, -2.69169618940638, 1.19839281085285], [1, -1.69065929318241, 0.73248077421585]
KB2, KA2 = [1.0, -2.0, 1.0], [1, -1.99004745483398, 0.99007225036621]
def kpow(x):
    x = x if x.ndim > 1 else x[:, None]
    return (signal.lfilter(KB2, KA2, signal.lfilter(KB1, KA1, x, axis=0), axis=0) ** 2).sum(1)
def blocks(x, a, b, win=0.4, hop=0.1):
    p = kpow(x); c = np.concatenate([[0], np.cumsum(p)]); w = int(win * SR); h = int(hop * SR)
    st = np.arange(int(a * SR), max(int(b * SR) - w, int(a * SR)) + 1, h); st = st[st + w <= len(p)]
    return (c[st + w] - c[st]) / w
def lufs_i(x, a=0.0, b=None):
    b = len(x) / SR if b is None else b; pw = blocks(x, a, b); pw = pw[-0.691 + 10 * np.log10(pw + 1e-30) > -70]
    if not len(pw): return -99.0
    rel = -0.691 + 10 * np.log10(pw.mean()) - 10; pw = pw[-0.691 + 10 * np.log10(pw) > rel]
    return float(-0.691 + 10 * np.log10(pw.mean()))
def lufs_m(x, a=0.0, b=None, win=0.4):
    b = len(x) / SR if b is None else b; pw = blocks(x, a, b, win, 0.01)
    return float(-0.691 + 10 * np.log10(pw.max() + 1e-30)) if len(pw) else -99.0
def F(x, a, b, fn=lufs_i, **k): return fn(x, a - T0, b - T0, **k)   # measure by film time
def chain(m):
    m = ff(m, "treble=g=2:f=1200:t=s:w=0.7"); return butter(m, 100, "high")
def room(m, under):
    d = pan(m, -0.1); wet = np.stack([signal.fftconvolve(m, IR[:, c])[:len(m)] for c in (0, 1)], 1)
    return d + wet * db2(lufs_i(d) - under - lufs_i(wet))

# ---- voices. One gain from Scene 1's "Be.. be.. bai.. bai.." at A-2: the picks were levelled to it (NOTES), so they keep their relation.
m1 = chain(rd("media/voice/hook-v3/picks/mummy-W62c-be-P2d-bai.wav")[:, 0]); G = A - 2.0 - lufs_i(pan(m1, -0.1))
vbus = np.zeros((N, 2)); spans = {}
for k, f, t in LINES:
    m = chain(edge(rd(f)[:, 0])); y = room(place(m, t), 16) * db2(G + (2.0 if k == "cry1" else 0.0)); vbus += y; spans[k] = (t, t + len(m) / SR)   # cry 1 reads 6 LU under cry 2: +2 keeps the climb but keeps her heard
    print(k, "peak", round(20 * np.log10(np.abs(y).max()), 1))
for k, f, t, lev in BREATHS:
    m = chain(edge(rd(f)[:, 0])); y = room(place(m, t), 16); y = y * db2(A + lev - lufs_m(y)); vbus += y
    print(k, "peak", round(20 * np.log10(np.abs(y).max()), 1))

# ---- room: the fan and the night behind the closed window, both unlooped cuts, the same for every mock
fan = butter(rd("media/sfx/s4-s5/fan-air-s4s5.wav")[:, 0], 5000, "low")[int((T0 - 49.9) * SR):][:N]
rng = np.random.default_rng(5); t = T0; k = []
while t < T1 + 4: k.append((t, float(rng.uniform(-1, 1) * 1.2))); t += rng.uniform(2.5, 4.0)
fanst = pan(fan, 0.0); fanst = fanst * db2(A - 33 - lufs_i(fanst)) * db2(env(k))[:, None]
ng = rd("media/sfx/s4-s5/amb-night-s4s5.wav"); ng = ng[int((T0 - 53.0) * SR):][:N]
ng = np.pad(ng, ((0, N - len(ng)), (0, 0))); ng = butter(butter(ng, 2500, "low"), 200, "high")
wetn = np.stack([signal.fftconvolve(ng.mean(1), IR[:, c])[:N] for c in (0, 1)], 1); ng = ng + wetn * db2(lufs_i(ng) - 12 - lufs_i(wetn)); ng = ng * db2(A - 41 - lufs_i(ng))
rbus = fanst + ng
endk = db2(env([(0, 0), (T1 - 0.1, 0), (T1, -60)]))[:, None]

# ---- bus
def bus(pre):
    lim = 10 ** (-2.4 / 20); ch = f"aresample={SR * 4},alimiter=limit={lim:.4f}:attack=1:release=150:asc=1:level=0,aresample={SR}"
    pad = np.pad(pre, ((0, SR // 10), (0, 0))); post = ff(pad, ch)
    lag = int(np.argmax(signal.correlate(post[:SR, 0], pad[:SR, 0], "full", "fft")) - (SR - 1))
    return post[max(lag, 0):max(lag, 0) + N]
PH = "pan=mono|c0=0.5*c0+0.5*c1,highpass=f=500:p=2,lowpass=f=8000:p=2,equalizer=f=6000:t=q:w=1.5:g=4"
def ebur(p):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", p, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", r)[-1]), float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", r)[-1])

def music(c):
    with tempfile.TemporaryDirectory() as d:
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", str(c["start"]), "-t", str(T1 - 74.6 + 1), "-i", os.path.join(PROJ, c["file"]), "-ac", "2", "-ar", str(SR), "-c:a", "pcm_f32le", f"{d}/m.wav"], check=True)
        x, _ = sf.read(f"{d}/m.wav", dtype="float64", always_2d=True)
    x = place(width(x, 0.7), 74.6)
    cry = x * db2(A + CRY_TARGET - F(x, 77.5, 84.1))             # the cries' calibration
    x2 = np.roll(x, -int(c.get("ret_skip", 0) * SR), axis=0)
    ret = x2 * db2(A + RET_TARGET - F(x2, 93.4, 95.6))             # the smile's own: the two never sound together, silence lies between
    u = np.clip((T - 86.5) / 0.01, 0, 1)[:, None]
    y = cry * (1 - u) + ret * u; e = env(ENV)
    # a drawn ride, only downward: the track's own swells may not come within 16 dB of cry 1 or 17 dB of cry 2 (sound-mix: 15 to 18 under speech)
    w = int(1.0 * SR); p = np.convolve(kpow(y * db2(e)[:, None]), np.ones(w) / w, "same"); lev = -0.691 + 10 * np.log10(p + 1e-20)
    ceil = np.where(T < 81.35, A - 5.0 - 16, A - 0.5 - 17); ride = np.minimum(0.0, ceil - lev); ride[(T < 75.5) | ((T > 86.25) & (T < 91.4))] = 0
    ride[T >= 91.4] = np.minimum(0.0, (A + c.get("ret_ceil", -18.0)) - lev[T >= 91.4])   # and nothing rises on the smile
    k = int(1.2 * SR); h = np.hanning(k); ride = np.minimum(ride, 0); ride = -np.maximum.reduce([np.roll(-ride, s) for s in range(-k // 2, k // 2, k // 8)]); ride = np.convolve(ride, h / h.sum(), "same")
    return y * db2(np.where(e <= -99, -400, e + ride))[:, None]

# her stop bursts run 2.4 dB over the ceiling: tame them on the voice stem, never on the bus (sound-mix)
def stem_cap(y, dbfs):
    lim = 10 ** (dbfs / 20); ch = f"aresample={SR * 4},alimiter=limit={lim:.4f}:attack=1:release=40:asc=0:level=0,aresample={SR}"
    pad = np.pad(y, ((0, SR // 10), (0, 0))); post = ff(pad, ch)
    lag = int(np.argmax(signal.correlate(post[int(5 * SR):int(6 * SR), 0], pad[int(5 * SR):int(6 * SR), 0], "full", "fft")) - (SR - 1))
    return post[max(lag, 0):max(lag, 0) + N]
vbus = stem_cap(vbus, -3.5)
meas = {}
for L in ["V"] + list(CAND):
    mb = np.zeros((N, 2)) if L == "V" else music(CAND[L])
    pre = (vbus + rbus + mb) * endk; mix = bus(pre)
    print(L, "pre", round(float(20 * np.log10(np.abs(pre).max())), 2), "post", round(float(20 * np.log10(np.abs(mix).max())), 2), "at", round(float(T[np.abs(mix).max(1).argmax()]), 3))
    wav = os.path.join(OUT, f"{L}.wav"); sf.write(wav, mix.astype(np.float32), SR, subtype="PCM_24")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", wav, "-c:a", "aac", "-b:a", "192k", os.path.join(OUT, f"{L}.m4a")], check=True); os.remove(wav)
    I, tp = ebur(os.path.join(OUT, f"{L}.m4a"))
    q = dict(I=I, tp_aac=tp, pre_peak=round(float(20 * np.log10(np.abs(pre).max())), 1), pre_peak_at=round(float(T[np.abs(pre).max(1).argmax()]), 2))
    for k in ("cry1", "cry2", "word"):
        a, b = spans[k]; q[f"{k}_voice"] = round(F(vbus, a, b) - A, 1)
    if L != "V":
        ph_v, ph_r = ff(vbus, PH), ff(rbus + mb, PH)
        for k in ("cry1", "cry2"):
            a, b = spans[k]; q[f"{k}_over_music"] = round(F(vbus, a, b) - F(mb, a, b), 1); q[f"{k}_over_rest_phone"] = round(F(ph_v, a, b) - F(ph_r, a, b), 1)
            q[f"{k}_music_peak"] = round(F(mb, a, b, lufs_m) - A, 1)
        q["music_under_word_dBFS"] = round(float(20 * np.log10(np.abs(mb[(T >= 86.52) & (T < 91.39)]).max() + 1e-12)), 1)
        q["return_level"] = [round(F(mb, a, a + 1.0, lufs_m) - A, 1) for a in (93.4, 94.4, 95.4)]
        q["return_max"] = round(F(mb, 92.0, 96.5, lufs_m) - A, 1)
    meas[L] = q; print(L, q)
meas["_room"] = dict(fan_night=round(F(rbus, 90.3, 91.3) - A, 1), fan_all=round(F(fanst, T0, T1) - A, 1), night_all=round(F(ng, T0, T1) - A, 1), fan_90=round(F(fanst, 90.3, 91.3) - A, 1), night_90=round(F(ng, 90.3, 91.3) - A, 1), voice_gain_db=round(float(G), 2))
json.dump(meas, open(os.path.join(HERE, "audition-measures.json"), "w"), indent=1)
