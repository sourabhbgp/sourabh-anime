"""Score the nahi->Amma junction: span a..b from the 'i' of nahi to the 'mm' of Amma.
Prints longest run below -20 dB (re line peak, 10 ms RMS, 1 ms hop), longest unvoiced run (pyin, 2 ms hop),
largest f0 step over 10 ms (st) and any rise >1 st inside the span after its fall (a restart). Usage: junction_score.py file@a:b ..."""
import sys, numpy as np, librosa
def runs(m):
    best = cur = 0
    for v in m: cur = cur + 1 if v else 0; best = max(best, cur)
    return best
for arg in sys.argv[1:]:
    p, sp = arg.split("@"); a, b = map(float, sp.split(":"))
    x, sr = librosa.load(p, sr=16000, mono=True); pk = 20 * np.log10(librosa.feature.rms(y=x, frame_length=160, hop_length=16)[0].max())
    seg = x[int(a * sr):int(b * sr)]
    db = 20 * np.log10(librosa.feature.rms(y=seg, frame_length=160, hop_length=16)[0] + 1e-9) - pk
    f0, vf, vp = librosa.pyin(seg, fmin=90, fmax=700, sr=sr, frame_length=1024, hop_length=32)
    st = 12 * np.log2(f0 / 100); good = ~np.isnan(st)
    jumps = [abs(st[i + 5] - st[i]) for i in range(len(st) - 5) if good[i] and good[i + 5]]
    # restart: after the running minimum, a rise of > 1 st
    mn, rise = 1e9, 0.0
    for v in st[good]: mn = min(mn, v); rise = max(rise, v - mn)
    print(f"{p.split('/')[-2]} {a:.2f}-{b:.2f}: min {db.min():.1f} dB, below -20 dB {runs(db < -20)} ms, unvoiced {runs(~good) * 2} ms,"
          f" max 10ms step {max(jumps):.1f} st, rise after fall {rise:.1f} st, f0 {np.nanmax(f0):.0f}->{np.nanmin(f0):.0f} Hz")
