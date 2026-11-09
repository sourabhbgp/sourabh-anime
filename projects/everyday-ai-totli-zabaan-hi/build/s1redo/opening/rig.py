"""Opening rig (2026-11-09 v3, board/DIRECTOR-OPENING.md): crane down through the canopy into the window.
One camera clock L(t) (0 -> 1, eased, at rest at T_LAND) drives every layer: each layer's log zoom is its depth factor
times the clock (room 1, wall K_W = 1.84: 2.5D parallax), and each layer's anchor glides to the frame centre (the
wall faster). At T_LAND the room sits on the exact shot-0 framing of K-03t1 (gcorr maps the rig onto shot 0).
Layers (prep.py makes them): W1 = D1 exterior (panes cut), W2 = D2 near exterior (registered to D1 on the 12 pane
corners, colour matched), D3 = room plate (K-03t1 pixels unchanged in the centre), LV = leaves, RF = glass reflection.
Used by build/s1redo/make_s1p.py:  img = rig.frame(t, mouth_name)  for t < rig.T_LAND."""
import os, json, numpy as np
from PIL import Image, ImageFilter
H = os.path.dirname(os.path.abspath(__file__)); P = os.path.abspath(f"{H}/../../..")
G = json.load(open(f"{H}/geom.json"))
W, HH, FPS = 1080, 1920, 30
C = np.array([W / 2, HH / 2])
T_LAND = 2.90                      # camera at rest on the shot-0 framing; make_s1p shows shot 0 itself from here
F = 1.55                           # wall scale on frame 0 (screen px per D1 px): the window is ~0.37 W
q = np.array(G["panes_D1"]); PW = q[1].mean(0)            # aim point: centre of the middle pane (D1 px)
K_SRC = (941, 1672)

def ease(u): return u * u * (3 - 2 * u)

# shot 0 of make_s1p: zoom 1.00 -> 1.05, centre (.5,.5) -> (.5,.48), eased over 0..3.27
def shot0_box(t):
    u = ease(min(max(t / 3.27, 0), 1)); z = 1 + 0.05 * u; cx, cy = .5, .5 - .02 * u
    sw, sh = K_SRC; cw, ch = sw / z, sh / z
    x0 = min(max(cx * sw - cw / 2, 0), sw - cw); y0 = min(max(cy * sh - ch / 2, 0), sh - ch)
    return x0, y0, cw, ch
_b = shot0_box(T_LAND)
S_LAND = W / _b[2]                                         # room scale at landing (screen px per K px)
P_ROOM = np.array([_b[0] + _b[2] / 2, _b[1] + _b[3] / 2])  # K point at screen centre at landing
# frame 0: the room seen small through the middle pane, both faces inside it (mother ~(120,1056), son ~(560,436) K px)
S_R0 = 0.369
FACES = np.array([340.0, 746.0])                           # K point put behind the pane centre on frame 0
LR = np.log(S_LAND / S_R0)                                 # room log zoom over the shot (~1.18)
K_W = 1.84                                                 # wall depth factor: the wall zooms K_W x faster than the room
PW0 = np.array([401.0, 898.0])                             # pane centre on screen at frame 0 (window ~0.37 W, left of centre)
PR0 = PW0 + (P_ROOM - FACES) * S_R0                        # room anchor (P_ROOM) on screen at frame 0

# one camera clock L: 0 -> 1 at T_LAND. Speed v = a + b t up to 2.4 s, then brakes to 0 by 2.9 s (smoothstep);
# L(1.5) = 0.35 puts the window at ~0.75 W at 1.5 s; the panes leave the frame at L ~ 0.8 (about 2.3 s)
_tt = np.linspace(0, T_LAND, 29001)
def _v(t, a, b):
    s = np.clip((t - 2.4) / 0.5, 0, 1); return (a + b * np.minimum(t, 2.4)) * (1 - s * s * (3 - 2 * s))
def _int(v): return np.concatenate([[0], np.cumsum((v[1:] + v[:-1]) / 2 * np.diff(_tt))])
_c1, _c2 = _int(_v(_tt, 1, 0)), _int(_v(_tt, 0, 1))
_aa, _bb = np.linalg.solve([[np.interp(1.5, _tt, _c1), np.interp(1.5, _tt, _c2)], [_c1[-1], _c2[-1]]], [0.35, 1.0])
_L = _int(_v(_tt, _aa, _bb))

def clock(t): return float(np.interp(min(t, T_LAND), _tt, _L))

def gcorr(t):
    """screen correction: the rig's landing pose -> shot 0's framing at time t (per-axis scale + offset)"""
    x0, y0, cw, ch = shot0_box(t); sx, sy = W / cw, HH / ch
    # q -> K point p = P_ROOM + (q - C)/S_LAND -> screen ((p - (x0,y0)) * (sx, sy))
    a = np.array([sx, sy]) / S_LAND; b = (P_ROOM - np.array([x0, y0])) * np.array([sx, sy]) - C * a
    return a, b

