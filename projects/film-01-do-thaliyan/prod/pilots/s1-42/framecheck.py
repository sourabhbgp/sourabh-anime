import numpy as np, cv2, glob
fs = sorted(glob.glob('frames/f*.png'))
prev = None; out = []
for i, f in enumerate(fs):
    a = cv2.imread(f).astype(np.int16)
    if prev is not None:
        d = np.abs(a - prev)
        out.append((i, float(d.mean()), float((d.max(2) > 40).mean() * 100), float(a.mean())))
    prev = a
print("frames", len(fs))
print("identical consecutive frames:", [i for i, m, p, b in out if m < 1e-6])
ms = np.array([m for _, m, _, _ in out])
print("mean diff min/median/max: %.3f %.3f %.3f" % (ms.min(), np.median(ms), ms.max()))
# spikes: a frame whose diff is far above both neighbours
for k in range(1, len(out) - 1):
    i, m, p, b = out[k]
    if m > 1.6 * max(out[k - 1][1], out[k + 1][1]): print("spike at frame", i, "%.3f vs %.3f %.3f" % (m, out[k - 1][1], out[k + 1][1]))
print("per 12 frames (frame, meandiff, %px>40, brightness):")
for k in range(0, len(out), 12): print("  %3d %.3f %.2f %.1f" % out[k])
print("last frames brightness:", ["%.1f" % b for _, _, _, b in out[-6:]])
