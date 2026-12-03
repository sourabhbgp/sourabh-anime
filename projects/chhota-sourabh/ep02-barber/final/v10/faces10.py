#!/usr/bin/env python3
"""Ep 02 v10 faces (V10-BRIEF). (1) Registers the v10 Codex in-place edits (draw/out) back onto their source drawings
(ECC affine on the crop; only pixels the edit really changed, inside the face ellipse, are pasted) -> faces/<k>-clean.png.
(2) Puts the v10 fine-strand hair (hair.py + hairmap10.json) on every face of the pre and end shots -> faces/<k>.png, with
each face's own landmarks. Point 1 fix: FA-big (the pickup smile) had NO hair in v9 (its blush failed the skin test, so
every clump was dropped); here it gets its own landmarks and a skin mask taken from the plain FA face.
Run from ep02-barber: uv run --with opencv-python-headless --with numpy python final/v10/faces10.py"""
import json, sys
from pathlib import Path
import cv2
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
V10 = ROOT / "final/v10"
sys.path.insert(0, str(V10))
import hair  # noqa: E402  (v10)

OUT = V10 / "faces"; OUT.mkdir(exist_ok=True)
CL6 = ROOT / "final/v6/end/clean"
F9 = ROOT / "final/v9/faces"
CROPS = json.load(open(V10 / "draw/crops.json"))
DIFFMASK = {"BAR1", "BAR2"}            # barber: paste where the edit differs (puff lines leave the face)


