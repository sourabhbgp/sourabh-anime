#!/usr/bin/env python3
"""Reel 13 score options: measure each candidate track (I cannot listen, so this is how tracks are screened).
Per track: length, loudness every 0.5 s (K-weighted, 1 s windows), its rests (0.25 s windows over 10 dB under the
running median of a centred 10 s window), the quietest and loudest 10 s stretches, and the loudness arc in 8 parts.
Writes music/analysis.json. Run from the repo root: .venv-voice/bin/python projects/reel13-story-copy/music/analyse_tracks.py
"""
import json, subprocess, sys
from pathlib import Path
import numpy as np
from scipy.signal import lfilter

HERE = Path(__file__).parent
SR = 48000


def load(f):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).astype(np.float64)


def kw(x):
    b1, a1 = [1.53512485958697, -2.69169618940638, 1.19839281085285], [1, -1.69065929318241, 0.73248077421585]
    b2, a2 = [1.0, -2.0, 1.0], [1, -1.99004745483398, 0.99007225036621]
    return lfilter(b2, a2, lfilter(b1, a1, x, axis=0), axis=0)


def curve(x, win, hop):
    y = (kw(x) ** 2).sum(1)
    c = np.cumsum(np.concatenate([[0], y]))
    w, h = int(win * SR), int(hop * SR)
    idx = np.arange(0, len(y) - w, h)
    return idx / SR + win / 2, -0.691 + 10 * np.log10((c[idx + w] - c[idx]) / w + 1e-12)


def analyse(f):
    x = load(f)
    dur = len(x) / SR
    t1, l1 = curve(x, 1.0, 0.5)
    tq, lq = curve(x, 0.25, 0.125)
    run = np.array([np.median(l1[max(0, i - 10):i + 11]) for i in range(len(l1))])
    runq = np.interp(tq, t1, run)
    under = runq - lq
    rests, cur = [], None
    for t, u in zip(tq, under):
        if u > 10:
            cur = [t, t, u] if cur is None else [cur[0], t, max(cur[2], u)]
        elif cur is not None:
            rests.append([round(cur[0], 2), round(cur[1], 2), round(cur[2], 1)]); cur = None
    if cur is not None: rests.append([round(cur[0], 2), round(cur[1], 2), round(cur[2], 1)])
    t10, l10 = curve(x, 10.0, 1.0)
    parts = np.array_split(l1, 8)
    return dict(file=f.name, duration=round(dur, 2), integrated_ungated=round(float(10 * np.log10(np.mean(10 ** (l1 / 10)))), 1),
                arc_8_parts_lufs=[round(float(10 * np.log10(np.mean(10 ** (p / 10)))), 1) for p in parts],
                quietest_10s=[round(float(t10[l10.argmin()] - 5), 1), round(float(l10.min()), 1)],
                loudest_10s=[round(float(t10[l10.argmax()] - 5), 1), round(float(l10.max()), 1)],
                rests_over_10db=rests, n_rests=len(rests),
                curve_1s=[[round(float(a), 2), round(float(b), 1)] for a, b in zip(t1, l1)])


if __name__ == "__main__":
    files = [Path(a) for a in sys.argv[1:]] or sorted((HERE / "src").glob("*.mp3"))
    out = {}
    for f in files:
        r = analyse(f); out[f.name] = r
        print(f"{f.name:28s} {r['duration']:7.1f}s  I {r['integrated_ungated']:6.1f}  arc {r['arc_8_parts_lufs']}  "
              f"rests {r['n_rests']}  quiet10 {r['quietest_10s']}  loud10 {r['loudest_10s']}")
    p = HERE / "analysis.json"
    old = json.loads(p.read_text()) if p.exists() else {}
    old.update(out); p.write_text(json.dumps(old, indent=1))
