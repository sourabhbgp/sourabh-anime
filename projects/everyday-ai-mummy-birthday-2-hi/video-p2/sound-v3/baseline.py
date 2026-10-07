# Baseline (v2) numbers: per-line loudness/peak of the voice stems, v2 limiter gain reduction per line.
import sys, numpy as np; sys.path.insert(0, "video-p2/sound-v3"); from lib import *
D = [13.3, 224/30, 14.4, 23.3, 21.1, 9.2, 48.4, 4.0, 895/30]; L = [int(round(d * SR)) for d in D]; OFF = np.concatenate([[0], np.cumsum(L)])
V = {0: "video-p2/s1v13/voice.wav", 1: "video-p2/s2/voice-v7.wav", 3: "video-p2/s4/voice.wav", 4: "video-p2/s5/voice-v3.wav",
     5: "video-p2/s6/voice.wav", 6: "video-p2/s7/voice-v7.wav", 8: "video-p2/s9/voice.wav"}
G1 = 10 ** (14.9 / 20); T = "out/join-tmp-v2/"
pre = rd(T + "pre.wav"); mus = rd(T + "music.wav"); out = rd(T + "mix.wav")
n = min(len(pre), len(out)); raw = pre[:n] * G1 + mus[:n]
# fit X on windows where the limiter is idle (|raw| small)
h = 480; idx = [i for i in range(0, n - h, h) if 0.05 < np.abs(raw[i:i+h]).max() < 0.3]
X = np.median([np.abs(out[i:i+h]).max() / np.abs(raw[i:i+h]).max() for i in idx]); print(f"v2 X = {dbfs(X):.2f} dB")
lim = raw * X; ceil = 10 ** (-2.3 / 20)
w = int(0.01 * SR); pk_in = np.array([np.abs(lim[i:i+w]).max() for i in range(0, n - w, w)]); pk_out = np.array([np.abs(out[i:i+w]).max() for i in range(0, n - w, w)])
gr = 20 * np.log10(np.maximum(pk_in, 1e-9) / np.maximum(pk_out, 1e-9)); gr[pk_in < ceil] = 0
print(f"pre-limiter peak {dbfs(np.abs(lim).max()):.2f} dBFS vs ceiling -2.3: excess {dbfs(np.abs(lim).max()) + 2.3:.2f} dB; "
      f"10 ms windows GR>3 dB: {(gr > 3).sum()}, >6: {(gr > 6).sum()}, max {gr.max():.1f} at {gr.argmax() * 0.01:.2f} s")
w50 = int(0.05 * SR); g50 = np.array([dbfs(np.abs(lim[i:i+w50]).max()) - dbfs(np.abs(out[i:i+w50]).max()) for i in range(0, n - w50, w50)])
print(f"50 ms windows GR>3: {(g50 > 3).sum()}, >6: {(g50 > 6).sum()}")
for s, f in V.items():
    x = rd(f, L[s], 1)[:, 0] * G1
    for a, b in segments(x):
        seg = x[int(a * SR):int(b * SR)]; t0 = OFF[s] / SR + a; i0, i1 = int(t0 * 100), int((OFF[s] / SR + b) * 100)
        print(f"S{s+1} {a:6.2f}-{b:6.2f}  reel {t0:6.2f}  LUFS {lufs(seg):6.1f}  peak {dbfs(np.abs(seg).max()):6.1f}  PLR {dbfs(np.abs(seg).max()) - lufs(seg):5.1f}  v2 GR max {gr[i0:i1].max():4.1f}")
