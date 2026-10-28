"""Step 6 (walk_v2B, venv python): cut the legs + flip-flops from the 8 ChatGPT walk panels.

Run: ~/Desktop/blender-experiments/.venv/bin/python tools/cutout/06_legs_prep.py   (from final/)
In:  art/wip/cutout/refs/walk_ref_01..08.png (435 px panels: contact R, down, passing, up, contact L, down,
     passing, up), parts.json + parts/shorts.png (our shorts), S1-02i (skin colour).
Out: art/wip/cutout/parts/legs_v2/pose_N.png (RGBA, upscaled by SX0 in both axes) + legs_v2.json
     (per pose: image size, panel hem y, shorts centre x, each foot's floor point, in that image's pixels).

Legs = everything of the figure below the panel's shorts hem (+HEM_SKIP px), white removed with a soft edge.
The thigh tops are extended upward (each column repeats its top pixel) so they tuck under OUR shorts.
Skin is matched to S1-02i's leg skin with a per-channel gain (skin-like pixels only).
"""
import json, os
import numpy as np, cv2
from PIL import Image, ImageFilter

FINAL = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CUT = FINAL + "/art/wip/cutout"
OUT = CUT + "/parts/legs_v2"
os.makedirs(OUT, exist_ok=True)
HEM_SKIP = 3      # panel px below the shorts blob dropped (the hem's own outline)
EXTEND = 30       # panel px the thigh tops are extended upward (hidden under our shorts)
OUR_SKIN = np.array([219.0, 165.0, 128.0])  # median leg skin in S1-02i (measured from parts/legR.png)

# our shorts: hem and width (same relative height as the panel measure)
meta = json.load(open(CUT + "/parts.json"))
x0, y0, x1, y1 = meta["parts"]["shorts"]["bbox"]
sa = np.array(Image.open(CUT + "/parts/shorts.png"))[..., 3] > 128
OUR_HEM = float(np.median([y0 + np.nonzero(sa[:, c])[0].max() for c in range(sa.shape[1]) if sa[:, c].any()]))


def our_width(dy):
    r = np.nonzero(sa[int(OUR_HEM - dy) - y0])[0]
    return r.max() - r.min() + 1, x0 + (r.max() + r.min()) / 2


def analyse(i):
    a = np.array(Image.open(CUT + "/refs/walk_ref_%02d.png" % i).convert("RGB")).astype(np.float32)
    H, W, _ = a.shape
    white = (a.min(2) > 225).astype(np.uint8)
    ff = white.copy(); m = np.zeros((H + 2, W + 2), np.uint8)
    for p in [(0, 0), (W - 1, 0), (0, H - 1), (W - 1, H - 1)]:
        if ff[p[1], p[0]] == 1:
            cv2.floodFill(ff, m, p, 2)
    fig = ff != 2
    L = a.mean(2); sat = a.max(2) - a.min(2)
    dark = ((L < 80) & (sat < 40) & fig).astype(np.uint8)
    op = cv2.morphologyEx(dark, cv2.MORPH_OPEN, np.ones((7, 7), np.uint8))
    n, lab, st, c = cv2.connectedComponentsWithStats(op)
    j = max([j for j in range(1, n) if 150 < c[j][1] < 330], key=lambda j: st[j, 4])
    sh = lab == j
    ys, xs = np.nonzero(sh)
    hem = np.full(W, -1)
    for x in range(xs.min(), xs.max() + 1):
        col = np.nonzero(sh[:, x])[0]
        if len(col):
            hem[x] = col.max()
    return a, fig, sh, hem, (xs.min(), xs.max(), ys.min(), ys.max())


