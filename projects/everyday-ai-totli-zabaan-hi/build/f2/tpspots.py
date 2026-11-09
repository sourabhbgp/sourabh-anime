import sys, subprocess, numpy as np
from scipy.signal import resample_poly
def os_peak(x):
    pk = np.zeros(len(x))
    for s in range(0, len(x), 48000 * 20):
        a = max(0, s - 480); seg = x[a:s + 48000 * 20 + 480]
        u = np.abs(resample_poly(seg, 4, 1, axis=0)).max(1).reshape(-1, 4).max(1)
        n = min(48000 * 20, len(x) - s); pk[s:s + n] = u[s - a:s - a + n]
    return pk
def dec(p):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-map', '0:a', '-f', 'f32le', '-ac', '2', '-ar', '48000', '-'], capture_output=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).astype(np.float64)
if __name__ == '__main__':
    thr = 10 ** (float(sys.argv[2]) / 20); pk = os_peak(dec(sys.argv[1])); i = np.flatnonzero(pk > thr)
    sp = np.split(i, np.flatnonzero(np.diff(i) > 4800) + 1) if len(i) else []
    print(len(sp), [(round(s[0] / 48000, 3), round(20 * np.log10(pk[s].max()), 3)) for s in sp][:40])
