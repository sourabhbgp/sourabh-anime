"""Shot G: hero lifts his head, turns a little toward camera, blinks, looks at camera and says
"ye main hi hoon". Drawn in the model-sheet v2 style (genF2 builds the base drawing).
24 fps, everything on twos (54 drawings = 4.5 s).

Motion is one continuous deformation field per drawing (so nothing tears or detaches):
  p' = p + w_head(p) * (Head(p, u_eff(p)) - p) + jaw + breeze
  w_head: 1 on the head, fades to 0 down the neck (collar stays) and away from the head.
  Head: fake 3/4 turn (features shift right and up inside the head shape, gaussian falloff,
        so the far side compresses and the near side widens) + roll about the neck + lift.
  u_eff: hair points use a lagging, overshooting spring copy of the head progress (tips more
        than roots: weight tau grows with distance from the head centre). Shine uses the head.
Eyes and mouth are redrawn per drawing from the sheet (blink cel, gaze, 5 mouth shapes).
"""
import json, sys, runpy, os
import numpy as np, cv2

ROOT = "/Users/sourabh/Desktop/sourabh-anime/lab/draw-test/"
OUT = ROOT + "out/G/"
sys.argv = ["genF2", OUT + "base_", ROOT + "specs/G_base_full.json", ROOT + "specs/G_base_face.json"]
G = runpy.run_path(ROOT + "tools/genF2.py")
for k_ in ("flats", "shades", "line_strokes", "eye_strokes", "EM", "EP", "PAL", "hx", "mask_fills", "catmull",
           "taper", "S", "K", "X0", "Y0", "W", "H", "yy", "reg", "REG", "HEAD_POLY", "disk", "c3", "to_json",
           "gaussian_filter1d", "MODEL", "PAL_BASE", "ellipse"):
    globals()[k_] = G[k_]

def src2(p):  # source px -> 3x canvas
    return np.array([(p[0] - X0) * K, (p[1] - Y0) * K], float)

# ---------------- base drawing (no eyes, no mouth)
MOUTH_BOX = (728, 191, 761, 203)
def in_box(P, b):
    q = P / K + np.array([X0, Y0])
    m = (q[:, 0] > b[0]) & (q[:, 0] < b[2]) & (q[:, 1] > b[1]) & (q[:, 1] < b[3])
    return m.mean()
base_lines = [s for s in line_strokes if in_box(s["pts"], MOUTH_BOX) < 0.5]
brows = [s for s in eye_strokes if s["tag"].startswith("brow")]
BASE = flats + shades + base_lines + brows
print("removed mouth lines:", len(line_strokes) - len(base_lines))

# ---------------- weight maps (3x canvas)
headm = np.zeros((H, W), np.uint8)
cv2.fillPoly(headm, [np.array(HEAD_POLY, np.int32)], 1)
dist_out = cv2.distanceTransform(1 - headm, cv2.DIST_L2, 5) / K  # src px
w_dist = np.clip(1 - dist_out / 22.0, 0, 1)
ysrc = yy / K + Y0
w_y = np.clip((228.0 - ysrc) / (228.0 - 204.0), 0, 1)
w_head = w_dist * w_y
w_head = w_head * w_head * (3 - 2 * w_head)  # smoothstep
w_head = cv2.GaussianBlur(w_head.astype(np.float32), (0, 0), 4 * K)
hair = ((reg == REG["hair"]).astype(np.float32))
HC = src2((745, 104))
xx = np.arange(W)[None, :].repeat(H, 0)
rr = np.hypot(xx - HC[0], yy - HC[1]) / K
tau = np.clip((rr - 30) / 70.0, 0, 1) * cv2.GaussianBlur(hair, (0, 0), 3 * K)
tau = cv2.GaussianBlur(tau, (0, 0), 2 * K)
FACE_C = src2((750, 172))
g_face = np.exp(-(((xx - FACE_C[0]) / (34 * K)) ** 2 + ((yy - FACE_C[1]) / (40 * K)) ** 2))
MOUTH_C = (745.0, 197.3)
jaw_w = np.clip((ysrc - 196.0) / 5.0, 0, 1) * np.clip(1 - np.abs(xx / K + X0 - 745) / 30.0, 0, 1) * (headm > 0)
jaw_w = cv2.GaussianBlur(jaw_w.astype(np.float32), (0, 0), 2 * K) * np.clip((224.0 - ysrc) / 5.0, 0, 1)

