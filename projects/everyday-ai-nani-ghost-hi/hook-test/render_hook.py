"""Render the hook test picture v2 (both versions, with label cards) to a silent MP4.

v2 (Sourabh, 2026-10-26): a normal full-screen dark bedroom, no card, no UI, no radial glow or vignette anywhere.
She is seen only in lightning flashes (double pulse, then decay), closer each time. Then the whole picture is pushed
backward (eased, slight 3D tilt) and becomes the image of a full-width dark-mode feed post (v4, the real trend look);
the post's rows fade in; inside it she hangs upside down on the ceiling (F1). She comes out UPSIDE DOWN, downward
and toward the lens: hands first (F2), then her inverted head and hair over the image's bottom edge and the action
row (F3, held through the line); silence; a hard cut to her closer face (F4) and the rush; black, rewind.

Frame-by-frame compositing in numpy/PIL (deterministic: every random effect is seeded by the frame
index), piped to ffmpeg. Needs matte.py and render_ui.sh to have run (media/art/hook/cut/).
Run from the repo root:
  .venv-parler/bin/python projects/everyday-ai-nani-ghost-hi/hook-test/render_hook.py [--frames t1,t2,..]
Output: out/hook-test-v8-picture.mp4 (mux_hook.sh adds the sound). With --frames: PNG stills to out/frames/.
"""
import argparse
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).parent))
import cues  # noqa: E402

P = cues.P
CUT = P / "media/art/hook/cut"
OUT = P / "out"
W, H = 1080, 1920
FPS = cues.FPS

# v4: the picture settles as the IMAGE of a full-width dark-mode feed post (must match ui/post-ui.html: header
# above it, action / likes / caption rows below it); before the push it is the full screen
POST = (0, 390, 1080, 1250)
FULL = (0, 0, 1080, 1920)
PX0, PY0, PX1, PY1 = POST
# v4 upside down: F2..F4 hang from their panel's TOP edge. Each is placed with its top inside or above the post
# image; she is drawn only inside the image or BELOW it (the two-copy method: the part above the image stays hidden,
# so her sleeves and shoulders stay attached inside the image while hands, head and hair break out over its bottom
# edge onto the action row toward the lens).
F2_S, F2_TOP = 0.75, 360.0  # (v4 to v7)
# v7.1: F3's drawn hands are smaller than F2's and set wider apart, so F2 now ends its burst at the size and place of
# F3's starting hands: each of F2's two forearms (separate arms hanging from the image's top) is scaled and placed on
# its own. Verify with hand_check.py.
# Per arm (left, right), computed from the cutouts so each F2 hand ends exactly on F3's starting hand: bangle bottom
# rows F2 834 / 829, F3 1252 / 1253; palm widths F2 427 / 397, F3 364 / 348; palm centres x F2 346 / 1078,
# F3 280 / 1140 (panel px). scale = F3 palm * F3_S0 / F2 palm; top = F3 bangle y - F2 bangle row * scale; dx = x match.
F2_S1 = (0.5525, 0.568)
F2_TOP1 = (686.5, 677.0)
F2_ARM_DX = (-78.5, 68.9)
F3_S, F3_TOP = 0.72, 380.0
F3_FACE = (720.0, 640.0)  # F3 face centre in panel px
# F4 starts at a scale where all four panel edges are already outside the frame (no visible box at any moment)
# and grows to F4_S1; its eyes (not the nose) are what the rush centres
F4_S0, F4_S1 = 0.94, 1.3
F4_FACE = (720.0, 900.0)  # F4 eye line centre in panel px
F1_CENTER_Y = 573.0  # F1 panel row at the post image's centre (placeholder only)
G_CENTER_Y = 650.0  # G1..G3 panel row at the post image's centre: the ceiling and her, the door below
# camera push over the line, centred on F3's eyes; capped so the caption stays above y 1500 and the bookmark icon
# left of x 940 in every frame
CAM_ANCHOR = (540.0, F3_TOP + F3_FACE[1] * F3_S)  # her eyes in F3: the push and the rush centre here
PUSH_MAX = 1.05  # a slow push-in through the whisper and the silence; v7: 5% keeps the rows out of the margins
# v7: F3 starts where its hands sit exactly on F2's final hands (measured hand centres in the cutouts: F2 (306, 1346)
# and (1134, 1359) at 0.75 / top 360; F3 (244, 1624) and (1203, 1632)): one body, the hands never move backward
F3_S0, F3_TOP0 = 0.648, 336.0  # top tuned so the fingertips sit on F2's final fingertips (measured per frame)
AFTERGLOW = 0.32  # v7: the close strike's afterglow held under the push back, so the room is SEEN becoming a post
FLICK = [0.30, 0.08, 0.22, 0.12, 0.05]  # v7: the dim flicker inside the post on "Beta..."
POST_PUSH = 0.03  # v7.1: the camera push across the post section (whole frame), continued by PUSH_MAX
SHAKE_OVERSCAN = 1.012  # shake crops a slight overscan (no wrapped edge pixels)


def ease_out(x):
    x = min(max(x, 0.0), 1.0)
    return 1 - (1 - x) ** 3


