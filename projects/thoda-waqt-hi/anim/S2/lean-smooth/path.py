"""Head path of the lean, v14 against new, per 24 fps frame (plate px at 941 wide; the camera is the same slow push).
  .venv-parler/bin/python lean-smooth/path.py   -> path-plot.png, path.json
"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image

import track

HERE = Path(__file__).resolve().parent
P = HERE / "work" / "plates"
OLD = [(580, P / "S2-16a.png"), (585, P / "S2-16ab-lean-1.png"), (587, P / "S2-16b.png"), (595, P / "S2-16bc-lean-1.png"),
       (597, P / "S2-16bc-lean-2.png"), (599, P / "sobs-f599.png")]
CH = json.load(open(HERE / "frames" / "chart.json"))
NEW = [(580, P / "S2-16a.png")] + [(c["frame"], HERE / "frames" / f"{c['image']}.png") for c in CH["swaps"]] + \
      [(599, P / "sobs-f599.png")]


def per_frame(seq):
    pts = [(f, track.measure(Image.open(p))) for f, p in seq]
    out = {}
    for n in range(580, 604):
        m = [q for f, q in pts if f <= n][-1]
        out[n] = (m["x"], m["y"])
    return pts, out


def stats(fr):
    ns = sorted(fr)
    st = [float(np.hypot(fr[b][0] - fr[a][0], fr[b][1] - fr[a][1])) for a, b in zip(ns, ns[1:])]
    return st


po, fo = per_frame(OLD)
pn, fn = per_frame(NEW)
so, sn = stats(fo), stats(fn)
fig, ax = plt.subplots(1, 3, figsize=(16, 5))
for pts, c, l in ((po, "tab:red", "v14"), (pn, "tab:green", "new")):
    xs, ys = [q["x"] for _, q in pts], [q["y"] for _, q in pts]
    ax[0].plot(xs, ys, "-o", color=c, label=l)
    for (f, q) in pts:
        ax[0].annotate(str(f), (q["x"], q["y"]), fontsize=7, xytext=(3, 3), textcoords="offset points")
ax[0].invert_yaxis(); ax[0].set_aspect("equal"); ax[0].legend(); ax[0].set_title("head (hair centroid) path, plate px; numbers = first frame (v11 clock)")
ns = sorted(fo)
ax[1].step(ns, [fo[n][0] for n in ns], where="post", color="tab:red", label="v14 x")
ax[1].step(ns, [fn[n][0] for n in ns], where="post", color="tab:green", label="new x")
ax[1].step(ns, [fo[n][1] for n in ns], where="post", color="tab:red", ls="--", label="v14 y")
ax[1].step(ns, [fn[n][1] for n in ns], where="post", color="tab:green", ls="--", label="new y")
ax[1].legend(); ax[1].set_title("x and y per frame"); ax[1].set_xlabel("v11 frame (v14 clock = frame - 64)")
ax[2].bar([n - 0.2 for n in ns[1:]], so, 0.4, color="tab:red", label="v14")
ax[2].bar([n + 0.2 for n in ns[1:]], sn, 0.4, color="tab:green", label="new")
ax[2].legend(); ax[2].set_title("head step per frame (px)"); ax[2].set_xlabel("v11 frame")
plt.tight_layout(); plt.savefig(HERE / "path-plot.png", dpi=110)
json.dump(dict(unit="plate px at 941 wide, hair centroid", old=[dict(frame=f, **q) for f, q in po],
               new=[dict(frame=f, **q) for f, q in pn],
               old_steps=[round(s, 1) for s in so if s > 0], new_steps=[round(s, 1) for s in sn if s > 0],
               old_longest_hold_frames=8, new_longest_hold_frames=2), open(HERE / "path.json", "w"), indent=1)
print("old steps", [round(s, 1) for s in so if s > 0])
print("new steps", [round(s, 1) for s in sn if s > 0])
