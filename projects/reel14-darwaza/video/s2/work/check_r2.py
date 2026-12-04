"""Self-check of scene2-r2 / hook-plus-s2-r2 (copy of check_r1.py): black and frozen frames, audio clicks, bell stop, contact strip."""
import subprocess, sys, numpy as np
from PIL import Image, ImageDraw
W, H = 270, 480
def frames(p):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-vf", f"scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                         capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3).astype(np.float32)
def audio(p):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", "1", "-ar", "48000", "-f", "f32le", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.float32).astype(np.float64)
for p, off in (("scene2-r2.mp4", 0), ("hook-plus-s2-r2.mp4", 202)):
    v = frames(p); n = len(v)
    mean = v.mean((1, 2, 3)); d = np.abs(np.diff(v, axis=0)).mean((1, 2, 3))
    print(p, "frames", n, "black (<8):", [i for i in range(n) if mean[i] < 8])
    print("  frozen (diff<0.05):", [i + 1 for i in range(n - 1) if d[i] < 0.05])
    big = [(i + 1, round(float(d[i]), 1)) for i in range(n - 1) if d[i] > 12]
    print("  big changes (cuts):", big)
    a = audio(p); sr = 48000
    hpd = np.abs(np.diff(a, 2)); thr = 8 * np.median(hpd) + 0.02
    cl = np.where(hpd > 0.25)[0] / sr
    print("  sample jumps >0.25 at s:", sorted(set(np.round(cl, 2)))[:20])
    if off:
        t0 = (off + 144) / 30
        for t in (t0 - 0.05, t0 - 0.01, t0 + 0.005, t0 + 0.02, t0 + 0.06):
            i = int(t * sr); print("  %.3f rms %.1f dB" % (t, 20 * np.log10(np.sqrt(np.mean(a[i:i + 240] ** 2)) + 1e-9)))
v = frames("scene2-r2.mp4")
picks = [0, 21, 23, 24, 26, 53, 54, 115, 117, 119, 134, 135, 143, 144, 149, 151, 153, 159, 161, 162, 164, 221]
cols = 8; rows = (len(picks) + cols - 1) // cols
s = Image.new("RGB", (cols * W, rows * (H + 22)), "white"); dr = ImageDraw.Draw(s)
for k, f in enumerate(picks):
    x, y = (k % cols) * W, (k // cols) * (H + 22)
    s.paste(Image.fromarray(v[f].astype(np.uint8)), (x, y + 22)); dr.text((x + 4, y + 4), f"f{f}", fill="black")
s.save("work/cuts-r2.jpg", quality=85)