def sample(mp, P):
    xi = np.clip(P[:, 0].round().astype(int), 0, W - 1)
    yi = np.clip(P[:, 1].round().astype(int), 0, H - 1)
    return mp[yi, xi]

PIV = src2((738, 216))
YAW, PITCH, ROLL, LIFT = 8.0, 6.5, -7.0, (2.0, -8.0)  # src px, src px, deg, src px

def head_map(P, u, wf):
    """u: progress (array per point), wf: face gaussian weight per point."""
    P1 = P + np.stack([YAW * K * u * wf, -PITCH * K * u * wf], 1)
    a = np.radians(ROLL * u)
    c, s = np.cos(a), np.sin(a)
    d = P1 - PIV
    P2 = PIV + np.stack([c * d[:, 0] - s * d[:, 1], s * d[:, 0] + c * d[:, 1]], 1)
    return P2 + np.stack([LIFT[0] * K * u, LIFT[1] * K * u], 1)

def deform(strokes, u_head, u_hair, jaw, sway):
    out = []
    for s in strokes:
        P = s["pts"]
        wh, ta, wf, wj = sample(w_head, P), sample(tau, P), sample(g_face, P), sample(jaw_w, P)
        if s["tag"] in ("shine",) or s["tag"].startswith("shine"):
            ta = ta * 0.0  # the shine belongs to the head shape, not to the locks
        u = u_head * (1 - ta) + u_hair * ta
        Pj = P + np.stack([np.zeros(len(P)), jaw * K * wj], 1)
        Q = Pj + wh[:, None] * (head_map(Pj, u, wf) - Pj)
        Q[:, 0] += sway * K * ta * wh
        out.append(dict(s, pts=Q))
    return out

# ---------------- eyes (from the sheet, per drawing)
def make_eyes(gaze, blink):
    strokes = []
    for k, ED in EM["design"].items():
        T = catmull(c3(ED["T"]), 60)
        thick = np.interp(np.linspace(0, 1, 60), np.linspace(0, 1, len(ED["thick"])), ED["thick"]) * K
        T2 = T + np.stack([np.zeros(60), thick], 1)
        B = catmull(c3(ED["B"]), 60)
        opening = np.zeros((H, W), np.uint8)
        cv2.fillPoly(opening, [np.vstack([T2 - np.array([0, 1.0]), B[::-1]]).astype(np.int32)], 1)
        opening = opening.astype(bool)
        def F(mask, col, tag, sig=0.6, mn=4):
            return mask_fills(mask & opening, col, tag + k, min_area=mn, sigma=sig, edge=0.4)
        icx, icy = (ED["iris"][0] + gaze[0] - X0) * K, (ED["iris"][1] + gaze[1] - Y0) * K
        irx, iry = ED["iris"][2] * K, ED["iris"][3] * K
        def ell(cx, cy, rx, ry):
            m_ = np.zeros((H, W), np.uint8)
            cv2.ellipse(m_, (int(round(cx)), int(round(cy))), (int(round(rx)), int(round(ry))), 0, 0, 360, 1, -1)
            return m_.astype(bool)
        iris = ell(icx, icy, irx, iry)
        o_ = np.argsort(T2[:, 0])
        ty = np.interp(np.arange(W), T2[o_, 0], T2[o_, 1])[None, :].repeat(H, 0)
        Cc = T2 * 0.3 + B * 0.7 + np.stack([np.zeros(60), 0.6 * K * np.sin(np.linspace(0, np.pi, 60))], 1)
        if blink < 1:
            strokes += F(np.ones((H, W), bool), hx(EP["white"]), "white")
            strokes += F(yy < ty + EM.get("lid_shadow_src", 1.6) * K, hx(EP["white_shadow"]), "whitesh")
            if ED.get("steps", 3) == 3:
                y0_, y1_ = icy - iry, icy + iry
                f1, f2 = EM["iris_steps"]
                strokes += F(iris, hx(EP["iris_bottom"]), "irisb")
                strokes += F(iris & (yy < y0_ + f2 * (y1_ - y0_)), hx(EP["iris_mid"]), "irism")
                strokes += F(iris & (yy < y0_ + f1 * (y1_ - y0_)), hx(EP["iris_top"]), "irist")
            else:
                strokes += F(iris, hx(EP["iris_r_mid"]), "iris")
            strokes += F(ell(icx + 0.05 * irx, icy + 0.05 * iry, irx * 0.42, iry * 0.48), hx(EP["pupil"]), "pupil")
            for cl in (EM["catchlights"] if ED.get("steps", 3) == 3 else EM["catchlights"][:1]):
                strokes += F(ell(icx + cl["dx"] * irx, icy + cl["dy"] * iry, max(1.5, cl["r"] * irx), max(1.5, cl["r"] * irx)),
                             hx(EP["catchlight"]), "light", sig=0.4, mn=2)
            # lid cel: skin slides down from the lash, the lash band rides on its edge
            E_ = T2 + blink * (Cc - T2)
            if blink > 0:
                lid = np.vstack([T - np.array([0, 1.5 * K]), E_[::-1]])
                strokes.append(S(lid, 0, PAL_BASE["skin"], "fill", tag="lid" + k))
                strokes.append(S(lid, 0.8, PAL_BASE["skin"], cyclic=True, tag="lide" + k))
            top = E_ - np.stack([np.zeros(60), thick * (1 - 0.35 * blink)], 1)
            lash = np.vstack([top, E_[::-1]])
            strokes.append(S(lash, 0, hx(EP["lash"]), "fill", tag="lash" + k))
            strokes.append(S(lash, 0.9, hx(EP["lash"]), cyclic=True, tag="lashe" + k))
            lo = B[int(60 * EM["lower_lash_span"][0]):int(60 * EM["lower_lash_span"][1])]
            strokes.append(S(lo, taper(len(lo), 0.9, 0.2), hx(EP["lower_lash"]), tag="lower" + k))
        else:  # closed design
            lid = np.vstack([T - np.array([0, 1.5 * K]), (B + np.array([0, 2.0 * K]))[::-1]])
            strokes.append(S(lid, 0, PAL_BASE["skin"], "fill", tag="lid" + k))
            strokes.append(S(lid, 0.8, PAL_BASE["skin"], cyclic=True, tag="lide" + k))
            strokes.append(S(Cc, taper(60, 4.2 if k == "L" else 3.6, 0.5, power=0.8, bias=0.55), hx(EP["lash"]), tag="lashc" + k))
        cs = T[int(60 * EM["crease_span"][0]):int(60 * EM["crease_span"][1])] - np.array([0, EM["crease_offset_src"] * K])
        strokes.append(S(cs, taper(len(cs), 0.8, 0.2), hx(EP["crease"]), tag="crease" + k))
    return strokes

