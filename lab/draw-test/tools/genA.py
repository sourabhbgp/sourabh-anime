"""Test A: an original anime head-and-shoulders drawn from code strokes.
Key 1 = front, eyes open. Key 2 = head tilted 7 deg, eyes closed.
In-betweens = per-point linear interpolation of the two keys (same strokes, same point counts),
with the iris clipped by the interpolated lids (what a GP mask layer does in the real tool).
Writes specs/A.json for tools/gp_render.py.
"""
import json, sys
import numpy as np
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from strokes import catmull, spiky, ellipse, resample, taper, S, lerp_drawing, to_json

W = H = 1000
INK = (0.17, 0.10, 0.10)
HAIR_INK = (0.07, 0.08, 0.16)
SKIN, SKIN_SH = (1.00, 0.87, 0.77), (0.93, 0.70, 0.62)
HAIR, HAIR_SH, HAIR_HI = (0.20, 0.26, 0.42), (0.12, 0.15, 0.27), (0.42, 0.52, 0.72)
SHIRT, SHIRT_SH = (0.93, 0.62, 0.22), (0.78, 0.45, 0.16)
IRIS, IRIS_LO, PUPIL = (0.30, 0.18, 0.12), (0.62, 0.40, 0.20), (0.10, 0.06, 0.05)
WHITE = (1, 1, 1)
EYE_WHITE = (0.99, 0.98, 0.97)

def eye_parts(cx, cy, mirror, closed):
    """Returns dict of local eye curves in canvas coords. mirror=-1 for the right eye."""
    def T(p):
        p = np.asarray(p, float)
        return np.stack([cx + mirror * p[:, 0], cy + p[:, 1]], 1)
    up_open = [(-47, 7), (-37, -13), (-16, -28), (10, -29), (30, -19), (40, -6)]
    up_shut = [(-47, 12), (-35, 18), (-15, 23), (10, 23), (30, 17), (40, 9)]
    low = [(-27, 27), (-8, 31), (15, 28)]
    up = catmull(up_shut if closed else up_open, 40)
    lo = catmull(low, 20)
    if closed:  # lower lid slides up onto the closed lid line
        lo = catmull([(-27, 22), (-8, 23), (15, 22)], 20)
    # eye white: upper lid (outer->inner) then lower boundary back (inner->outer)
    lower_bound = catmull([(40, 0), (28, 24), (0, 31), (-30, 26), (-47, 7)], 40)
    if closed:
        lower_bound = up[::-1].copy()
    white = np.vstack([up, lower_bound])
    return {"up": T(up), "lo": T(lo), "white": T(white), "lower_bound": T(lower_bound)}