def ease_in(x):
    x = min(max(x, 0.0), 1.0)
    return x * x


def load_rgb(p):
    return Image.open(p).convert("RGB")


def lum(a):
    return a[..., 0] * 0.299 + a[..., 1] * 0.587 + a[..., 2] * 0.114


# ---------------------------------------------------------------- assets
# v5 plates: each lightning position has its lit picture and its own dark frame (never the empty room)
A = {}
for _e in ("E1", "E2", "E3"):
    A[_e] = load_rgb(CUT / f"flash-{_e}.png")
    A[_e + "-dark"] = load_rgb(CUT / f"{_e}-dark.png")
for _g in ("G1", "G2", "G3"):
    A[_g] = load_rgb(CUT / f"{_g}-lit.png")
    A[_g + "-dark"] = load_rgb(CUT / f"{_g}-dark.png")
G_PLACEHOLDER = not (P / "media/art/hook/G1-hd.png").exists()  # F1 stands in until G1..G4 are drawn
# v9.7 (Sourabh 2026-10-27: no thunder without its light; she is seen only in a flash): the second, stronger roar at
# r2 gets its own flash at her doorway position (E1), brighter than strike 1, three pulses
R2 = [1.2, 0.3, 1.0, 0.15, 0.6, 0.4, 0.25, 0.16, 0.14]
STRIKES = [("s1", "E1", cues.FAR), ("r2", "E1", R2), ("s2", "E2", cues.MID), ("s3", "E3", cues.CLOSE)]  # time order
A["E4-dark"] = load_rgb(CUT / "E4-dark.png")
# v10.2 (QA v10.1: the room pulled back about 4% at the cut to strike 1): the empty room (H4) is drawn a little smaller
# and lower than strike 1's room (L1b-2). Fitted on the edges of flash-E4 vs flash-E1 (corr 0.63): E1 = 1.025 x E4
# about the plate centre, shifted (-8, -64) px. The E4 plate is warped by that, so the cut keeps the room in place.
_s, _tx, _ty = 1.025, -8.0, -64.0
_cx, _cy = A["E4-dark"].size[0] / 2, A["E4-dark"].size[1] / 2
A["E4-dark"] = A["E4-dark"].transform(A["E4-dark"].size, Image.AFFINE,
                                      (1 / _s, 0, _cx - (_cx + _tx) / _s, 0, 1 / _s, _cy - (_cy + _ty) / _s),
                                      resample=Image.BICUBIC)
# v8: the J plates (fingers round the screen's left edge, then her face) and their clean room; the panel's LEFT edge is
# the frame's left edge (the fingers touch the very leftmost pixel); scale to the frame height
J = {n: np.asarray(Image.open(CUT / f"{n}-plate.png").convert("RGB")).astype(np.float32)
     for n in ("J1s", "J2s", "J3", "J4")}  # v8.2: J1s, J2s built from J3 (identical fingers)
JROOM = Image.open(CUT / "Jroom.png").convert("RGB")
JIMG = {n: Image.fromarray(J[n].astype(np.uint8)) for n in J}
SJ = H / 2173.0
# her top finger sits on the same row in every J panel (measured top finger rows 899 / 863 / 770 / 770 panel px)
J_DY = {"J1s": 129.0, "J2s": 129.0, "J3": 129.0, "J4": 129.0}
J_BAND = {"J1s": 440.0, "J2s": 440.0, "J3": 440.0, "J4": 660.0}  # panel px of each J taken over the clean room
J_FEATHER = 120.0
J_EDGE = 7.0  # panel px: the drawn fingers start 6 px in from the panel edge; shift them onto the frame's first column
EYE_J4 = (135.0, 525.0)  # her eye in J4 (panel px)
DISSOLVE = 3  # frames
# v8.3: the hand and the face as cutouts that slide in from behind the screen's left edge. The layers are scaled up
# 1.55x about the left edge (Instagram on tall iPhones crops about 48 px off each side: the smallest finger now shows
# about 80 px past that), with the top finger at frame row TOP_ROW.
PAD = 60
def _pad(name):
    a = np.asarray(Image.open(CUT / f"{name}.png").convert("RGBA"))
    return Image.fromarray(np.pad(a, ((0, 0), (PAD, 0), (0, 0)), mode="edge"), "RGBA")
HAND = _pad("J3hand")
FACE = _pad("J4face")
LK = 1.55
TOP_ROW = 620.0
ROW0 = 795.0  # the top finger's frame row at scale 1
FINGERS = [("j1", -1e9, 940.0), ("f2", 940.0, 1098.0), ("f3", 1098.0, 1250.0), ("f4", 1250.0, 1372.0)]
SLIDE = 11  # frames
REACH = 300.0  # px: start fully off-frame
# v8.2: the peek is lit by real lightning: one cold whole-room pulse (room to about luma 20 to 25), a dip, a smaller
# pulse, then her face and hand settle at the held level (whole-frame gain per frame)
J4_FLICK = [1.95, 1.15, 1.6, 1.3, 1.12, 1.04]
JROOM_FRAME = None  # filled after j_frame is defined
RUSH_END = 5.0  # the rush's last frame: her eye at 5x, rendered sharp from the panel
B = {n: Image.open(CUT / f"{n}-cut.png").convert("RGBA") for n in ["F2", "F3", "F4"]}
for _side, _box in (("F2L", (0, 0, 720, B["F2"].height)), ("F2R", (720, 0, 1440, B["F2"].height))):
    _im = Image.new("RGBA", B["F2"].size, (0, 0, 0, 0))
    _im.paste(B["F2"].crop(_box), _box[:2])
    B[_side] = _im  # each of F2's two forearms on its own (they are separate arms, joined only off-picture)


