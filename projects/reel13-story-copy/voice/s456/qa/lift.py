"""Bully calibration: STRESS (frame loudness p95 - p30 over active frames, dB), WORD STRESS (loudest voiced 0.25 s
window vs the median voiced window, dB: a punched word, not a quiet lead-in or tail), LIFT (highest 0.25 s window
median pitch vs the take's median pitch, st: the rise on the stressed word), spread. On the S4 bully takes, the
approved Scene 2 pick (bully-t2) and the rejected polite Scene 2 takes (bully-1, bully-2). Run from voice/."""
import sys, numpy as np, librosa
for p in sys.argv[1:]:
    y, sr = librosa.load(p, sr=16000); hop = 160
    f0, vf, _ = librosa.pyin(y, fmin=75, fmax=500, sr=sr, frame_length=1024, hop_length=hop)
    db = 20 * np.log10(librosa.feature.rms(y=y, frame_length=1024, hop_length=hop)[0] + 1e-9); act = db > db.max() - 35
    g = vf & act & ~np.isnan(f0); med = np.median(f0[g])
    pw, lw = [], []
    for i in range(0, len(g) - 25, 5):
        m = g[i:i + 25]
        if m.sum() >= 12: pw.append(np.median(f0[i:i + 25][m])); lw.append(np.mean(db[i:i + 25][m]))
    print(p.split("/")[-1][:-4].ljust(12), f"f0 {med:.0f}  stress {np.percentile(db[act],95)-np.percentile(db[act],30):.1f} dB  word-stress {max(lw)-np.median(lw):.1f} dB  lift +{12*np.log2(max(pw)/med):.1f} st  dip {12*np.log2(min(pw)/med):.1f} st  spread {12*np.log2(np.percentile(f0[g],90)/np.percentile(f0[g],10)):.1f}")
