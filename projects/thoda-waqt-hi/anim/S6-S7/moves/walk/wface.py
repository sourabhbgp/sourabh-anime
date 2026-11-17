"""S6-01 walk: every face is the approved plate's own head, never the model's (worker wface, 2026-11-17).
Drawings 0-8 (3/4 front to profile): S6-01a's head; 9-20 (lost profile to back): S6-01b's head (the closest angle).
Per drawing the model's head (hair + skin, colour matte) is measured; the plate head is scaled to its hair height,
placed on its hair top and centre (smoothed across drawings), the model's head pixels left outside are the clean
background of the other plate, then the plate head is pasted with its own matte. Body, legs, gate: the model's.
  .venv-parler/bin/python walk/wface.py        (reads walk/work/frames-model/, writes walk/frames/)
"""
import json, shutil, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd

HERE = Path(__file__).resolve().parent
FR = HERE / "frames"; ORIG = HERE / "work" / "frames-model"; WK = HERE / "work"
BOARD = HERE.parents[3] / "board" / "frames"
PW, PH = 941, 1672
if not ORIG.exists():
    ORIG.mkdir(parents=True)
    for p in FR.glob("walk-*.png"): shutil.copy2(p, ORIG / p.name)
ld = lambda p: np.asarray(Image.open(p).convert("RGB").resize((PW, PH), Image.LANCZOS), np.float32)
A, B = ld(BOARD / "S6-01a.png"), ld(BOARD / "S6-01b.png")
N = 21
D = [ld(ORIG / f"walk-{j:02d}.png") for j in range(N)]
CX = [534, 533, 528, 519, 506, 484, 461, 441, 423, 404, 386, 367, 347, 324, 295, 270, 250, 235, 225, 215, 215]
TY = [605, 607, 608, 608, 608, 606, 604, 601, 600, 600, 601, 600, 596, 586, 581, 569, 559, 550, 570, 580, 588]
SRC = ["A"] * 9 + ["B"] * 12
PL = {"A": (A, (480, 595, 590, 703)), "B": (B, (178, 578, 262, 657))}   # plate, head box (hair top .. collar)


def hair_box(F, box, it=2):
    """the hair blob (dark, grey, thick: thin gate bars are opened away), its matte and box."""
    x0, y0, x1, y1 = box
    a = F[y0:y1, x0:x1]
    mx, mn = a.max(2), a.min(2)
    hair = nd.binary_opening((mx < 62) & (mx - mn < 40), iterations=it)
    lab, n = nd.label(hair)
    sizes = nd.sum(np.ones_like(lab), lab, range(1, n + 1))
    hm = lab == 1 + int(np.argmax(sizes))
    hm = nd.binary_fill_holes(nd.binary_dilation(hm, iterations=it))
    ys, xs = np.nonzero(hm)
    return full(hm, box), (xs.min() + x0, ys.min() + y0, xs.max() + x0, ys.max() + y0)


def diff_head(F, bg, box, cut):
    """the head in F where it differs from the clean plate bg (same static camera), rows below cut dropped."""
    x0, y0, x1, y1 = box
    d = nd.gaussian_filter(np.abs(F - bg).max(2), 1)[y0:y1, x0:x1] > 30
    d = nd.binary_fill_holes(nd.binary_closing(d, iterations=2))
    d[max(0, cut - y0):] = False
    lab, n = nd.label(d)
    if n:
        sizes = nd.sum(np.ones_like(lab), lab, range(1, n + 1)); d = lab == 1 + int(np.argmax(sizes))
    return full(d, box)


def full(m, box):
    o = np.zeros((PH, PW), bool); x0, y0, x1, y1 = box; o[y0:y1, x0:x1] = m; return o


# plate heads: A = its difference from B (clean there), cut at the collar; B = the hair blob + the neck under it
PH_ = {}
_, hbA = hair_box(A, PL["A"][1])
PH_["A"] = (diff_head(A, B, (470, 595, 600, 703), 703), hbA)
mB, hbB = hair_box(B, PL["B"][1])
yy, xx = np.mgrid[0:PH, 0:PW]
neck = (np.hypot((xx - 222) / 16, (yy - 650) / 12) < 1) & (yy < 657)
PH_["B"] = (mB | neck, hbB)
# the model's head per drawing: hair box (for size and place); 0-10 also its full head (to cover the model's face)
meas = []
for j in range(N):
    box = (CX[j] - 75, TY[j] - 25, CX[j] + 75, TY[j] + 115)
    hm, hb = hair_box(D[j], box)
    old = None
    if j <= 10:
        old = diff_head(D[j], B if j <= 8 else A, box, hb[1] + 94)
    meas.append((old, hb))
