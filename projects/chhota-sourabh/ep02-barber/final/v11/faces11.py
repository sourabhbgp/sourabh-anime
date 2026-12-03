#!/usr/bin/env python3
"""Ep 02 v11 faces (V11-BRIEF). (1) Registers the v11 Codex in-place edits (draw/out) onto their source drawings (ECC
affine; only pixels the edit changed, inside a face mask, are pasted) -> faces/<k>-clean.png:
  S03 (the close with matched eyes: same size, amber left / brown right), C-up2 (puppy-eye please), C-twitch2 (v10 twitch
  on the fixed eyes), BUL (squirm effort face), L-sneeze, FA-sniff, F-need (opening side look with needy brows),
  BCU-bliss / BCU-puff / BCU-stun (the new barber close, on the sharp redraw draw/out/BCU.png).
(2) Eye colour: the pickup faces (FA, FA-big, FA-sad, FA-sniff) get the picture-right iris recoloured brown (the master).
(3) The v11 separate-strand hair (hairmap11) on every boy face of the pre and end shots -> faces/<k>.png.
Run from ep02-barber: uv run --with opencv-python-headless --with numpy python final/v11/faces11.py"""
import json, sys
from pathlib import Path
import cv2
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
V11 = ROOT / "final/v11"
sys.path.insert(0, str(V11))
import hair  # noqa: E402  (v11)

OUT = V11 / "faces"; OUT.mkdir(exist_ok=True)
CL6 = ROOT / "final/v6/end/clean"
F9 = ROOT / "final/v9/faces"
F10 = ROOT / "final/v10/faces"
CROPS = json.load(open(V11 / "draw/crops.json"))
rd = lambda p: cv2.imread(str(p)).astype(np.float32)


