import sys, subprocess, numpy as np
from scipy.signal import resample_poly
for p in sys.argv[1:]:
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-map', '0:a', '-f', 'f32le', '-ac', '2', '-ar', '48000', '-'], capture_output=True).stdout
    x = np.frombuffer(raw, np.float32).reshape(-1, 2).astype(np.float64); best = 0; where = 0
    for c in range(2):
        for s in range(0, len(x), 48000 * 20):
            seg = x[max(0, s - 480):s + 48000 * 20 + 480, c]; u = np.abs(resample_poly(seg, 4, 1)); i = u.argmax()
            if u[i] > best: best = u[i]; where = (max(0, s - 480) * 4 + i) / 4 / 48000
    print(p, 'TP %.3f dBTP at %.2f s' % (20 * np.log10(best), where), 'sample peak %.3f' % (20 * np.log10(np.abs(x).max())))
