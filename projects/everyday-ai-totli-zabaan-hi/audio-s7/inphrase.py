"""Longest dip inside a phrase: ms below -25 and -35 dB re the phrase peak (10 ms RMS, 2 ms hop). Usage: inphrase.py file@a:b[,a:b] ..."""
import sys, subprocess, numpy as np
for arg in sys.argv[1:]:
    p, sp = arg.split("@"); SR = 16000
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout, np.float32).astype(float)
    out = []
    for s in sp.split(","):
        a, b = map(float, s.split(":")); y = x[int(a * SR):int(b * SR)]; h = 32; w = 160
        e = np.array([20 * np.log10(np.sqrt((y[i:i + w] ** 2).mean()) + 1e-9) for i in range(0, len(y) - w, h)]); e -= e.max()
        def longest(th):
            best = cur = 0; at = 0
            for i, v in enumerate(e):
                cur = cur + 1 if v < th else 0
                if cur > best: best, at = cur, i
            return best * h / SR * 1000, a + at * h / SR
        l25, t25 = longest(-25); l35, t35 = longest(-35)
        out.append(f"[{a:.2f}-{b:.2f} <-25dB {l25:.0f}ms@{t25:.2f} <-35dB {l35:.0f}ms]")
    print(p.split("/")[-1], " ".join(out))
