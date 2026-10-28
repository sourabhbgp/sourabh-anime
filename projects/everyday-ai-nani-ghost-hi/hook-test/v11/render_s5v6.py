"""v6 (reviews/qa-s5-v5.md): N5m on the clink, then a cut away to his relieved face for 0.4 s, back on N5o with
the door already closing (no same-framing vanish); the handle settles over 6 frames; his warm rim kept as drawn.
v5 (reviews/qa-s5-v4.md; S2 audio v3: S5 from 46.33): the reveal is a real cut on her first word straight into
the tight framing; the gap column clipped to the lintel and the threshold; the close slides N5m's own leaf (no handle
pop) and settles on N5g's shut leaf in its last 3 frames; she withdraws before the door closes (a cut to N5o, the
threshold with the diya alone, when drawn); N5g-r's warm rim graded down by half.
v4 (Sourabh: never any padding): the whole scene on N5g-ext (the art agent's outpaint of N5g, original at 0, 0;
scaled like N5g so every composite lands on the same pixels); no stretched fill anywhere; every frame clamped to real
drawn pixels. v3: Render scene S5 v3 "The shadow" on the approved audio v8 clock (media/voice/s5/mix_s5_v8.py; S5 at 46.02 global),
after out/s4-v2.mp4 -> out/s5-v3.mp4. One drawing for the whole scene: N5g (the dark room, Beta frozen). Everything
else is light, door states and small regions composited onto it, and one camera:
  the steps    a slow push; from step 3 a faint flicker under the door, from step 4 her diya's glow grows (N5h's light,
               ADDED, inside the strip only), the feet sliding in with steps 5 and 6
  the creak    the door opens gradually: the leaf (N5g's own, handle and all) slides with an eased edge, the gap shows
               N5i (her face cold and dark but for the flame)
  the reveal   she leans in: the door region cross-dissolves to N5j graded to diya-only light (no wipe, no warm pop),
               the push to about 1.3 on her face; her lip flap (mouths-N5j)
  his line     back on N5g's angle, an eased zoom to about 1.3 on his face (N5g-r, his relief, with mouths-N5g-r when
               drawn), framed inside the safe zones, the door still in frame
  the diya     she bends and sets her diya at his threshold (N5m, graded the same way, dissolved in), the set-down clink
  the close    the leaf slides shut ending on the thud (the gap shows her bent at the threshold until the leaf covers it)
  after        a small steady glow stays under his door (N5n's light); her own moving glow leaves with her steps
QA s5 v2 folded in: every door mask clipped to the door, the gap and the floor wedge (no old lit phone); the reveal a
dissolve with the grade ramped; the close no longer swapped; the glow is added light inside the strip (no haze, no
seam); N5g padded right and at the bottom so Beta's face sits inside the safe zones; the flicker only near the flame;
the handle moves with the leaf. Sourabh: N5j at N5i's diya-only exposure; the drop under his eye and the white line
along the top edge (the drawings' border rows) cleaned; N5k2 dropped.
  .venv-parler/bin/python projects/everyday-ai-nani-ghost-hi/hook-test/v11/render_s5v3.py [--frames 52.0,57.3]
"""
import argparse
import importlib.util
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter

H = Path(__file__).resolve().parent
P = H.parents[1]
sys.path.insert(0, str(P / "media/voice/s5"))
_spec = importlib.util.spec_from_file_location("mix_s5_v8", P / "media/voice/s5/mix_s5_v8.py")
M8 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(M8)
MB = M8.M  # mix_s5: SR, dec, the line clips MU, BE

ART, OUT = P / "media/art/hook11", P / "out"
FPS, W, H_ = 30, 1080, 1920
T0 = 46.35  # v5: S5's audio from 46.33 (S2 audio v3)
G = lambda x: T0 + x  # noqa: E731
S = dict(steps=list(M8.STEP_T), cut=M8.MUSIC_CUT, creak=M8.T_CREAK, creak_end=M8.T_CREAK + (M8.CREAK[1] - M8.CREAK[0]),
         mu=M8.T_MU, be=M8.T_BE, be_end=M8.T_BE + 1.92, setdown=M8.T_SETDOWN,
         thud=M8.T_CLOSE + 0.30, away=list(M8.AWAY_T), end=M8.LEN)
