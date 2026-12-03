"""Per word (large-v3 times, widened 0.05 s each side): share of its active 10 ms frames that are VOICED (pYIN), WHISPER
(unvoiced, energy under 400 Hz < 15% of 0-4 kHz, centroid < 3500: a vowel on breath), CREAK (unvoiced, under-400 share
>= 40%: low rough voice) or FRIC (centroid >= 3500: s, sh, ch, th, ph bursts), plus the longest whisper run in the word
and p90 pitch (the peak of the word). Run from voice/. Usage: wordclass.py heard.jsonl > wordclass.txt"""
import json, sys, numpy as np, librosa
for l in open(sys.argv[1]):
    d = json.loads(l); p = d["path"]; y, sr = librosa.load(p, sr=16000); hop = 160
    f0, vf, _ = librosa.pyin(y, fmin=75, fmax=500, sr=sr, frame_length=1024, hop_length=hop)
    S = np.abs(librosa.stft(y, n_fft=1024, hop_length=hop)) ** 2; fr = librosa.fft_frequencies(sr=sr, n_fft=1024)
    n = min(S.shape[1], len(vf)); S = S[:, :n]; vf = vf[:n]; f0 = f0[:n]
    db = 10 * np.log10(S.sum(0) + 1e-12); act = db > db.max() - 35
    low = S[fr < 400].sum(0) / (S[fr < 4000].sum(0) + 1e-12); cen = (fr[:, None] * S).sum(0) / (S.sum(0) + 1e-12)
    un = act & ~vf; wh = un & (low < .15) & (cen < 3500); cr = un & (low >= .4); fc = un & (cen >= 3500)
    out = []
    for w, a, b in d["words"]:
        i, j = max(0, int((a - .05) * 100)), min(n, int((b + .05) * 100)); m = act[i:j]
        if not m.any(): out.append(f"{w}: silent"); continue
        sh = lambda x: round(100 * x[i:j][m].mean())
        r, best = 0, 0
        for k in range(i, j):
            r = r + 1 if wh[k] else 0; best = max(best, r)
        ff = f0[i:j][vf[i:j] & ~np.isnan(f0[i:j])]
        out.append(f"{w} v{sh(vf)} w{sh(wh)} c{sh(cr)} f{sh(fc)} wrun{best/100:.2f} pk{round(float(np.percentile(ff, 90))) if len(ff) else '-'}")
    print(d["file"][:-4].ljust(14), " | ".join(out))
