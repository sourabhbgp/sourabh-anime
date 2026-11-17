"""Scene 3 FACES: a PATCH module for the S3 slideshow builder (build_slideshow_v2.py and its copies, v4 on).
Only faces change: his mouth on S3-01b, his lids across the same-face picture changes, one slow tear on S3-10.

    sys.path.insert(0, str(PROJ / "anim/S3/faces")); import s3_faces
    s3_faces.install(globals())     # in the builder, after plate() and render_shot() exist (and after any layer code
                                    # that redefines them), before main()

install() wraps the builder's plate(name) and render_shot(s, t): render_shot records t, plate(name) returns the plate
with this frame's face paint (pasted in PLATE px, before the camera crop, so every code layer drawn on top in
render_shot and the push still apply). Builders built another way can call paint(name, t, pil_rgb) -> pil_rgb
themselves (None when nothing changes at t).
Times are the S3 clock (audio/S3/timing.json, v2/v3 cut). Everything is timed in 24 fps frames: f24(t) = the 24 fps
frame covering t, so the 30 fps render uses the covering 24 fps frame (as Scene 2's patches).
README.md has the plan, the reasons and the checks.
"""
import json, math
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
BOXES = json.loads((HERE / "boxes.json").read_text())   # "<plate>|<who>": [x, y, size] in plate px


def f24(t):
    return int(math.floor(t * 24 + 1e-6))


# ---- 1. lip flap: "Haan maa, rakh do." (3.35 to 4.66) on S3-01b, shot 2 (2.875 to 5.425 visible)
LIP = json.loads((HERE / "lipsync/states.json").read_text())
LIP_PLATE = "S3-01b"
MOUTHS = ["closed", "slight", "aa", "o"]


# ---- 1b. v5: Friend A's lip flap on the NEW S3-07a/b/c: "Tu aaya kar, baat karne ka mann nahi hai toh mat kar."
# (23.15 to 26.33). A's drawn mouth is open: his CLOSED mouth is pasted on every other frame of the shot.
LIPA = json.loads((HERE / "lipsync/statesA.json").read_text())
LIPA_PLATES = set(LIPA["plates"]) | {f"S3-07v{i:02d}" for i in range(15)}   # v5c: the handover plates
# v5c: the handover plates carry 07b's face (v00) or 07c's face (v01..v14), pixel for pixel: their lids
LID_ALIAS = {"S3-07v00": "S3-07b", **{f"S3-07v{i:02d}": "S3-07c" for i in range(1, 15)}}


def mouthA_at(t):
    i = f24(t) - LIPA["first_frame"]
    return LIPA["states"][i] if 0 <= i < len(LIPA["states"]) else 0


def mouth_at(t):
    """0..3 for the 24 fps frame covering t. Outside the chart: 0 (closed). The plate's own mouth (open, teeth) never
    shows: state 0 is pasted too."""
    i = f24(t) - LIP["first_frame"]
    return LIP["states"][i] if 0 <= i < len(LIP["states"]) else 0


