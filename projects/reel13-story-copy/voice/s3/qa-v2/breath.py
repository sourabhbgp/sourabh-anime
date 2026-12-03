"""Splits every active frame (within 35 dB of the peak) that pYIN calls unvoiced into: WHISPER-like (energy under 400 Hz
< 15% of 0-4 kHz and centroid < 3500 Hz: a vowel spoken on breath, or 'h'), CREAK-like (under-400 share >= 40%: low
irregular voice that pYIN misses, a tired/low ending), FRICATIVE (centroid >= 3500: s, ch, th bursts, normal).
Prints per take the longest whisper run and creak run (s), their totals, and where they are.
Natural 'h' aspiration is under ~0.08 s; a whispered word is 0.12 s or more. Usage: breath.py files... (JSON lines)"""
import sys, json, numpy as np, librosa
def runs(m):
    out, i = [], 0
    while i < len(m):
        if m[i]:
            j = i
            while j < len(m) and m[j]: j += 1
            out.append((i, j)); i = j
        else: i += 1
    return out
for p in sys.argv[1:]:
    y, sr = librosa.load(p, sr=16000); hop = 160
    f0, vf, _ = librosa.pyin(y, fmin=75, fmax=500, sr=sr, frame_length=1024, hop_length=hop)
    S = np.abs(librosa.stft(y, n_fft=1024, hop_length=hop)) ** 2; fr = librosa.fft_frequencies(sr=sr, n_fft=1024)
    n = min(S.shape[1], len(vf)); S = S[:, :n]; vf = vf[:n]
    db = 10 * np.log10(S.sum(0) + 1e-12); act = db > db.max() - 35
    low = S[fr < 400].sum(0) / (S[fr < 4000].sum(0) + 1e-12)
    cen = (fr[:, None] * S).sum(0) / (S.sum(0) + 1e-12)
    un = act & ~vf
    wh = un & (low < .15) & (cen < 3500); cr = un & (low >= .4)
    # bridge 1-frame gaps
    for m in (wh, cr):
        for i in range(1, n - 1):
            if not m[i] and m[i - 1] and m[i + 1]: m[i] = True
    W, C = runs(wh), runs(cr)
    lw = max([(b - a) for a, b in W], default=0) * .01; lc = max([(b - a) for a, b in C], default=0) * .01
    rec = {"file": p.split("/")[-1], "dir": p.split("/")[-2] if "/" in p else "s3",
           "whisper_max": round(lw, 2), "whisper_total": round(wh.sum() * .01, 2),
           "whisper_at": [f"{a*.01:.2f}+{(b-a)*.01:.2f}" for a, b in W if b - a >= 8],
           "creak_max": round(lc, 2), "creak_total": round(cr.sum() * .01, 2),
           "creak_at": [f"{a*.01:.2f}+{(b-a)*.01:.2f}" for a, b in C if b - a >= 8]}
    print(json.dumps(rec), flush=True)
