"""side_v6 step 2b: parts6 = parts5 with relaxed, curled hands (no new drawing: the drawn fingers are folded).
For each arm part, rows past the knuckle line (measured along the wrist -> hand axis) are re-sampled so the fingers
are 55 % as long: the fingertips (nails, outline) stay, the fingers read as bent in toward the palm. A soft shade
is laid on the fold. The vacated tips become transparent.
Run: ~/Desktop/blender-experiments/.venv/bin/python tools/42_hands_v6.py   (after 43_parts_v6.py; edits the hand pieces in parts6/ in place)"""
import json, shutil, os
import numpy as np, cv2
from PIL import Image

M = json.load(open("parts6/parts.json"))
PV = M["pivots"]
KNUCKLE = {"near_hand": 842.0, "far_hand": 855.0}  # source y of the finger roots (where the fingers split)
C = 0.55

for n, yk in KNUCKLE.items():
    s = n.split("_")[0]
    x0, y0, x1, y1 = M["parts"][n]["bbox"]
    im = np.array(Image.open(f"parts6/{n}.png")).astype(np.float32)
    h, w = im.shape[:2]
    W = np.array(PV[s + "_wrist"], float); Hn = np.array(PV[s + "_hand"], float)
    u = (Hn - W) / np.linalg.norm(Hn - W); nv = np.array([-u[1], u[0]])
    # knuckle line: the point on the hand axis at source y = yk
    tk = (yk - W[1]) / u[1]
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    X, Y = xx + x0, yy + y0
    t = (X - W[0]) * u[0] + (Y - W[1]) * u[1]
    q = (X - W[0]) * nv[0] + (Y - W[1]) * nv[1]
    ts = np.where(t > tk, tk + (t - tk) / C, t)
    sx = W[0] + ts * u[0] + q * nv[0] - x0
    sy = W[1] + ts * u[1] + q * nv[1] - y0
    out = cv2.remap(im, sx.astype(np.float32), sy.astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=0)
    # a soft shade on the fold (the bent finger joints), on skin only
    fold = (np.exp(-((t - (tk + 6)) / 7.0) ** 2) * (t > tk - 6)).astype(np.float32)
    out[..., :3] *= (1 - 0.18 * fold)[..., None]
    Image.fromarray(np.clip(out, 0, 255).astype(np.uint8), "RGBA").save(f"parts6/{n}.png")
    print(n, "fingers folded at y", yk, "to", int(C * 100), "% length")