START, END = 46.33, G(S["end"])
LEAN = (G(S["mu"]) + 0.05, G(S["mu"]) + 0.05)          # v5: the reveal is a cut on her first word
BE_IN = (G(S["be"]) - 0.35, G(S["be"]) + 0.30)         # the camera eases onto his face
BEND = (G(S["be_end"]) + 0.10, G(S["setdown"]) - 0.03)  # she bends (N5j -> N5m), the diya down on the clink
BACK = (G(S["be_end"]), G(S["be_end"]) + 0.65)         # the camera eases back from his face to the door
CLOSE = (G(S["thud"]) - 0.42, G(S["thud"]))            # the leaf slides shut, ending on the thud

# ---------------------------------------------------------------- drawings (norm: 2160 tall, 1440 wide)
FIX = {"N5g": [((1280, 1678, 1310, 1700), (0, 22))], "N5g-r": [((1280, 1678, 1310, 1700), (0, 22))]}


def raw(n, mouth=None):
    im = Image.open(ART / f"{n}-hd.png").convert("RGB")
    a0 = np.asarray(im).astype(np.float32).copy()
    E = 5  # the drawings' border rows/columns (a thin white line along the top edge)
    a0[:E] = a0[E]; a0[-E:] = a0[-E - 1]; a0[:, :E] = a0[:, E:E + 1]; a0[:, -E:] = a0[:, -E - 1:-E]
    for (x0, y0, x1, y1), (dx, dy) in FIX.get(n, []):
        src = a0[y0 + dy:y1 + dy, x0 + dx:x1 + dx].copy()
        yq, xq = np.mgrid[y0:y1, x0:x1]
        m = np.clip(np.minimum(np.minimum(xq - x0, x1 - 1 - xq), np.minimum(yq - y0, y1 - 1 - yq)) / 4.0, 0, 1)[..., None]
        a0[y0:y1, x0:x1] = a0[y0:y1, x0:x1] * (1 - m) + src * m
    im = Image.fromarray(a0.round().astype(np.uint8))
    if mouth is not None:
        (x, y, s), ms = mouth
        m = ms if ms.size == (s, s) else ms.resize((s, s), Image.LANCZOS)
        im.paste(m, (x, y), m)
    w, h = im.size
    nw = round(w * 2160 / h)
    im = im.resize((nw, 2160), Image.LANCZOS)
    if nw > 1440:
        l = (nw - 1440) // 2
        im = im.crop((l, 0, l + 1440, 2160))
    return np.asarray(im).astype(np.float32)


def _big():
    """N5g-ext at N5g's own scale (2160 / 2057) with N5g's 36 px left crop: N5g's pixels sit at (0, 0)"""
    im = Image.open(ART / "N5g-ext-hd.png").convert("RGB")
    sc = 2160 / 2057
    im = im.resize((round(im.size[0] * sc), round(im.size[1] * sc)), Image.LANCZOS)
    a = np.asarray(im).astype(np.float32)[:, 36:].copy()
    E = 5
    a[:E] = a[E]; a[:, -E:] = a[:, -E - 1:-E]; a[-E:] = a[-E - 1]
    for (x0, y0, x1, y1), (dx, dy) in FIX["N5g"]:  # (raw px: the drop under his eye, same place on the outpaint)
        x0, y0, x1, y1 = [round(v * sc) for v in (x0, y0, x1, y1)]
        x0, x1 = x0 - 36, x1 - 36
        dy = round(dy * sc)
        src = a[y0 + dy:y1 + dy, x0:x1].copy()
        yq, xq = np.mgrid[y0:y1, x0:x1]
        m = np.clip(np.minimum(np.minimum(xq - x0, x1 - 1 - xq), np.minimum(yq - y0, y1 - 1 - yq)) / 4.0, 0, 1)[..., None]
        a[y0:y1, x0:x1] = a[y0:y1, x0:x1] * (1 - m) + src * m
    return a


BIG = _big()


