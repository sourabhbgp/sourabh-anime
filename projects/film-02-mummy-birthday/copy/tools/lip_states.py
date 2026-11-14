#!/usr/bin/env python3
"""Mouth shape per 30 fps frame from her voice: loudness + rough vowel class (LPC formants F1/F2).
Shapes: 0 closed, 1 parted, 2 small, 3 medium, 4 midwide, 5 wide (aa), 6 oo, 7 ee.
Rules: never more than 2 ordinal steps between frames, a shape holds >= 2 frames, closed only in real gaps (>= 4 frames),
mouth leads the sound by one frame. usage: lip_states.py <wav> <start_s> <dur_s> -> json list"""
import sys, json, subprocess
import numpy as np
from scipy.signal import butter, sosfilt

SR = 16000
def load(wav, t0, dur):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t0), "-t", str(dur), "-i", wav, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32)

def lpc(x, order):
    x = x * np.hanning(len(x))
    r = np.correlate(x, x, "full")[len(x) - 1:len(x) + order]
    a = np.zeros(order + 1); a[0] = 1; e = r[0] + 1e-9
    for i in range(1, order + 1):
        k = -(r[i] + np.dot(a[1:i], r[i - 1:0:-1][:i - 1])) / e if i > 1 else -r[1] / e
        a[1:i + 1] = a[1:i + 1] + k * np.concatenate([a[1:i][::-1], [1]])[:i] if False else a[1:i + 1]
        prev = a.copy(); a[i] = k
        for j in range(1, i): a[j] = prev[j] + k * prev[i - j]
        e *= (1 - k * k)
    return a

def formants(x):
    x = np.append(x[0], x[1:] - 0.97 * x[:-1])
    a = lpc(x, 12)
    rts = [r for r in np.roots(a) if np.imag(r) > 0.01]
    fr = sorted(np.angle(rts) * SR / (2 * np.pi))
    bw = {}
    out = [f for f in fr if 250 < f < 3800]
    return out

def states(wav, t0, dur):
    a = load(wav, t0, dur)
    sos = butter(4, [200, 4000], "bandpass", fs=SR, output="sos")
    b = sosfilt(sos, a)
    n = int(dur * 30)
    hop = SR // 30; win = int(0.032 * SR)
    L = []; F1 = []; F2 = []; HF = []
    hi = sosfilt(butter(4, 4500, "highpass", fs=SR, output="sos"), a)
    for i in range(n):
        c = i * hop + hop // 2
        seg = b[max(0, c - win // 2):c + win // 2]
        if len(seg) < win // 2: L.append(-90); F1.append(0); F2.append(0); HF.append(-90); continue
        L.append(20 * np.log10(np.sqrt(np.mean(seg ** 2)) + 1e-7))
        hs = hi[max(0, c - win // 2):c + win // 2]; HF.append(20 * np.log10(np.sqrt(np.mean(hs ** 2)) + 1e-7))
        f = formants(a[max(0, c - win // 2):c + win // 2]) if L[-1] > -60 else []
        F1.append(f[0] if len(f) > 0 else 0); F2.append(f[1] if len(f) > 1 else 0)
    L = np.array(L); F1 = np.array(F1); F2 = np.array(F2)
    top = np.percentile(L, 95)
    rel = np.clip((L - (top - 30)) / 30, 0, 1)
    voiced = rel > 0.30
    st = np.zeros(n, int)
    osc = np.array([(0.65 * rel[i] + 0.35 * np.clip((F1[i] - 300) / 450, 0, 1)) if F1[i] else rel[i] for i in range(n)])
    vs = np.sort(osc[voiced]); rank = np.array([np.searchsorted(vs, v) / max(len(vs) - 1, 1) for v in osc])   # 0..1 among speech frames
    for i in range(n):
        if not voiced[i]: st[i] = 0; continue
        f1, f2 = F1[i], F2[i]
        r = rel[i]
        open_score = rank[i]
        if f1 and f1 < 460 and 0 < f2 < 1250 and r > 0.4: st[i] = 6          # oo / o: low F1, low F2
        elif f1 and f1 < 480 and f2 > 2150 and r > 0.5: st[i] = 7             # ee / i: low F1, high F2
        elif open_score < 0.18: st[i] = 1
        elif open_score < 0.42: st[i] = 2
        elif open_score < 0.66: st[i] = 3
        elif open_score < 0.86: st[i] = 4
        else: st[i] = 5
    # short dips inside speech stay parted, closed only in gaps of >= 4 frames
    out = st.copy(); i = 0
    while i < n:
        if out[i] == 0:
            j = i
            while j < n and out[j] == 0: j += 1
            if j - i < 4 and i > 0 and j < n: out[i:j] = 1
            i = j
        else: i += 1
    # median smoothing of 3 on the open-line shapes (keeps oo/ee as they are)
    m = out.copy()
    for i in range(1, n - 1):
        w = sorted(out[i - 1:i + 2]); m[i] = w[1] if out[i] < 6 else out[i]
    out = m
    # hold each shape >= 2 frames
    i = 1
    while i < n:
        if out[i] != out[i - 1]:
            j = i + 1
            while j < n and out[j] == out[i]: j += 1
            if j - i < 2 and j < n: out[i:j] = out[i - 1]
            i = j
        else: i += 1
    # a wide mouth is never held longer than 5 frames (anime flap): step down one shape
    run = 0
    for i in range(n):
        run = run + 1 if i and out[i] == out[i - 1] and out[i] in (4, 5) else (1 if out[i] in (4, 5) else 0)
        if run > 5: out[i] = out[i] - 1; run = 0
    # ordinal step limit (oo ~ 2, ee ~ 3): never more than 2 steps between frames
    ordn = {0: 0, 1: 1, 2: 2, 3: 3, 4: 4, 5: 5, 6: 2, 7: 3}
    res = [int(out[0])]
    for i in range(1, n):
        cur, want = res[-1], int(out[i])
        if abs(ordn[want] - ordn[cur]) > 2:
            tgt = ordn[cur] + (2 if ordn[want] > ordn[cur] else -2)
            want = {0: 0, 1: 1, 2: 2, 3: 3, 4: 4, 5: 5}[tgt]
        res.append(want)
    res = res[1:] + [0]                                                  # one frame ahead of the sound
    return res, L.tolist(), F1.tolist(), F2.tolist()

if __name__ == "__main__":
    wav, t0, dur = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
    s, L, F1, F2 = states(wav, t0, dur)
    print(json.dumps(s))
