"""Head path check: the bindi (dark red dot) position on every output frame of the G and H shots (smooth = no jump)."""
import sys, subprocess, numpy as np, cv2
V = sys.argv[1]
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", V, "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True).stdout
F = np.frombuffer(raw, np.uint8).reshape(-1, 1920, 1080, 3)
def bindi(a, box):
    x0, y0, x1, y1 = box; c = a[y0:y1, x0:x1].astype(int); b, g, r = c[..., 0], c[..., 1], c[..., 2]
    m = ((r - g > 70) & (r - b > 50) & (r < 190) & (g < 80)).astype(np.uint8)
    n, l, st, ce = cv2.connectedComponentsWithStats(m)
    k = [i for i in range(1, n) if 40 < st[i, 4] < 900 and 0.5 < st[i, 2] / max(st[i, 3], 1) < 2]
    if not k: return None
    i = max(k, key=lambda i: st[i, 4]); return round(ce[i][0] + x0, 1), round(ce[i][1] + y0, 1)
for name, f0, f1, box in [("G4", 117, 219, (200, 150, 700, 700)), ("G6", 291, 326, (200, 150, 700, 700)), ("H", 326, 389, (300, 300, 900, 900))]:
    prev = None; out = []
    for f in range(f0, f1):
        p = bindi(F[f], box)
        d = None if (p is None or prev is None) else round(float(np.hypot(p[0] - prev[0], p[1] - prev[1])), 1)
        out.append(f"{f}:{p}:{d}"); prev = p
    print(name, " ".join(out))
