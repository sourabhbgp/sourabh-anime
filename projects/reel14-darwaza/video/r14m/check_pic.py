#!/usr/bin/env python3
"""r14m: end-to-end check of a spliced picture against r14l and the package clips (one decode pass).
Every r14l frame outside the replaced ranges must equal its r14m frame (shift -12 after the s6 range); every frame
inside a range is compared with the clip's own decoded frame (codec only: mean abs diff small).
Run: ../../.venv-parler/bin/python video/r14m/check_pic.py <r14m.mp4> a,b,clip,n [...]"""
import sys, subprocess, json
import numpy as np
from pathlib import Path
W, H = 1080, 1920; FB = W * H * 3
def dec(p):
    return subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(p), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
def rd(d):
    b = d.stdout.read(FB); return None if len(b) < FB else np.frombuffer(b, np.uint8)
out = Path(sys.argv[1]); reps = []
for t in sys.argv[2:]:
    a, b, c, n = t.split(","); reps.append((int(a), int(b), Path(c), int(n)))
reps.sort()
dm, dn = dec("video/r14/darwaza-r14l.mp4"), dec(out)
res = {}; outside_bad = 0; i = 0; o = 0
for a, b, c, n in reps:
    while i < a:
        x, y = rd(dm), rd(dn); i += 1; o += 1
        if not np.array_equal(x, y): outside_bad += 1
    for _ in range(a, b): rd(dm); i += 1
    dc = dec(c); ds = []
    for k in range(n):
        y, z = rd(dn), rd(dc); o += 1
        ds.append(float(np.abs(y.astype(np.int16) - z).mean()))
    dc.kill()
    res[f"[{a},{b}) {c.name}"] = dict(frames=n, mean=round(float(np.mean(ds)), 2), worst=round(max(ds), 2))
while True:
    x, y = rd(dm), rd(dn)
    if x is None or y is None:
        tail = (x is None) != (y is None); break
    if not np.array_equal(x, y): outside_bad += 1
    i += 1; o += 1
print(json.dumps(dict(r14l_frames=i, out_frames=o, outside_frames_differ=outside_bad, count_mismatch_at_end=tail, ranges=res), indent=1))