def pad(a):
    """the 1440 x 2160 composite placed back into the outpainted plate (where it equals N5g, it equals the outpaint)"""
    out = BIG_G.copy()
    out[:2160, :1440] = a
    return out


def load_mouths(n):
    if (ART / f"mouths-{n}-0.png").exists() and (ART / f"mouths/{n}/box.json").exists():
        return (tuple(json.loads((ART / f"mouths/{n}/box.json").read_text())["box"]),
                [Image.open(ART / f"mouths-{n}-{i}.png").convert("RGBA") for i in range(4)])
    return None


MJ = load_mouths("N5j")
HAS_R = (ART / "N5g-r-hd.png").exists()
MR = load_mouths("N5g-r") if HAS_R else None

A = {n: raw(n) for n in ("N5g", "N5h", "N5i", "N5j", "N5m", "N5n")}
A["N5g"] = BIG[:2160, :1440].copy()  # the base IS the outpaint's original region (no seam at its edges)
BASE = A["N5g"]
yy, xx = np.mgrid[0:2160, 0:1440].astype(np.float32)

# ---------------------------------------------------------------- door zones (norm px): door, gap, floor wedge only
DOOR = ((xx >= 700) & (xx <= 1215) & (yy >= 420) & (yy < 1500))
FLOOR = ((xx >= 700) & (xx <= 1130) & (yy >= 1500) & (yy < 1590)) | ((xx >= 700) & (xx <= 1020) & (yy >= 1590) & (yy < 1700))
STRIP = ((xx >= 700) & (xx <= 1130) & (yy >= 1480) & (yy < 1600))
ZONE = gaussian_filter((DOOR | FLOOR).astype(np.float32), 5)[..., None]
STRIPZ = gaussian_filter(STRIP.astype(np.float32), 14)[..., None]


def region(n, edge):
    """n's door/gap/floor-wedge region where it differs from N5g (clipped to the zone: no old lit phone, no Beta); the
    whole gap column (the latch line to the state's leaf edge) is always the state's own (no shut handle in the gap)"""
    d = gaussian_filter(np.abs(A[n] - BASE).max(2), 2)
    m = np.clip((d - 10.0) / 12.0, 0, 1)
    gap = ((xx >= 735) & (xx <= edge + 12) & (yy >= 446) & (yy < 1496)).astype(np.float32)
    m = np.maximum(m, gaussian_filter(gap, 2))[..., None] * ZONE
    return gaussian_filter(m, (3, 3, 0)).clip(0, 1)


def light_of(n):
    """n's added light under the door: (n - N5g), positive only, inside the strip (the glow, the feet's shadows)"""
    return np.maximum(A[n] - BASE - 6.0, 0) * STRIPZ  # (above 6 levels: the light only, no flat lift of the strip)


X0, XI, XJ, XM = 770.0, 820.0, 935.0, 915.0
M_I, M_J, M_M = region("N5i", XI), region("N5j", XJ), region("N5m", XM)
GLOW_H = light_of("N5h")   # her moving glow (with the feet)
GLOW_N = light_of("N5n")   # the threshold diya's small steady glow
# centred under the door where she set the diya down in N5m (its flame at x 837; N5n's glow is drawn at x 981)
GLOW_N = np.roll(GLOW_N, 837 - 981, axis=1) * gaussian_filter(((xx >= 700) & (xx <= 1130)).astype(np.float32), 8)[..., None]

# her face in N5i: cold and dark but the flame (Sourabh: frightening for a beat)
_Li = gaussian_filter(A["N5i"].mean(2) * M_I[..., 0], 3)
FL_I = np.unravel_index(int(np.argmax(_Li)), _Li.shape)
NEAR_I = np.exp(-(((xx - FL_I[1]) / 45.0) ** 2 + ((yy - FL_I[0]) / 60.0) ** 2))[..., None]
N5I = A["N5i"] * (NEAR_I + (1 - NEAR_I) * np.array([0.36, 0.42, 0.55], np.float32))