# ---- 2. lids: only where a same-face picture change happens (the lids close on the old picture, it changes while
# they are shut, they open on the new one), plus the blink that lets the tear go on S3-10. No idle blinks.
C, H = "closed", "half"
# (plate, who, first 24 fps frame, pattern, why)
EVENTS = [
    # 10.00: S3-03 (floor wide) > S3-03c (his close face), soft 8 fr, blend f236 to f244. Eyes close on the last of her
    # laugh (9.79), stay shut under the whole dissolve, open on "Sun na" (sun 10.18): half 10.21, open 10.25.
    ("S3-03", "him", 235, [H] + [C] * 9, "cut 10.00 out: closes on the wide, shut through the dissolve"),
    ("S3-03c", "him", 236, [C] * 9 + [H], "cut 10.00 in: shut under the dissolve, opens on her 'Sun na'"),
    # v5, the NEW S3-07a/b/c (2026-11-17 redraw: A beside him, glass in A's hand). One head; the closed frame is the
    # same picture on a, b and c (v5-07/build_lids_07.py), so each swap happens while nothing on screen changes.
    # 26.20: 07a > 07b HARD (his eyes lift to A as A finishes 26.33): a natural blink with the swap inside it
    ("S3-07a", "him", 627, [H, C], "swap 26.20 out"),
    ("S3-07b", "him", 629, [C, H], "swap 26.20 in: opens looking at A"),
    # v5c: the HANDOVER (video model, anim/S3/handover-video/, plates S3-07v00..v14 on twos f650 to f680, then 07c).
    # His eyes drop inside a blink at the start of the move: v00 (07b's eyes) f650 half, f651 closed; v01 (07c's
    # eyes) f652 closed, f653 half. The hand touches the glass on f662 (27.583), the finger sound 27.6.
    ("S3-07v00", "him", 650, [H, C], "handover starts: eyes close on 07b's look"),
    ("S3-07v01", "him", 652, [C, H], "eyes open down on the glass (07c's look)"),
    # 31.64: S3-08a > 08b HARD (the ONE smile, 4 frames after A's laugh 31.47): the smile arrives as the eyes open
    ("S3-08a", "him", 758, [H, C], "swap 31.64 out"),
    ("S3-08b", "him", 760, [C, H], "swap 31.64 in: opens into the small smile"),
    # S3-10 (36.6 to 39.6): one slower blink after the held breath 37.35; the tear spills over the lid while the eyes
    # are shut and is sliding when they open (the wet eye changes inside the blink)
    ("S3-10", "him", 909, [H, C, C, C, H], "37.875 to 38.04: the blink that lets the tear go"),
]
# v4's note (void since the S3-07 redraw: 07b > 07c now changes the eyes too, so it is blinked above). Not blinked,
# on purpose: the optional slow blink on S3-03c (her message):
# the eyes already open on her first word at 10.21; a second blink 1.5 s later dilutes it. Switch on below if wanted.
SLOW_03C = False
if SLOW_03C:   # between "aaj" (11.32) and "soch" (about 11.75): he takes her voice in
    EVENTS.append(("S3-03c", "him", 280, [H, H, C, C, C, C, H, H], "optional slow blink 11.67 to 12.0"))


def _schedule():
    by = {}
    for p, who, f0, pat, _ in EVENTS:
        for i, st in enumerate(pat):
            by.setdefault((p, f0 + i), {})[who] = st
    return by


SCHED = _schedule()

# ---- 3. the tear on S3-10 (plate px). From the gold eye's lower lid (his right eye, picture-left), straight down the
# cheek through the moonlight streak, clear of the hair strands (they cross at x >= 560). Slow and small, Scene 1's
# method (anim/S1/cryface/build_cryface.py): a painted bead with a highlight and a darker lower rim, a faint wet trail.
TEAR_PLATE = "S3-10"
LINE = [(551.0, 803.0), (551.0, 814.0), (550.5, 832.0), (549.5, 852.0), (549.0, 872.0), (549.0, 892.0),
        (549.5, 912.0)]
FORM, SLIDE_AT, SLIDE = 37.80, 38.06, 1.75     # wells while the lids close; slides from the opening; slow, still
                                                # sliding at the cut (39.6), about two thirds down the path
BEAD = (3.5, 4.7)                               # semi-axes across, along (plate px): about 9 x 13 px on the 1080 frame
TEAR_BOX = (520, 780, 80, 160)                  # x, y, w, h: the region the tear can touch


def _polyline_at(pts, u):
    pts = np.asarray(pts, np.float32)
    seg = np.hypot(*np.diff(pts, axis=0).T)
    d = min(max(u, 0.0), 1.0) * seg.sum()
    for i, s in enumerate(seg):
        if d <= s or i == len(seg) - 1:
            k = min(d / s, 1.0) if s else 0.0
            return pts[i] + (pts[i + 1] - pts[i]) * k, (pts[i + 1] - pts[i]) / (s or 1.0)
        d -= s


def _smooth(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)


def tear_state(t):
    """None before it forms; else dict(u = place on LINE 0..1, r = bead size 0..1)."""
    if t < FORM:
        return None
    if t < SLIDE_AT:
        return dict(u=0.0, r=0.45 + 0.55 * _smooth((t - FORM) / (SLIDE_AT - FORM)))
    x = min((t - SLIDE_AT) / SLIDE, 1.0)          # Scene 1's ease: slow start, faster, slows toward the end
    u = 0.55 * x ** 2.2 / (0.55 * x ** 2.2 + 0.45 * (1 - x) ** 1.6 + 1e-9)
    return dict(u=u, r=1.0)


