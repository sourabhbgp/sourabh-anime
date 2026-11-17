"""Thoda Waqt S3 v5, full build (ANIM-BRIEF-S3-V5-BUILD.md, worker v5build, 2026-11-17): the motion layers below +
(1) HIS WALK in S3-06 (AniSora walkA3, Sourabh approved: anim/S3/walk/, clean plate + matte, composite.Walk), under
the v5 layers (the passing scooter and the falling leaves in front of him, the leaf light and the sweep kept off him);
(2) the NEW S3-07a/b/c (A beside him, the glass in A's hand): layers re-aimed (layers_s3.py STALL07/TARP07), A's lip
flap 23.15 to 26.33 and his blinks at the swaps 26.20 and 27.55 (faces/s3_faces.py, faces/v5-07/), a new push;
(3) the S3-01b v5 lips (faces/mouths). Flag --no-walk: S3-06 as v4 (the held stride).

Motion layers (MOTION-PLAN-v5.md): v4 unchanged (cut, timing, camera, faces patch, audio) + the v5 MOTION DESIGN
layers of layers_s3.py (apply_v5: dust motes, steam on the clink, her shadow leaving, light sweeps in the dissolves, the
lamp breathing, the glow dip on the stop, the headlight sweep, leaves, birds, tarp flicker, flame, pour, rays, rain
outside, dusk sky, windows, the scooter path). Flags: --v4 (v5 layers off, for A/B), --scooter-standin (grey test
shape on the scooter path), --parallax (the M9 try), --no-scooter (layers_s3.SCOOTER off if he rejects the sprites).

v4 notes:
Thoda Waqt S3, animation STEP 2 v4 (ANIM-BRIEF-S3-STEP2.md): v3 (= v2's picture, step 1 locked, with the music
audio/S3/S3-FINAL-music.wav) + the code layers of layers_s3.py (sun through leaves, steam, the phone's glow flicker,
leaf shadows, the bulb, rain on the glass and its light), in plate space on the scene clock, + the FACES patch
(anim/S3/faces/, merged when it lands: lip flap, blinks, tear). The picture's cut, timing and camera are v2's.

v2 notes:
Thoda Waqt S3, animation Step 1 (the slideshow) v2 (Sourabh 2026-11-17): 3B is OPTION A, "Let her talk"
(board/S3B-OPTIONS.md): S3-03 floor wide 2.0 s > S3-03c (NEW close, his face while her message plays; her words
begin on the cut; his thumb stops it inside "thi" at 12.4, heard, not seen) 4.0 s > S3-04 the stopped bubble 1.8 s >
S3-05 head back 3.8 s, 4-frame cut fully in on the phone's knock 15.85; a thin cool glow at the face-down phone's
edges dies at 17.6 (the screen times out: a light layer on S3-05). Scene 45.6 s: every time after 3B is 5.6 s later
(audio/S3/timing.json from mix_s3.py). Base = v1d (no flashback, no memory line, S3-10 framed right of its strip).
No blink plates yet: the blinks at 13.2 (S3-03c) and 18.4 (S3-05) are listed in REPORT-v2.md.

v1d notes:
Thoda Waqt S3, animation Step 1 (the slideshow) v1d (Sourabh 2026-11-17): v1's picture and timing (40 s, no
flashback) with no memory line at all (audio/S3/S3-FINAL.wav from mix_s3.py, FLASHBACK = False): only the rain
starting on the window and his face carry 3E. One picture fix kept from v1c: S3-10 is framed right of its art's
left-edge strip (x >= 12%), push 1.14 to 1.22.

v1 notes:
Thoda Waqt S3, animation Step 1 (the slideshow) v1 (ANIM-BRIEF-S3.md, 2026-11-17).

Scope (Sourabh): the cut, camera moves, joins and timing on the approved audio (audio/S3/S3-FINAL.wav, no music).
No lip sync, no in-betweens, no motion design (no screen layer, no tear, no rain, no sliding hands). Method and code
from anim/S2/build_slideshow_v8.py: plain sRGB mixing, boxes in percent of each plate's 9:16 area, log-zoom moves.

Clock: audio/S3/timing.json (t = 0 is the centre of the 0.7 s dissolve from Scene 2's S2-16c). The S2 side of that
dissolve is S2-16c with Scene 2 v8's last push continued (S2 time = S3 time + S2_AT0); before -0.35 the join video
uses Scene 2 v8's own frames.

Joins (meaning first, research "Joins"): dissolves only where time passes, between the six beats (3A..3F, the
audio's dissolve times); soft cuts 6 to 8 frames for same-moment angle changes; one 4-frame cut fully in on an impact
(the phone onto the tiles). Same-face changes (S3-07a > b > c, S3-08a > b) are HARD swaps on the registered plates:
there are no blink plates yet (listed in REPORT-v1.md). The body move S3-02a > b (her hands leave) is a 4-frame swap
on the registered plate.

Run (.venv-parler): python build_slideshow_v1.py [--fps 30] [--json-only] [--still T] [--strip T0 T1 DIR] [--join]
"""
import json, math, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageFilter

