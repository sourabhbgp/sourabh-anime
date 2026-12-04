"""Timbre distance (mean MFCC 1..12, Praat) between voices on the SAME line, and loud-but-unpitched runs (whisper or
breath) with their times. Usage: <py> timbre.py dist <ref.wav> <wav>...  |  <py> timbre.py runs <wav>..."""
import sys
import numpy as np
import parselmouth

def mf(p):
    s = parselmouth.Sound(p)
    m = s.to_mfcc(number_of_coefficients=12).to_array()[1:13]
    e = s.to_intensity(time_step=0.01).values[0]
    n = min(m.shape[1], len(e))
    keep = e[:n] > e.max() - 25
    return m[:, :n][:, keep].mean(1)

if sys.argv[1] == "dist":
    r = mf(sys.argv[2])
    for p in sys.argv[3:]:
        print(f"{np.linalg.norm(mf(p) - r):6.1f}  {p}")
else:
    for p in sys.argv[2:]:
        s = parselmouth.Sound(p)
        f0 = s.to_pitch_ac(time_step=0.01, pitch_floor=75, pitch_ceiling=600).selected_array["frequency"]
        it = s.to_intensity(time_step=0.01, minimum_pitch=75).values[0]
        n = min(len(f0), len(it)); f0, it = f0[:n], it[:n]
        loud = it > it.max() - 22
        runs, a = [], None
        for i in range(n):
            u = loud[i] and f0[i] == 0
            if u and a is None: a = i
            if (not u or i == n - 1) and a is not None:
                if i - a >= 12: runs.append(f"{a/100:.2f}-{i/100:.2f}")
                a = None
        print(f"{p:44} {' '.join(runs) or '-'}")