def draw_tear(reg, t, ox, oy):
    """reg: float RGB region of the plate whose top-left is plate (ox, oy). Paints in place."""
    st = tear_state(t)
    if st is None:
        return reg
    Hh, Ww = reg.shape[:2]
    yy, xx = np.mgrid[0:Hh, 0:Ww].astype(np.float32)
    xx += ox
    yy += oy
    light = np.zeros((Hh, Ww), np.float32)
    if st["u"] > 0:                              # faint wet trail where it passed
        for k in np.linspace(0, st["u"], 240):
            p, _ = _polyline_at(LINE, k)
            d = np.hypot(xx - p[0], yy - p[1])
            light = np.maximum(light, 0.13 * np.exp(-(d / 1.1) ** 2))
    p, v = _polyline_at(LINE, st["u"])
    n = np.array([-v[1], v[0]])
    dx, dy = xx - p[0], yy - p[1]
    along, across = dx * v[0] + dy * v[1], dx * n[0] + dy * n[1]
    wx, wy = BEAD[0] * st["r"], BEAD[1] * st["r"]
    e = np.sqrt((across / wx) ** 2 + (along / wy) ** 2)
    body = np.clip((1.0 - e) * 2.5, 0, 1)
    rim = np.clip(1.0 - np.abs(e - 0.85) * 4.0, 0, 1) * (along > -0.3 * wy)        # darker lower edge
    hx, hy = p[0] - 0.35 * wx, p[1] - 0.4 * wy                                      # moonlight: upper left
    spec = np.clip(1.5 - np.hypot(xx - hx, yy - hy) / (0.5 * st["r"] + 0.35), 0, 1)
    light = np.maximum(light, 0.45 * body)
    cool = np.array([196.0, 212.0, 245.0], np.float32)                             # night blue water
    reg *= (1.0 - 0.45 * rim)[..., None]
    reg += (cool - reg) * light[..., None]
    reg += (np.array([238.0, 244.0, 255.0], np.float32) - reg) * np.clip(spec, 0, 1)[..., None]
    return reg


# ---- the paint
_patch = {}


def _rgba(name):
    if name not in _patch:
        a = np.asarray(Image.open(HERE / name).convert("RGBA"), np.float32)
        _patch[name] = (a[..., :3], a[..., 3:] / 255.0)
    return _patch[name]


def _lay(out, key, file):
    x, y, s = BOXES[key]
    rgb, al = _rgba(file)
    reg = out[y:y + s, x:x + s]
    h, w = reg.shape[:2]
    out[y:y + h, x:x + w] = reg * (1 - al[:h, :w]) + rgb[:h, :w] * al[:h, :w]


def paint_key(name, t):
    """A hashable key for what paint() does on this plate at t (None = nothing): the builder may cache by it."""
    if name == LIP_PLATE:
        return ("mouth", mouth_at(t))
    lids = SCHED.get((name, f24(t)))
    tear = tear_state(t) if name == TEAR_PLATE else None
    ma = mouthA_at(t) if name in LIPA_PLATES else None
    if not lids and tear is None and ma is None:
        return None
    return ("face", tuple(sorted(lids.items())) if lids else (), f24(t) if tear is not None else None, ma)


def paint(name, t, im):
    """im: the PIL RGB plate `name`. Returns the painted PIL image, or None when nothing changes at t."""
    k = paint_key(name, t)
    if k is None:
        return None
    out = np.asarray(im.convert("RGB"), np.float32).copy()
    if k[0] == "mouth":
        _lay(out, f"{LIP_PLATE}|mouth", f"mouths/mouth{k[1]}.png")
    else:
        for who, st in k[1]:
            src = LID_ALIAS.get(name, name)
            _lay(out, f"{src}|{who}", f"lids/{src}-{who}-{st}.png")
        if k[3] is not None:
            _lay(out, "S3-07|mouthA", f"mouthsA/mouth{k[3]}.png")
        if k[2] is not None:
            x, y, w, h = TEAR_BOX
            out[y:y + h, x:x + w] = draw_tear(out[y:y + h, x:x + w], f24(t) / 24.0, x, y)
    return Image.fromarray(np.clip(out + 0.5, 0, 255).astype(np.uint8))


def install(g):
    """g = the builder's globals(). Wraps plate(name) and render_shot(s, t)."""
    _plate, _render_shot, inner_box = g["plate"], g["render_shot"], g["_inner"]
    now = [None]
    cache = {}

    def render_shot(s, t):
        now[0] = t
        try:
            return _render_shot(s, t)
        finally:
            now[0] = None

    def plate(name):
        base = _plate(name)
        t = now[0]
        if t is None:
            return base
        k = paint_key(name, t)
        if k is None:
            return base
        ck = (name, k)
        if ck not in cache:
            if len(cache) > 48:
                cache.clear()
            im = paint(name, t, base[0])
            cache[ck] = (im, *inner_box(im))
        return cache[ck]

    g["plate"], g["render_shot"] = plate, render_shot
    g["S3_FACES"] = EVENTS
    return EVENTS