info = {"our_hem": OUR_HEM, "poses": {}}
cuts = []
for i in range(1, 9):
    a, fig, sh, hem, bb = analyse(i)
    H, W, _ = a.shape
    hm = float(np.median(hem[hem > 0]))
    r = np.nonzero(fig[int(hm - 25), bb[0] - 6:bb[1] + 7])[0]
    width = r.max() - r.min() + 1
    centre = bb[0] - 6 + (r.max() + r.min()) / 2
    # legs: figure pixels below the hem (per column; outside the shorts columns, below the median hem)
    yy = np.arange(H)[:, None].repeat(W, 1)
    hcol = np.where(hem > 0, hem, int(hm)).astype(np.float32)[None, :].repeat(H, 0)
    legs = fig & ~sh & (yy > hcol + HEM_SKIP) & (yy > bb[2] + 20)
    n, lab, st, _ = cv2.connectedComponentsWithStats(legs.astype(np.uint8))
    keep = np.zeros_like(legs)
    for j in range(1, n):
        if st[j, 4] > 30:
            keep |= lab == j
    legs = keep
    # background trapped between the legs (poses 3, 7): thick near-white areas; thin white sandal edges survive
    wt = ((a.min(2) > 222) & legs).astype(np.uint8)
    wt = cv2.morphologyEx(wt, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    legs &= ~(cv2.dilate(wt, np.ones((3, 3), np.uint8)) > 0)
    # soft alpha from whiteness on the boundary, un-premultiply from white
    alpha = legs.astype(np.float32)
    edge = legs & ~(cv2.erode(legs.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0)
    ewhite = np.clip((a.min(2) - 150) / 105.0, 0, 1)
    alpha[edge] = 1 - ewhite[edge] * 0.85
    # edge pixels take the darkest neighbour (the outline ink): un-premultiplying from white left light dots (v2B)
    rgb = a.copy()
    ink = cv2.erode(a, np.ones((3, 3), np.uint8))
    rgb[edge] = ink[edge]
    # skin gain (skin-like pixels only, soft weight)
    sk = legs & (a[..., 0] > a[..., 1]) & (a[..., 1] > a[..., 2]) & (a[..., 0] - a[..., 2] > 50) & (a.mean(2) > 120)
    gain = OUR_SKIN / np.median(a[sk], 0)
    wsk = np.clip(((a[..., 0] - a[..., 2]) - 30) / 40.0, 0, 1) * np.clip((a.mean(2) - 90) / 40.0, 0, 1)
    rgb = rgb * (1 + (gain[None, None, :] - 1) * wsk[..., None])
    # extend the thigh tops upward: each column repeats its top leg pixel for EXTEND px
    top = np.full(W, -1)
    for x in range(W):
        col = np.nonzero(legs[:, x])[0]
        if len(col) and col.min() <= hcol[0, x] + HEM_SKIP + 6:
            top[x] = col.min()
    for x in range(W):
        t = top[x]
        if t > 0:
            t2 = min(t + 2, H - 1)
            if not legs[t2, x]:
                t2 = t
            for y in range(max(t - EXTEND, 0), t):
                rgb[y, x] = rgb[t2, x]
                alpha[y, x] = alpha[t2, x]
    ys, xs = np.nonzero(alpha > 0)
    cx0, cx1, cy0, cy1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
    # feet floor points: lowest rows of each side (split at the shorts centre)
    # feet floor points: split the feet at the biggest jump of the bottom profile near the middle
    prof = np.full(W, -1.0)
    for x in range(W):
        col = np.nonzero(legs[:, x])[0]
        if len(col):
            prof[x] = col.max()
    xs_ = np.nonzero(prof > 0)[0]
    lo, hi = xs_.min(), xs_.max()
    span = hi - lo
    best, split = -1, int(centre)
    for x in range(int(lo + 0.3 * span), int(lo + 0.7 * span)):
        jump = abs(prof[x + 1] - prof[x]) if prof[x] > 0 and prof[x + 1] > 0 else 999
        if jump > best:
            best, split = jump, x + 1
    feet = {}
    for side, sel in (("L", np.arange(W) < split), ("R", np.arange(W) >= split)):
        m = legs.copy(); m[:, ~sel] = False
        fy, fx = np.nonzero(m)
        yb = fy.max()
        s_ = fy >= yb - 4
        feet[side] = [float(fx[s_].mean() - cx0), float(yb + 1 - cy0)]
    cuts.append(dict(i=i, rgb=rgb[cy0:cy1, cx0:cx1], alpha=alpha[cy0:cy1, cx0:cx1], width=width,
                     hem=hm - cy0, centre=centre - cx0, feet=feet, gain=gain.tolist()))

ow, oc = our_width(int(round(np.median([c["width"] for c in cuts]) * 0 + 58)))
SX0 = float(ow / np.median([c["width"] for c in cuts]))
info["sx0"] = SX0
info["our_width_at_hem-58"] = float(ow)
for c in cuts:
    h, w = c["alpha"].shape
    W2, H2 = int(round(w * SX0)), int(round(h * SX0))
    rgba = np.dstack([np.clip(c["rgb"], 0, 255), c["alpha"] * 255]).astype(np.uint8)
    im = Image.fromarray(rgba, "RGBA").resize((W2, H2), Image.LANCZOS)
    # mild sharpen of the colour only (the panels are 435 px, upscaled about 2.2x)
    rgb = im.convert("RGB").filter(ImageFilter.UnsharpMask(radius=1.6, percent=60, threshold=2))
    im = Image.merge("RGBA", (*rgb.split(), im.split()[3]))
    im.save(OUT + "/pose_%d.png" % c["i"])
    k = SX0 * W2 / w
    info["poses"][str(c["i"])] = dict(size=[W2, H2], hem=c["hem"] * SX0, centre=c["centre"] * SX0,
                                      feet={s: [v[0] * SX0, v[1] * SX0] for s, v in c["feet"].items()},
                                      panel_width=int(c["width"]), skin_gain=[round(g, 3) for g in c["gain"]])
json.dump(info, open(CUT + "/legs_v2.json", "w"), indent=1)
print(json.dumps(info, indent=1)[:3000])