def rgba_f(p):
    a = np.asarray(Image.open(p).convert("RGBA")).astype(np.float32) / 255.0
    return a[..., :3] * 255.0, a[..., 3:4]


UI_POST = rgba_f(CUT / "post-ui.png")
TXT = {k: rgba_f(CUT / f"{k}.png") for k in ["text-din", "text-verA", "text-verB"]}

# background: plain dark (no radial glow, no vignette: Sourabh 2026-10-26); grain is added last
BG = np.broadcast_to(np.array([9, 11, 15], np.float32), (H, W, 3)).copy()
VIG = 1.0


def rr_mask(w, h, r):
    """antialiased rounded-rect alpha, h x w x 1"""
    if r < 0.5:
        return np.ones((h, w, 1), np.float32)
    y = np.abs(np.arange(h, dtype=np.float32) + 0.5 - h / 2)[:, None] - (h / 2 - r)
    x = np.abs(np.arange(w, dtype=np.float32) + 0.5 - w / 2)[None, :] - (w / 2 - r)
    d = np.sqrt(np.maximum(x, 0) ** 2 + np.maximum(y, 0) ** 2) + np.minimum(np.maximum(x, y), 0) - r
    return np.clip(0.5 - d, 0, 1)[..., None]


def post_mask_full(dx=0, dy=0):
    f = np.zeros((H, W, 1), np.float32)
    f[PY0 + dy:PY1 + dy, max(PX0 + dx, 0):min(PX1 + dx, W)] = 1.0
    return f


def push_at(cc, t):
    """push-back progress 0..1 (smooth ease-in-out)"""
    k = (t - cc["push"]) / (cc["push_end"] - cc["push"])
    k = min(max(k, 0.0), 1.0)
    return k * k * k * (k * (6 * k - 15) + 10)


def perspective_coeffs(dst, src):
    """PIL PERSPECTIVE data mapping output points `dst` to input points `src` (4 points each)"""
    m = []
    for (x, y), (u, v) in zip(dst, src):
        m.append([x, y, 1, 0, 0, 0, -u * x, -u * y])
        m.append([0, 0, 0, x, y, 1, -v * x, -v * y])
    b = np.array(src, float).reshape(8)
    return np.linalg.solve(np.array(m, float), b).tolist()


def a_panel(name, w, h, zoom, k):
    """view of a room panel filling a w x h rect (cover fit), pushed in by `zoom`; k: 0 full screen, 1 card"""
    sc = max(w / 1440.0, h / 2177.0) * zoom
    if name.startswith("G"):
        ay = F1_CENTER_Y if G_PLACEHOLDER else G_CENTER_Y
    else:
        ay = 1088.0 + (984.0 - 1088.0) * k
    ax = 720.0
    data = (1 / sc, 0, ax - (w / 2) / sc, 0, 1 / sc, ay - (h / 2) / sc)
    im = A[name].transform((w, h), Image.AFFINE, data, resample=Image.BICUBIC)
    return np.asarray(im).astype(np.float32)


def b_layer(name, scale, src, dst):
    """full-frame straight-alpha RGB + alpha of a B cutout; panel point `src` lands on frame point `dst`"""
    data = (1 / scale, 0, src[0] - dst[0] / scale, 0, 1 / scale, src[1] - dst[1] / scale)
    im = B[name].transform((W, H), Image.AFFINE, data, resample=Image.BICUBIC)
    a = np.asarray(im).astype(np.float32)
    return a[..., :3], a[..., 3:4] / 255.0


def over(dst, rgb, a):
    return dst * (1 - a) + rgb * a


def drain(c, k):
    gl = lum(c)[..., None] * np.array([0.84, 0.94, 1.10], np.float32)
    return c * (1 - k) + gl * k


def strike_at(cc, t):
    """(plate, level): the lightning position on screen and its light level (0 = its own dark frame)"""
    cur, lvl = "E4", 0.0  # v9.2 (Sourabh): before the first strike the dark room is EMPTY; the first flash shows her
    for cue, plate, pat in STRIKES:
        if t + 1e-6 >= cc[cue]:
            cur = plate
            n = round((t - cc[cue]) * FPS)
            lvl = pat[n] if n < len(pat) else 0.0
    return cur, lvl


BLACK = np.broadcast_to(np.array([3, 3, 4], np.float32), (H, W, 3)).copy()  # the planned black (grain goes on it)