def diya_only(a, m, edge=XJ):
    """lit by the diya alone: a warm pool round the flame, falling off fast, cold and dark beyond; her face at N5i's
    exposure; the floor wedge at N5i's level"""
    Lj = gaussian_filter(a.mean(2) * m[..., 0], 3)
    fy, fx = np.unravel_index(int(np.argmax(Lj)), Lj.shape)
    r2 = (xx - fx) ** 2 + ((yy - fy) * 0.9) ** 2
    pool = np.clip(np.exp(-r2 / (2 * 95.0 ** 2)) + 0.35 * np.exp(-r2 / (2 * 190.0 ** 2)), 0, 1)[..., None]
    out = a * (0.10 * np.array([0.6, 0.7, 0.9], np.float32) + pool * 0.95)
    ib = np.where(M_I[..., 0] > 0.5, N5I.mean(2), np.nan)
    tgt = np.nanpercentile(ib[max(0, FL_I[0] - 260):FL_I[0] - 20, FL_I[1] - 90:FL_I[1] + 90], 75)
    cur = np.percentile(out.mean(2)[max(0, fy - 260):max(1, fy - 20), fx - 90:fx + 90], 75)
    out = out * min(1.0, tgt / max(cur, 1.0))
    gapc = gaussian_filter(((xx >= 735) & (xx <= edge + 12) & (yy >= 446) & (yy < 1496)).astype(np.float32), 2)[..., None]
    out = out * gapc + np.maximum(out, BASE) * (1 - gapc)  # never darker than the room (no box), but the gap is hers
    return out, np.exp(-r2 / (2 * 60.0 ** 2))[..., None]


N5J, NEAR_J = diya_only(A["N5j"], M_J)
N5M, NEAR_M = diya_only(A["N5m"], M_M, XM)
HAS_O = (ART / "N5o-hd.png").exists()
FLOORZ_PRE = gaussian_filter(FLOOR.astype(np.float32), 5)[..., None]
if HAS_O:
    A["N5o"] = raw("N5o")
    M_O = region("N5o", XM)
    N5O, NEAR_O = diya_only(A["N5o"], M_O, XM)
    # the same diya as N5m: its light (over the room) matched to N5m's on the floor wedge (N5o has no face to meter)
    _fl = (FLOORZ_PRE[..., 0] > 0.5)
    _lm = (((N5M - BASE) * M_M).mean(2))[_fl].mean()
    _lo = (((N5O - BASE) * M_O).mean(2))[_fl].mean()
    N5O = N5O - FLOORZ_PRE * np.maximum(N5O - BASE, 0) * (1 - min(1.0, _lm / max(_lo, 1e-3)))  # the floor light only
O_CUT = G(S["setdown"]) + 0.25
FACE_AWAY = (O_CUT, O_CUT + 0.40)  # QA v5 #1: the cut away to his face, covering her withdrawal
JM = {i: diya_only(raw("N5j", (MJ[0], MJ[1][i])), M_J)[0] for i in range(4)} if MJ else {0: N5J}

# ---------------------------------------------------------------- Beta's line: N5g-r (relief) with its mouths
if HAS_R:
    _R = raw("N5g-r")
    M_R = gaussian_filter((np.abs(_R - BASE).max(2) > 10).astype(np.float32), 4)[..., None]
    M_R = M_R * gaussian_filter(((yy > 1600) & (yy < 1960) & (xx > 1150)).astype(np.float32), 8)[..., None]  # his face only
    RM = {i: raw("N5g-r", (MR[0], MR[1][i])) if MR else _R for i in range(4)}

    def _derim(r):  # QA v4 #6: N5g-r's warm rim (hair, cheek) graded down by half toward N5g's cold light
        warm = np.clip((r[..., 0] - r[..., 2]) - (BASE[..., 0] - BASE[..., 2]), 0, None)[..., None]
        return np.clip(r - 0.5 * warm * np.array([1.0, 0.55, 0.0], np.float32), 0, 255)
    # QA v5 #3: his rim stays the drawn warm orange (the v5 de-rim read pink)
else:
    M_R, RM = None, None

# ---------------------------------------------------------------- the leaf edge (norm px, on the latch side)
LEAF = ((yy >= 420) & (yy < 1540)).astype(np.float32)[..., None]


