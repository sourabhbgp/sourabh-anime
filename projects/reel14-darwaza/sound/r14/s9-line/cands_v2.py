"""r14 v2 scene 9 line "Mummy, office mein hoon. Kaisi ho?": every take measured AS IS (tempo 1.00, no stretch):
speech length, the pause after "hoon.", pitch, the lift on "Kaisi ho?". Writes cand-v2/<take>.wav (trimmed to 60 ms
before the onset, 15 ms fade in) and cands-v2.json. Slot: ends 96.58, starts no earlier than 94.27 (2.31 s).
Run (from projects/reel14-darwaza): ../../.venv-voice/bin/python sound/r14/s9-line/cands_v2.py"""
import glob, json, sys
from pathlib import Path
import numpy as np, soundfile as sf
sys.path.insert(0, "sound/r13")
from r13lib import phrases, rd
from f0_lines import f0_stats

SR = 48000; D = Path("sound/r14/s9-line"); SLOT = round(96.58 - 94.27, 2)
(D / "cand-v2").mkdir(exist_ok=True)
def env(x, h=240):
    n = len(x) // h; return np.array([20 * np.log10(np.sqrt(np.mean(x[i*h:(i+1)*h] ** 2)) + 1e-12) for i in range(n)])
def dips(x):
    e = env(x); low = e < e.max() - 30; runs = []; i = 0
    while i < len(low):
        if low[i]:
            j = i
            while j < len(low) and low[j]: j += 1
            if (j - i) * 0.005 >= 0.035: runs.append((i * 0.005, j * 0.005))
            i = j
        else: i += 1
    return runs
def rms_db(x): return 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-12)
def speech(x):
    ph = phrases(x, rel=-45, gap=0.05); return ph[0][0], ph[-1][1]

out = {}
for f in sorted(glob.glob("voice/beats/r14v2-s09*/09-beta-office.wav")):
    take = f.split("/")[2]; x = rd(f)
    s0, s1 = speech(x)
    z = x[max(0, int((s0 - 0.06) * SR)):].copy()
    k = int(0.015 * SR); z[:k] *= np.linspace(0, 1, k)
    sf.write(D / f"cand-v2/{take}.wav", z.astype(np.float32), SR, subtype="FLOAT")
    a0, a1 = speech(z)
    inner = [d for d in dips(z) if 0.3 < d[0] and d[1] < a1 - 0.2 and d[1] - d[0] > 0.08]
    p = max(inner, key=lambda d: d[1] - d[0]) if inner else None       # the pause after "hoon."
    m = dict(take=take, tempo=1.0, len_s=round(a1 - a0, 2), fits=bool(a1 - a0 <= SLOT), slot_s=SLOT,
             f0=f0_stats(z[int(a0 * SR):int(a1 * SR)], SR), tail_after_last_s=round(len(z) / SR - a1, 2))
    if p:
        P1, P2 = z[int(a0 * SR):int(p[0] * SR)], z[int(p[1] * SR):int(a1 * SR)]
        f1, f2 = f0_stats(P1, SR), f0_stats(P2, SR)
        m.update(pause_after_hoon=[round(p[0], 2), round(p[1], 2)], pause_s=round(p[1] - p[0], 2),
                 len_p1_s=round(p[0] - a0, 2), len_kaisi_s=round(a1 - p[1], 2), f0_p1=f1, f0_kaisi_ho=f2,
                 kaisi_lift_st=round(12 * np.log2(f2[2] / f1[1]), 1), kaisi_vs_p1_db=round(rms_db(P2) - rms_db(P1), 1))
    out[take] = m; print(json.dumps(m))
json.dump(out, open(D / "cands-v2.json", "w"), indent=1)