HERE = Path(__file__).resolve().parent
PROJ = HERE.parents[1]
FRAMES = PROJ / "board" / "frames"


def arg(name, default):
    return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else default


W, H = 1080, 1920
RFPS = int(arg("--fps", 24))
FR = 1 / 24                      # timing unit: joins and swaps are written in 24 fps frames
AUDIO = PROJ / "audio/S3/S3-FINAL-music.wav"   # v3/v4: with the music (Simple Duet)
TAG = "v5c"   # v5c (final v5): + S3-02ab in-between, new 07b eyes, the handover video. v5b (interim) = friends' mouths,
              # audio without the glass slide, S3-06 v2, S3-07c v10 as a hard swap
OUT = HERE / (f"S3-slideshow-{TAG}.mp4" if RFPS == 24 else f"S3-slideshow-{TAG}-{RFPS}fps.mp4")
if "--out" in sys.argv:
    OUT = HERE / sys.argv[sys.argv.index("--out") + 1]
tj = json.load(open(PROJ / "audio/S3/timing.json"))
BEAT = tj["beats"]
DIS = tj["dissolves"]
SCENE_END = tj["total"]          # 45.6
SH = 5.6                         # every time after 3B moves this much (v2)
FULL = [0.0, 0.0, 100.0, 100.0]

# ---- Scene 2 v8's end (its build_slideshow_v8.py shot 7: S2-16c, FULL to at_zoom(1.16, 45, 38), log-zoom linear)
S2_END = 30.763
S2_AT0 = S2_END - 0.15            # audio/S3/mix_s3.py: Scene 3's t = 0 sits 0.15 s before Scene 2's end
S2_A, S2_B = 22.92 - 6 * FR / 2, S2_END   # shot 7's visible span in Scene 2 v8


def zoom(box):
    return 100.0 / box[2]


def at_zoom(z, cx, cy):
    w = 100.0 / z
    return [min(max(cx - w / 2, 0.0), 100 - w), min(max(cy - w / 2, 0.0), 100 - w), w, w]


def aim(p, z, target):
    """Box at zoom z that puts plate point p on screen point target (percent), clamped."""
    w = 100.0 / z
    return [min(max(p[0] - target[0] * w / 100, 0.0), 100 - w), min(max(p[1] - target[1] * w / 100, 0.0), 100 - w),
            w, w]


def centre(box):
    return box[0] + box[2] / 2, box[1] + box[3] / 2


def screen(p, box):
    return (p[0] - box[0]) / box[2] * 100, (p[1] - box[1]) / box[3] * 100


S2_E = at_zoom(1.16, 45.0, 38.0)


def s2_box(t2):
    """Scene 2 v8 shot 7's box at Scene 2 time t2, continued past its end at the same rate (u > 1)."""
    u = (t2 - S2_A) / (S2_B - S2_A)
    w = 100.0 * (S2_E[2] / 100.0) ** u
    return [S2_E[0] * u, S2_E[1] * u, w, w]


# ---- joins: (centre, length s, kind, why). Shot k runs from T[k-1] to T[k].
def mid(k):
    a, b = DIS[k]
    return round((a + b) / 2, 3)


DX = 0.7
JOINS = [
    (3.00, 6 * FR, "soft", "same moment, new angle: the wide from the desk corner to the close profile at the grille, "
                           "after her line (ends 2.39), before his (3.35)"),
    (5.30, 6 * FR, "soft", "same moment: his answer ends 4.66; the low desk camera, fully in 5.43 before the plate's "
                           "clink 5.78 (moved from 5.5 so the hands swap clears the join by 0.5 s and 02b has 1.5 s "
                           "clean before the night dissolve)"),
    (mid("3A_to_3B"), DX, "dissolve", "time passes: afternoon to another night"),
    (10.00, 8 * FR, "soft", "same moment, size x3: on the laugh's breath, into his face; her words begin on the cut "
                            "(sun 10.18)"),
    (14.00, 6 * FR, "soft", "his eyes, then what he sees: the stopped bubble (the stop was 12.4, heard on his face)"),
    (15.76, 4 * FR, "impact", "the phone onto the tiles: 4 frames, fully in 15.84 on the knock 15.85"),
    (mid("3B_to_3C"), DX, "dissolve", "time passes: night to the stall, another day"),
    (17.00 + SH, 8 * FR, "soft", "same moment, new angle: from the wide across the road to the bench; fully in "
                                 "before the glass slides"),
    (mid("3D_in"), DX, "dissolve", "time passes: another morning at the stall"),
    (mid("3D_to_3E"), DX, "dissolve", "time passes: that night, the rain starts under it"),
    (31.00 + SH, 8 * FR, "soft", "same moment: the shape on the bed, then his face at pillow level"),
    (34.00 + SH, 6 * FR, "soft", "same moment: the face, then the hand; fully in before the blanket"),
    (mid("3E_to_3F"), DX, "dissolve", "time passes: another day, a dry dusk at the stall"),
]
T = [0.0] + [c for c, *_ in JOINS] + [SCENE_END]
XDS = {round(c, 3): x for c, x, *_ in JOINS}
XIN = DX   # the dissolve in from Scene 2 (-0.35 to 0.35)