def j_frame(name, scale=SJ, anchor=None, at=None):
    """a J panel's left band (her fingers, then her face) over the clean dark room, placed with the panel's left edge
    on the frame's left edge (or, with anchor/at, panel point `anchor` landing on frame point `at`)"""
    dy = J_DY[name]
    if anchor is None:
        anchor, at = (0.0, 0.0), (0.0, 0.0)
    ax, ay = anchor
    fx, fy = at
    data_room = (1 / scale, 0, ax - fx / scale, 0, 1 / scale, ay - fy / scale)
    room = np.asarray(JROOM.transform((W, H), Image.AFFINE, data_room, resample=Image.BICUBIC)).astype(np.float32)
    data_j = (1 / scale, 0, ax + J_EDGE - fx / scale, 0, 1 / scale, ay - dy - fy / scale)  # fingers on pixel 0
    plate = np.asarray(JIMG[name].transform((W, H), Image.AFFINE, data_j, resample=Image.BICUBIC)).astype(np.float32)
    xp = (np.arange(W, dtype=np.float32) - fx) / scale + ax  # panel x of each frame column
    yp = (np.arange(H, dtype=np.float32) - fy) / scale + ay - dy  # the shifted plate's panel row of each frame row
    band = np.clip((J_BAND[name] - xp) / J_FEATHER, 0, 1)[None, :, None]
    band = band * band * (3 - 2 * band) * np.clip(yp / 40.0, 0, 1)[:, None, None]  # rows the shift uncovered: room
    return room * (1 - band) + plate * band


JROOM_FRAME = np.asarray(JROOM.transform((W, H), Image.AFFINE, (1 / SJ, 0, 0, 0, 1 / SJ, 0),
                                         resample=Image.BICUBIC)).astype(np.float32)


VERSION = "v10.2"


