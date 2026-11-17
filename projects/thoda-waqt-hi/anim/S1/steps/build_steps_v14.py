"""Thoda Waqt S1: the girl WALKS in shot 8 (17.10 to 18.51), on her two step sounds (worker s1steps, 2026-11-18;
ART-BRIEF-S1-STEPS.md). The drop-in for S1 v14: v13 with ONE change, nothing else moves.

Sourabh: at 0:17 to 0:18 two of her steps are heard but she stands still. The sound is right (her exit starts 17.12,
her steps are in the approved mix at 17.47 and 18.14, the puddle step at 19.29); the picture was missing: the plan's
"umbrella slides away, a later layer" was never built. So the picture is fixed, the audio is v13's bytes.

The walk (the kitchen method, see build_assets.py): ONE plate. The umbrella is the plate's own pixels; under its rim the
skirt and feet are six Codex in-place drawings; her old place is the clean road. She walks AWAY up the lane, seen from
high behind (as S1-05pb shows her next, far up the lane; the steps pan right and go far in the mix):
  - on THREES (24 fps clock; 30 fps reads the same clock): the whole figure holds 3 frames, then moves on
  - contacts ON the sounds: LEFT foot lands f419 (17.458; sound 17.47), RIGHT foot lands f435 (18.125; sound 18.14);
    the front foot alternates L, R. Per step: contact 6 fr, lift 3 fr, passing 7 fr.
  - the path: toward the lane's vanishing point, she gets smaller as she goes (a scale about (930, 250) in plate
    pixels, so the umbrella's right edge never moves right: the v12 safe-zone reframe holds, the camera is v12's)
  - body calm: a 2 px dip after each contact, nothing else; no rotation, no warp
  - rain: the far and mid rain stay behind her where she IS (the matte moves with her), the road rings are the plate's
Every other shot, the camera, the timing and the audio are v13's (GOP splice; only frames 16.83 to 18.71 re-encode).

  python build_steps_v14.py [--fps 30]   -> S1-motion-v14-steps.mp4 (or S1-motion-v14-steps-30fps.mp4), in this folder
  python build_steps_v14.py --still T    -> work/still_T.png
To take it as S1 v14: copy the two files to ../S1-motion-v14.mp4 and ../S1-motion-v14-30fps.mp4 (or import this module
before any later change: it only wraps B.animated_plate for S1-05ta).
"""
import json
import math
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage as nd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "motion"))
import build_motion_v13 as V13           # noqa: E402

B, vA = V13.B, V13.vA
RFPS = B.RFPS
NAME = "S1-05ta"
AS = HERE / "assets"
META = json.loads((AS / "meta.json").read_text())
FX0, FY0, FX1, FY1 = META["fig_box"]
CX0, CY0, CW, CH = META["crop"]

# ---------------------------------------------------------------- the walk chart (24 fps frame numbers)
# (first frame of the hold, drawing): p1 L contact, p2 R lift, p3 R passing, p4 R contact, p5 L lift, p6 L passing
TICKS = [(404, "p4"), (407, "p4"), (410, "p5"), (413, "p6"), (416, "p6"),
         (419, "p1"), (422, "p1"), (425, "p2"), (428, "p3"), (431, "p3"),
         (435, "p4"), (438, "p4"), (441, "p5"), (444, "p6"), (447, "p6")]
CONTACTS = {419: "L", 435: "R"}                     # the front foot at each contact drawing: alternates
DIP = {407: 2.0, 422: 2.0, 438: 2.0}                # plate px down, the hold after each contact
F0 = TICKS[0][0]
PIVOT = (930.0, 250.0)                              # plate px: the scale's fixed point (the lane's far end side)
KAPPA = 4.375 / 995.0                               # per frame: 70 plate px a step (16 frames) at her start depth
FEET = (742.0, 1270.0)                              # plate px: under her feet (the soft shadow)
WIN = (16.875, 18.66)                               # shot 8 on screen (both joins)

_fig = {}
_clean = {}


def state(t):
    """The drawing, the scale and the dip at scene time t."""
    f = t * 24.0 + 1e-3
    k = 0
    for i, (f0, _p) in enumerate(TICKS):
        if f >= f0:
            k = i
    f0, pose = TICKS[k]
    return pose, math.exp(-KAPPA * (f0 - F0)), DIP.get(f0, 0.0)


def fig(pose):
    if pose not in _fig:
        a = np.asarray(Image.open(AS / f"fig-{pose}.png").convert("RGBA")).astype(np.float32)
        al = a[..., 3:4] / 255.0
        _fig[pose] = np.dstack([a[..., :3] * al, al[..., 0]])        # premultiplied
    return _fig[pose]


def clean():
    if not _clean:
        _clean["plate"] = np.asarray(Image.open(AS / "clean-plate.png").convert("RGB")).astype(np.float32)
        k = np.zeros(_clean["plate"].shape[:2], np.float32)
        k[CY0:CY0 + CH, CX0:CX0 + CW] = np.asarray(Image.open(AS / "hole.png").convert("L")).astype(np.float32) / 255.0
        _clean["hole"] = k
    return _clean["plate"], _clean["hole"]


