#!/usr/bin/env python3
"""phones: fit every phone screen, cut the front layers, write data.json for patch.py.
Run: .venv-parler/bin/python new/derived/phones/build.py   (from copy/). Rerun when a plate changes."""
import json, os, sys
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
H_ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H_)
import fit
COPY = os.path.abspath(os.path.join(H_, "../../.."))
W = os.path.join(COPY, "new/w")
D = lambda n: os.path.join(H_, n)
A = lambda n: "assets/new/derived/phones/" + n          # path as the wide scene sees it

def inv(Hm, p):
    q = np.linalg.inv(Hm) @ np.array([p[0], p[1], 1.0]); return (q[0] / q[2], q[1] / q[2])

def art2frame(p, size=(1672, 941)):
    K, ox, oy = fit.frame_k(*size); return (p[0] * K - ox, p[1] * K - oy)

out = {}

# ---- S4: close plate (shot 1) and the approved over-the-shoulder (shot 3), same UI layout (370 x 760) ----
UI4 = (370, 760)
r = fit.fit(os.path.join(W, "phone-s4.png"), (590, 450), D("phone-s4-front.png"))
c = np.array(r["corners_frame"]); Hm = fit.homography([(0, 0), (UI4[0], 0), UI4, (0, UI4[1])], c)
out["s4fs"] = {"plate": "assets/new/w/phone-s4.png", "front": A("phone-s4-front.png"), "ui": UI4,
               "m": fit.matrix3d(Hm), "corners": r["corners_frame"],
               "origin": [round(float(c[:, 0].mean()), 1), round(float(c[:, 1].mean() - 0.12 * (c[3][1] - c[0][1])), 1)]}
r = fit.fit(os.path.join(W, "s4i-ots.png"), (640, 700), D("s4i-ots-front.png"))
c = np.array(r["corners_frame"]); Hm = fit.homography([(0, 0), (UI4[0], 0), UI4, (0, UI4[1])], c)
out["s4ots"] = {"front": A("s4i-ots-front.png"), "ui": UI4, "m": fit.matrix3d(Hm), "corners": r["corners_frame"]}

# ---- S6: shots 4 and 5 on ONE plate (s6a-thumb; shot 4 = the thumb-off paste, s6_plate.py), UI 300 x 640 ----
UI6 = (300, 640)
ra = fit.fit(os.path.join(W, "s6a-thumb.png"), (560, 300), D("s6-thumb-front.png"))
rb = fit.fit(D("s6-nothumb.png"), (560, 300), D("s6-nothumb-front.png"))
c = np.array(ra["corners_frame"]); Hm = fit.homography([(0, 0), (UI6[0], 0), UI6, (0, UI6[1])], c)
# thumb layer for shot 5: the approved hand region (soft mask from s6_plate.py) times the front alpha
th = np.asarray(Image.open(D("s6-thumb-hand.png"))).astype(float)
fa = np.asarray(Image.open(D("s6-thumb-front.png"))).astype(float)
th[..., 3] = th[..., 3] * fa[..., 3] / 255.0
Image.fromarray(th.round().astype(np.uint8), "RGBA").save(D("s6-thumb-layer.png"))
# where the thumb pad rests (art px, measured on s6a-thumb) -> UI px: his cheek goes there
pad = inv(Hm, art2frame((547, 482)))
PH = (939, 1675); pw = 440; ps = pw / PH[0]; cheek = (330 * ps, 520 * ps)
photo = {"left": round(pad[0] - cheek[0], 1), "top": round(pad[1] - cheek[1], 1), "width": pw, "height": round(PH[1] * ps, 1)}
padf = art2frame((547, 482))
out["s6"] = {"plate4": A("s6-nothumb.png"), "front4": A("s6-nothumb-front.png"), "plate5": "assets/new/w/s6a-thumb.png",
             "thumb": A("s6-thumb-layer.png"), "ui": UI6, "m": fit.matrix3d(Hm), "corners": ra["corners_frame"],
             "corners4": rb["corners_frame"], "photo": photo, "pad_ui": [round(pad[0], 1), round(pad[1], 1)],
             "origin": [round(padf[0], 1), round(padf[1] - 60, 1)]}

# ---- S7: the voice note on the desk (UI 600 x 1280; the posted 600 x 1000 card sits 140 px down) ----
UI7 = (600, 1280)
r = fit.fit(os.path.join(W, "phone-s7.png"), (300, 520), D("phone-s7-front.png"), tl_hint=(80, 460))
c = np.array(r["corners_frame"]); Hm = fit.homography([(0, 0), (UI7[0], 0), UI7, (0, UI7[1])], c)
tip = art2frame((598, 640))                                   # index fingertip pad (art px)
tipu = inv(Hm, tip)
out["s7"] = {"plate": "assets/new/w/phone-s7.png", "front": A("phone-s7-front.png"), "ui": UI7, "m": fit.matrix3d(Hm),
             "corners": r["corners_frame"], "tip_ui": [round(tipu[0], 1), round(tipu[1], 1)],
             "origin": [round(tip[0] - 120, 1), round(tip[1] - 40, 1)]}

json.dump(out, open(D("data.json"), "w"), indent=1)
for k, v in out.items(): print(k, {kk: vv for kk, vv in v.items() if kk not in ("m",)})
