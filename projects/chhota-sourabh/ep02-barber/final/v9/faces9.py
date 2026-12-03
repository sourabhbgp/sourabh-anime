#!/usr/bin/env python3
"""Ep 02 v9 faces. (1) Registers the v9 Codex in-place edits (draw/out) back onto their source drawings (ECC affine on
the crop, feathered face ellipse: only the face changes) -> faces/<k>-clean.png. (2) Puts the v9 clump hair (hair.py,
hairmap9.json) on every face used by the pre and end shots -> faces/<k>.png. Same places on every face (one map, each
face's own landmark affine); wmul makes the locks thicker on small (wide) faces so they read at 360 px.
Run from ep02-barber: uv run --with opencv-python-headless --with numpy python final/v9/faces9.py"""
import json, sys
from pathlib import Path
import cv2
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
V9 = ROOT / "final/v9"
sys.path.insert(0, str(V9))
import hair  # noqa: E402

OUT = V9 / "faces"; OUT.mkdir(exist_ok=True)
CL6 = ROOT / "final/v6/end/clean"
EDITS = {  # key: (source image, crop box) -- the box the Codex input was cut from (draw/crops.json)
    "OF-sneeze": ("final/open/reg/N-clean.png", [270, 760, 670, 1160]),
    "FA-big": ("final/v6/end/clean/FA-happy-clean.png", [120, 560, 500, 940]),
    "B-s1": ("final/v6/B/reg/key.png", [110, 1270, 550, 1710]),
    "B-s2": ("final/v6/B/reg/key.png", [110, 1270, 550, 1710]),
    "L-cross": ("final/v6/end/clean/S1-08r2-clean.png", [150, 720, 770, 1340]),
    "W2-clean": ("board/frames/S1-03Wr2.png", [280, 700, 660, 1080]),
}


