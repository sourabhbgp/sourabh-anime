#!/usr/bin/env python3
"""Ep 02 v11 hair map (V11-BRIEF 5: clearly separate strands, not stubble: 4 to 5 longer strands per lock, wider gaps, a stronger
fan, so each strand reads at phone size; group 4 = a real swept CLUMP of 7 strands). Was: Ep 02 v10 hair map (V10-BRIEF point 7): the same 7 clump places as v9 (opening-plate space, S1-01a 941 px) but each
clump is 7 to 10 FINE strands (staggered lengths, a slight fan, each with its own bend), plus 2 loose strays at a
different angle, so it reads as a lock of cut hair, not a drawn mark. Changes of place: the brow clump moves off the brow
to the temple beside the brown eye, steep (it read as a bushy eyebrow); the lip clump turns diagonal at the mouth corner
(it read as a moustache). Fields as v9 plus "tip": which end is the fine loose end (+1 / -1).
Run from ep02-barber: uv run --with numpy python final/v10/gen_hairmap10.py"""
import json
from pathlib import Path
import numpy as np

H = Path(__file__).resolve().parent
rng = np.random.default_rng(11)
hairs = []
# name, centre, angle, length, n strands, spacing, group, width
CLUMPS = [
    ("cheek",  (372, 1046), -0.38, 64, 9, 2.6, 1, 2.3),
    ("brow",   (636, 884),   1.25, 50, 7, 2.5, 1, 2.2),     # v10: temple beside the brown eye, steep (not along the brow)
    ("lash",   (560, 906),   0.60, 34, 5, 2.4, 1, 1.9),
    ("edge_r", (652, 1062), -0.55, 76, 7, 2.8, 1, 2.3),
    ("bridge", (470, 972),   0.62, 70, 8, 2.5, 2, 2.2),
    ("lip",    (538, 1080),  0.95, 50, 7, 2.4, 2, 2.0),     # v10: diagonal at the picture-right mouth corner (no moustache)
    ("edge_l", (300, 1108),  0.70, 70, 7, 2.7, 2, 2.2),
    ("nose",   (478, 1012), -0.30, 62, 8, 2.6, 3, 2.4),     # topper clump (last shot)
]
SW, SS = 1.95, 1.35          # look pass 2: thicker than the first v10 try (vanished at 360 px), still finer than v9
for name, c, ang, L, n, sp, g, w in CLUMPS:
    n = max(4, int(round(n * 0.55)))                       # v11: 4 to 5 strands
    w, sp, L = w * SW * 1.05, sp * SS * 2.3, L * 1.22         # v11: wider gaps, longer
    bend = float(rng.uniform(0.08, 0.16)) * (1 if rng.random() < 0.5 else -1)
    tip = 1 if rng.random() < 0.5 else -1
    d = np.array([np.cos(ang), np.sin(ang)]); nrm = np.array([-d[1], d[0]])
    for i in range(n):
        o = (i - (n - 1) / 2) * sp * rng.uniform(0.8, 1.2)
        along = rng.normal(0, 0.10 * L)
        fan = (i - (n - 1) / 2) / max(1, n - 1) * 0.55 * tip          # the loose end splays a little
        p = np.array(c) + nrm * o + d * along
        hairs.append(dict(c=[round(float(p[0]), 1), round(float(p[1]), 1)], ang=round(float(ang + fan + rng.normal(0, 0.05)), 3),
                          L=round(float(L * rng.uniform(0.6, 1.08)), 1), bend=round(bend + float(rng.normal(0, 0.05)), 3),
                          w=round(float(w * rng.uniform(0.75, 1.1)), 2), g=g, r=0.0, k=name, name=name, tip=tip))
    for s in (1,):                                                      # v11: one stray
        p = np.array(c) + nrm * s * (n / 2 + 1.5) * sp + d * rng.normal(0, 0.2 * L)
        hairs.append(dict(c=[round(float(p[0]), 1), round(float(p[1]), 1)], ang=round(float(ang + s * rng.uniform(0.25, 0.45)), 3),
                          L=round(float(L * rng.uniform(0.35, 0.55)), 1), bend=round(float(rng.normal(0, 0.15)), 3),
                          w=round(float(w * 0.7), 2), g=g, r=0.0, k=name, name=name, tip=tip))
# group 4: the one swept hair from the barber's forearm that lands on his face in shot B (stroke 2) and stays after B
for i in range(7):                                          # v11: a real clump (7 strands, fanned) across the cheek and nose
    o = (i - 3) * 6.5
    hairs.append(dict(c=[436.0 + o * 0.35, 1004.0 + o], ang=round(0.35 + (i - 3) * 0.07, 3), L=round(72.0 * (0.75 + 0.25 * np.cos(i)), 1),
                      bend=round(0.12 + 0.03 * (i % 3), 3), w=round(2.4 * SW, 2), g=4, r=0.0, k="speck", name="speck", tip=1))
v6 = json.loads((H / "../v6/hairmap.json").read_text())
json.dump(dict(note="v11 separate-strand clumps (opening-plate space, S1-01a 941 px). c centre, ang rad, L, bend, w, g group, k clump, tip",
               landmarks=v6["landmarks"], nose=v6["nose"], skin_probes=v6["skin_probes"], hairs=hairs),
          open(H / "hairmap11.json", "w"), indent=1)
print(len(hairs), "hairs in", len(CLUMPS), "clumps")
