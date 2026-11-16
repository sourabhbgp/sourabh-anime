"""Sobs pilot: checks on a rendered try (reads work/<tag>-schedule.json and work/<tag>-keep.npy).
  python checks.py --tag t1
    -> work/<tag>-checks.json and pictures: -peaks.png (rest, catch 1, catch 2 at full size), -phone.png (the same
       at phone size), -strip-c1.png / -strip-c2.png (every frame of each catch, 2x crop), -edges.png (the overlap
       edges at 3x on the peak frame), -changed.png (what differs from v8 on the peak frame)."""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd

A = sys.argv[1:]
sys.argv = sys.argv[:1]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parent))
import lib                                              # noqa: E402
import build_slideshow_v8 as B                          # noqa: E402

TAG = A[A.index("--tag") + 1] if "--tag" in A else "t1"
FPS = 24
S = json.loads((HERE / "work" / f"{TAG}-schedule.json").read_text())
rows = S["rows"]
keep = np.load(HERE / "work" / f"{TAG}-keep.npy")       # screen frames from 25.0 s
K0 = round(25.0 * FPS)
clips = {c: lib.Clip(HERE / c) for c in {r["clip"] for r in rows}}
m = next(iter(clips.values())).m
pc = next(iter(clips.values())).pc
ring = (m > 0.05) & (m < 0.6)
core = nd.binary_erosion(m > 0.95, iterations=12).astype(np.float32)
used = sorted({(r["clip"], r["model_frame"]) for r in rows})
seam = {u: float(np.abs(clips[u[0]].frames[u[1]] - pc).mean(2)[ring].mean()) for u in used}
lap = {u: lib.lap_energy(clips[u[0]].frames[u[1]], core) for u in used}
lap_plate = lib.lap_energy(pc, core)
# frame to frame: mean abs change inside the mask between consecutive output drawings (a pop shows as a spike)
step = []
for a, b in zip(rows, rows[1:]):
    fa, fb = clips[a["clip"]].frames[a["model_frame"]], clips[b["clip"]].frames[b["model_frame"]]
    step.append(round(float((np.abs(fb - fa).mean(2) * m).sum() / m.sum()), 2))
trav = [r["got_px"] for r in rows]
dstep = [round(abs(b - a), 1) for a, b in zip(trav, trav[1:])]
# against v8 itself: the same frames built from the plain plate
v8 = np.stack([B.frame((K0 + k) / FPS) for k in range(len(keep))])
diff = np.abs(keep.astype(np.int16) - v8.astype(np.int16)).max(3)
changed = [int((d > 24).sum()) for d in diff]
kpk = int(np.argmax(changed))


def screen_box(box, t):
    """plate px box -> screen px box under the camera at t."""
    bx = B.box_at(B.SHOTS[-1], t)
    im, ox, oy, bw, bh = B.plate("S2-16c")
    f = lambda x, y: ((x - ox - bw * bx[0] / 100) / (bw * bx[2] / 100) * B.W, (y - oy - bh * bx[1] / 100) / (bh * bx[3] / 100) * B.H)   # noqa: E731
    (x0, y0), (x1, y1) = f(box[0], box[1]), f(box[2], box[3])
    return [int(max(0, x0)), int(max(0, y0)), int(min(B.W, x1)), int(min(B.H, y1))]


still = {}
for name, pbox in (("her face", (606, 470, 800, 700)), ("his head + her hand on it", (380, 500, 600, 735)),
                   ("her saree + braid", (620, 720, 941, 1672)), ("room left of them", (0, 0, 300, 640))):
    worst = 0
    for k in range(len(keep)):
        x0, y0, x1, y1 = screen_box(pbox, (K0 + k) / FPS)
        worst = max(worst, int(diff[k][y0:y1, x0:x1].max()))
    still[name] = worst
res = dict(tag=TAG, drawings_used=len(used), sharpness_plate=round(lap_plate, 2),
           sharpness_used_min_max=[round(min(lap.values()), 2), round(max(lap.values()), 2)],
           seam_mean_abs_max=round(max(seam.values()), 2),
           seam_worst=[f"{u[0].split('/')[-1]} f{u[1]}" for u in sorted(seam, key=seam.get)[-3:]],
           frame_to_frame_change_in_mask=dict(median=float(np.median(step)), max=max(step),
                                              at=rows[int(np.argmax(step)) + 1]["t"]),
           travel_step_px=dict(max=max(dstep), list=dstep),
           changed_px_vs_v8=dict(peak=max(changed), at=round((K0 + kpk) / FPS, 3),
                                 catch1=max(changed[2:20]), breath=max(changed[60:])),
           max_level_difference_vs_v8_in_still_areas=still)
(HERE / "work" / f"{TAG}-checks.json").write_text(json.dumps(res, indent=1))
print(json.dumps(res, indent=1))

# ---- pictures
t_c1 = max(range(2, 20), key=lambda k: changed[k]); t_c2 = kpk
trip = [0, t_c1, t_c2]
full = Image.new("RGB", (B.W * 3 + 40, B.H), (255, 255, 255))
for j, k in enumerate(trip):
    full.paste(Image.fromarray(keep[k]), (j * (B.W + 20), 0))
full.save(HERE / "work" / f"{TAG}-peaks.png")
full.resize((full.size[0] * 720 // B.H, 720), Image.LANCZOS).save(HERE / "work" / f"{TAG}-phone.png")
for nm, k0, k1 in (("c1", 2, 22), ("c2", 22, 44)):
    x0, y0, x1, y1 = screen_box((0, 560, 720, 1120), (K0 + k0) / FPS)
    th = []
    for k in range(k0, k1):
        t_ = Image.fromarray(keep[k][y0:y1, x0:x1]).resize(((x1 - x0) // 2, (y1 - y0) // 2), Image.LANCZOS)
        r = rows[k]
        ImageDraw.Draw(t_).text((6, 4), f"{r['t']:.3f} f{r['model_frame']} {r['got_px']}px", fill=(255, 70, 70))
        th.append(t_)
    w, h = th[0].size
    cols = 5
    sh = Image.new("RGB", (w * cols, h * ((len(th) + cols - 1) // cols)))
    for j, t_ in enumerate(th):
        sh.paste(t_, (j % cols * w, j // cols * h))
    sh.save(HERE / "work" / f"{TAG}-strip-{nm}.png")
x0, y0, x1, y1 = screen_box((330, 640, 620, 1010), (K0 + t_c2) / FPS)
e = Image.new("RGB", ((x1 - x0) * 2 * 2 + 10, (y1 - y0) * 2), (255, 255, 255))
e.paste(Image.fromarray(v8[t_c2][y0:y1, x0:x1]).resize(((x1 - x0) * 2, (y1 - y0) * 2), Image.LANCZOS), (0, 0))
e.paste(Image.fromarray(keep[t_c2][y0:y1, x0:x1]).resize(((x1 - x0) * 2, (y1 - y0) * 2), Image.LANCZOS), ((x1 - x0) * 2 + 10, 0))
e.save(HERE / "work" / f"{TAG}-edges.png")
v = v8[t_c2].astype(np.float32) * 0.35
v[diff[t_c2] > 24] = (255, 60, 60)
Image.fromarray(v.astype(np.uint8)).save(HERE / "work" / f"{TAG}-changed.png")
