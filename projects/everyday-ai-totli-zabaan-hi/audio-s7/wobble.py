"""Voice unsteadiness: pitch wobble (cents RMS around a 120 ms smoothed contour), pitch breaks (jumps over 2 st between voiced 10 ms frames),
and HNR proxy (pyin voiced probability mean). Usage: wobble.py file@a:b ..."""
import sys, numpy as np, librosa
from scipy.ndimage import uniform_filter1d
for arg in sys.argv[1:]:
    p, sp = arg.split("@"); a, b = map(float, sp.split(":")); x, sr = librosa.load(p, sr=16000, mono=True, offset=a, duration=b - a)
    f0, vf, vp = librosa.pyin(x, fmin=80, fmax=450, sr=sr, frame_length=1024, hop_length=160)
    c = 1200 * np.log2(np.where(vf, f0, np.nan) / 100); wob = []; br = 0
    seg = np.split(np.arange(len(c)), np.where(~vf)[0])
    for s in seg:
        s = s[vf[s]] if len(s) else s
        if len(s) > 12: y = c[s]; wob.append(y - uniform_filter1d(y, 12)); br += int((np.abs(np.diff(y)) > 200).sum())
    w = np.concatenate(wob) if wob else np.array([0.0])
    print(f"{p.split('/')[-1]} {a:.2f}-{b:.2f} wobble {np.sqrt((w**2).mean()):.0f} c, breaks {br}, voiced-prob {np.nanmean(vp[vf]):.2f}")