def xd(t):
    return XDS.get(round(t, 3), 0.0)


def vis(start, end, first=False, last=False):
    return (start - XIN / 2 if first else start - xd(start) / 2), (end if last else end + xd(end) / 2)


_cache = {}


def _inner(im):
    pw, ph = im.size
    if pw / ph > 9 / 16:
        bh, bw = ph, ph * 9 / 16
    else:
        bw, bh = pw, pw * 16 / 9
    return (pw - bw) / 2, (ph - bh) / 2, bw, bh


HV = HERE / "handover-video" / "frames" / "s1234"   # v5c: the video-model handover drawings (Sourabh's pick)


def plate(name):
    if name not in _cache:
        im = Image.open((HV if name.startswith("S3-07v") else FRAMES) / f"{name}.png").convert("RGB")
        _cache[name] = (im, *_inner(im))
    return _cache[name]


# S3-05: the face-down phone's screen still lit: a thin cool glow at its edges on the tiles, dying at 17.6
PHONE05 = [(163, 1376), (238, 1350), (332, 1410), (258, 1437)]   # plate px (S3-05 is 941 x 1672), measured on a crop
_glow = {}


def glow_layer(name):
    if name not in _glow:
        from PIL import ImageDraw
        im, *_ = plate(name)
        m = Image.new("L", im.size, 0)
        ImageDraw.Draw(m).polygon(PHONE05, fill=255)
        # light leaks out under the face-down screen onto the tiles: soft, spread low (toward the camera), none on
        # the phone's back
        lo = Image.new("L", im.size, 0)
        ImageDraw.Draw(lo).polygon([(x, y + 7) for x, y in PHONE05], fill=255)
        ring = np.asarray(lo.filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(13)), np.float32) / 255
        ring *= 1 - np.asarray(m.filter(ImageFilter.GaussianBlur(1.0)), np.float32) / 255
        col = np.array([80, 135, 255], np.float32) * 0.6
        _glow[name] = Image.fromarray(np.clip(ring[..., None] * col, 0, 255).astype(np.uint8))
    return _glow[name]


def glow_k(t):
    """Lit from the knock, dims to a third at 17.3 (the timeout's dim), off at 17.6."""
    if t < 17.25:
        return 1.0
    if t < 17.35:
        return 1.0 - 0.67 * (t - 17.25) / 0.10
    if t < 17.52:
        return 0.33
    return max(0.0, 0.33 * (1 - (t - 17.52) / 0.08))


sys.path.insert(0, str(HERE))
import layers_s3 as LAYERS   # noqa: E402
NO_LAYERS = "--no-layers" in sys.argv
LAYERS.V5 = "--v4" not in sys.argv
LAYERS.SCOOTER_STANDIN = "--scooter-standin" in sys.argv
if "--no-scooter" in sys.argv:
    LAYERS.SCOOTER = False
LAYERS.PARALLAX_07 = "--parallax" in sys.argv


# ---- (1) his walk in S3-06 (anim/S3/walk/REPORT.md: clip w1-flf-49-s4096-m4 = walkA3, 19.6 to 22.6, every 2nd frame)
WALK = None
if "--no-walk" not in sys.argv:
    sys.path.insert(0, str(HERE / "walk"))
    import composite as WALKC   # noqa: E402
    WALK = WALKC.Walk(HERE / "walk/raw/w1-flf-49-s4096-m4.mp4", 19.6, 22.6, "every2")
_walk_pil, _walk_ex = {}, {}


def walk_plate(t):
    """S3-06 at scene time t: the clean plate + his walking drawing (+ the parked scooter in front of him), and the
    plate-size soft mask of his figure (for the light layers that keep people out)."""
    i = WALK.at(t)
    if i not in _walk_pil:
        from scipy import ndimage as _nd
        im = Image.fromarray(np.clip(WALK.plate_at(t) + 0.5, 0, 255).astype(np.uint8))
        ex = np.zeros((im.size[1], im.size[0]), np.float32)
        a = WALK.alphas[i]
        if i > 0 and a.max() > 0:
            ex[WALKC.CY0:WALKC.CY1, WALKC.CX0:WALKC.CX1] = np.clip(
                _nd.gaussian_filter(_nd.binary_dilation(a > 0.05, iterations=6).astype(np.float32), 6.0) * 1.3, 0, 1)
        _walk_pil[i], _walk_ex[i] = (im, *_inner(im)), ex
    return _walk_pil[i], _walk_ex[i]