def compose_hook(cc, t, fidx):
    """one frame at local time t (before grain); fidx seeds the random effects"""
    rng = np.random.default_rng(10_000 + fidx)
    if cc["black"] <= t < cc["rewind"]:
        return BLACK.copy()
    if t >= cc["din"]:
        rgb, a = TXT["text-din"]
        k = (t - cc["din"]) / (cc["end"] - cc["din"])
        z = 1.0 + 0.03 * k
        im = Image.fromarray(np.dstack([rgb, a * 255]).astype(np.uint8), "RGBA")
        data = (1 / z, 0, 540 - 540 / z, 0, 1 / z, 960 - 960 / z)
        ar = np.asarray(im.transform((W, H), Image.AFFINE, data, resample=Image.BICUBIC)).astype(np.float32)
        return over(BG.copy(), ar[..., :3], ar[..., 3:4] / 255.0)
    if t >= cc["rewind"]:
        return rewind_frame(cc, t, fidx, rng)
    eye_frame = ((EYE_J4[0] - J_EDGE) * SJ * LK, TOP_ROW + ((EYE_J4[1] + J_DY["J4"]) * SJ - ROW0) * LK)
    if L4_ON:
        eye_frame = (L4_EYE[0] * LS + L4_X, L4_EYE_Y)
    if PH:
        eye_frame = p_frame_xy(*P4_EYE)
    if FULLKP:
        eye_frame = p_kp_xy("P4", *P4_EYE_KP)
    if t >= cc["hit"]:
        # the last frame of the rush: her eye fills the frame, rendered sharp from the panel; 2 frames of shake
        n = round((t - cc["hit"]) * FPS)
        dx, dy = (int(v) for v in rng.integers(-7, 8, 2)) if n < 2 else (0, 0)
        if FULLKP:  # v8.9: P4's white eye at 5x, rendered from the whole panel
            return kp_frame("P4", z=RUSH_END, about=eye_frame, at=(540.0 + dx, 900.0 + dy))
        if PH:  # v8.7: P4's white eye at 5x, rendered from the panel, over the room at the same scale
            z = RUSH_END
            ex, ey = eye_frame
            data = (1 / (SJ * z), 0, ex / SJ - (540.0 + dx) / (SJ * z), 0, 1 / (SJ * z), ey / SJ - (900.0 + dy) / (SJ * z))
            room = np.asarray(JROOM.transform((W, H), Image.AFFINE, data, resample=Image.BICUBIC)).astype(np.float32)
            rgb, a = p_layer(4, z=z, at=(540.0 + dx, 900.0 + dy), about=(ex, ey))
            return np.clip(over(room, rgb, a), 0, 255)
        if L4_ON:  # her milky eye at 5x, rendered sharp from the panel, over the room at the same scale
            z = RUSH_END
            ex, ey = eye_frame
            data = (1 / z, 0, ex / SJ - (540.0 + dx) / (SJ * z), 0, 1 / z, ey / SJ - (900.0 + dy) / (SJ * z))
            data = (1 / (SJ * z), 0, ex / SJ - (540.0 + dx) / (SJ * z), 0, 1 / (SJ * z), ey / SJ - (900.0 + dy) / (SJ * z))
            room = np.asarray(JROOM.transform((W, H), Image.AFFINE, data, resample=Image.BICUBIC)).astype(np.float32)
            rgb, a = l4_layer(0.0, LS * z, (540.0 + dx, 900.0 + dy))
            return np.clip(over(room, rgb, np.minimum(1.0, a * 1.5)), 0, 255)
        return j_frame("J4", SJ * RUSH_END, (EYE_J4[0], EYE_J4[1] + J_DY["J4"]), (540.0 + dx, 900.0 + dy))

    # --- the room: lightning (H1, H2, H3 in the E slots); each strike dies to its own dark frame (her still there)
    if t < cc["j1"]:
        # one slow push across the room, through the dark empty hold; v9.2: 3% more in the empty first second so the
        # opening visibly moves (QA v9.2: it read as a still black frame)
        # v10 (QA + taste v9.8: the first second read as a still frame): a visible 10% eased push in the empty first
        # second, then the slow push on
        zoom = 1.0 + 0.10 * ease_out(min(t, cc["s1"]) / max(cc["s1"], 1e-6)) + 0.06 * t / cc["j1"]
        plate, lvl = strike_at(cc, t)
        content = a_panel(plate + "-dark", W, H, zoom, 0.0)
        if t < cc["s1"]:
            content = content * 1.35  # the empty room before the first strike: dim but readable (luma about 17, not 13)
        if lvl > 0:
            lit = a_panel(plate, W, H, zoom, 0.0)
            if lvl > 1.0:  # the peak brightens the drawn light, cold blue (never washes toward white)
                lit = np.clip(lit * (1.0 + (lvl - 1.0) * np.array([0.85, 1.0, 1.2], np.float32)), 0, 255)
            content = content + (lit - content) * min(lvl, 1.0)
        floor = np.array([7, 8, 11], np.float32)
        if cc["leave"] <= t < cc["leave_end"]:
            # v8.2: in the dark after the last flash, H3's dark frame (her still faintly there) sinks to near-black ...
            kk = min(1.0, (t - cc["leave"]) / (cc["leave_end"] - cc["leave"]))
            content = floor + (content - floor) * (1 - 0.85 * kk)
        elif t >= cc["leave_end"]:
            # ... and in that darkest frame it hard-cuts to the empty J room (no dissolve between two room drawings),
            # which rises back to its dark level: she is gone
            kk = min(1.0, (t - cc["leave_end"]) / (cc["j1"] - cc["leave_end"]))
            room_f = kp_frame(None) if FULLKP else JROOM_FRAME
            content = floor + (room_f - floor) * (0.15 + 0.85 * kk)
        frame = content
        dx = dy = 0
        if any(cc[c] <= t < cc[c] + 0.15 for c in ("r2", "s2", "s3")):
            dx, dy = (int(v) for v in rng.integers(-3, 4, 2))
        if (dx, dy) != (0, 0):
            frame = shake_frame(frame, dx, dy)
        return np.clip(frame, 0, 255)

    if FULLKP:
        # --- v8.9: the door-frame peek as whole panels: K1..K8 then P1..P4, 2-frame soft dissolves (same room)
        seq = [("j1", "K1")] + [(f"k{i}", f"K{i}") for i in range(2, 9)] + \
              [("j4", "P1"), ("p2", "P2"), ("peek", "P3"), ("p4", "P4")]
        cur = max(i for i, (c, n) in enumerate(seq) if t + 1e-6 >= cc[c])
        frame = kp_frame(seq[cur][1])
        # hard cuts between drawings (v9.1, QA v9.0: 2-frame crossfades showed two hands, two heads, two eyes); only the
        # first hand fades in over the clean K room
        nd = (t - cc[seq[cur][0]]) * FPS
        if cur == 0 and nd < 2:
            w = (nd + 1) / 3.0
            frame = kp_frame(None) * (1 - w) + frame * w
    else:
        frame = JROOM_FRAME.copy()
        ks = [f"k{i}" for i in range(2, 9)]
        cur = 1
        for i, c in enumerate(ks, 2):
            if t + 1e-6 >= cc[c]:
                cur = i
        pull = 8.0 * ease_out(min(1.0, max(0.0, (t - cc["k8"]) * FPS / 6.0)))
        trem = 1.2 * np.sin(2 * np.pi * 0.9 * t) if cur >= 5 else 0.0  # a slow tremble on the holds
        rgb, a = k_layer(cur, pull + trem, 0.4 * trem)
        if cur > 1:
            nd = (t - cc[f"k{cur}"]) * FPS
            if nd < 2:  # 2-frame soft dissolve from the previous drawing
                w = (nd + 1) / 3.0
                rgb0, a0 = k_layer(cur - 1, trem, 0.4 * trem)
                rgb, a = rgb0 * (1 - w) + rgb * w, a0 * (1 - w) + a * w
        if PH and t >= cc["j4"]:
            # v8.7: the peek drawn with the hand, P1..P4 on K8's hand (no hand move), 2-frame soft dissolves
            seq = [("j4", 1), ("p2", 2), ("peek", 3), ("p4", 4)]
            cur = max(i for c, i in seq if t + 1e-6 >= cc[c])
            rgb, a = p_layer(cur, pull + trem, 0.4 * trem)
            start = cc[[c for c, i in seq if i == cur][0]]
            nd = (t - start) * FPS
            if nd < 2:
                w = (nd + 1) / 3.0
                if cur == 1:
                    rgb0, a0 = k_layer(8, pull + trem, 0.4 * trem)
                else:
                    rgb0, a0 = p_layer(cur - 1, pull + trem, 0.4 * trem)
                rgb, a = rgb0 * (1 - w) + rgb * w, a0 * (1 - w) + a * w
        frame = over(frame, rgb, a)
    nf = round((t - cc["peek"]) * FPS)
    if 0 <= nf < len(J4_FLICK):
        gl = J4_FLICK[nf] - 1.0
        frame = np.clip(frame * (1.0 + gl * np.array([0.85, 1.0, 1.25], np.float32)), 0, 255)
    # --- her face: a slow 4% push on her eye from the peek to the rush, then the rush onto her eye
    if t >= cc["j4"]:
        # v10 (taste v9.8: the peek sat still under "Beta"): a 12% creep onto her eye, easing in toward the rush
        CREEP = 1.12
        u = min(1.0, (t - cc["j4"]) / (cc["rush"] - cc["j4"]))
        z = 1.0 + (CREEP - 1.0) * ease_in(u)
        if t >= cc["rush"]:
            i = round((t - cc["rush"]) * FPS)  # 0..3, accelerating
            z = CREEP * (1.0 + (RUSH_END / CREEP - 1.0) * ((i + 1) / 5.0) ** 2)
        frame = zoom_at(frame, z, eye_frame)
    return np.clip(frame, 0, 255)