def build(tilt=0.0, blink=0.0):
    d = []
    # neck
    d.append(S(catmull([(452, 600), (450, 700), (446, 800), (554, 800), (550, 700), (548, 600)], 60, closed=True), 0, SKIN, "fill", tag="neck"))
    d.append(S(catmull([(450, 640), (500, 690), (550, 640), (550, 715), (500, 750), (450, 715)], 60, closed=True), 0, SKIN_SH, "fill", tag="neck_sh"))
    # shirt
    shirt = catmull([(446, 780), (380, 800), (275, 830), (195, 880), (150, 980), (150, 1060), (850, 1060), (850, 980), (805, 880), (725, 830), (620, 800), (554, 780), (500, 800)], 120, closed=True)
    d.append(S(shirt, 0, SHIRT, "fill", tag="shirt"))
    d.append(S(catmull([(446, 790), (500, 845), (554, 790), (600, 815), (500, 880), (400, 815)], 60, closed=True), 0, SHIRT_SH, "fill", tag="shirt_sh"))
    d.append(S(catmull([(200, 1000), (215, 900), (275, 840), (380, 805), (446, 782)], 50), taper(50, 4.2, 0.6, bias=0.4), INK, tag="shoulderL"))
    d.append(S(catmull([(800, 1000), (785, 900), (725, 840), (620, 805), (554, 782)], 50), taper(50, 4.2, 0.6, bias=0.4), INK, tag="shoulderR"))
    d.append(S(catmull([(440, 784), (470, 812), (500, 818), (530, 812), (560, 784)], 40), taper(40, 3.4, 0.8), INK, tag="collar"))
    d.append(S(catmull([(428, 800), (465, 834), (500, 842), (535, 834), (572, 800)], 40), taper(40, 2.6, 0.5), INK, tag="collar2"))
    d.append(S(catmull([(300, 900), (318, 950), (322, 1000)], 20), taper(20, 2.2, 0.3), INK, tag="foldL"))
    d.append(S(catmull([(700, 900), (682, 950), (678, 1000)], 20), taper(20, 2.2, 0.3), INK, tag="foldR"))
    d.append(S(catmull([(450, 650), (448, 720), (446, 782)], 30), taper(30, 3.0, 0.6), INK, tag="neckL"))
    d.append(S(catmull([(550, 650), (552, 720), (554, 782)], 30), taper(30, 3.0, 0.6), INK, tag="neckR"))
    # ears (behind face edge)
    for m, tag in ((1, "earL"), (-1, "earR")):
        ear = [(500 - m * 128, 470), (500 - m * 150, 458), (500 - m * 160, 490), (500 - m * 150, 528), (500 - m * 126, 545)]
        d.append(S(catmull(ear, 30, closed=True), 0, SKIN, "fill", tag=tag + "f"))
        d.append(S(catmull(ear, 30), taper(30, 3.0, 0.7), INK, tag=tag))
        d.append(S(catmull([(500 - m * 146, 478), (500 - m * 140, 500), (500 - m * 134, 520)], 12), taper(12, 1.8, 0.4), INK, tag=tag + "i"))
    # face
    face = [(372, 390), (366, 470), (378, 560), (412, 630), (462, 683), (500, 702), (538, 683), (588, 630), (622, 560), (634, 470), (628, 390), (500, 330)]
    d.append(S(catmull(face, 120, closed=True), 0, SKIN, "fill", tag="face"))
    d.append(S(catmull(face[:11], 110), taper(110, 3.6, 1.0, power=0.4), INK, tag="faceline"))
    # cheek blush (soft shadow tone, flat)
    for m, tag in ((1, "blushL"), (-1, "blushR")):
        d.append(S(ellipse((500 - m * 82, 588), 20, 7, 32), 0, (1.0, 0.76, 0.70), "fill", tag=tag))
    # hair: one silhouette of concave arcs between spike tips
    arc = []
    angs = np.radians(np.linspace(192, -12, 13))
    for i, a in enumerate(angs):
        k = 1.0 if i % 2 == 0 else 0.90
        arc.append((500 + 232 * k * np.cos(a), 405 - 262 * k * np.sin(a)))
    outer = [(336, 650), (300, 560)] + arc + [(700, 560), (664, 650)]
    inner = [(642, 560), (628, 430), (596, 476), (556, 416), (514, 478), (470, 418), (426, 472), (388, 432), (358, 560)]
    tips = outer + inner
    bows = [8, 8] + [6] * (len(arc) - 1) + [8, 8, 8] + [24, 34, 30, 34, 30, 34, 30, 24, 8]
    assert len(bows) == len(tips), (len(bows), len(tips))
    hair = spiky(tips, bows, (500, 330), 260)
    d.append(S(hair, 0, HAIR, "fill", tag="hair"))
    # hair shadow band just above the bang tips + skin shadow cast on the forehead
    bang = spiky(inner[1:-1], [34, 30, 34, 30, 34, 30], (500, 330), 80, closed=False)
    up = bang - np.stack([np.zeros(80), 34 + 12 * np.sin(np.linspace(0, 3 * np.pi, 80))], 1)
    d.append(S(np.vstack([bang, up[::-1]]), 0, HAIR_SH, "fill", tag="hair_sh"))
    down = bang + np.array([0, 22])
    d.append(S(np.vstack([bang, down[::-1]]), 0, SKIN_SH, "fill", tag="forehead_sh"))
    # draw the face shadow before the hair so the hair covers its top: reorder
    fs = d.pop(); hs = d.pop(); hf = d.pop()
    d += [fs, hf, hs]
    # hair highlight: three thin light slivers on an arc (the anime "ring")
    for i, (x, y, a) in enumerate([(420, 250, -0.55), (500, 228, 0.0), (580, 248, 0.55)]):
        d.append(S(ellipse((x, y), 30, 6, 32, rot=a), 0, HAIR_HI, "fill", tag=f"hi{i}"))
    d.append(S(hair, taper(260, 3.4, 2.0, power=0.3), HAIR_INK, cyclic=True, tag="hairline"))
    for i, (pts, r) in enumerate([
        ([(470, 210), (455, 320), (466, 418)], 2.4), ([(540, 200), (548, 320), (552, 416)], 2.4),
        ([(380, 270), (372, 360), (388, 430)], 2.2), ([(620, 270), (630, 360), (628, 428)], 2.2),
        ([(330, 380), (318, 470), (330, 560)], 2.0), ([(670, 380), (682, 470), (670, 560)], 2.0)]):
        d.append(S(catmull(pts, 24), taper(24, r, 0.2, bias=0.35), HAIR_INK, tag=f"strand{i}"))
    # brows
    for m, tag in ((1, "browL"), (-1, "browR")):
        dy = 5 * blink
        d.append(S(catmull([(500 - m * 100, 478 + dy), (500 - m * 70, 466 + dy), (500 - m * 32, 470 + dy)], 24), taper(24, 3.0, 0.4, bias=0.4), INK, tag=tag))
    # eyes
    for m, cx, tag in ((1, 440, "L"), (-1, 560, "R")):
        e = eye_parts(cx, 528, m, closed=blink > 0.5)
        d.append(S(e["white"], 0, EYE_WHITE, "fill", tag="white" + tag))
        ic = np.array([cx - m * 0, 532])
        d.append(S(ellipse(ic, 19, 25, 48), 0, IRIS, "fill", tag="iris" + tag))
        d.append(S(ellipse(ic + [0, 10], 14, 11, 48), 0, IRIS_LO, "fill", tag="irislo" + tag))
        d.append(S(ellipse(ic - [0, 3], 9, 13, 48), 0, PUPIL, "fill", tag="pupil" + tag))
        d.append(S(ellipse(ic + [-m * 7, -11], 6.5, 6.5, 32), 0, WHITE, "fill", tag="hl1" + tag))
        d.append(S(ellipse(ic + [m * 8, 12], 3, 3, 24), 0, WHITE, "fill", tag="hl2" + tag))
        d.append(S(ellipse(ic, 19, 25, 48), 1.2, PUPIL, cyclic=True, tag="irisline" + tag))
        d.append(S(e["up"], taper(40, 5.6, 1.2, power=0.5, bias=0.3), (0.08, 0.05, 0.05), tag="lid" + tag))
        d.append(S(e["lo"], taper(20, 1.6, 0.3), INK, tag="low" + tag))
        d[-1]["lower_bound"] = e["lower_bound"]
    # nose and mouth
    d.append(S(catmull([(506, 582), (500, 598), (492, 601)], 12), taper(12, 1.9, 0.4), INK, tag="nose"))
    d.append(S(catmull([(478, 640), (500, 644), (523, 639)], 20), taper(20, 2.4, 0.5), INK, tag="mouth"))
    # head tilt: rotate everything above the neck about the chin, neck lines bend gradually
    if tilt:
        a = np.radians(tilt)
        piv = np.array([500.0, 700.0])
        R = np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]])
        for s in d:
            if s["tag"].startswith(("shirt", "shoulder", "collar", "fold")):
                continue
            p = s["pts"]
            w = np.clip((790 - p[:, 1]) / (790 - 680), 0, 1)[:, None] if s["tag"].startswith("neck") else 1.0
            rot = (p - piv) @ R.T + piv
            s["pts"] = p * (1 - w) + rot * w
    return d