def render_plate(name, box, t=None):
    im, ox, oy, bw, bh = plate(name)
    if name == "S3-06" and WALK is not None and t is not None:
        (im, ox, oy, bw, bh), LAYERS.DYN_EXCL06 = walk_plate(t)
    if t is not None and not NO_LAYERS:
        arr = LAYERS.apply(name, t, np.asarray(im, np.float32))
        im = Image.fromarray(np.clip(arr + 0.5, 0, 255).astype(np.uint8))
    x, y, w, h = box
    x0, y0 = ox + bw * x / 100, oy + bh * y / 100
    return np.asarray(im.resize((W, H), Image.LANCZOS, box=(x0, y0, x0 + bw * w / 100, y0 + bh * h / 100)),
                      np.float32)


def hermite(x, s0, s1):
    return (-2 * x ** 3 + 3 * x ** 2) + s0 * (x ** 3 - 2 * x ** 2 + x) + s1 * (x ** 3 - x ** 2)


def profile(kind, x):
    x = min(1.0, max(0.0, x))
    if kind == "lin":
        return x
    if kind == "settle":   # the last shot: steady pull back that eases a little into the full framing (never 0)
        return hermite(x, 1.25, 0.5)
    if kind == "settle_tail":   # v5: the same pull back, run to 45.95 (TAIL): 1.01 at 45.6, 1.00 at 45.95, no rest
        return hermite(x, 1.25, 1.49)
    raise ValueError(kind)


def cam_box(cam, kind, u):
    f, e = cam
    uu = profile(kind, u)
    w = f[2] * (e[2] / f[2]) ** uu
    return [f[0] + (e[0] - f[0]) * uu, f[1] + (e[1] - f[1]) * uu, w, w]


SHOTS = []


def shot(n, plates, cam, kind="lin", fades=(), subj=None, note=""):
    SHOTS.append(dict(n=n, plates=plates, cam=cam, kind=kind, fades=list(fades), start=T[n - 1], end=T[n],
                      subj=subj, note=note))


HARD = 0.01   # a swap over 0.01 frame = a hard cut on the frame at/after its time (24 and 30 fps)

# Subject points (plate %), measured on work/grid*.jpg
HEAD01 = (62.0, 26.0)     # S3-01 his head at the window
FACE01B = (32.0, 28.0)    # S3-01b his face in profile (the gold eye)
HIM02 = (51.0, 22.0)      # S3-02a/b him small at the window
PLATE02 = (40.0, 70.0)    # the thali
FACE03 = (44.0, 42.0)     # S3-03 his face over the phone glow
PLAY04 = (40.0, 45.0)     # S3-04 his thumb on the play button / the bubble
FACE05 = (68.0, 36.0)     # S3-05 his face tipped back
HIM06 = (26.0, 51.0)      # S3-06 him walking
FACE07 = (28.5, 47.5)     # S3-07a/b/c his face (v5: the NEW 07, him left, A right)
GLASS07 = (40.0, 52.0)    # v5: between his face, the glass and A's face (the push target)
FACE08 = (16.0, 55.0)     # S3-08a/b his face (three-shot)
HAIR09 = (80.0, 56.0)     # S3-09 his hair on the pillow
EYES10 = (60.0, 47.0)     # S3-10 his eyes
FIST11 = (45.0, 45.0)     # S3-11 his fist on the blanket
HIM12 = (25.0, 60.0)      # S3-12 him on the bench

# 3A (afternoon) ------------------------------------------------------------------------------------------------
shot(1, ["S3-01"], (aim(HEAD01, 1.04, (60.0, 26.0)), aim(HEAD01, 1.15, (57.0, 28.0))), subj=(HEAD01, HEAD01),
     note="Dissolve in from S2-16c (time passes, -0.35 to 0.35; Scene 2's push goes on under it). The wide from the "
          "desk corner, him at the window, back to the room. Her line off screen 1.00 to 2.39. Push 1.04 to 1.15 "
          "(2.9% a second) toward him, drifting him a little left for the cut to his profile.")
shot(2, ["S3-01b"], (aim(FACE01B, 1.10, (35.0, 30.0)), aim(FACE01B, 1.17, (37.0, 31.0))), subj=(FACE01B, FACE01B),
     note="Soft cut to the close profile at the grille. He answers without turning, 3.35 to 4.66. Push 1.10 to 1.17 "
          "(2.7% a second).")