def door_slide(gap_plate, leaf_plate, x_leaf0, xe, x_right=1215.0):
    """inside the door: left of the edge the gap plate, right of it the leaf plate's leaf slid so its edge sits at xe"""
    k = np.clip((xe - xx) / 5.0 + 0.5, 0, 1)[..., None]
    slid = np.roll(leaf_plate, int(round(xe - x_leaf0)), axis=1)
    inside = LEAF * (xx >= 700)[..., None] * (xx <= x_right)[..., None]
    door = gap_plate * k + slid * (1 - k)
    return gap_plate * (1 - inside) + door * inside


def ease(x):
    x = min(max(x, 0.0), 1.0)
    return x * x * (3 - 2 * x)


def flicker(fi, amp=0.08):
    rng = np.random.default_rng(6600 + fi)
    return 1.0 + amp * np.sin(fi * 1.9) + amp * 0.6 * rng.normal()


def her_glow(t, fi):
    """her moving glow under the door: faint flicker from step 3, growing from step 4, the feet sliding in on steps 5
    and 6; after the thud it slides off and fades with her steps (the threshold glow stays)"""
    s = [G(x) for x in S["steps"]]
    if t < s[2]:
        return 0.0, 0
    if t < G(S["creak"]):
        a = 0.12 * ease((t - s[2]) / 0.6) + 0.88 * ease((t - s[3] + 0.2) / (s[5] - s[3] + 0.2))
        off = 90 * (1 - ease((t - s[4]) / (s[5] - s[4])))
        return a * flicker(fi), int(off)
    k = 1 - ease((t - G(S["creak"])) / 0.30)  # QA v3 #4: it fades over 9 frames as the door opens
    if k > 0:
        return k * flicker(fi), 0
    return 0.0, 0  # from here her light is the diya in the gap; the diya she leaves is GLOW_N


def shut_plate(t, fi, steady=False):
    a = BASE.copy()
    g, off = her_glow(t, fi)
    if g > 0:
        a = a + np.roll(GLOW_H, off, axis=1) * g
    if steady:  # the threshold diya's glow, steady (a small calm flicker)
        a = a + GLOW_N * (1.0 + 0.03 * np.sin(fi * 0.7))
    return a


def with_region(plate, region_plate, m, near=None, fi=0):
    rp = region_plate if near is None else region_plate * (1 + (flicker(fi, 0.05) - 1) * near)
    return plate * (1 - m) + rp * m


FLOORZ = gaussian_filter(FLOOR.astype(np.float32), 5)[..., None]


def lights(t, fi):
    """the light added under the door: her moving glow (to the creak), the threshold diya's steady glow (from the
    set-down: the diya is outside the door, so its glow is there through the close and after it, unbroken)"""
    add = 0.0
    g, off = her_glow(t, fi)
    if g > 0:
        add = add + np.roll(GLOW_H, off, axis=1) * g
    if t >= G(S["setdown"]):
        add = add + GLOW_N * (1.0 + 0.03 * np.sin(fi * 0.7))
    return add