# ---------------- mouth (model sheet: X closed, S slight, A open, O round, E wide)
MOUTHS = {"X": dict(w=9.5, h=0.0), "S": dict(w=9.0, h=2.0), "A": dict(w=9.0, h=5.6, tongue=True, teeth=True),
          "O": dict(w=5.6, h=5.4, round=True, tongue=True), "E": dict(w=11.0, h=3.0, teeth=True)}
JAW = {"X": 0.0, "S": 0.4, "A": 1.6, "O": 1.3, "E": 0.7}
MANG = np.radians(7.0)
MINT, TONGUE, TEETH = [0.36, 0.13, 0.13], [0.75, 0.36, 0.33], [0.98, 0.97, 0.95]
LIP = hx(PAL["skin"]["line"])

def mouth(shape):
    m = MOUTHS[shape]
    n = 30
    t = np.linspace(-1, 1, n)
    def place(lx, ly):
        x = lx * np.cos(MANG) - ly * np.sin(MANG) + MOUTH_C[0]
        y = lx * np.sin(MANG) + ly * np.cos(MANG) + MOUTH_C[1]
        return np.stack([(x - X0) * K, (y - Y0) * K], 1)
    st = []
    if m["h"] == 0:
        P = place(t * m["w"], 0.5 * t * t - 0.3)
        st.append(S(P, taper(n, 1.7, 0.4, power=0.6), LIP, tag="mouth"))
        return st
    if m.get("round"):
        a = np.linspace(0, 2 * np.pi, 40, endpoint=False)
        lx, ly = m["w"] * np.cos(a), m["h"] * 0.5 * np.sin(a) + m["h"] * 0.3
        poly = place(lx, ly)
    else:
        top = place(t * m["w"], -0.25 * m["h"] * (1 - t * t) * 0.3)
        bot = place(t[::-1] * m["w"] * 0.92, m["h"] * np.sin(np.pi * (t[::-1] + 1) / 2) ** 0.8)
        poly = np.vstack([top, bot])
    st.append(S(poly, 0, MINT, "fill", tag="mouthin"))
    msk = np.zeros((H, W), np.uint8)
    cv2.fillPoly(msk, [poly.astype(np.int32)], 1)
    if m.get("tongue"):
        cy = MOUTH_C[1] + m["h"] * 0.75
        tm = np.zeros((H, W), np.uint8)
        cv2.ellipse(tm, tuple(((np.array([MOUTH_C[0], cy]) - [X0, Y0]) * K).astype(int)), (int(m["w"] * 0.7 * K), int(m["h"] * 0.45 * K)), np.degrees(MANG), 0, 360, 1, -1)
        st += mask_fills((tm & msk).astype(bool), TONGUE, "tongue", min_area=4, sigma=0.6, edge=0.3)
    if m.get("teeth"):
        tt = np.zeros((H, W), np.uint8)
        P = place(t * m["w"], np.zeros(n) + 0.15 * m["h"])
        cv2.polylines(tt, [P.astype(np.int32)], False, 1, int(max(2, 0.28 * m["h"] * K)))
        st += mask_fills((tt & msk).astype(bool), TEETH, "teeth", min_area=4, sigma=0.5, edge=0.3)
    st.append(S(poly, 0.9, LIP, cyclic=True, tag="mouthline"))
    up_ = place(t * m["w"] * 1.05, -0.1 * (1 - t * t))
    st.append(S(up_, taper(n, 1.8, 0.4, power=0.6), LIP, tag="upperlip"))
    lo = place(np.linspace(-0.4, 0.4, 12) * m["w"], np.zeros(12) + m["h"] + 1.4)
    st.append(S(lo, taper(12, 0.9, 0.2), LIP, tag="lowerlip"))
    return st