KS = 0.92  # v8.5: K panel px to frame px, 78% of v8.4 (no upscale, sharp); K1's tips still reach about 140 px
K_TOP = 470.0  # the hand's top row in K1..K7 (K8 sits about 15 px higher: K8_DY)
K8_DY = 84.0  # v8.6: the new K8 sits 84 px higher than K7 (row-profile match): lowered by 84
KPAD = 60
KH = {}
for _i in range(1, 9):
    _a = np.asarray(Image.open(CUT / f"K{_i}hand.png").convert("RGBA"))
    KH[_i] = Image.fromarray(np.pad(_a, ((0, 0), (KPAD, 0), (0, 0)), mode="edge"), "RGBA")


L4_ON = (CUT / "L4face.png").exists()
if L4_ON:
    _a = np.asarray(Image.open(CUT / "L4face.png").convert("RGBA"))
    L4F = Image.fromarray(np.pad(_a, ((0, 0), (KPAD + 100, 0), (0, 0)), mode="edge"), "RGBA")
LS = 0.95  # L4 panel px to frame px
L4_EYE = (95.0, 786.0)  # her milky eye in L4 (panel px)
L4_X = 70.0  # px: her head sits this far in, so the eye clears Instagram's 48 px side crop
L4_EYE_Y = 420.0  # the eye's frame row


def l4_layer(dx, scale=LS, eye_at=None):
    """L4's head placed with its eye at eye_at (default: its resting place), shifted dx px (the slide)"""
    if eye_at is None:
        eye_at = (L4_EYE[0] * LS + L4_X + dx, L4_EYE_Y)
    pad = KPAD + 100
    data = (1 / scale, 0, L4_EYE[0] + pad - eye_at[0] / scale, 0, 1 / scale, L4_EYE[1] - eye_at[1] / scale)
    im = np.asarray(L4F.transform((W, H), Image.AFFINE, data, resample=Image.BICUBIC)).astype(np.float32)
    return im[..., :3], im[..., 3:4] / 255.0


# v8.7: P1..P4 (the peek drawn with the hand). Their hand is a redraw of K8: matched to K8's hand region by a search
# over a uniform scale and a shift (IoU 0.72): K8 panel = 1.12 x P panel + (-30, -130)
P_S, P_DX, P_DY = 1.12, -30.0, -130.0
P_TOPPAD = 0  # (v8.8 first try padded the hair upward with edge rows: it smeared into bars)
PH = {}
for _i in range(1, 5):
    if (CUT / f"P{_i}hand.png").exists():
        _a = np.asarray(Image.open(CUT / f"P{_i}hand.png").convert("RGBA"))
        # v8.8: padded up as well (edge rows): her hanging hair continues to and off the top of the frame
        PH[_i] = Image.fromarray(np.pad(_a, ((P_TOPPAD, 0), (KPAD, 0), (0, 0)), mode="edge"), "RGBA")
P4_EYE = (441.0, 408.0)  # P4's white eye (panel px)



def p_frame_xy(px, py):
    """P panel point -> frame point (K8's placement, no shake)"""
    xk, yk = P_S * px + P_DX, P_S * py + P_DY
    oy = K_TOP - K8_DY
    return xk * KS, TOP_ROW + (yk - oy) * KS