IB02 = "--no-ib02" not in sys.argv   # v5c: Mom's hands in-between S3-02ab (approved), INBETWEENS-v6.md item 1
shot(3, ["S3-02a", "S3-02ab", "S3-02b"] if IB02 else ["S3-02a", "S3-02b"],
     (aim(HIM02, 1.00, (51.0, 22.0)), aim((46.0, 45.0), 1.07, (50.0, 47.0))),
     fades=[(0, 1, 5.95, HARD), (1, 2, 5.95 + 2 * FR, HARD)] if IB02 else [(0, 1, 5.95, 4)], subj=(HIM02, HIM02),
     note="Soft cut to the low desk camera: her hands set the thali down (clink 5.78), then leave (a to b 5.95 to "
          "6.12, 4 frames on the registered plate) before her steps away 6.55; he never turns. b clean 6.12 to 7.65. "
          "Push 1.00 to 1.07 (2.3% a second), between the plate and him.")
# 3B (night) -----------------------------------------------------------------------------------------------------
FACE03C = (50.0, 53.0)    # S3-03c his face (eyes at 55%)
shot(4, ["S3-03"], (aim(FACE03, 1.00, (44.0, 42.0)), aim((47.0, 46.0), 1.06, (50.0, 46.0))), subj=(FACE03, FACE03),
     note="Dissolve (another night). On the floor against the bed, the phone at his chest; her laugh 9.18. Push 1.00 "
          "to 1.06 (2.5% a second).")
shot(5, ["S3-03c"], (at_zoom(1.00, 50.0, 50.0), aim(FACE03C, 1.10, (50.0, 50.0))), subj=(FACE03C, FACE03C),
     note="NEW close (option A): soft cut 8 fr on the laugh's breath; her words begin on the cut: 'Sun na... main aaj "
          "na, soch rahi th-'; his thumb stops it at 12.4 (heard; the thumb is out of frame); he does not move; 1.6 s of "
          "silence on his face. Push 1.00 to 1.10 (2.3% a second).")
shot(6, ["S3-04"], (aim(PLAY04, 1.03, (42.0, 45.0)), aim(PLAY04, 1.08, (45.0, 45.0))), subj=(PLAY04, PLAY04),
     note="Soft cut 6 fr: the stopped bubble, play icon, the dot frozen; his thumb still on it. Push 1.03 to 1.08 (2.6% "
          "a second).")
shot(7, ["S3-05"], (aim(FACE05, 1.03, (64.0, 37.0)), aim(FACE05, 1.12, (61.0, 38.0))), subj=(FACE05, FACE05),
     note="4-frame cut fully in on the phone's knock 15.85: face down by his foot, head back 16.2, the long breath 16.3, "
          "the far dog 17.0, the glow at the phone's edges dies 17.6 (light layer), the far two-wheeler 18.0 to 19.2. "
          "Push 1.03 to 1.12 (2.0% a second). Dissolve to the stall 19.6.")
# 3C (first tea) -------------------------------------------------------------------------------------------------
shot(8, ["S3-06"], (FULL, aim(HIM06, 1.08, (30.0, 50.0))), subj=(HIM06, HIM06),
     note="Dissolve (another day): the wide across the road; the scooter 14.45. He walks in from the left (a held "
          "stride: his walk is a motion-step job). Push 1.00 to 1.08 (2.3% a second), drifting with his walk.")
HAND = json.load(open(HV / "chart.json"))["drawings"]          # v5c: f650..f678 on twos, 07c from f680
HV_PLATES = [d["plate"][:-4] for d in HAND]
EPS = 0.001   # a swap ON a 24 fps frame boundary: switch just before it, so frame n shows the new drawing
shot(9, ["S3-07a", "S3-07b"] + HV_PLATES + ["S3-07c"], (FULL, aim(GLASS07, 1.12, (42.0, 50.0))),
     fades=[(0, 1, 20.60 + SH, HARD)] + [(1 + i, 2 + i, d["frame24"] / 24 - EPS, HARD) for i, d in enumerate(HAND)]
           + [(1 + len(HAND), 2 + len(HAND), 680 / 24 - EPS, HARD)], subj=(FACE07, FACE07),
     note="v5c: soft cut on his sitting; A beside him, the glass already in A's hand. A says his line 23.15 to 26.33 "
          "facing him (lip flap). a to b HARD at 26.20 inside a blink (his eyes lift to A). The HANDOVER (video model, "
          "whole drawings on twos f650 to f678, eyes drop inside the f650 to f653 blink): his hand takes the glass on "
          "f662 (27.583, the finger sound 27.6), A lets go, both his hands close round it; 07c from 28.333 holds to "
          "the dissolve 28.75. Push 1.00 to 1.12 (1.6% a second) toward the glass; no parallax.")