def maps(t):
    """per layer (scale_xy, offset_xy) with screen = s * p + o; wall p in D1 px, room p in K px"""
    L = clock(t); a, b = gcorr(t)
    out = {"L": L}
    sw = F * np.exp(K_W * LR * L)
    pw = C + (PW0 - C) * (1 - L) ** 2                     # the front layer re-centres faster (parallax)
    o = pw - sw * PW
    # the wall is dropped once the middle pane covers the whole frame (nothing of it can show)
    pane = np.array(G["panes_D1"][1]) * sw + o; pane = pane * a + b
    covered = pane[[0, 3], 0].max() < -2 and pane[[1, 2], 0].min() > W + 2 and pane[[0, 1], 1].max() < -2 and pane[[2, 3], 1].min() > HH + 2
    if not covered: out["wall"] = (a * sw, a * o + b)
    sr = S_R0 * np.exp(LR * L)
    pr = C + (PR0 - C) * (1 - L)
    o = pr - sr * P_ROOM
    out["room"] = (a * sr, a * o + b)
    return out

# ---------- images ----------
def _rgba(path): return Image.open(path).convert("RGBA")
class Pyr:
    """a layer with px-per-unit r0 and half/quarter levels; draws with EXTENT bicubic, blending two levels by scale"""
    def __init__(self, img, r0, origin=(0, 0), levels=3, premul=True):
        self.r0, self.org = r0, np.array(origin, float)
        a = np.asarray(img, np.float32) / 255.0
        if a.shape[2] == 4 and premul: a = np.dstack([a[..., :3] * a[..., 3:], a[..., 3:]])
        self.L = [a]
        for k in range(1, levels):
            prev = self.L[-1]; h, w = prev.shape[:2]
            chans = [Image.fromarray(prev[..., c]).resize((w // 2, h // 2), Image.LANCZOS) for c in range(prev.shape[2])]
            self.L.append(np.dstack([np.asarray(c, np.float32) for c in chans]))
        self.I = [[Image.fromarray(l[..., c]) for c in range(l.shape[2])] for l in self.L]
    def draw(self, s, o):
        """s, o: screen = s * p_unit + o ; returns float array HxWxC (premultiplied if RGBA)"""
        sm = float(min(s))
        lv = np.log2(self.r0 / sm) - 0.25                  # sample at >= ~0.84 of each level's px
        lv = min(max(lv, 0.0), len(self.L) - 1.0); k0 = int(np.floor(lv)); w1 = lv - k0
        res = None
        for k, wk in ((k0, 1 - w1), (min(k0 + 1, len(self.L) - 1), w1)):
            if wk <= 1e-4: continue
            r = self.r0 / 2 ** k
            # screen (0..W) -> unit p = (q - o)/s -> level px = (p - org) * r
            x0 = ((0 - o[0]) / s[0] - self.org[0]) * r; x1 = ((W - o[0]) / s[0] - self.org[0]) * r
            y0 = ((0 - o[1]) / s[1] - self.org[1]) * r; y1 = ((HH - o[1]) / s[1] - self.org[1]) * r
            arr = np.dstack([np.asarray(ch.transform((W, HH), Image.EXTENT, (x0, y0, x1, y1), Image.BICUBIC), np.float32) for ch in self.I[k]])
            res = arr * wk if res is None else res + arr * wk
        return res
    def bounds_ok(self, s, o, margin=2):
        h, w = self.L[0].shape[:2]
        x0 = ((0 - o[0]) / s[0] - self.org[0]) * self.r0; x1 = ((W - o[0]) / s[0] - self.org[0]) * self.r0
        y0 = ((0 - o[1]) / s[1] - self.org[1]) * self.r0; y1 = ((HH - o[1]) / s[1] - self.org[1]) * self.r0
        return x0 >= margin and y0 >= margin and x1 <= w - margin and y1 <= h - margin

_W1 = _W2 = _RF = _LV = None; _D3 = {}
def _load():
    global _W1, _W2, _RF, _LV, _W2V
    if _W1 is not None: return
    _W1 = Pyr(_rgba(f"{H}/W1.png"), 2.0)
    _W2 = Pyr(_rgba(f"{H}/W2.png"), G["W2_scale"], origin=G["W2_origin_D1px"])
    _W2V = Pyr(Image.open(f"{H}/W2valid.png").convert("L").convert("RGB"), G["W2_scale"], origin=G["W2_origin_D1px"], premul=False)
    x0, y0, x1, y1 = G["RF_box_D1x2"]
    rf = Image.open(f"{H}/RF.png").convert("RGB")
    _RF = Pyr(rf, 2.0, origin=(x0 / 2, y0 / 2), levels=2)
    lv = Image.open(f"{H}/LV.png").convert("RGBA")
    _LV = np.asarray(lv, np.float32) / 255.0

def room_plate(mouth_name):
    """D3 with this mouth drawing's pixels where it differs from the closed mouth (lip flap stays consistent)"""
    if mouth_name not in _D3:
        A = f"{P}/board/chatgpt/s1-polish"
        d3 = np.asarray(Image.open(f"{H}/D3.png").convert("RGB")).copy()
        kc = np.asarray(Image.open(f"{A}/K-03t1__closed.png").convert("RGB"))
        kv = np.asarray(Image.open(f"{A}/K-{mouth_name}.png").convert("RGB"))
        ox, oy = G["D3_K_offset"]
        diff = np.any(kv != kc, axis=2)
        reg = d3[oy:oy + 1672, ox:ox + 941]; reg[diff] = kv[diff]
        _D3[mouth_name] = Pyr(Image.fromarray(d3), 1.0, origin=(-ox, -oy), levels=3)
    return _D3[mouth_name]

# blend D1 -> D2: starts once D2 overfills the frame by >= 24 px on every side; 12 frames, smoothstep (<= 0.125/frame)
BLEND_FR = 12
def _d2_overfill(t):
    m = maps(t)
    if "wall" not in m: return 1e9
    s, o = m["wall"]; X0, Y0 = G["W2_origin_D1px"]
    Hm = np.array(G["H_D2_D1"]); c = np.array([[0, 0, 1], [941, 0, 1], [941, 1672, 1], [0, 1672, 1]], float) @ Hm.T
    c = c[:, :2] / c[:, 2:]; sc = c * s + o              # D2 corners on screen
    # inside margin of the (convex) quad to the screen rect
    left = max(sc[0, 0], sc[3, 0]); right = min(sc[1, 0], sc[2, 0]); top = max(sc[0, 1], sc[1, 1]); bot = min(sc[2, 1], sc[3, 1])
    return min(-left, right - W, -top, bot - HH)
_tb = None
def blend_start():
    global _tb
    if _tb is None:
        for f in range(int(T_LAND * FPS)):
            if _d2_overfill(f / FPS) >= 24: _tb = f / FPS; break
    return _tb

def leaves(t, out):
    """screen-space canopy above the camera: rises out fastest, scale 1 -> 1.3, blur 9 -> 3 px as it goes"""
    u = t / 1.45
    if u >= 1.15: return out
    dy = -0.62 * HH * (0.40 * u + 0.60 * u * u)
    sc = 1 + 0.30 * min(u, 1.15)
    sig = 9 - 6 * min(u, 1.0)
    h, w = _LV.shape[:2]
    # screen = sc*(p*W/w - W/2) + W/2, y: sc*p*HH/h + dy  (anchored at the top centre)
    x0 = (0 - W / 2) / sc + W / 2; x1 = (W - W / 2) / sc + W / 2; y0 = (0 - dy) / sc; y1 = (HH - dy) / sc
    bx = (x0 * w / W, y0 * h / HH, x1 * w / W, y1 * h / HH)
    pm = np.dstack([_LV[..., :3] * _LV[..., 3:], _LV[..., 3:]])
    im8 = Image.fromarray(np.clip(pm * 255 + 0.5, 0, 255).astype(np.uint8), "RGBA")   # premultiplied, kept as plain channels
    L = np.asarray(im8.transform((W, HH), Image.EXTENT, bx, Image.BICUBIC).filter(ImageFilter.GaussianBlur(sig)), np.float32)
    a = np.clip(L[..., 3:] / 255, 0, 1)
    return out * (1 - a) + L[..., :3]
def frame(t, mouth_name, diag=None):
    _load()
    m = maps(t)
    room = room_plate(mouth_name).draw(*m["room"]) * 255
    out = room
    if "wall" in m:
        s, o = m["wall"]
        tb = blend_start(); k = 0.0
        if t >= tb: k = ease(min((t - tb) * FPS / BLEND_FR, 1.0))
        if k < 1:
            assert _W1.bounds_ok(s, o), f"D1 out of bounds at t={t:.3f}"
            w1 = _W1.draw(s, o)
        if k > 0:
            w2 = _W2.draw(s, o)
            wv = _W2V.draw(s, o)[..., :1]
            assert k == 0 or wv.min() > 0.999, f"D2 does not overfill at t={t:.3f}"
            wall = w2 if k >= 1 else w1 * (1 - k) + w2 * k
        else: wall = w1
        a = np.clip(wall[..., 3:], 0, 1)
        # glass reflection: 15 % over the panes, fading out as the camera nears the glass (clock 0.40 -> 0.70)
        rz = 0.15 * (1 - ease(min(max((m["L"] - 0.40) / 0.30, 0), 1)))
        if rz > 0:
            rf = _RF.draw(s, o) * 255
            glass = (1 - a) * rz
            out = out * (1 - glass) + rf * glass
        out = out * (1 - a) + wall[..., :3] * 255
        if diag is not None: diag.update(blend=k, wall_cover=float((a < 0.5).mean()))
    out = leaves(t, out)
    return out