def door_plate(t, fi):
    L = lights(t, fi)
    if t < G(S["creak"]):
        return BASE + L
    i_state = with_region(BASE, N5I, M_I, NEAR_I, fi)
    if t < G(S["creak_end"]):  # the door opens over the creak: N5g's leaf slides from the shut line to N5i's edge
        u = ease((t - G(S["creak"])) / (G(S["creak_end"]) - G(S["creak"])))
        a = door_slide(i_state, BASE, X0, X0 + (XI - X0) * u)
        if u > 0.85:  # settle on N5i's own leaf over the last frames
            a = a + (i_state - a) * ((u - 0.85) / 0.15)
        return a + L
    j_state = lambda st: with_region(BASE, JM.get(st, N5J), M_J, NEAR_J, fi)  # noqa: E731
    if t < LEAN[1]:  # QA v3 #2: no dissolve (two faces): N5i holds, then a hard cut to N5j at matched exposure on
        return i_state + L  # her first breath before the line
    if t < G(S["setdown"]):
        return j_state(mouth_at("N5j", t)) + L
    m_state = with_region(BASE, N5M, M_M, NEAR_M, fi)  # QA v3 #2: a hard cut to her bent on the clink
    if HAS_O and t >= O_CUT:  # QA v4 #5: she has withdrawn: the threshold with the diya alone
        m_state = with_region(BASE, N5O, M_O, NEAR_O, fi)
    if t < CLOSE[0]:
        return m_state + L
    if t < CLOSE[1]:  # the leaf slides shut ending on the thud; the light through the gap onto the floor narrows with it
        u = ease((t - CLOSE[0]) / (CLOSE[1] - CLOSE[0]))
        xe = XM + (X0 - XM) * u
        frac = (xe - X0) / (XM - X0)
        light = m_state - BASE
        m_c = BASE + light - light * FLOORZ * (1 - frac)
        a = door_slide(m_c, m_c, XM, xe)  # QA v4 #4: N5m's own leaf slides (no handle pop)
        k = max(0.0, (t - (CLOSE[1] - 6 / FPS)) / (6 / FPS))  # QA v5 #2: its last 6 frames settle on N5g's shut leaf
        if k > 0:
            a = a * (1 - k) + door_slide(m_c, BASE, X0, xe) * k
        return a + L
    return BASE + L


# ---------------------------------------------------------------- lip flap
SR = MB.SR


