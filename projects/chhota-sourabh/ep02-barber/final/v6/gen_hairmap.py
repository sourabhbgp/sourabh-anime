#!/usr/bin/env python3
"""Ep 02 v6: write final/v6/hairmap.json, the fixed map of stuck cut hair (opening-plate space, S1-01a 941 px wide).
Drifts of short fine hairs per landing group + singles + a few long ones across features and past the outline.
Run from ep02-barber: uv run --with opencv-python-headless --with numpy python final/v6/gen_hairmap.py"""
import json
from pathlib import Path
import cv2
import numpy as np

H = Path(__file__).resolve().parent
nc = cv2.imread(str(H / "../open/reg/N-clean.png")).astype(np.float32)
PH, PW = nc.shape[:2]
skin_c = np.median(nc[1000:1060, 430:520].reshape(-1, 3), 0)
skin = (np.abs(nc - skin_c).sum(2) < 40).astype(np.uint8)
skin[:770] = 0; skin[1185:] = 0; skin[:, :270] = 0; skin[:, 690:] = 0
core = cv2.erode(skin, np.ones((9, 9), np.uint8)) > 0
# never on the eye openings (any expression) or the mouth
block = np.zeros((PH, PW), np.uint8)
for cx in (368, 584):
    cv2.ellipse(block, (cx, 925), (96, 80), 0, 0, 360, 1, -1)      # eye, lid and brow: hair under a brow reads as a messy brow
cv2.ellipse(block, (475, 1086), (52, 24), 0, 0, 360, 1, -1)
cv2.ellipse(block, (476, 1022), (30, 16), 0, 0, 360, 1, -1)        # nostrils and the nose tip (the tuft's own place)
ok = core & (block == 0)
rng = np.random.default_rng(61)
hairs = []


def add(c, ang, L, g, bend=None, w=None, name=None):
    h = dict(c=[round(float(c[0]), 1), round(float(c[1]), 1)], ang=round(float(ang), 3), L=round(float(L), 1),
             bend=round(float(rng.uniform(-0.16, 0.16) if bend is None else bend), 3),
             w=round(float(rng.uniform(1.9, 2.9) if w is None else w), 2), g=g, r=round(float(rng.uniform(0, 1)), 3))
    if name:
        h["name"] = name; h["r"] = 0.0
    hairs.append(h)


def drift(c, spread, n, g, ang, jit=0.55, Lr=(11, 24), mask=ok):
    """n hairs around c (gaussian, spread = (sx, sy)), directions around ang"""
    k = tries = 0
    while k < n and tries < n * 60:
        tries += 1
        x = c[0] + rng.normal() * spread[0]; y = c[1] + rng.normal() * spread[1]
        xi, yi = int(round(x)), int(round(y))
        if not (0 <= xi < PW and 0 <= yi < PH) or not mask[yi, xi]:
            continue
        if any((x - h["c"][0]) ** 2 + (y - h["c"][1]) ** 2 < 5.5 ** 2 for h in hairs):
            continue
        L = rng.uniform(*Lr) * (1.7 if rng.random() < 0.22 else 1.0)
        add((x, y), ang + rng.normal() * jit, L, g)
        k += 1
    return k


# group 0: on his face at frame 0 (nearly clean)
add((338, 1068), 0.4, 16, 0); add((512, 1146), -0.3, 14, 0); add((612, 838), 0.2, 15, 0)
# group 1: landing 1, the forehead (picture-right of the fringe gap), a few sliding toward the temple
drift((566, 826), (30, 11), 24, 1, -0.35)
drift((628, 846), (10, 8), 4, 1, 0.5)
# group 2: landing 2, the brown eye: lid, lashes and the cheek under it
lid = core & (block == 0)
drift((596, 1040), (27, 15), 24, 2, 0.75)
add((588, 1004), 1.25, 22, 2, bend=0.12, w=2.6, name="lash")          # caught in the lower lashes
# group 3: with the nose tuft: picture-left cheek, nose bridge and sides, chin
drift((342, 1052), (26, 18), 20, 3, 0.5)
add((474, 968), 0.45, 26, 3, bend=0.1, w=2.6, name="bridge_a")
add((486, 986), -0.6, 16, 3, w=2.2, name="bridge_b")
add((446, 1004), -0.5, 15, 3, name="nose_l"); add((510, 1010), 0.8, 16, 3, name="nose_r")
drift((470, 1140), (30, 9), 9, 3, 0.2)
# group 4: jaws, forehead left, upper lip
drift((604, 1108), (22, 15), 15, 4, -0.4)
drift((368, 1118), (22, 14), 14, 4, 0.45)
drift((384, 828), (24, 10), 12, 4, 0.3)
add((506, 1066), 0.9, 15, 4, w=2.2, name="lip")                        # across the picture-right corner of the upper lip
add((444, 1062), -0.7, 13, 4, w=2.1, name="lip_l")
# group 5: the last fill, everywhere, + long ones past the outline
drift((476, 1000), (120, 110), 46, 5, 0.0, jit=1.6, Lr=(9, 20))
for nm, c, ang, L in (("edge_l_a", (296, 1066), 0.35, 34), ("edge_l_b", (306, 1104), -0.5, 28), ("edge_r_a", (654, 1078), -0.6, 36),
                      ("edge_r_b", (640, 1118), 0.45, 28), ("edge_chin", (452, 1172), 1.2, 26), ("edge_r_c", (662, 1030), 0.2, 26)):
    add(c, ang, L, 5, bend=0.14, w=2.7, name=nm)
# the nose tuft: 6 longer hairs crossing on the nose tip
NOSE = (476.0, 1008.0)
for i in range(6):
    add((NOSE[0] + rng.uniform(-7, 7), NOSE[1] + (i - 2.5) * 2.2 + rng.uniform(-3, 3)), -0.35 + (i - 2.5) * 0.42 + rng.uniform(-0.08, 0.08), rng.uniform(40, 56), 3,
        bend=rng.uniform(-0.16, 0.16), w=2.8, name="tuft")

out = dict(note="v6 stuck hair, opening-plate space (S1-01a, 941 px wide). c centre, ang rad, L length, bend, w width, g landing group, r order inside the group (level)",
           landmarks=dict(eye_amber=[365, 952], eye_brown=[585, 952], mouth=[475, 1085]), nose=list(NOSE),
           skin_probes=[[330, 1080], [620, 1080], [476, 1040], [400, 1110], [560, 1110]], hairs=hairs)
json.dump(out, open(H / "hairmap.json", "w"), indent=0)
by = {}
for h in hairs:
    by[h["g"]] = by.get(h["g"], 0) + 1
print(len(hairs), "hairs", by)
