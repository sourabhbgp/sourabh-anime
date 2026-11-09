"""Helpers copied unchanged from audio-s6/build_s6.py (lines 26-73: decode, filters, envelopes, K-weighted loudness, bedroom IR). T and N are set by the caller via setup()."""
import subprocess, numpy as np
from scipy import signal
SR = 48000; T = None
def setup(t):
    global T; T = t
def decode(p, ss=None, dur=None, ch=1):
    cmd = ["ffmpeg", "-v", "error"] + (["-ss", str(ss)] if ss is not None else []) + (["-t", str(dur)] if dur else []) + ["-i", p, "-ac", str(ch), "-ar", str(SR), "-f", "f32le", "-"]
    x = np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.float32).astype(np.float64)
    return x if ch == 1 else x.reshape(-1, ch)
def butter(x, f, kind, order=2): return signal.sosfilt(signal.butter(order, f, kind, fs=SR, output="sos"), x, axis=0)
def peq(x, f0, gdb, q):
    a_ = 10 ** (gdb / 40); w = 2 * np.pi * f0 / SR; al = np.sin(w) / (2 * q)
    b = [1 + al * a_, -2 * np.cos(w), 1 - al * a_]; a = [1 + al / a_, -2 * np.cos(w), 1 - al / a_]
    return signal.lfilter(np.array(b) / a[0], np.array(a) / a[0], x, axis=0)
def db2(g): return 10 ** (np.asarray(g) / 20)
def envt(knots, tt):
    ts, gs = zip(*knots); y = np.interp(tt, ts, gs)
    for (t0, g0), (t1, g1) in zip(knots[:-1], knots[1:]):   # raised cosine between knots
        m = (tt >= t0) & (tt < t1)
        if t1 > t0: u = (tt[m] - t0) / (t1 - t0); y[m] = g0 + (g1 - g0) * (1 - np.cos(np.pi * u)) / 2
    return y
def env(knots): return envt(knots, T)
def place(buf, x, t, g=1.0):
    i = int(round(t * SR)); x = x[:max(0, len(buf) - i)]; buf[i:i + len(x)] += x * g
def fade(x, a=0.01, b=0.03):
    x = x.copy(); na, nb = int(a * SR), int(b * SR)
    if na: x[:na] *= np.sin(np.linspace(0, np.pi / 2, na)) ** 2
    if nb: x[-nb:] *= np.cos(np.linspace(0, np.pi / 2, nb)) ** 2
    return x
KB1, KA1 = [1.53512485958697, -2.69169618940638, 1.19839281085285], [1, -1.69065929318241, 0.73248077421585]; KB2, KA2 = [1.0, -2.0, 1.0], [1, -1.99004745483398, 0.99007225036621]
def kp(x):   # K-weighted power (48 kHz coefficients), mono or summed channels
    y = signal.lfilter(KB2, KA2, signal.lfilter(KB1, KA1, x, axis=0), axis=0) ** 2
    return y if y.ndim == 1 else y.sum(1)
def lufs(x, a=0, b=None):   # gated (-70 abs, -10 rel) integrated loudness over [a, b] s, 0.4 s blocks
    y = kp(x)[int(a * SR):int(b * SR) if b else None]; w, h = int(.4 * SR), int(.1 * SR)
    bl = np.array([y[i:i + w].mean() for i in range(0, max(1, len(y) - w), h)]) + 1e-30; l = -0.691 + 10 * np.log10(bl)
    bl = bl[l > -70]; l2 = -0.691 + 10 * np.log10(bl.mean()); bl = bl[-0.691 + 10 * np.log10(bl) > l2 - 10]
    return float(-0.691 + 10 * np.log10(bl.mean()))
def stmax(x, a, b, w=3.0):   # max short-term (3 s) loudness of windows fully inside [a, b]; if shorter, the whole span
    y = kp(x); n = int(w * SR); s, e = int(a * SR), int(b * SR)
    if e - s <= n: return -0.691 + 10 * np.log10(y[s:e].mean() + 1e-30)
    c = np.convolve(y[s:e], np.ones(n) / n, "valid"); return float(-0.691 + 10 * np.log10(c.max() + 1e-30))
def make_ir(rt, pre_ms, seed):   # same recipe as mix_s4s5.py
    n = int(SR * (pre_ms / 1000 + rt * 1.2)); t = np.arange(n) / SR; r = np.random.default_rng(seed)
    tail = np.convolve(r.standard_normal(n) * 10 ** (-3 * t / rt), np.ones(4) / 4, "same")
    ir = np.zeros(n); p = int(pre_ms / 1000 * SR); ir[p:] = tail[:n - p] * 0.35
    for dd, g in [(0.007, .5), (0.011, .4), (0.017, .3), (0.023, .25)]: ir[p + int(dd * SR)] += g
    return ir / np.abs(ir).max() * 0.9
IR = np.stack([make_ir(0.4, 6, 7), make_ir(0.4, 6, 11)], 1)
def room_wet(m, wet_db):   # mono source in his bedroom -> stereo, dry centre + small wet
    w = np.stack([signal.fftconvolve(m, IR[:, c])[:len(m)] for c in (0, 1)], 1)
    w *= db2(wet_db) * np.sqrt((m ** 2).mean() + 1e-20) / (np.sqrt((w ** 2).mean() + 1e-20))
    return np.stack([m, m], 1) * 0.7071 + w