# 3D (small smile) -----------------------------------------------------------------------------------------------
shot(10, ["S3-08a", "S3-08b"], (at_zoom(1.00, 50.0, 50.0), aim(FACE08, 1.12, (22.0, 55.0))),
     fades=[(0, 1, BEAT["laugh_burst_3D"] + 4 * FR, HARD)], subj=(FACE08, FACE08),
     note="Dissolve (another morning). The three on the bench; B tells, A laughs. ONE small smile: a to b HARD at "
          "26.04, 4 frames after A's laugh burst 25.87; the smile holds 2.1 s and the dissolve takes it into the "
          "night (no return to a: one change fewer, and the smile meeting the crying night is the uneven healing). "
          "Push 1.00 to 1.12 (2.1% a second) toward him.")
# 3E (crying night) ----------------------------------------------------------------------------------------------
shot(11, ["S3-09"], (at_zoom(1.00, 50.0, 50.0), aim(HAIR09, 1.07, (74.0, 55.0))), subj=(HAIR09, HAIR09),
     note="Dissolve (that night; the rain starts under it). The shape under the blanket; the rain starts on the "
          "window, no words. Push 1.00 to 1.07 (2.4% a second) toward his hair.")
S310_X0 = 12.0   # S3-10's art has a leftover strip of the S3-09 room left of a black line at 10.3 to 11.7%: never shown
shot(12, ["S3-10"], ([S310_X0 + 0.2, 4.0, 100 / 1.14, 100 / 1.14], aim(EYES10, 1.22, (58.0, 46.0))), subj=(EYES10, EYES10),
     note="Soft cut to his face at pillow level; the held breath 31.75. Eyes welling (the tear is a motion-step "
          "layer). Push 1.14 to 1.22 (2.1% a second), right of the art's left-edge strip (x >= 12%).")
shot(13, ["S3-11"], (aim(FIST11, 1.02, (48.0, 45.0)), aim(FIST11, 1.08, (46.0, 45.0))), subj=(FIST11, FIST11),
     note="Soft cut to his fist on the blanket's edge: the blanket 34.25, the catch 34.55. Push 1.02 to 1.08 (2.6% "
          "a second).")
# 3F (back at the stall) -----------------------------------------------------------------------------------------
shot(14, ["S3-12"], (aim(HIM12, 1.10, (27.0, 58.0)), FULL), kind="settle_tail", subj=(HIM12, HIM12),
     note="Dissolve (another day, dry dusk). He sits right beside them. The konte's PULL BACK 1.10 to 1.00 (2.2% a "
          "second), easing a little into the full S0-stall-view framing at 40.0; the scooter 37.4.")

assert len(SHOTS) == len(T) - 1
SWAPS = [(s["n"], st, st + fr * FR) for s in SHOTS for _, _, st, fr in s["fades"]]
for n, a, b in SWAPS:
    if n == 9 and a > 27.0:   # v5c: the handover is drawn motion on twos (ends 28.333, 0.42 s before the dissolve)
        continue
    for c, x, *_ in JOINS:
        ja, jb = c - x / 2, c + x / 2
        assert b <= ja - 0.5 + 1e-3 or a >= jb + 0.5 - 1e-3, f"shot {n} swap {a:.2f}-{b:.2f} too near join {c}"
for s in SHOTS:
    for bx in s["cam"]:
        assert -1e-6 <= bx[0] <= 100 - bx[2] + 1e-6 and -1e-6 <= bx[1] <= 100 - bx[3] + 1e-6, (s["n"], bx)
        if s["plates"] == ["S3-10"]:
            assert bx[0] >= S310_X0, ("S3-10 strip in frame", bx)


def ease_io(x):
    x = min(1.0, max(0.0, x))
    return 0.5 - 0.5 * math.cos(math.pi * x)


TAIL = 0.35   # v5: Scene 4 dissolves in over 45.25 to 45.95: S3-12's pull-back runs to 1.00 at 45.95 (1.01 at 45.6),
              # so it keeps easing under the join with no rest (anim/S4/REPORT-v1.md, open point 2)


def box_at(s, t):
    a, b = vis(s["start"], s["end"], s["n"] == 1, s["n"] == len(SHOTS))
    if s["n"] == len(SHOTS):
        b += TAIL
    return cam_box(s["cam"], s["kind"], (t - a) / (b - a))


def weights(s, t):
    w = [1.0] + [0.0] * (len(s["plates"]) - 1)
    for i, j, st, fr in s["fades"]:
        k = ease_io((t - st) / (fr * FR))
        if k > 0:
            w = [x * (1 - k) for x in w]
            w[j] += k
    return w


def render_shot(s, t):
    box = box_at(s, t)
    img = None
    for name, k in zip(s["plates"], weights(s, t)):
        if k <= 1e-4:
            continue
        a = render_plate(name, box, t) * k
        img = a if img is None else img + a
    if s["plates"] == ["S3-05"] and glow_k(t) > 0:
        gl, ox, oy, bw, bh = (glow_layer("S3-05"), *plate("S3-05")[1:])
        x, y, w, h = box
        x0, y0 = ox + bw * x / 100, oy + bh * y / 100
        img = img + glow_k(t) * np.asarray(gl.resize((W, H), Image.LANCZOS, box=(x0, y0, x0 + bw * w / 100,
                                                                                  y0 + bh * h / 100)), np.float32)
    return img


