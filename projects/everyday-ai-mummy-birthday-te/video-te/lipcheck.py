"""Render-level lip check: in each talking shot, the mouth region must change on the frames where the Telugu state
changes, and stay still where it does not. Uses the final MP4 and mouths.json (per-speaker tracks, posted frames)."""
import json, subprocess, sys
import numpy as np
V = sys.argv[1]
T = json.load(open("mouths.json"))
# (label, first posted frame, end frame, speaker, box x, y, size) ; box = mouth overlay in frame px, padded below
SH = [("hook a", 0, 83, "MUMMY", 517.5, 585.7, 202.7),
      ("s1 twirl", 417 + 180, 417 + 294, "MUMMY", 405, 246.8, 300), ("s1 beta", 417 + 294, 417 + 363, "BETA", 142.5, 675.8, 345),
      ("s1 ask", 417 + 429, 417 + 500, "MUMMY", 450, 246.8, 300),
      ("s2 talk", 992 + 119, 992 + 178, "MUMMY", 270, 498.4, 270),
      ("s3 give 1", 1419, 1419 + 74, "MUMMY", 202.5, 657.4, 247.5), ("s3 give 2", 1419 + 117, 1419 + 162, "MUMMY", 202.5, 657.4, 247.5),
      ("s3 wave", 1419 + 162, 1419 + 201, "BETA", 708.8, 631.1, 217.5),
      ("s5 call a", 2045, 2045 + 72, "MUMMY", 517.5, 585.7, 202.7), ("s5 call c", 2045 + 117, 2045 + 152, "MUMMY", 517.5, 585.7, 202.7),
      ("s5 angry d", 2045 + 152, 2045 + 234, "BETA", 630.3, 677.1, 255.8), ("s5 angry f", 2045 + 269, 2045 + 308, "BETA", 630.3, 677.1, 255.8),
      ("s5 door k", 2045 + 479, 2045 + 632, "MUMMY", 360, 359.6, 247.5),
      ("s7 twirl", 3097 + 146, 3097 + 208, "MUMMY", 405, 246.8, 300), ("s7 give", 3097 + 208, 3097 + 281, "MUMMY", 202.5, 657.4, 247.5),
      ("s7 angry", 3097 + 281, 3097 + 336, "BETA", 630.3, 677.1, 255.8)]
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", V, "-vf", "format=gray", "-f", "rawvideo", "-"], capture_output=True, check=True).stdout
fr = np.frombuffer(raw, np.uint8).reshape(-1, 1920, 1080)
bad = 0
for lab, a, b, spk, x, y, s in SH:
    st = T[spk][a:b]
    x0, y0, x1, y1 = int(x + s * .2), int(y + s * .45), int(x + s * .8), int(y + s * .95)  # lower face: the mouth
    d = [float(np.mean(np.abs(fr[f, y0:y1, x0:x1].astype(int) - fr[f - 1, y0:y1, x0:x1].astype(int)))) for f in range(a + 1, b)]
    ch = [st[i] != st[i - 1] for i in range(1, len(st))]
    DIP = [(3097 + round(a * 30), 3097 + round(b * 30)) for a, b in ((4.55, 5.15), (6.62, 7.22), (9.07, 9.67))]
    keep = [not any(p <= a + 1 + i <= q for p, q in DIP) for i in range(len(d))]
    d = [v for v, k in zip(d, keep) if k]; ch = [c for c, k in zip(ch, keep) if k]
    base = np.median([v for v, c in zip(d, ch) if not c] or [0])
    hit = sum(1 for v, c in zip(d, ch) if c and v > base + 1.0)
    false = sum(1 for v, c in zip(d, ch) if not c and v > base + 1.5)
    n = sum(ch)
    ok = n == 0 or (hit / n > 0.8 and false <= 2)
    bad += not ok
    print(f"{lab:12s} {spk:5s} frames {b - a:3d} state changes {n:3d} seen {hit:3d} unexplained jumps {false:2d} open frames {sum(1 for v in st if v):3d} {'OK' if ok else 'CHECK'}")
print("shots to check:", bad)
