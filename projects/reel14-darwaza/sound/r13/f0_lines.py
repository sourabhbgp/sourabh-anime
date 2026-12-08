"""Median F0 of every line in a voice stem (normalised autocorrelation, as voice/s9/make_s9.py).
Usage: f0_lines.py <voice.wav> <reel.json>"""
import json, sys
import numpy as np, soundfile as sf
from scipy.signal import resample_poly


def f0track(x, sr=16000):
    h, w = int(0.01 * sr), int(0.04 * sr); out = []
    pk = np.abs(x).max() + 1e-12
    for i in range(0, len(x) - w, h):
        fr = x[i:i + w] - x[i:i + w].mean()
        if np.sqrt(np.mean(fr ** 2)) < 0.03 * pk: out.append(np.nan); continue
        ac = np.correlate(fr, fr, "full")[w - 1:]; lo, hi = sr // 600, sr // 70
        k = lo + np.argmax(ac[lo:hi]); out.append(sr / k if ac[k] / ac[0] > 0.5 else np.nan)
    return np.array(out)


def f0_stats(x, sr):
    y = resample_poly(x, 1, sr // 16000)
    f = f0track(y); f = f[~np.isnan(f)]
    return [int(np.percentile(f, q)) for q in (10, 50, 90)] if len(f) else [0, 0, 0]


if __name__ == "__main__":
    x, sr = sf.read(sys.argv[1], always_2d=True); x = x.mean(1)
    J = json.load(open(sys.argv[2]))
    for l in J["lines"]:
        if l.get("voice_db") is None: continue
        p = f0_stats(x[int(l["at"] * sr):int(l["end"] * sr)], sr)
        print("%-24s %7.2f  p10 %4d p50 %4d p90 %4d  %s" % (l["line"], l["at"], *p, l["text"][:44]))