def placed(pose, s, dip, shape):
    """The figure at scale s about PIVOT (+ dip): (premultiplied rgb, alpha) on a full plate-size canvas, and its box."""
    f = fig(pose)
    h, w = f.shape[:2]
    nw, nh = max(1, round(w * s)), max(1, round(h * s))
    x0 = round(PIVOT[0] + s * (FX0 - PIVOT[0]))
    y0 = round(PIVOT[1] + s * (FY0 - PIVOT[1]) + dip)
    if (nw, nh) == (w, h):
        g = f
    else:
        g = np.dstack([np.asarray(Image.fromarray(f[..., c], "F").resize((nw, nh), Image.LANCZOS)) for c in range(4)])
        g[..., 3] = np.clip(g[..., 3], 0, 1)
    H, W = shape
    assert x0 >= 0 and y0 >= 0 and x0 + nw <= W and y0 + nh <= H, (x0, y0, nw, nh)
    return g, (x0, y0, x0 + nw, y0 + nh)


def shadow(s, dip, shape):
    """A soft dark patch on the wet road under her feet (her reflection), plate size, 0..1."""
    H, W = shape
    cx = PIVOT[0] + s * (FEET[0] - PIVOT[0])
    cy = PIVOT[1] + s * (FEET[1] - PIVOT[1]) + dip
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    d = ((xx - cx) / (62.0 * s)) ** 2 + ((yy - cy) / (44.0 * s)) ** 2
    return 0.38 * np.exp(-1.6 * d)


_orig_animated = B.animated_plate


def animated_plate(name, t, weather=True):
    out = _orig_animated(name, t, weather)
    if name != NAME:
        return out
    pose, s, dip = state(t)
    cp, hole = clean()
    a = out.astype(np.float32)
    a = a * (1 - hole[..., None]) + cp * hole[..., None]            # her old place: the clean road
    H, W = a.shape[:2]
    a *= (1 - shadow(s, dip, (H, W)))[..., None]
    g, (x0, y0, x1, y1) = placed(pose, s, dip, (H, W))
    reg = a[y0:y1, x0:x1]
    a[y0:y1, x0:x1] = g[..., :3] + reg * (1 - g[..., 3:4])
    # the rain mattes follow her: the plate's person matte without her old blob, plus her where she is now
    c = B.cfg(name)
    if "_m0" not in c:
        m0 = {k: (None if v is None else v.copy()) for k, v in c["mattes"].items()}
        for v in m0.values():
            if v is not None:
                v[760:1340, 500:] = 0.0                              # her blob in the plate (he is left of x 470)
        c["_m0"] = m0
    al = np.zeros((H, W), np.float32)
    al[y0:y1, x0:x1] = g[..., 3]
    al = nd.binary_fill_holes(al > 0.5).astype(np.float32)
    c["mattes"] = {k: (al if v is None else np.maximum(v, al)) for k, v in c["_m0"].items()}
    return np.clip(a + 0.5, 0, 255).astype(np.uint8)


assert B.render_shot.__globals__ is vars(B), "render_shot must read B.animated_plate"
B.animated_plate = animated_plate
frame = B.frame
SUF = "" if RFPS == 24 else f"-{RFPS}fps"
OLD = HERE.parent / f"S1-motion-v13{SUF}.mp4"
OUT = HERE / f"S1-motion-v14-steps{SUF}.mp4"
WORK = HERE / "work"


def changed_frames():
    return list(range(int(WIN[0] * RFPS) - 1, int(WIN[1] * RFPS) + 2))


def render_job(job):
    ns, d = job
    for n in ns:
        p = Path(d) / f"f{n:05d}.png"
        if not p.exists():
            Image.fromarray(frame(n / RFPS)).save(p, compress_level=1)
    return len(ns)


class Frames(dict):
    def __getitem__(self, k):
        return np.asarray(Image.open(dict.__getitem__(self, k)).convert("RGB"))


def main():
    from multiprocessing import get_context
    sys.path.insert(0, str(HERE.parents[1] / "JOIN"))
    import qafix_tools as Q
    assert [CONTACTS[k] for k in sorted(CONTACTS)] == ["L", "R"]
    ns = changed_frames()
    d = WORK / f"frames-{RFPS}"
    d.mkdir(parents=True, exist_ok=True)
    jobs = int(B.arg("--jobs", 3))
    print(f"rendering {len(ns)} frames ({ns[0]} to {ns[-1]}) with {jobs} jobs -> {d}", flush=True)
    with get_context("spawn").Pool(jobs) as pool:
        pool.map(render_job, [(ns[k::jobs], str(d)) for k in range(jobs)])
    info = Q.splice(OLD, Frames({n: d / f"f{n:05d}.png" for n in ns}), OUT)
    (WORK / f"splice-{RFPS}.json").write_text(json.dumps(info, indent=1, default=str))
    print("wrote", OUT)


if __name__ == "__main__":
    if "--still" in sys.argv:
        t = float(B.arg("--still", 0))
        WORK.mkdir(parents=True, exist_ok=True)
        Image.fromarray(frame(t)).save(WORK / f"still_{t:.3f}.png")
        print(WORK / f"still_{t:.3f}.png")
    else:
        main()
