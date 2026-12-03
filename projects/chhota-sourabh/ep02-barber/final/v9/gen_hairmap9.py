#!/usr/bin/env python3
"""Ep 02 v9: the hair map = 6 loose clumps of cut hair + a few lash strands (V9-BRIEF point 1), opening-plate space
(board/frames/S1-01a.png, 941 px wide). Each clump is 3 to 6 near-parallel long dark hairs sharing one bend, packed side
by side, so it reads as a clipped lock (never radiating: no "spider"). Clump id "k"; landing group "g": 1 = snip 1,
2 = snip 2, 3 = the topper's fresh clump on the nose (last shot only).
Run from ep02-barber: uv run --with numpy python final/v9/gen_hairmap9.py"""
import json
from pathlib import Path
import numpy as np

H = Path(__file__).resolve().parent
rng = np.random.default_rng(9)
hairs = []

# name, centre, angle (rad, screen), length, n hairs, spacing, group, width
CLUMPS = [
    ("cheek",  (372, 1046), -0.38, 46, 6, 3.4, 1, 3.4),     # picture-left cheek, under the amber eye
    ("brow",   (612, 826),  -0.30, 40, 5, 3.2, 1, 3.2),     # on the brown eye's brow
    ("lash",   (560, 906),   0.60, 24, 3, 3.0, 1, 2.6),     # lying along the brown eye's upper lashes
    ("edge_r", (652, 1062), -0.55, 58, 4, 3.6, 1, 3.4),     # sticking out past the picture-right cheek outline
    ("bridge", (470, 972),   0.62, 52, 5, 3.4, 2, 3.4),     # across the nose bridge
    ("lip",    (506, 1061),  0.12, 40, 4, 3.0, 2, 3.0),     # upper lip edge, above the mouth line
    ("edge_l", (300, 1108),  0.70, 50, 4, 3.4, 2, 3.2),     # sticking out past the picture-left jaw
    ("nose",   (478, 1012), -0.30, 46, 5, 3.4, 3, 3.6),     # topper: the fresh clump that lands on his nose tip
]
SL, SW, SS = 1.45, 1.5, 1.35          # v9 look pass: bigger, darker locks than the first try
for name, c, ang, L, n, sp, g, w in CLUMPS:
    L, w, sp, n = L * SL, w * SW, sp * SS, n + (1 if n >= 4 else 0)
    bend = float(rng.uniform(0.10, 0.18)) * (1 if rng.random() < 0.5 else -1)
    d = np.array([np.cos(ang), np.sin(ang)]); nrm = np.array([-d[1], d[0]])
    for i in range(n):
        o = (i - (n - 1) / 2) * sp
        along = rng.normal(0, 0.12 * L)
        p = np.array(c) + nrm * o + d * along
        hairs.append(dict(c=[round(float(p[0]), 1), round(float(p[1]), 1)], ang=round(float(ang + rng.normal(0, 0.07)), 3),
                          L=round(float(L * rng.uniform(0.72, 1.05)), 1), bend=round(bend + float(rng.normal(0, 0.02)), 3),
                          w=round(float(w * rng.uniform(0.85, 1.1)), 2), g=g, r=0.0, k=name, name=name))
v6 = json.loads((H / "../v6/hairmap.json").read_text())
json.dump(dict(note="v9 clumps (opening-plate space, S1-01a 941 px). c centre, ang rad, L, bend, w, g landing group, k clump",
               landmarks=v6["landmarks"], nose=v6["nose"], skin_probes=v6["skin_probes"], hairs=hairs),
          open(H / "hairmap9.json", "w"), indent=1)
print(len(hairs), "hairs in", len(CLUMPS), "clumps")
