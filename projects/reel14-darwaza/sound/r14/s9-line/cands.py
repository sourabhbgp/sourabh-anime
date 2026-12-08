"""r14 scene 9 line: every take -> inner pauses tightened + one Rubber Band R3 tempo pass to the target length,
then measured (length, pitch, the 'kaisi ho?' lift, 'jaldi batao' level). Writes cand/<take>.wav and cands.json.
Run (from projects/reel14-darwaza): ../../.venv-voice/bin/python sound/r14/s9-line/cands.py"""
import glob, json, subprocess, sys, tempfile
from pathlib import Path
import numpy as np, soundfile as sf
sys.path.insert(0, "sound/r13")
from r13lib import phrases, rd
from f0_lines import f0_stats

SR = 48000; D = Path("sound/r14/s9-line"); TARGET = 2.30
NEW_P = (0.16, 0.08)                     # after "hoon." / after "batao,"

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
def tighten(x, gaps):
    pieces, pos = [], 0
    for a, b, new in sorted(gaps):
        mid, cut = (a + b) / 2, (b - a) - new
        pieces.append(x[int(pos * SR):int((mid - cut / 2) * SR)]); pos = mid + cut / 2
    pieces.append(x[int(pos * SR):])
    k = int(0.02 * SR); u = np.linspace(0, np.pi / 2, k); y = pieces[0]
    for s_ in pieces[1:]:
        y = np.concatenate([y[:-k], y[-k:] * np.cos(u) + s_[:k] * np.sin(u), s_[k:]])
    return y
def rubber(x, tempo):
    with tempfile.TemporaryDirectory() as td:
        a, b = Path(td) / "a.wav", Path(td) / "b.wav"
        sf.write(a, x, SR, subtype="FLOAT")
        subprocess.run(["rubberband", "-q", "-3", "-F", "-T", str(tempo), str(a), str(b)], check=True)
        return sf.read(b)[0]
def rms_db(x): return 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-12)
def speech(x):
    ph = phrases(x, rel=-45, gap=0.05); return ph[0][0], ph[-1][1]

out = {}
for f in sorted(glob.glob("voice/beats/r14-s09*/09-beta-office.wav")):
    take = f.split("/")[2]; x = rd(f)
    inner = [d for d in dips(x) if 0.3 < d[0] and d[1] < len(x) / SR - 0.25 and d[1] - d[0] > 0.12]
    inner = sorted(inner, key=lambda d: d[0])[-2:]        # the last two real pauses: after "hoon." and after "batao,"
    gaps = [(a, b, n) for (a, b), n in zip(inner, NEW_P)]
    y = tighten(x, gaps)
    s0, s1 = speech(y); tempo = max(1.0, (s1 - s0) / TARGET)
    z = rubber(y, tempo)
    z0, z1 = speech(z)
    z = z[max(0, int((z0 - 0.06) * SR)):]                 # start 60 ms before the onset (as voices_r13)
    k = int(0.015 * SR); z[:k] *= np.linspace(0, 1, k)
    sf.write(D / f"cand/{take}.wav", z.astype(np.float32), SR, subtype="FLOAT")
    # parts in the processed line: P1 "Mummy, office mein hoon." / P2 "Jaldi batao," / P3 "kaisi ho?"
    zd = [d for d in dips(z) if d[0] > 0.3 and d[1] < len(z) / SR - 0.2][-2:]
    a0, a1 = speech(z)
    P = [(a0, zd[0][0]), (zd[0][1], zd[1][0]), (zd[1][1], a1)] if len(zd) == 2 else None
    m = dict(take=take, pauses_old=[round(b - a, 2) for a, b in inner], tempo=round(tempo, 3),
             raw_speech_s=round(speech(x)[1] - speech(x)[0], 2), len_s=round(a1 - a0, 2), f0=f0_stats(z, SR))
    if P:
        seg = lambda p: z[int(p[0] * SR):int(p[1] * SR)]
        f1, f3 = f0_stats(seg(P[0]), SR), f0_stats(seg(P[2]), SR)
        m.update(parts_s=[[round(a, 2), round(b, 2)] for a, b in P], f0_p1=f1, f0_kaisi_ho=f3,
                 kaisi_lift_st=round(12 * np.log2(f3[2] / f1[1]), 1),          # p90 of "kaisi ho?" over the line's p50
                 jaldi_vs_p1_db=round(rms_db(seg(P[1])) - rms_db(seg(P[0])), 1),
                 kaisi_vs_p1_db=round(rms_db(seg(P[2])) - rms_db(seg(P[0])), 1),
                 tail_after_last_s=round(len(z) / SR - a1, 2))
    out[take] = m; print(json.dumps(m))
json.dump(out, open(D / "cands.json", "w"), indent=1)