# ---------------- timeline (54 drawings on twos)
ND = 54
dt = 2 / 24.0
def smooth01(x):
    x = np.clip(x, 0, 1)
    return x * x * (3 - 2 * x)
def spring(target, w0, z, h=1 / 240.0):
    out, x, v = [], 0.0, 0.0
    tt = np.arange(0, ND * dt, h)
    for t in tt:
        a = w0 * w0 * (target(t) - x) - 2 * z * w0 * v
        v += a * h
        x += v * h
        out.append(x)
    out = np.array(out)
    return lambda t: np.interp(t, tt, out)
tgt = lambda t: smooth01((t - 0.30) / 1.0)
u_head_f = spring(tgt, 9.0, 0.48)
u_hair_f = spring(u_head_f, 9.0, 0.28)
times = np.arange(ND) * dt
u_head = np.array([u_head_f(t) for t in times])
u_hair = np.array([u_hair_f(t - 1.5 / 24) for t in times])  # roots follow, tips lag 1-3 frames
blink = np.zeros(ND)
for i_, b_ in zip(range(8, 12), (0.5, 1.0, 1.0, 0.45)):
    blink[i_] = b_
gaze_u = smooth01((times - 1.05) / 0.6)
GAZE_END = (1.6, -0.6)
LINE_START = 27  # drawing index where the voice starts (2.25 s)
VIS = "X S E E A A E X S A A A S E E O O S X".split()
shape = ["X"] * ND
for j, v_ in enumerate(VIS):
    if LINE_START + j < ND:
        shape[LINE_START + j] = v_
sway = 0.35 * np.sin(2 * np.pi * times / 2.4)

frames, face_frames = [], []
timeline = []
for d in range(ND):
    sh = shape[d]
    jaw = JAW[sh]
    strokes = BASE + make_eyes((GAZE_END[0] * gaze_u[d], GAZE_END[1] * gaze_u[d]), blink[d]) + mouth(sh)
    for s_ in strokes:
        s_["layer"] = "line"
    out = deform(strokes, u_head[d], u_hair[d], jaw, sway[d])
    frames.append({"frame": d + 1, "strokes": to_json([dict(s, pts=s["pts"]) for s in out])})
    timeline.append(dict(d=d + 1, u_head=round(float(u_head[d]), 3), u_hair=round(float(u_hair[d]), 3), blink=float(blink[d]), mouth=sh))
CW, CH = 1140, 900  # canvas: source x 520..900, y 0..300
json.dump({"W": CW, "H": CH, "out": OUT + "g_", "transparent": True, "percent": 120,
           "frames": [{"frame": f["frame"], "strokes": [s for s in f["strokes"]]} for f in frames], "frame_end": ND},
          open(ROOT + "specs/G.json", "w"))
json.dump(timeline, open(OUT + "timeline.json", "w"), indent=0)
print("drawings", ND, "max u_head", u_head.max().round(3), "max u_hair", u_hair.max().round(3))