def clip_iris(d):
    """Hide iris parts above the (interpolated) upper lid and below the eye-white lower edge."""
    by = {s["tag"]: s for s in d}
    for side in "LR":
        up = by["lid" + side]["pts"]
        white = by["white" + side]["pts"]
        lowb = white[len(white) // 2:]
        o_u, o_l = np.argsort(up[:, 0]), np.argsort(lowb[:, 0])
        for t in ("iris", "irislo", "pupil", "hl1", "hl2", "irisline"):
            p = by[t + side]["pts"]
            yu = np.interp(p[:, 0], up[o_u, 0], up[o_u, 1])
            yl = np.interp(p[:, 0], lowb[o_l, 0], lowb[o_l, 1])
            yl = np.maximum(yl, yu)
            p[:, 1] = np.clip(p[:, 1], yu, yl)
        by["irisline" + side]["r"] = by["irisline" + side]["r"] * 0  # iris rim stroke would trace the lid; drop it
    return d

if __name__ == "__main__":
    k1 = build(0, 0)
    k2 = build(7, 1)
    ts = [0.0, 0.18, 0.5, 0.82, 1.0]  # eased spacing: slow out, fast middle, slow in
    drawings = [clip_iris(lerp_drawing(k1, k2, t)) for t in ts]
    # also the raw, unclipped middle drawing to show what plain interpolation does
    drawings.append(lerp_drawing(k1, k2, 0.5))
    spec = {"W": W, "H": H, "bg": [0.96, 0.95, 0.92], "out": sys.argv[1],
            "frames": [{"frame": i + 1, "strokes": to_json(dr)} for i, dr in enumerate(drawings)],
            "frame_end": len(drawings)}
    json.dump(spec, open(sys.argv[2], "w"))
    print("strokes per drawing:", len(k1), "points:", sum(len(s["pts"]) for s in k1))
