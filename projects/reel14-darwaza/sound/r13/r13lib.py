"""r13 helpers: speech phrases, read any wav at 48 kHz mono."""
import json, sys
import numpy as np, soundfile as sf
from scipy.signal import resample_poly
V = "voice/"
SR = 48000


def env(x, h=480):
    n = len(x) // h
    return np.array([20 * np.log10(np.sqrt(np.mean(x[i * h:(i + 1) * h] ** 2)) + 1e-12) for i in range(n)])


def phrases(x, rel=-32, gap=0.15):
    e = env(x); e = e > e.max() + rel; runs = []; i = 0
    while i < len(e):
        if e[i]:
            j = i
            while j < len(e) and e[j]: j += 1
            if runs and i * 0.01 - runs[-1][1] < gap: runs[-1][1] = j * 0.01
            else: runs.append([i * 0.01, j * 0.01])
            i = j
        else: i += 1
    return [[round(a, 2), round(b, 2)] for a, b in runs if b - a > 0.06]


def rd(p):
    x, sr = sf.read(p, always_2d=True); x = x.mean(1)
    return x if sr == SR else resample_poly(x, SR, sr)


