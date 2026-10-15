# S3 music: the same bed S2 ends on, carried on unbroken under all of S3 (Sourabh, 2026-10-05: strings + Sad Trio,
# low, one continuous feel; the soft clock tick stays). Writes video-p2/s3/music.wav at FINAL levels, as s2/music.py.
# S2 (s2/music.py) runs 7.60 s from S1's tail and ends 3 dB under the join level (its EASE). S3 continues each file at
# S2's end point (file positions + 7.60) with S1's own gains and the same -3 dB, flat: no fade in, no step, 10 ms guard.
#   strings "Unraveling" (Scott Buckley, CC BY 4.0): file 59.55 s at S3 0.00;  piano "Sad Trio" (Kevin MacLeod, CC BY 4.0): 57.60 s
import subprocess, sys, wave, numpy as np
import sys as _s; _s.path.insert(0, "video-p2"); import bedpos   # PINNED positions (bedpos.py)
W = "video-p2/s3"; M = "../everyday-ai-mummy-birthday-hi/media/music/candidates"; SR = 48000
DUR = float(sys.argv[1]) if len(sys.argv) > 1 else 10.70
import re
S2_DUR = float(re.search(r'DUR = "s2", ([0-9.]+)', open("video-p2/s2/make_s2.py").read()).group(1))   # where S2 leaves the bed
S2_END_DB = -3.0                 # and at what level (s2/music.py EASE end; its voice duck has released by then)
S1_DUR, TAIL_DB = 29.70, 5.0   # v12 S1 (2026-10-07, the hook rework; v11 43.10, v10 44.30, v9 53.20, v8 47.20, v7 49.20)
S1_LAYERS = [("unraveling.mp3", 35.62, 15.37, -29.3, 1.5, 1.5), ("sad-trio.mp3", 36.99, 18.69, -28.8, 1.2, 1.5)]   # v12 (s1/music.py prints these): same end positions (49.95, 48.00), v11 gains (-11.1, +8.4 dB)
EASE = [(0.0, S2_END_DB), (DUR, S2_END_DB)]   # flat at S2's end level (low)

import os; JOIN = os.environ.get("JOIN") == "1"   # JOIN=1 (join_s1_s3.sh): no 10 ms end guard, writes music-join.wav
PRE = 0.05   # decode 50 ms early and drop it: an mp3 seek starts with a few ms of ramp (a dip at every join, found 2026-10-06)

def dec(f, off, dur):
    pre = min(PRE, off)
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{off - pre:.4f}", "-t", f"{dur + pre:.3f}", "-i", f, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True)
    return np.frombuffer(r.stdout, "<f4").reshape(-1, 2).astype(np.float64)[int(round(pre * SR)):]

def lufs(x):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-af", "ebur128", "-f", "null", "-"], input=x.astype("<f4").tobytes(), capture_output=True)
    return float([l for l in r.stderr.decode().split("\n") if l.strip().startswith("I:")][-1].split()[1])

n = int(round(DUR * SR)); out = np.zeros((n, 2))
for f, off, t0, target, fin, fout in S1_LAYERS:
    seg = dec(f"{M}/{f}", off, S1_DUR - t0)                      # S1's segment, S1's fades: S1's gain
    fi = int(fin * SR); seg[:fi] *= (np.sin(np.linspace(0, np.pi / 2, fi)) ** 2)[:, None]
    fo = int(fout * SR); seg[-fo:] *= (np.cos(np.linspace(0, np.pi / 2, fo)) ** 2)[:, None]
    g = 10 ** ((target - lufs(seg)) / 20) * 10 ** (TAIL_DB / 20)
    cont = dec(f"{M}/{f}", bedpos.s3_start(f), DUR)[:n]   # pinned: ends exactly where S4 starts (bedpos.py)
    out[:len(cont)] += cont * g
    print(f"{f}: S1 gain {20*np.log10(g) - TAIL_DB:+.1f} dB + tail {TAIL_DB:+.0f} dB, from file {off + S1_DUR - t0 + S2_DUR:.2f} s")
out *= (10 ** (np.interp(np.arange(n) / SR, [a for a, _ in EASE], [d for _, d in EASE]) / 20))[:, None]
if not JOIN: k = int(0.01 * SR); out[-k:] *= np.linspace(1, 0, k)[:, None]
with wave.open(f"{W}/music-join.wav" if JOIN else f"{W}/music.wav", "wb") as o:
    o.setnchannels(2); o.setsampwidth(2); o.setframerate(SR); o.writeframes((np.clip(out, -1, 1) * 32767).astype("<i2").tobytes())
print("music.wav", lufs(out), "LUFS")