def register(edit, full, box, base=None, ell=None, thr=38):
    """edit (path) of the crop `box` of `full` (array) -> pasted onto `base` (default full). ell: (cx, cy, rx, ry) in crop
    fractions for the paste mask (default the face ellipse)."""
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    crop = full[y0:y1, x0:x1]
    ed = cv2.resize(cv2.imread(str(edit)), (w, h), interpolation=cv2.INTER_AREA).astype(np.float32)
    g = lambda a: cv2.GaussianBlur(cv2.cvtColor(np.clip(a, 0, 255).astype(np.uint8), cv2.COLOR_BGR2GRAY), (0, 0), 1.5).astype(np.float32)
    M = np.eye(2, 3, dtype=np.float32)
    try:
        _, M = cv2.findTransformECC(g(crop), g(ed), M, cv2.MOTION_AFFINE, (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 200, 1e-6), None, 5)
    except cv2.error as e:
        print(edit.name, "ECC failed, identity", e)
    reg = cv2.warpAffine(ed, M, (w, h), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REFLECT)
    d = (np.abs(reg - crop).max(2) > thr).astype(np.uint8)
    d = cv2.morphologyEx(d, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    d = cv2.dilate(d, np.ones((15, 15), np.uint8)).astype(np.float32)
    e = np.zeros((h, w), np.float32)
    cx, cy, rx, ry = ell or (0.5, 0.53, 0.43, 0.43)
    cv2.ellipse(e, (int(w * cx), int(h * cy)), (int(w * rx), int(h * ry)), 0, 0, 360, 1, -1)
    m = cv2.GaussianBlur(e * d, (0, 0), 0.012 * w)[..., None]
    out = (full if base is None else base).copy()
    out[y0:y1, x0:x1] = out[y0:y1, x0:x1] * (1 - m) + reg * m
    print(Path(edit).name, "ECC shift", np.round(M[:, 2], 2), "scale", np.round([M[0, 0], M[1, 1]], 4))
    return out


def brown_iris(img, c, r):
    """recolour golden/yellow iris pixels inside the circle (c, r) to the master's dark chocolate brown (keeps the shading)"""
    out = img.copy()
    x, y = int(c[0]), int(c[1])
    sub = np.clip(out[y - r:y + r, x - r:x + r], 0, 255).astype(np.uint8)
    hsv = cv2.cvtColor(sub, cv2.COLOR_BGR2HSV).astype(np.float32)
    yy, xx = np.mgrid[-r:r, -r:r]
    circ = (xx * xx + yy * yy) < r * r
    gold = circ & (hsv[..., 0] >= 14) & (hsv[..., 0] < 32) & (hsv[..., 1] > 195) & (hsv[..., 2] > 130)   # the bright gold only (skin is < 180 sat)
    hsv2 = hsv.copy()
    hsv2[..., 0] = 10
    hsv2[..., 1] = np.minimum(hsv[..., 1] * 0.85, 200)
    hsv2[..., 2] = hsv[..., 2] * 0.55
    rgb2 = cv2.cvtColor(hsv2.astype(np.uint8), cv2.COLOR_HSV2BGR).astype(np.float32)
    m = cv2.GaussianBlur(gold.astype(np.float32), (0, 0), 0.8)[..., None]
    out[y - r:y + r, x - r:x + r] = out[y - r:y + r, x - r:x + r] * (1 - m) + rgb2 * m
    return out, int(gold.sum())


# landmarks (amber eye, brown eye, mouth) on a 600 px view of each face box (v10)
V5C = {"S1-03Wr1": [290, 760, 630, 1100], "S1-03r1": [200, 690, 760, 1250], "S1-08r2": [160, 730, 760, 1330],
       "FA": [120, 560, 500, 940], "FC-down": [70, 630, 390, 950], "FD-up": [180, 620, 680, 1120]}
LM = {"S1-03r1": [(195, 370), (355, 365), (275, 468)], "FA": [(240, 455), (365, 440), (290, 520)],
      "FC-down": [(240, 415), (360, 415), (300, 470)], "FD-up": [(210, 340), (345, 280), (345, 465)],
      "S1-08r2": [(235, 250), (395, 200), (330, 355)], "FA-big": [(260, 418), (392, 390), (319, 483)]}
V5C["FA-big"] = V5C["FA"]
for k in ("FA-sad", "FA-sniff"):
    V5C[k] = V5C["FA"]; LM[k] = LM["FA"]
LKEYS = ("S1-08r2", "L-up", "L-cross2", "L-twitch", "L-pre1", "L-pre2", "L-sneeze")
for k in LKEYS:
    V5C[k] = V5C["S1-08r2"]; LM[k] = LM["S1-08r2"]
CKEYS = ("S03", "C-up2", "C-twitch2", "BUL")
for k in CKEYS:
    V5C[k] = V5C["S1-03r1"]; LM[k] = LM["S1-03r1"]
SKIP = {"FD-up": ["lash", "edge_l"]}
for k in LKEYS:
    SKIP[k] = ["lash"]
SKIN = {"FD-up", "FC-down", "FA-big"} | set(LKEYS)
WMUL = {"FA": 1.45, "FA-big": 1.45, "FA-sad": 1.45, "FA-sniff": 1.45, "FC-down": 1.45, "FD-up": 1.1}
for k in CKEYS:
    WMUL[k] = 1.05


def face_affine(k):
    x0, y0, x1, y1 = V5C[k]
    S = (x1 - x0) / 600
    return hair.affine([(x0 + a * S, y0 + b * S) for a, b in LM[k]])


def haired(k, img, groups, skin_src=None):
    A = face_affine(k)
    skin = None
    if k in SKIN:
        skin = hair.auto_skin(skin_src if skin_src is not None else img, A)
        if k == "FA-big":
            mouth = (np.abs(img - np.array([110, 110, 220], np.float32)).sum(2) < 120) | (img.mean(2) < 60)
            skin &= ~cv2.dilate(mouth.astype(np.uint8), np.ones((9, 9), np.uint8)).astype(bool)
    return hair.draw(img, A, skip=set(SKIP.get(k, [])), skin=skin, groups=groups, wmul=WMUL.get(k, 1.0))


def kept_hairs(k, img, groups, skin_src=None):
    """the list of hairs hair.draw would put on this face (for per-frame rendering: the sneeze burst)"""
    A = face_affine(k)
    hs = hair.select(hair.load(), 1.0, set(SKIP.get(k, [])), groups)
    skin = hair.auto_skin(skin_src if skin_src is not None else img, A)
    Hh, Ww = skin.shape
    on = lambda q: 0 <= int(q[0]) < Ww and 0 <= int(q[1]) < Hh and bool(skin[int(q[1]), int(q[0])])
    out = []
    for h in hs:
        p = hair.pts(h, 5) @ A[:, :2].T + A[:, 2]
        ok = (on(p[0]) or on(p[-1])) if h.get("name", "").startswith("edge") else (on(p[2]) and (on(p[0]) or on(p[-1])))
        if ok:
            out.append(h)
    return out


if __name__ == "__main__":
    E = V11 / "draw/out"
    s03r1 = rd(CL6 / "S1-03r1-clean.png")
    clean = {}
    clean["S03"] = register(E / "S03-fix.png", s03r1, CROPS["S03-fix"][1])
    clean["C-up2"] = register(E / "C-up2.png", s03r1, CROPS["C-up2"][1], base=clean["S03"])
    tw = rd(F10 / "C-twitch-clean.png")                                    # v10 twitch: its nose/mouth change only
    dm = (np.abs(tw - s03r1).max(2) > 30).astype(np.uint8)
    dm[:1000] = 0                                                          # never the eyes
    dm = cv2.GaussianBlur(cv2.dilate(dm, np.ones((9, 9), np.uint8)).astype(np.float32), (0, 0), 2)[..., None]
    clean["C-twitch2"] = clean["S03"] * (1 - dm) + tw * dm
    bx = CROPS["BUL"][1]                                                   # effort face only (no cape change): the face ellipse
    fx0, fy0, fx1, fy1 = V5C["S1-03r1"]
    W_, H_ = bx[2] - bx[0], bx[3] - bx[1]
    clean["BUL"] = register(E / "BUL.png", s03r1, bx, base=clean["S03"],
                            ell=(((fx0 + fx1) / 2 - bx[0]) / W_, ((fy0 + fy1) / 2 + 20 - bx[1]) / H_, 0.43 * (fx1 - fx0) / W_, 0.40 * (fy1 - fy0) / H_))
    s08 = rd(CL6 / "S1-08r2-clean.png")
    clean["L-sneeze"] = register(E / "L-sneeze.png", s08, CROPS["L-sneeze"][1])
    fa = rd(CL6 / "FA-clean.png")
    clean["FA-sniff"] = register(E / "FA-sniff.png", fa, CROPS["FA-sniff"][1])
    ops = rd(V11 / "draw/open-side-full.png")
    clean["F-need"] = register(E / "F-need.png", ops, CROPS["F-need"][1])
    bcu = rd(E / "BCU.png")
    for k in ("BCU-bliss", "BCU-puff", "BCU-stun"):
        clean[k] = register(E / f"{k}.png", bcu, [0, 0, bcu.shape[1], bcu.shape[0]], ell=(0.42, 0.40, 0.40, 0.30))
    cv2.imwrite(str(OUT / "BCU-clean.png"), bcu.astype(np.uint8))
    # pickup faces: picture-right iris brown (the master)
    clean["FA"], clean["FA-sad"] = fa, rd(CL6 / "FA-sad-clean.png")      # already brown on the picture-right (checked)
    srcFA = {"FA-big": rd(F9 / "FA-big-clean.png")}                     # the smile: its picture-right iris drawn golden
    for k, im in srcFA.items():
        x0, y0, x1, y1 = V5C[k]; S = (x1 - x0) / 600
        bxy = (x0 + LM[k][1][0] * S, y0 + LM[k][1][1] * S)
        clean[k], n = brown_iris(im, bxy, 26)
        print(k, "brown iris px", n)
    for k, im in clean.items():
        cv2.imwrite(str(OUT / f"{k}-clean.png"), np.clip(im, 0, 255).astype(np.uint8))
    # hair
    SRC = dict(clean)
    for k in ("S1-08r2", "FC-down", "FD-up"):
        SRC[k] = rd(CL6 / f"{k}-clean.png")
    for k in ("L-up", "L-cross2", "L-twitch", "L-pre1", "L-pre2"):
        SRC[k] = rd(F10 / f"{k}-clean.png")
    post_b = set(LKEYS) | {"FA-sad", "FD-up", "FC-down"}
    for k, img in SRC.items():
        if k.startswith("BCU") or k in ("F-need", "FA-sniff", "L-sneeze"):
            continue
        cv2.imwrite(str(OUT / f"{k}.png"), np.clip(haired(k, img, (1, 2, 4) if k in post_b else (1, 2)), 0, 255).astype(np.uint8))
    json.dump(dict(A=face_affine("S1-08r2").tolist(), A_FA=face_affine("FA").tolist()), open(OUT / "affines.json", "w"))
    print("faces done")