# placement: scale = hair height ratio, top-centre aligned; smoothed (3-tap) inside each source run
raw = []
for j in range(N):
    s = SRC[j]; _, pb = PH_[s]; _, mb = meas[j]
    sc = (mb[3] - mb[1]) / (pb[3] - pb[1])
    raw.append([sc, (mb[0] + mb[2]) / 2, mb[1]])
raw = np.array(raw, float)
sm = raw.copy()
for run in (range(0, 9), range(9, N)):
    r = list(run)
    for c in range(3):
        v = raw[r, c]; pad = np.r_[v[0], v, v[-1]]
        sm[r, c] = (pad[:-2] + 2 * pad[1:-1] + pad[2:]) / 4
# back heads 9-19: the hair measure is noisy where gate bars touch the hair; a smooth fit (scale linear 1.33 > 1.15,
# the model's head shrinking as he nears the gate; place = quadratic fit of the measured hair top-centre)
r = np.arange(9, 20)
sm[r, 0] = np.linspace(1.33, 1.15, len(r))
for c in (1, 2):
    sm[r, c] = np.polyval(np.polyfit(r, raw[r, c], 2), r)
sm[0] = [1.0, (PH_["A"][1][0] + PH_["A"][1][2]) / 2, PH_["A"][1][1]]      # the ends are the plates exactly
sm[N - 1] = [1.0, (PH_["B"][1][0] + PH_["B"][1][2]) / 2, PH_["B"][1][1]]


def place(P, m, hb, sc, cx, top):
    """plate P's head (matte m, hair box hb) scaled by sc about its hair top-centre to (cx, top): rgb + alpha full frame."""
    hx, hy = (hb[0] + hb[2]) / 2, hb[1]
    M = np.diag([1 / sc, 1 / sc]); off = (hy - top / sc, hx - cx / sc)
    al = nd.gaussian_filter(m.astype(np.float32), 0.8)
    al = nd.affine_transform(al, M, offset=off, order=1, mode="constant")
    rgb = np.stack([nd.affine_transform(P[..., c], M, offset=off, order=1, mode="nearest") for c in range(3)], -1)
    return rgb, np.clip(al, 0, 1)[..., None]


log = []
for j in range(N):
    s = SRC[j]; P, _ = PL[s]; pm, pb = PH_[s]
    sc, cx, top = sm[j]
    rgb, al = place(P, pm, pb, sc, cx, top)
    if sc > 1.05:                                                    # the upscaled head: unsharp to the drawing's line weight
        bl = np.stack([nd.gaussian_filter(rgb[..., c], 1.2) for c in range(3)], -1)
        rgb = np.clip(rgb + 0.7 * (rgb - bl), 0, 255)
    chin = top + (PH_[s][0].nonzero()[0].max() - pb[1]) * sc - 10      # the pasted head's lowest row, less 10 px
    out = D[j].copy()
    # the model's head pixels the plate head does not cover: the clean background of the other plate
    bg = B if j <= 8 else A
    fill = np.zeros((PH, PW), bool) if meas[j][0] is None else nd.binary_dilation(meas[j][0], iterations=3) & (al[..., 0] < 0.5)
    fill[int(chin):] = False                                         # below the chin the model's own neck stays
    fa = nd.gaussian_filter(fill.astype(np.float32), 1.0)[..., None]
    out = out * (1 - fa) + bg * fa
    out = out * (1 - al) + rgb * al
    if j in (0,): out = D[j]                                         # drawing 0 already is S6-01a's head (diff 4/255)
    Image.fromarray(np.clip(out + .5, 0, 255).astype(np.uint8)).save(FR / f"walk-{j:02d}.png")
    log.append(dict(drawing=j, face="S6-01a" if s == "A" else "S6-01b", scale=round(sc, 3), cx=round(cx, 1),
                    top=round(top, 1), raw=[round(v, 1) for v in raw[j]], fill_px=int(fill.sum())))
(WK / "wface.json").write_text(json.dumps(log, indent=1))
for l in log: print(l)