def p_layer(i, dx=0.0, dy=0.0, z=1.0, at=None, about=None):
    """P_i placed on K8's hand; optional zoom z with frame point `about` moved to `at` (the rush)"""
    k = KS * P_S * z
    oy = K_TOP - K8_DY
    if about is None:
        about, at = (0.0, 0.0), (0.0, 0.0)
    # frame X' -> unzoomed X = (X' - at) / z + about, then X -> panel
    ax = (about[0] - at[0] / z - dx) / (KS * P_S) - P_DX / P_S + KPAD
    ay = ((about[1] - at[1] / z - TOP_ROW - dy) / KS + oy - P_DY) / P_S + P_TOPPAD
    data = (1 / k, 0, ax, 0, 1 / k, ay)
    im = np.asarray(PH[i].transform((W, H), Image.AFFINE, data, resample=Image.BICUBIC)).astype(np.float32)
    return im[..., :3], im[..., 3:4] / 255.0


# v8.9: whole K/P panels (door-frame peek), scaled so the square panel covers the frame height; the frame shows the
# panel's left 810 px (the jamb on the left edge)
import json as _json
FULLKP = (CUT / "K1full.png").exists() and (CUT / "KP-place.json").exists()
if FULLKP:
    KPF = {nm: Image.open(CUT / f"{nm}full.png").convert("RGB") for nm in
           [f"K{i}" for i in range(1, 9)] + [f"P{i}" for i in range(1, 5)]}
    KPROOM = Image.open(CUT / "KProom.png").convert("RGB")  # the old K room: fills above and below
    KPF[None] = Image.open(CUT / "Kroom.png").convert("RGB")  # the clean new room (the empty room before the hand)
    KPLACE = _json.loads((CUT / "KP-place.json").read_text())
    KPLACE[None] = KPLACE["K5"]
FS = 1.36  # panel px -> frame px (1440 -> 1958: covers 1920 with a little overscan for the alignment shifts)
FOY = -19.0  # frame y of the panel's top
P4_EYE_KP = (598.0, 545.0)  # P4's milky eye (panel px), the centre of its white
P4_EYE_F = None


# v9.2 (Sourabh, 2026-10-27): the peek at 70%, so she takes about half the screen. v9.4: the grab (grid K4, drawn in
# the P room) plays in the same layout, each panel by its placement [s, tx, ty] (matte.py), so the hand keeps its size.
# The panels sit on the frame's bottom, P's jamb on the old K jamb; the old K room fills what they leave uncovered
# (90 px soft seams).
PZ = 0.70
FSP = FS * PZ
P_JAMB = 137.0  # P's jamb left edge (panel px)
OXP = FS * KPLACE["_k_jamb_old"] - FSP * P_JAMB if FULLKP else 0.0  # P's jamb lands where K's has been
FOYP = 1930.0 - FSP * 1440  # P's bottom just under the frame's bottom
P_SEAM = 90.0


def p_kp_xy(nm, px, py):
    """panel point -> frame point (no zoom)"""
    s, tx, ty = KPLACE[nm]
    return (OXP + FSP * (s * px + tx), FOYP + FSP * (s * py + ty))


def kp_frame(nm, z=1.0, about=None, at=None):
    """a K or P panel (or None: the clean room) in the P layout over the old K room; optional zoom z moving frame
    point `about` to `at`"""
    if about is None:
        about, at = (0.0, 0.0), (0.0, 0.0)
    k0 = FS * z
    data = (1 / k0, 0, (about[0] - at[0] / z) / FS, 0, 1 / k0, (about[1] - at[1] / z - FOY) / FS)
    room = np.asarray(KPROOM.transform((W, H), Image.AFFINE, data, resample=Image.BICUBIC)).astype(np.float32)
    s, tx, ty = KPLACE[nm]
    k = FSP * s * z
    cx = ((about[0] - at[0] / z - OXP) / FSP - tx) / s
    cy = ((about[1] - at[1] / z - FOYP) / FSP - ty) / s
    rgb = np.asarray(KPF[nm].transform((W, H), Image.AFFINE, (1 / k, 0, cx, 0, 1 / k, cy),
                                       resample=Image.BICUBIC)).astype(np.float32)
    q = (np.arange(H, dtype=np.float32) - at[1]) / k + cy  # the panel row of each frame row
    bottom_in = at[1] + (1440.0 - cy) * k < H  # seam the bottom only when the panel ends inside the frame
    edge = (np.minimum(q, 1440.0 - q) if bottom_in else q) * k
    a = np.clip(edge / P_SEAM, 0, 1)[:, None, None]
    return room * (1 - a) + rgb * a


def k_layer(i, dx, dy):
    """a K hand placed with the panel's left border on the frame's left edge, its top at TOP_ROW, shifted by dx, dy"""
    oy = K_TOP - (K8_DY if i == 8 else 0.0)
    data = (1 / KS, 0, KPAD - dx / KS, 0, 1 / KS, oy - (TOP_ROW + dy) / KS)
    im = np.asarray(KH[i].transform((W, H), Image.AFFINE, data, resample=Image.BICUBIC)).astype(np.float32)
    return im[..., :3], im[..., 3:4] / 255.0


