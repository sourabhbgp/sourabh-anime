"""Flash-rate check (WCAG 2.3.1 general flash, adapted): per frame the mean relative luminance (linear) of the whole
frame and of each quarter; a flash = a pair of opposing swings of >= 10% of the brighter value with the darker under
0.80; count flashes in every 1 s window (must be <= 3)."""
import subprocess, sys
import numpy as np
p = sys.argv[1]
fps = float(sys.argv[2]) if len(sys.argv) > 2 else 24
W, H = 270, 480
x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-vf", f"scale={W}:{H}", "-f", "rawvideo",
                                  "-pix_fmt", "rgb24", "-"], capture_output=True).stdout, np.uint8).reshape(-1, H, W, 3)
s = x.astype(np.float32) / 255
lin = np.where(s <= 0.04045, s / 12.92, ((s + 0.055) / 1.055) ** 2.4)
Y = lin @ np.array([0.2126, 0.7152, 0.0722], np.float32)
regions = {"full": Y.mean((1, 2)), "top": Y[:, :H // 2].mean((1, 2)), "bottom": Y[:, H // 2:].mean((1, 2)),
           "left": Y[:, :, :W // 2].mean((1, 2)), "right": Y[:, :, W // 2:].mean((1, 2))}
worst = 0
for name, y in regions.items():
    ext = [0]
    for i in range(1, len(y) - 1):
        if (y[i] - y[i - 1]) * (y[i + 1] - y[i]) < 0:
            ext.append(i)
    ext.append(len(y) - 1)
    # keep only swings that qualify
    sw = []
    for a, b in zip(ext[:-1], ext[1:]):
        hi, lo = max(y[a], y[b]), min(y[a], y[b])
        if hi - lo >= 0.1 * hi and lo < 0.8:
            sw.append(b)
    sw = np.array(sw)
    # a flash = 2 opposing transitions; count transitions per 1 s window / 2
    mx = 0
    for i in range(len(y)):
        n = ((sw >= i) & (sw < i + fps)).sum()
        mx = max(mx, n / 2)
    worst = max(worst, mx)
    print(f"{name:7s} lum range {y.min():.3f}..{y.max():.3f}  qualifying swings {len(sw)}  max flashes in 1 s {mx:.1f}")
print("WORST", worst, "PASS" if worst <= 3 else "FAIL")
np.savetxt(p + ".lum.txt", regions["full"], fmt="%.4f")
