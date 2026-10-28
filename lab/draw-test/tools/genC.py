"""Test C: animate the traced hero (test B strokes).
Key 2 is made by editing key-1 points (the same strokes, same point counts), so in-betweens are a
plain per-point lerp. Two edits:
  blink: points inside each eye box squash onto the lower lash line (soft edge).
  arm:   points inside the raised forearm rotate about the elbow so the hand drops a little.
Frames 1-5 = blink (key1, 3 in-betweens, key2), frames 6-10 = arm.
"""
import json, sys
import numpy as np
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from strokes import lerp_drawing, to_json

B = np.load(sys.argv[1], allow_pickle=True).tolist()
OUT, SPEC = sys.argv[2], sys.argv[3]
W, H = 1020, 1620

def copy(d):
    return [dict(s, pts=s["pts"].copy(), r=s["r"].copy()) for s in d]

EYES = [  # center, axis angle (deg), half width, half height, closing line (as fraction of h, + = down)
    ((586, 408), 12, 56, 24, 0.55),
    ((727, 440), 14, 48, 22, 0.55),
]

def blink(d):
    d = copy(d)
    for s in d:
        P = s["pts"]
        for (c, ang, hw, hh, close) in EYES:
            a = np.radians(ang)
            ux, uy = np.cos(a), np.sin(a)
            rel = P - c
            u = rel[:, 0] * ux + rel[:, 1] * uy
            v = -rel[:, 0] * uy + rel[:, 1] * ux
            # weight: 1 inside the box, linear falloff over 10 px outside it
            wu = np.clip(1 - (np.abs(u) - hw) / 10, 0, 1)
            wv = np.clip(1 - (np.abs(v) - hh) / 8, 0, 1)
            w = wu * wv
            # select like an animator would: only strokes that belong to the eye (mostly inside the box);
            # hair masses and the big skin fill that merely touch the box are left alone
            if (w > 0.99).mean() < 0.6:
                continue
            if s["kind"] == "line":
                s["r"] = s["r"] * np.where(w > 0.5, 0.75, 1.0)
            vt = close * hh + (v - close * hh) * 0.06
            v2 = v * (1 - w) + vt * w
            P[:] = c + np.stack([u * ux - v2 * uy, u * uy + v2 * ux], 1)
    return d

def arm(d, deg=-9.0):
    d = copy(d)
    poly = np.array([(782, 360), (1020, 410), (1020, 590), (930, 610), (830, 560), (770, 470)], float)
    piv = np.array([1005.0, 520.0])
    a = np.radians(deg)
    R = np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]])
    import cv2
    cnt = poly.astype(np.float32).reshape(-1, 1, 2)
    for s in d:
        P = s["pts"]
        dist = np.array([cv2.pointPolygonTest(cnt, (float(x), float(y)), True) for x, y in P])
        w = np.clip((dist + 16) / 16, 0, 1)[:, None]  # 1 inside, fades to 0 over 16 px outside
        P[:] = P * (1 - w) + ((P - piv) @ R.T + piv) * w
    return d

# underlay: traced fills are a flat jigsaw with nothing painted beneath, so moving any piece opens a
# hole to the background. Paint the hero silhouette once in skin colour under everything (like a cel
# painter's base coat). Same in both keys, so it never moves.
import cv2
from strokes import S
hero = cv2.imread(OUT.rsplit("/", 2)[0] + "/B/B_dbg_hero.png", 0)
cn = max(cv2.findContours((hero > 0).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0], key=cv2.contourArea)
skin = [0.91, 0.64, 0.47]
for f in B:  # pick the traced fill under the cheek as the skin colour
    if f["kind"] == "fill" and cv2.pointPolygonTest(f["pts"].astype(np.float32).reshape(-1, 1, 2), (600.0, 480.0), False) > 0:
        skin = f["color"]
B = [S(cv2.approxPolyDP(cn, 1.0, True)[:, 0, :].astype(float), 0, skin, "fill", layer="fill", tag="underlay")] + B
k1 = B
seq = []
for k2 in (blink(B), arm(B)):
    for t in (0.0, 0.2, 0.5, 0.8, 1.0):
        seq.append(lerp_drawing(k1, k2, t))
spec = {"W": W, "H": H, "bg": [0.62, 0.62, 0.62], "out": OUT,
        "frames": [{"frame": i + 1, "strokes": to_json(dr)} for i, dr in enumerate(seq)], "frame_end": len(seq)}
json.dump(spec, open(SPEC, "w"))
print("drawings", len(seq))