def register(k):
    src, (x0, y0, x1, y1) = CROPS[k]
    full = cv2.imread(str(ROOT / src)).astype(np.float32)
    w, h = x1 - x0, y1 - y0
    crop = full[y0:y1, x0:x1]
    ed = cv2.resize(cv2.imread(str(V10 / f"draw/out/{k}.png")), (w, h), interpolation=cv2.INTER_AREA).astype(np.float32)
    g = lambda a: cv2.GaussianBlur(cv2.cvtColor(np.clip(a, 0, 255).astype(np.uint8), cv2.COLOR_BGR2GRAY), (0, 0), 1.5).astype(np.float32)
    M = np.eye(2, 3, dtype=np.float32)
    try:
        _, M = cv2.findTransformECC(g(crop), g(ed), M, cv2.MOTION_AFFINE, (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 200, 1e-6), None, 5)
    except cv2.error as e:
        print(k, "ECC failed, identity", e)
    reg = cv2.warpAffine(ed, M, (w, h), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REFLECT)
    d = (np.abs(reg - crop).max(2) > 38).astype(np.uint8)
    d = cv2.morphologyEx(d, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    d = cv2.dilate(d, np.ones((15, 15), np.uint8)).astype(np.float32)
    ell = np.zeros((h, w), np.float32)
    if k in DIFFMASK:
        cv2.ellipse(ell, (int(w * 0.36), int(h * 0.52)), (int(w * 0.34), int(h * 0.40)), 0, 0, 360, 1, -1)
    else:
        cv2.ellipse(ell, (w // 2, int(h * 0.53)), (int(w * 0.43), int(h * 0.43)), 0, 0, 360, 1, -1)
    m = cv2.GaussianBlur(ell * d, (0, 0), 0.012 * w)[..., None]
    out = full.copy()
    out[y0:y1, x0:x1] = crop * (1 - m) + reg * m
    print(k, "ECC shift", np.round(M[:, 2], 2), "scale", np.round([M[0, 0], M[1, 1]], 4))
    return out


# landmarks (amber eye, brown eye, mouth) on a 600 px view of each face box (v9 faces9.py; FA-big measured for v10)
V5C = {"S1-03Wr1": [290, 760, 630, 1100], "S1-03r1": [200, 690, 760, 1250], "S1-08r2": [160, 730, 760, 1330],
       "FA": [120, 560, 500, 940], "FC-down": [70, 630, 390, 950], "FD-up": [180, 620, 680, 1120], "S1-03Wr2": [280, 700, 660, 1080]}
LM = {"S1-03Wr1": [(225, 405), (385, 395), (310, 495)], "S1-03r1": [(195, 370), (355, 365), (275, 468)],
      "FA": [(240, 455), (365, 440), (290, 520)], "FC-down": [(240, 415), (360, 415), (300, 470)],
      "FD-up": [(210, 340), (345, 280), (345, 465)], "S1-08r2": [(235, 250), (395, 200), (330, 355)],
      "S1-03Wr2": [(268, 330), (405, 287), (362, 435)], "FA-big": [(260, 418), (392, 390), (319, 483)]}
V5C["FA-big"] = V5C["FA"]
V5C["FA-sad"] = V5C["FA"]; LM["FA-sad"] = LM["FA"]
for k in ("L-up", "L-cross2", "L-twitch", "L-pre1", "L-pre2"):
    V5C[k] = V5C["S1-08r2"]; LM[k] = LM["S1-08r2"]
for k in ("C-up", "C-twitch"):
    V5C[k] = V5C["S1-03r1"]; LM[k] = LM["S1-03r1"]
LKEYS = ("S1-08r2", "L-up", "L-cross2", "L-twitch", "L-pre1", "L-pre2")
SKIP = {"FD-up": ["lash", "edge_l"], "S1-03Wr2": ["edge_l"]}
for k in LKEYS:
    SKIP[k] = ["lash"]
SKIN = {"FD-up", "FC-down", "S1-03Wr2", "FA-big"} | set(LKEYS)
SKIN_FROM = {"FA-big": CL6 / "FA-clean.png"}           # the plain face's skin (blush and the open mouth would fail the test)
WMUL = {"S1-03Wr1": 1.5, "S1-03Wr2": 1.5, "FA": 1.45, "FA-big": 1.45, "FA-sad": 1.45, "FC-down": 1.45, "FD-up": 1.1, "S1-03r1": 1.05,
        "C-up": 1.05, "C-twitch": 1.05}
SRC = {"S1-03Wr1": CL6 / "S1-03Wr1-clean.png", "S1-03r1": CL6 / "S1-03r1-clean.png", "S1-08r2": CL6 / "S1-08r2-clean.png",
       "FA": CL6 / "FA-clean.png", "FA-sad": CL6 / "FA-sad-clean.png", "FC-down": CL6 / "FC-down-clean.png", "FD-up": CL6 / "FD-up-clean.png",
       "FA-big": F9 / "FA-big-clean.png", "S1-03Wr2": F9 / "W2-clean-clean.png"}
for k in ("L-up", "L-cross2", "L-twitch", "L-pre1", "L-pre2", "C-up", "C-twitch"):
    SRC[k] = OUT / f"{k}-clean.png"


def face_affine(k):
    x0, y0, x1, y1 = V5C[k]
    S = (x1 - x0) / 600
    return hair.affine([(x0 + a * S, y0 + b * S) for a, b in LM[k]])


def haired(k, img, groups=(1, 2, 4)):
    A = face_affine(k)
    skin = None
    if k in SKIN:
        sf = cv2.imread(str(SKIN_FROM[k])).astype(np.float32) if k in SKIN_FROM else img
        skin = hair.auto_skin(sf, A)
        if k == "FA-big":                    # keep hair off the open mouth of the big smile
            mouth = (np.abs(img - np.array([110, 110, 220], np.float32)).sum(2) < 120) | (img.mean(2) < 60)
            skin &= ~cv2.dilate(mouth.astype(np.uint8), np.ones((9, 9), np.uint8)).astype(bool)
    return hair.draw(img, A, skip=set(SKIP.get(k, [])), skin=skin, groups=groups, wmul=WMUL.get(k, 1.0))


if __name__ == "__main__":
    for k in CROPS:
        cv2.imwrite(str(OUT / f"{k}-clean.png"), np.clip(register(k), 0, 255).astype(np.uint8))
    for k, p in SRC.items():
        img = cv2.imread(str(p)).astype(np.float32)
        post_b = k in LKEYS or k in ("FA-sad", "FD-up", "FC-down")          # after B: the swept speck stays on his face
        cv2.imwrite(str(OUT / f"{k}.png"), np.clip(haired(k, img, (1, 2, 4) if post_b else (1, 2)), 0, 255).astype(np.uint8))
    json.dump(dict(A=face_affine("S1-08r2").tolist()), open(OUT / "S1-08r2-affine.json", "w"))
    print("faces done")