def frame(t):
    """Scene 3 frame at S3 time t (t may be down to -0.35: the dissolve in from S2-16c)."""
    t = min(t, SCENE_END - 1e-6)
    out = None
    if t < XIN / 2:   # the Scene 2 side of the dissolve in
        k = 1 - ease_io((t + XIN / 2) / XIN)
        if k > 1e-4:
            out = render_plate("S2-16c", s2_box(t + S2_AT0)) * k
    for i, s in enumerate(SHOTS):
        a, b = vis(s["start"], s["end"], i == 0, i == len(SHOTS) - 1)
        if not (a <= t < b):
            continue
        k = 1.0
        xa, xb = (XIN if i == 0 else xd(s["start"])), xd(s["end"])
        if t < s["start"] + xa / 2:
            k = ease_io((t - a) / xa)
        if i < len(SHOTS) - 1 and t > s["end"] - xb / 2:
            k = min(k, 1 - ease_io((t - (s["end"] - xb / 2)) / xb))
        if k <= 1e-4:
            continue
        im = render_shot(s, t) * k
        out = im if out is None else out + im
    return np.clip(out + 0.5, 0, 255).astype(np.uint8)


def metrics():
    blends = sorted([(c - x / 2, c + x / 2) for c, x, *_ in JOINS] + [(a, b) for _, a, b in SWAPS])
    blends = [(0.0, XIN / 2)] + blends
    merged = []
    for a, b in blends:
        if merged and a <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], b)
        else:
            merged.append([a, b])
    midb = sum(b - a for a, b in merged)
    edges = [x for ab in merged for x in ab] + [SCENE_END]
    clean = [(edges[i], edges[i + 1]) for i in range(1, len(edges) - 1, 2)]
    motion, trace = [], []
    for s in SHOTS:
        a, b = vis(s["start"], s["end"], s["n"] == 1, s["n"] == len(SHOTS))
        f, e = s["cam"]
        motion.append(dict(shot=s["n"], zoom=[round(zoom(f), 3), round(zoom(e), 3)],
                           log_zoom_pct_s=round(math.log(zoom(e) / zoom(f)) / (b - a) * 100, 1),
                           drift_pct_s=round(math.dist(centre(f), centre(e)) / (b - a), 1)))
    for k in range(len(SHOTS) - 1):
        so, si = SHOTS[k], SHOTS[k + 1]
        c = JOINS[k][0]
        eo = screen(so["subj"][1], box_at(so, c))
        ei = screen(si["subj"][0], box_at(si, c))
        trace.append(dict(join=c, kind=JOINS[k][2], out=[round(v, 1) for v in eo], into=[round(v, 1) for v in ei],
                          jump=round(math.dist(eo, ei), 1)))
    n = len(JOINS) + len(SWAPS)
    return dict(changes=n, joins=len(JOINS), swaps=len(SWAPS), seconds_per_change=round(SCENE_END / n, 2),
                mid_blend_share=round(midb / SCENE_END, 3),
                clean_spans=[[round(a, 2), round(b, 2), round(b - a, 2)] for a, b in clean],
                shortest_clean=round(min(b - a for a, b in clean), 2), motion=motion, eye_trace=trace)


def write_json():
    rows = []
    for s in SHOTS:
        a, b = vis(s["start"], s["end"], s["n"] == 1, s["n"] == len(SHOTS))
        rows.append(dict(shot=s["n"], plates=s["plates"], start=round(s["start"], 3), end=round(s["end"], 3),
                         length=round(s["end"] - s["start"], 3), visible=[round(a, 3), round(b, 3)],
                         frames24=[round(a * 24), round(b * 24)],
                         cam=dict(start=[round(v, 2) for v in s["cam"][0]], end=[round(v, 2) for v in s["cam"][1]],
                                  profile=s["kind"]),
                         swaps=[dict(frm=s["plates"][i], to=s["plates"][j], start=round(st, 3),
                                     end=round(st + fr * FR, 3), frames=fr) for i, j, st, fr in s["fades"]],
                         note=s["note"]))
    json.dump(dict(scene="Thoda Waqt S3", step="1 (slideshow)", fps=24, scene_end=SCENE_END, mixing="plain sRGB",
                   audio=str(AUDIO.relative_to(PROJ)),
                   join_in=dict(kind="dissolve", start=-XIN / 2, end=XIN / 2, frm="S2-16c (Scene 2 v8's push continued)"),
                   joins=[dict(centre=round(c, 3), length=round(x, 3), start=round(c - x / 2, 3),
                               end=round(c + x / 2, 3), kind=k, why=why) for c, x, k, why in JOINS],
                   metrics=metrics(), shots=rows,
                   note="Times are join centres (S3 clock). Boxes are percent of each plate's 9:16 area."),
              open(HERE / "timing-shots-v5.json", "w"), indent=1)


