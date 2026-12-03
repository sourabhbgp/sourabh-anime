import sys, numpy as np, librosa
for p in sys.argv[1:]:
    y, sr = librosa.load(p, sr=16000)
    f0, vf, _ = librosa.pyin(y, fmin=90, fmax=450, sr=sr, frame_length=1024, hop_length=160)
    v = f0[vf & ~np.isnan(f0)]
    print(p.split('/')[-1], "p5..p95:", [int(np.percentile(v, q)) for q in (5, 10, 25, 50, 75, 90, 95)],
          "IQR st %.1f" % (12 * np.log2(np.percentile(v, 75) / np.percentile(v, 25))), "under 130 Hz: %d%%" % (100 * np.mean(v < 130)))