def register(k):
    src, (x0, y0, x1, y1) = EDITS[k]
    full = cv2.imread(str(ROOT / src)).astype(np.float32)
    w, h = x1 - x0, y1 - y0
    crop = full[y0:y1, x0:x1]
    ed = cv2.resize(cv2.imread(str(V9 / f"draw/out/{k}.png")), (w, h), interpolation=cv2.INTER_AREA).astype(np.float32)
    g = lambda a: cv2.GaussianBlur(cv2.cvtColor(np.clip(a, 0, 255).astype(np.uint8), cv2.COLOR_BGR2GRAY), (0, 0), 1.5).astype(np.float32)
    M = np.eye(2, 3, dtype=np.float32)
    try:
        _, M = cv2.findTransformECC(g(crop), g(ed), M, cv2.MOTION_AFFINE, (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 200, 1e-6), None, 5)
    except cv2.error as e:
        print(k, "ECC failed, identity", e)
    reg = cv2.warpAffine(ed, M, (w, h), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REFLECT)
    m = np.zeros((h, w), np.float32)
    r = 0.43 if k != "OF-sneeze" else 0.47                    # the sneeze moves the brows: reach them
    cv2.ellipse(m, (w // 2, int(h * (0.53 if k != "OF-sneeze" else 0.47))), (int(w * r), int(h * r)), 0, 0, 360, 1, -1)
    m = cv2.GaussianBlur(m, (0, 0), 0.04 * w)[..., None]
    out = full.copy()
    out[y0:y1, x0:x1] = crop * (1 - m) + reg * m
    print(k, "ECC shift", np.round(M[:, 2], 2), "scale", np.round([M[0, 0], M[1, 1]], 4))
    return out


def tilt():
    """OT-tilt is a whole-plate edit (head, hand, shoulders): register the whole frame to the opening base."""
    base = cv2.imread(str(V9 / "draw/in/OT-tilt.png")).astype(np.float32)
    ed = cv2.imread(str(V9 / "draw/out/OT-tilt.png")).astype(np.float32)
    E = np.zeros_like(base); h, w = min(base.shape[0], ed.shape[0]), min(base.shape[1], ed.shape[1]); E[:] = base; E[:h, :w] = ed[:h, :w]
    g = lambda a: cv2.GaussianBlur(cv2.cvtColor(np.clip(a, 0, 255).astype(np.uint8), cv2.COLOR_BGR2GRAY), (0, 0), 2.0).astype(np.float32)
    M = np.eye(2, 3, dtype=np.float32)
    try:
        _, M = cv2.findTransformECC(g(base), g(E), M, cv2.MOTION_AFFINE, (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 200, 1e-6), None, 5)
    except cv2.error as e:
        print("tilt ECC failed", e)
    reg = cv2.warpAffine(E, M, (base.shape[1], base.shape[0]), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REFLECT)
    print("OT-tilt ECC shift", np.round(M[:, 2], 2), "scale", np.round([M[0, 0], M[1, 1]], 4))
    return reg


# landmarks (amber eye, brown eye, mouth) on a 600 px view of each face box (v6 faces6.py; W2 and the B faces measured for v9)
V5C = {"S1-03Wr1": [290, 760, 630, 1100], "S1-03r1": [200, 690, 760, 1250], "S1-08r2": [160, 730, 760, 1330],
       "FA": [120, 560, 500, 940], "FC-down": [70, 630, 390, 950], "FD-up": [180, 620, 680, 1120], "S1-03Wr2": [280, 700, 660, 1080]}
LM = {"S1-03Wr1": [(225, 405), (385, 395), (310, 495)], "S1-03r1": [(195, 370), (355, 365), (275, 468)],
      "FA": [(240, 455), (365, 440), (290, 520)], "FC-down": [(240, 415), (360, 415), (300, 470)],
      "FD-up": [(210, 340), (345, 280), (345, 465)], "S1-08r2": [(235, 250), (395, 200), (330, 355)],
      "S1-03Wr2": [(268, 330), (405, 287), (362, 435)]}
for k in ("FA-big", "FA-sad"):
    V5C[k] = V5C["FA"]; LM[k] = LM["FA"]
V5C["L-cross"] = V5C["S1-08r2"]; LM["L-cross"] = LM["S1-08r2"]
SKIP = {"FA-big": ["lip"], "FD-up": ["lip", "lash", "edge_l"], "S1-08r2": ["lash"], "L-cross": ["lash"], "S1-03Wr2": ["edge_l"]}
SKIN = {"FD-up", "S1-08r2", "L-cross", "FC-down", "S1-03Wr2", "FA-big"}
WMUL = {"S1-03Wr1": 1.7, "S1-03Wr2": 1.7, "FA": 1.6, "FA-big": 1.6, "FA-sad": 1.6, "FC-down": 1.6, "FD-up": 1.15, "S1-03r1": 1.1}
SRC = {"S1-03Wr1": CL6 / "S1-03Wr1-clean.png", "S1-03r1": CL6 / "S1-03r1-clean.png", "S1-08r2": CL6 / "S1-08r2-clean.png",
       "FA": CL6 / "FA-clean.png", "FA-sad": CL6 / "FA-sad-clean.png", "FC-down": CL6 / "FC-down-clean.png", "FD-up": CL6 / "FD-up-clean.png",
       "FA-big": OUT / "FA-big-clean.png", "L-cross": OUT / "L-cross-clean.png", "S1-03Wr2": OUT / "W2-clean-clean.png"}


def face_affine(k):
    x0, y0, x1, y1 = V5C[k]
    S = (x1 - x0) / 600
    return hair.affine([(x0 + a * S, y0 + b * S) for a, b in LM[k]])


def haired(k, img, groups=(1, 2), skin_from=None):
    A = face_affine(k)
    skin = hair.auto_skin(skin_from if skin_from is not None else img, A) if k in SKIN else None
    return hair.draw(img, A, skip=set(SKIP.get(k, [])), skin=skin, groups=groups, wmul=WMUL.get(k, 1.0))


if __name__ == "__main__":
    for k in EDITS:
        cv2.imwrite(str(OUT / f"{k}-clean.png"), np.clip(register(k), 0, 255).astype(np.uint8))
    cv2.imwrite(str(OUT / "OT-tilt-clean.png"), np.clip(tilt(), 0, 255).astype(np.uint8))
    for k, p in SRC.items():
        img = cv2.imread(str(p)).astype(np.float32)
        cv2.imwrite(str(OUT / f"{k}.png"), np.clip(haired(k, img), 0, 255).astype(np.uint8))
    for k in ("S1-08r2", "L-cross"):
        json.dump(dict(A=face_affine(k).tolist()), open(OUT / f"{k}-affine.json", "w"))
    print("faces done")