def encode(frames_iter, nframes, audio_args, out):
    enc = subprocess.Popen(
        ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(RFPS),
         "-i", "-", *audio_args, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "slow",
         "-crf", "16", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart",
         str(out)], stdin=subprocess.PIPE)
    for im in frames_iter:
        enc.stdin.write(im.tobytes())
    enc.stdin.close()
    enc.wait()
    print("frames", nframes, "->", out)


def join():
    """S2S3-join.mp4: the last 6 s of Scene 2 v8 into the first 8 s of Scene 3 (24 fps). Scene 2 v8's own frames
    up to the dissolve, then this builder (S2-16c continued under the dissolve). Audio as mix_s3.py's join, from
    Scene 2 v8's own audio (the scratch reprise): its last 0.35 s faded (cos^2), Scene 3 overlapping 0.15 s."""
    v8 = PROJ / "anim/S2/S2-slideshow-v8.mp4"
    t2_from = S2_END - 6.0
    j_end = 6.0 - 0.15 + 8.0                       # join time; S3 t = join t - 5.85
    n_s2 = round((S2_AT0 - XIN / 2 - t2_from) * 24)   # v8 frames before the dissolve starts
    n_all = round(j_end * 24)
    dec = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", f"{t2_from:.4f}", "-i", str(v8), "-frames:v", str(n_s2),
                            "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)

    def frames():
        for _ in range(n_s2):
            yield np.frombuffer(dec.stdout.read(W * H * 3), np.uint8)
        for n in range(n_s2, n_all):
            yield frame(n / 24 - 5.85)

    wav = HERE / "work" / "_join.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t2_from:.4f}", "-i", str(v8), "-i", str(AUDIO),
                    "-filter_complex",
                    f"[0:a]aresample=48000,afade=t=out:st={6.0 - XIN / 2:.3f}:d={XIN / 2:.3f}:curve=qsin,"
                    f"atrim=0:6.0[a];[1:a]atrim=0:8.0,adelay=5850|5850[b];[a][b]amix=inputs=2:normalize=0,"
                    f"atrim=0:{j_end:.3f}", "-c:a", "pcm_s24le", str(wav)], check=True)
    global RFPS
    RFPS = 24
    encode(frames(), n_all, ["-i", str(wav)], HERE / "S2S3-join.mp4")
    wav.unlink()


# the FACES patch (anim/S3/faces/README.md): wraps plate() and render_shot(); paints his face on the PLATE (lip flap
# on S3-01b, blinks inside the same-face changes, the S3-10 tear) before the layers and the camera crop. SLOW_03C off.
NO_FACES = "--no-faces" in sys.argv
if not NO_FACES:
    sys.path.insert(0, str(HERE / "faces"))
    import s3_faces   # noqa: E402
    assert not s3_faces.SLOW_03C, "SLOW_03C must stay off (Sourabh)"
    s3_faces.install(globals())

# v5b: the FRIENDS' mouths patch (anim/S3/friends/README.md), installed after the faces patch; wraps walk_plate too
if "--no-friends" not in sys.argv:
    sys.path.insert(0, str(HERE / "friends"))
    import friends   # noqa: E402
    friends.install(globals())

# the FRIENDS patch (anim/S3/friends/README.md), AFTER the faces patch: the friends' mouths on S3-06, S3-08a/b, S3-12
# (B's lip flap on his murmur, A's laugh on the burst 31.47, A's one answer on S3-06), on the plate before the layers.
if "--no-friends" not in sys.argv:
    sys.path.insert(0, str(HERE / "friends"))
    import friends   # noqa: E402
    friends.install(globals())


def main():
    write_json()
    print(json.dumps(metrics(), indent=None))
    if "--json-only" in sys.argv:
        return
    if "--still" in sys.argv:
        t = float(arg("--still", 0))
        Image.fromarray(frame(t)).save(HERE / "work" / f"still_{t:.2f}.png")
        return
    if "--strip" in sys.argv:
        i = sys.argv.index("--strip")
        t0, t1, d = float(sys.argv[i + 1]), float(sys.argv[i + 2]), Path(sys.argv[i + 3])
        d.mkdir(parents=True, exist_ok=True)
        for n in range(round(t0 * RFPS), round(t1 * RFPS)):
            Image.fromarray(frame(n / RFPS)).save(d / f"f{n:05d}.png")
        return
    nframes = round(SCENE_END * RFPS)
    encode((frame(n / RFPS) for n in range(nframes)), nframes, ["-i", str(AUDIO)], OUT)


if __name__ == "__main__":
    main()