def layer(img, dx, dy):
    """a padded J cutout (hand or face) placed at scale LK about the screen's left edge, shifted by (dx, dy) px"""
    k = SJ * LK
    data = (1 / k, 0, J_EDGE + PAD - dx / k, 0, 1 / k, ROW0 / SJ - J_DY["J3"] - (TOP_ROW + dy) / k)
    im = np.asarray(img.transform((W, H), Image.AFFINE, data, resample=Image.BICUBIC)).astype(np.float32)
    return im[..., :3], im[..., 3:4] / 255.0


def shake_frame(frame, dx, dy):
    """shake by cropping a slight overscan, so no edge pixels wrap around"""
    im = Image.fromarray(np.clip(frame, 0, 255).astype(np.uint8))
    z = SHAKE_OVERSCAN
    data = (1 / z, 0, 540 - 540 / z - dx / z, 0, 1 / z, 960 - 960 / z - dy / z)
    return np.asarray(im.transform((W, H), Image.AFFINE, data, resample=Image.BICUBIC)).astype(np.float32)


def zoom_at(frame, z, anchor):
    im = Image.fromarray(np.clip(frame, 0, 255).astype(np.uint8))
    ax, ay = anchor
    data = (1 / z, 0, ax - ax / z, 0, 1 / z, ay - ay / z)
    return np.asarray(im.transform((W, H), Image.AFFINE, data, resample=Image.BICUBIC)).astype(np.float32)


def zoom_frame(frame, z):
    im = Image.fromarray(np.clip(frame, 0, 255).astype(np.uint8))
    ax, ay = CAM_ANCHOR
    data = (1 / z, 0, ax - ax / z, 0, 1 / z, ay - ay / z)
    return np.asarray(im.transform((W, H), Image.AFFINE, data, resample=Image.BICUBIC)).astype(np.float32)


def rewind_frame(cc, t, fidx, rng):
    """VHS rewind: the hook so far played backward fast, with scan lines and tracking noise"""
    n = round((cc["din"] - cc["rewind"]) * FPS)
    i = round((t - cc["rewind"]) * FPS)
    end_t = len(cues.FAR) / FPS + 0.05  # ends on strike 1's dark frame, not its lit frame (no pop before the card)
    src_t = cc["hit"] - (cc["hit"] - end_t) * (i + 1) / n  # from the face back to the start, fast from frame 1
    src_t = round(src_t * FPS) / FPS
    f = compose_hook(cc, src_t, fidx + 7)
    f = drain(f, 0.55)
    # v10 (taste v9.8: the grey VHS bars looked cheap): a clean rewind, the hook running backward fast, drained of
    # colour, with only a slight colour fringe; no tracking band, no line noise, no scan lines
    f[..., 0] = np.roll(f[..., 0], 2, axis=1)
    f[..., 2] = np.roll(f[..., 2], -2, axis=1)
    return np.clip(f, 0, 255)


def label_frame(seg, t):
    rgb, a = TXT[seg["png"]]
    k = (t - seg["start"]) / (seg["end"] - seg["start"])
    z = 1.0 + 0.02 * k
    im = Image.fromarray(np.dstack([rgb, a * 255]).astype(np.uint8), "RGBA")
    data = (1 / z, 0, 540 - 540 / z, 0, 1 / z, 960 - 960 / z)
    ar = np.asarray(im.transform((W, H), Image.AFFINE, data, resample=Image.BICUBIC)).astype(np.float32)
    return over(BG.copy(), ar[..., :3], ar[..., 3:4] / 255.0) * VIG


def frame_at(segs, gt, fidx):
    for s in segs:
        if s["start"] - 1e-6 <= gt < s["end"] - 1e-6:
            if s["kind"] == "label":
                return label_frame(s, gt)
            return compose_hook(s["cues"], round((gt - s["start"]) * FPS) / FPS, fidx)
    return None


def finish(f, fidx):
    if f is None:
        return np.zeros((H, W, 3), np.uint8)
    rng = np.random.default_rng(900_000 + fidx)
    grain = rng.normal(0, 3.4, (H, W)).astype(np.float32)[..., None]
    return np.clip(f + grain, 0, 255).astype(np.uint8)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--frames", help="comma-separated global times: write PNG stills only")
    args = ap.parse_args()
    segs, total = cues.timeline()
    OUT.mkdir(exist_ok=True)
    if args.frames:
        (OUT / "frames").mkdir(exist_ok=True)
        for ts in args.frames.split(","):
            gt = float(ts)
            fi = round(gt * FPS)
            Image.fromarray(finish(frame_at(segs, fi / FPS, fi), fi)).save(OUT / "frames" / f"f{gt:06.2f}.png")
        return
    n = round(total * FPS)
    dst = OUT / f"hook-test-{VERSION}-picture.mp4"
    ff = subprocess.Popen(
        ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
         "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-tune", "grain",
         "-pix_fmt", "yuv420p", "-r", str(FPS), str(dst)], stdin=subprocess.PIPE)
    for fi in range(n):
        ff.stdin.write(finish(frame_at(segs, fi / FPS, fi), fi).tobytes())
        if fi % 60 == 0:
            print(f"frame {fi}/{n}", flush=True)
    ff.stdin.close()
    ff.wait()
    print("wrote", dst)


if __name__ == "__main__":
    main()