def states(x, start_closed=0.0, cap=2):
    w = int(SR / FPS)
    n = int(np.ceil(len(x) / w)) + 1
    e = np.array([np.sqrt((x[i * w:(i + 1) * w + w // 2] ** 2).mean()) if i * w < len(x) else 0.0 for i in range(n)])
    r = e / max(np.percentile(e[e > 0], 95), 1e-9)
    st = np.where(r < 0.12, 0, np.where(r < 0.32, 1, np.where(r < 0.62, 2, 3)))
    st[: int(round(start_closed * FPS))] = 0
    out = st.copy()
    i = 0
    while i < len(out):
        j = i + 1
        while j < len(out) and st[j] == st[i]:
            j += 1
        if j - i == 1 and i + 1 < len(out):
            out[i + 1] = out[i]
            i += 2
        else:
            i = j
    out = np.minimum(out, cap)
    return np.where((out == 2) & (np.arange(len(out)) % 6 >= 4), 1, out)


LIP = {"N5j": (G(S["mu"]), states(MB.dec(*MB.MU))), "N5g-r": (G(S["be"]), states(MB.dec(*MB.BE), start_closed=0.55))}


def mouth_at(n, t):
    t0, st = LIP[n]
    i = int(np.floor((t - t0) * FPS + 1e-6))
    return int(st[i]) if 0 <= i < len(st) else 0


# ---------------------------------------------------------------- one camera on the padded plate
FACE_B = (1290.0, 1790.0)     # Beta's face (norm px; his eyes at about y 1770)
FACE_J = (870.0, 760.0)       # Mummy's face in N5j
BF_FRAME = (680.0, 1250.0)    # where his face sits in frame on the door shots (inside x 940, y 1500)


def at(z, p, f):
    """camera centre that puts plate point p at frame point f at zoom z"""
    s = (H_ / 2160) * z
    return p[0] - (f[0] - W / 2) / s, p[1] - (f[1] - H_ / 2) / s


def cam(t):
    if FACE_AWAY[0] <= t < FACE_AWAY[1]:  # his relieved face (his line's framing), a hard cut both ways
        return (1.30,) + at(1.30, FACE_B, (600.0, 1100.0))
    s5 = G(S["steps"][5])
    if t < s5:
        z = 1.0 + 0.05 * ease((t - START) / (s5 - START))
        return (z,) + at(z, FACE_B, BF_FRAME)
    if t < LEAN[0]:
        z = 1.05 + 0.07 * (t - s5) / (LEAN[0] - s5)
        return (z,) + at(z, FACE_B, BF_FRAME)
    z_door = 1.12
    if t < BE_IN[0]:  # QA v4 #2: cut straight into the tight framing on her face, then a slow creep
        z = 1.30 + 0.02 * (t - LEAN[0]) / (BE_IN[0] - LEAN[0])
        return (z,) + at(z, FACE_J, (W / 2, 820.0))
    zb = 1.30
    cb = at(zb, FACE_B, (600.0, 1100.0))  # his face centred, well inside the safe zones; the door above-left
    if t < BACK[0]:  # onto his face for his line (from her push)
        zj = 1.32
        cj = at(zj, FACE_J, (W / 2, 820.0))
        u = ease((t - BE_IN[0]) / (BE_IN[1] - BE_IN[0]))
        return zj + (zb - zj) * u, cj[0] + (cb[0] - cj[0]) * u, cj[1] + (cb[1] - cj[1]) * u
    u = ease((t - BACK[0]) / (BACK[1] - BACK[0]))  # back to the door framing for the diya and the close, then a creep
    z = zb + (z_door - zb) * u + 0.03 * max(0.0, (t - BACK[1]) / (END - BACK[1]))
    cd = at(z, FACE_B, BF_FRAME)
    return z, cb[0] + (cd[0] - cb[0]) * u, cb[1] + (cd[1] - cb[1]) * u


def view(a, z, cx, cy):
    im = Image.fromarray(np.clip(a, 0, 255).round().astype(np.uint8))
    sc = (H_ / 2160) * z
    hw, hh = W / sc / 2, H_ / sc / 2
    cx = min(max(cx, hw), im.size[0] - hw)
    cy = min(max(cy, hh), im.size[1] - hh)
    k = 1 / sc
    return np.asarray(im.transform((W, H_), Image.AFFINE, (k, 0, cx - hw, 0, k, cy - hh), resample=Image.BICUBIC)).astype(np.float32)


def grade(a):
    return np.clip(a * 1.08 + 2.0, 0, 255)


BIG_G = None


def frame_at(t, fi):
    a = door_plate(t, fi)
    if HAS_R and t >= BE_IN[0]:  # his relief, his line, and held to the end of S5 (QA v3 #3)
        k = ease((t - BE_IN[0]) / 0.25)
        r = RM[mouth_at("N5g-r", t)] if t >= G(S["be"]) else RM[0]
        a = a * (1 - M_R * k) + r * (M_R * k)
    global BIG_G
    if BIG_G is None:
        BIG_G = grade(BIG)
    z, cx, cy = cam(t)
    return view(pad(grade(a)), z, cx, cy)


def finish(f, fi):
    rng = np.random.default_rng(7700_000 + fi)
    return np.clip(f + rng.normal(0, 3.4, (H_, W)).astype(np.float32)[..., None], 0, 255).astype(np.uint8)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--frames")
    args = ap.parse_args()
    f0, f1 = round(START * FPS), round(END * FPS)
    if args.frames:
        d = OUT / "frames" / "s5v6"
        d.mkdir(parents=True, exist_ok=True)
        for ts in args.frames.split(","):
            fi = round(float(ts) * FPS)
            Image.fromarray(finish(frame_at(fi / FPS, fi), fi)).save(d / f"f{fi:04d}.png")
        return
    dst = OUT / "s5-v6-picture.mp4"
    ff = subprocess.Popen(
        ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H_}", "-r", str(FPS),
         "-i", "-", "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-tune", "grain", "-pix_fmt", "yuv420p",
         "-r", str(FPS), str(dst)], stdin=subprocess.PIPE)
    for fi in range(f0, f1):
        ff.stdin.write(finish(frame_at(fi / FPS, fi), fi).tobytes())
    ff.stdin.close()
    ff.wait()
    with open(OUT / "s5-v6-mouths.txt", "w") as fh:
        for fi in range(f0, f1):
            t = fi / FPS
            if LEAN[1] <= t < G(S["be"]):
                fh.write(f"{fi} {t:.3f} N5j {mouth_at('N5j', t)}\n")
            elif HAS_R and G(S["be"]) <= t:
                fh.write(f"{fi} {t:.3f} N5g-r {mouth_at('N5g-r', t)}\n")
    print("wrote", dst, "N5g-r:", HAS_R, "mouths N5g-r:", bool(MR))


if __name__ == "__main__":
    main()
