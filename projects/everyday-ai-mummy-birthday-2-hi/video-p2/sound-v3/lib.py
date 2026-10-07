# Shared helpers for the v3 sound pass (read-only on scene folders). Run with .venv-voice python from the P2 root.
import subprocess, wave, numpy as np
from scipy.signal import lfilter
SR = 48000
SCENES = ["s1", "s2", "s3", "s4", "s5", "s6", "s7", "s8", "s9"]
def rd(f, n=None, ch=2):
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", str(ch), "-ar", str(SR), "-f", "f32le", "-"],
                      capture_output=True, check=True).stdout, "<f4").reshape(-1, ch).astype(np.float64)
    if n is None: return x
    y = np.zeros((n, ch)); y[:min(n, len(x))] = x[:n]; return y
def wr(f, x, bits=32):
    x = np.atleast_2d(x.T).T if x.ndim == 1 else x
    with wave.open(f, "wb") as o:
        o.setnchannels(x.shape[1]); o.setframerate(SR)
        if bits == 32: o.setsampwidth(4); o.writeframes((np.clip(x, -1, 1) * 2147483647).astype("<i4").tobytes())
        else: o.setsampwidth(2); o.writeframes((np.clip(x, -1, 1) * 32767).astype("<i2").tobytes())
# ITU-R BS.1770 K-weighting at 48 kHz
_B1, _A1 = [1.53512485958697, -2.69169618940638, 1.19839281085285], [1.0, -1.69065929318241, 0.73248077421585]
_B2, _A2 = [1.0, -2.0, 1.0], [1.0, -1.99004745483398, 0.99007225036621]
def kw(x): return lfilter(_B2, _A2, lfilter(_B1, _A1, x, axis=0), axis=0)
def lufs(x):                       # ungated loudness of a short stretch (mono or stereo, channel sum)
    k = kw(x if x.ndim == 2 else x[:, None]); ms = (k ** 2).mean(axis=0).sum()
    return -0.691 + 10 * np.log10(ms + 1e-20)
def gated_lufs(x, blk=0.4):        # BS.1770 gated integrated loudness (abs -70, rel -10)
    x = x if x.ndim == 2 else x[:, None]; k = kw(x); h = int(blk * SR); st = h // 4
    z = np.array([(k[i:i + h] ** 2).mean(axis=0).sum() for i in range(0, max(1, len(k) - h + 1), st)])
    l = -0.691 + 10 * np.log10(z + 1e-20); z1 = z[l > -70]
    if not len(z1): return -99.0
    rel = -0.691 + 10 * np.log10(z1.mean()) - 10; z2 = z[l > rel]
    return -0.691 + 10 * np.log10(z2.mean())
def dbfs(v): return 20 * np.log10(max(v, 1e-12))
def segments(mono, thr_db=-45, min_sil=0.22, min_len=0.12, win=0.01):
    h = int(win * SR); n = len(mono) // h
    r = np.array([np.sqrt((mono[i * h:(i + 1) * h] ** 2).mean()) for i in range(n)])
    on = 20 * np.log10(r + 1e-12) > thr_db; segs = []; i = 0
    while i < n:
        if on[i]:
            j = i
            while j < n and (on[j] or (j + int(min_sil / win) < n and on[j:j + int(min_sil / win)].any())): j += 1
            if (j - i) * win >= min_len: segs.append((i * win, j * win))
            i = j
        else: i += 1
    return segs
