"""v12 (Sourabh): no second shadow flash; after the steps and the clink a slow eased zoom to very close on the door
gap; ONE soft flash in which her face appears at once, graded way down (mostly shadow, the milky eye reads), the bell
ON it (a jolt, no punch-in: already close); the morning as before, earlier. v11.9 was: Render the hook v11.9 picture (1080x1920, 30 fps) on the cues_v119.py clock: v11.6's one-drawing night (D0, then D1
only, camera moves and composited regions) re-ordered: two shadow flashes, the footsteps alone (the camera holds on
the door and creeps to the gap), the hair in the gap after the clink, ONE flash with her milky eye in the gap (EG1;
EG2 after it), the bell. QA v11.6 folded in: a shadow only removes the flash's light (never darker than the unlit
room); the hair graded down near the gap's black under a dark mass with soft tops; the curtain states dissolved over
4 frames and toned down; the after-flash dip eased in; a faint incoming-call screen on the ringing phone, fading off.
When the art agent's SHD0/SHD1/SHD2 (lit edits of D1 with drawn cast shadows) land, their lit region replaces the
extracted shadows. Grade as v11.6.
  .venv-parler/bin/python projects/everyday-ai-nani-ghost-hi/hook-test/v11/render_v119.py [--frames 0,42,1.5]
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).parent))
import cues_v12b as cues  # noqa: E402  (v12b: the zoom to the gap 8.37 to 10.17, the eye flash 10.17, the bell 10.23)
import panels_v115 as PN  # noqa: E402
import ui_v112 as UI  # noqa: E402

C, FPS = cues.C, cues.FPS
OUT = cues.P / "out"
W, H = 1080, 1920
S0 = H / PN.PH
REG = json.loads((Path(__file__).parent / "register_v119.json").read_text())
FLOOR = np.array([5.5, 7.0, 8.0], np.float32)   # blacks at luma about 6.5, a teal-grey cast
TINT = np.array([0.86, 1.0, 1.04], np.float32)  # teal-grey, not royal blue
COLD = np.array([0.88, 1.0, 1.12], np.float32)  # the flash: cold white-blue


def lum(a):
    return a[..., 0] * 0.299 + a[..., 1] * 0.587 + a[..., 2] * 0.114


def ease_io(x):
    x = min(max(x, 0.0), 1.0)
    return x * x * (3 - 2 * x)


def desat(a, s):
    L = lum(a)[..., None]
    return L + (a - L) * s


def night(lit, mid=20.0):
    """the night grade: desaturated 0.6, a toe that crushes the decor, the median luma at `mid`, the cool floor"""
    c = desat(lit, 0.6) * TINT
    x = np.clip(c / 255.0, 0, 1) ** 1.45  # crush the darks (posters, plant, shelf go nearly black)
    med = np.median(lum(x * 255.0))
    k = (mid - lum(FLOOR[None, None])[0, 0]) / max(med, 1e-3)
    return np.clip(FLOOR + x * 255.0 * k, 0, 255)


def flash_lit(lit, mid=52.0):
    """the lit version for a lightning pulse: the drawn room brought up to a median luma `mid` (the drawings are night
    panels), colder, harder shadows; the drawn light (the bar through the slit, the window) clips toward white-blue"""
    c = desat(lit, 0.55) * COLD
    x = np.clip(c / 255.0, 0, 1) ** 1.2
    k = mid / max(np.median(lum(x * 255.0)), 1e-3)
    return np.clip(x * 255.0 * k, 0, 255)


def phone_grade(lit, mid=17.0):
    """P2/P3: the night grade, but the phone's screen and its drawn spill keep their light (the only source)"""
    d = night(lit, mid)
    L = lum(lit)
    m = np.clip((L - 70.0) / 110.0, 0, 1)[..., None] ** 0.8
    keep = desat(lit, 0.5) * np.array([0.9, 1.0, 1.1], np.float32)
    return np.clip(d * (1 - m) + keep * m, 0, 255)


PV_SEED = (650, 940)  # a point on PV's drawn blank screen (drawing px after normalising)


def day_soft(lit):
    """the Y panels are already a light natural morning: a gentle lift and warmth only"""
    return np.clip(255.0 * (lit / 255.0) ** 0.94 * np.array([1.02, 1.0, 0.97], np.float32), 0, 255)


def day(lit):
    """bright and warm, while he looks wrecked"""
    return np.clip(255.0 * (lit / 255.0) ** 0.86 * np.array([1.04, 1.0, 0.94], np.float32), 0, 255)


def _opt(n):
    return (PN.ART / f"{n}-hd.png").exists() or (PN.ART / f"{n}.png").exists()


NIGHT = ["D0", "D1", "SH1", "SH2", "SH3", "SH4"]
CURTAIN_NAMES = [n for n in ("CB1", "CB2", "CB3") if _opt(n)]
SHD_NAMES = [n for n in ("SHD0", "SHD1", "SHD2") if _opt(n)]
EYE_NAMES = [n for n in ("EG1", "EG2") if _opt(n)]
NIGHT = NIGHT + SHD_NAMES + EYE_NAMES
WAKE = {n: (n if _opt(n) else "Y1") for n in ("YA", "YB", "YC")}  # Y1 stands in until the face edits land
MORNING = ["Y1", "Y2", "Y3", "Y4", "PV"] + sorted({v for v in WAKE.values() if v != "Y1"})
LIT = {n: PN._base(n) for n in NIGHT + CURTAIN_NAMES}  # unpadded: the night is D1's frame
LIT.update({n: PN.load(n) for n in MORNING})
from scipy.ndimage import gaussian_filter, binary_opening, label  # noqa: E402

# ---------------------------------------------------------------- the shadows (SH1, SH2) as masks in D1's frame
# The SH set registers onto D1 within 4 px (register_v116.json), so SH px = D1 px. In SH1/SH2 the shadow is a dark
# silhouette inside the flash's glow on the wall: darkness = 1 - (the drawing / its local maximum over 300 px), where
# the glow is bright; right of the SH leaf (x > 985), above the quilt; enclosed holes filled, the biggest piece kept,
# the hair and fingers kept from the soft map. Laid on D1 it is scaled 0.88 about its foot and moved 115 px left, so
# SH2's claw stays left of Instagram's icon column at the camera's right limit (D1 has no extension).
SHADOW_XFORM = {"SH1": (0.95, (1050.0, 1600.0), (-60.0, 0.0)),   # the far one: mostly on the wall right of the leaf
                "SH2": (0.88, (1050.0, 1600.0), (-115.0, 0.0))}  # the closer one: the claw left of x 920


def _shadow(n):
    from scipy.ndimage import maximum_filter, binary_fill_holes
    a = gaussian_filter(lum(LIT[n]), 1.2)
    lm = gaussian_filter(maximum_filter(gaussian_filter(a, 4), size=301), 30)
    d = np.clip(1 - a / np.maximum(lm, 1.0), 0, 1) * np.clip((lm - 50.0) / 40.0, 0, 1)
    h, w = d.shape
    yy_, xx_ = np.mgrid[0:h, 0:w]
    reg = np.clip((xx_ - 985.0) / 12.0, 0, 1) * ((yy_ > 200) & (yy_ < 1545))
    m = np.clip((d - 0.35) / 0.3, 0, 1) * reg
    core = binary_fill_holes(m > 0.5)
    lab, nl = label(core)
    keep = lab == (1 + int(np.argmax(np.bincount(lab.ravel())[1:])))
    near = gaussian_filter(keep.astype(np.float32), 25) > 0.02
    m = np.clip(np.maximum(m * near, gaussian_filter(keep.astype(np.float32), 2) * 0.95), 0, 1)
    m = gaussian_filter(m, 2.0)  # a cast shadow's soft edge
    s, (fx, fy), (tx, ty) = SHADOW_XFORM[n]
    im = Image.fromarray((m * 255).astype(np.uint8))
    # output p -> input q = (p - f - t) / s + f
    co = (1 / s, 0, fx - (fx + tx) / s, 0, 1 / s, fy - (fy + ty) / s)
    return np.asarray(im.transform((w, h), Image.AFFINE, co, resample=Image.BICUBIC)).astype(np.float32) / 255.0


SHADOW = {"flash1": _shadow("SH1")}

# ---------------------------------------------------------------- SH4's hair, moved into D1's gap
# In SH4 the strands hang in the slit at x 670 to 730; D1's slit sits 110 px to the right (its leaf is drawn turned less).
HAIR_BOX, HAIR_DX = (668, 1110, 734, 1500), 110
HAIR_DY = -340  # QA v11.7 #4: the strands hang at her head height (her eye at D1 y 693), not at knee height


def _hair_on(plate):
    """QA v11.6 #2: the strands as a barely-there hint in the graded plate: their value only about 10 luma over the
    gap's own black (no highlights), a soft dark mass above them fading into the gap (they hang from something), the
    tops feathered over 18 px"""
    x0, y0, x1, y1 = HAIR_BOX
    a4, a3 = LIT["SH4"][y0:y1, x0:x1], LIT["SH3"][y0:y1, x0:x1]
    m = np.clip((lum(a4) - lum(a3) - 5.0) / 12.0, 0, 1)
    m = gaussian_filter(m, 0.9)
    m *= np.clip((np.arange(y1 - y0) - 4) / 18.0, 0, 1)[:, None]  # the soft tops
    out = plate.copy()
    xs = slice(x0 + HAIR_DX, x1 + HAIR_DX)
    y0, y1 = y0 + HAIR_DY, y1 + HAIR_DY
    reg = out[y0:y1, xs]
    black = np.percentile(lum(reg), 10)
    strand = (black + 18.0) * TINT / lum(TINT[None, None])[0, 0]  # QA v11.7 #4: a faint grey hint (+18)
    out[y0:y1, xs] = reg * (1 - m[..., None]) + strand * m[..., None]
    # the dark mass above: a soft blob at the top of the strands, inside the slit, darkening it toward black
    h, w = out.shape[:2]
    yy_, xx_ = np.mgrid[0:h, 0:w]
    cxm, cym = (x0 + x1) / 2 + HAIR_DX, y0 - 30  # (y0 already at head height)
    blob = np.exp(-(((xx_ - cxm) / 30.0) ** 2 + ((yy_ - cym) / 110.0) ** 2))[..., None]
    return out * (1 - 0.45 * blob) + FLOOR * 0.45 * blob


# ---------------------------------------------------------------- the curtain region (CB1..CB3 onto D1, when drawn)
def _curtain(n):
    d = np.abs(LIT[n] - LIT["D1"]).max(2)
    m = gaussian_filter((gaussian_filter(d, 3) > 10).astype(np.float32), 8)
    m = np.clip(m * 1.6, 0, 1)
    h, w = m.shape
    m[:, 700:] = 0  # the curtain and window are on the left: nothing outside them may change
    return LIT["D1"] * (1 - m[..., None]) + LIT[n] * 0.64 * m[..., None]  # QA v11.7 #6: 20% further down


CURTAIN_SEQ = [(2.25, "CB1"), (2.45, "CB2"), (2.65, "CB3"), (2.95, "CB2"), (3.2, "CB1"), (3.45, None)]

# ---------------------------------------------------------------- night plates
TEAL = np.array([0.62, 1.0, 1.22], np.float32)


def _reads(lit, plate):
    """the door's own local highlights (edges, mouldings, handle, the gap's edge, the hair) lifted toward luma 70 to 90
    with a soft mask inside the door area; the rest of the room stays dark (QA v11.3 #5)"""
    L = lum(lit)
    m = np.clip((L - gaussian_filter(L, 10) - 3.0) / 7.0, 0, 1)
    h, w = L.shape
    yy_, xx_ = np.mgrid[0:h, 0:w]
    box = np.clip(np.minimum.reduce([(xx_ - 700) / 40.0, (1230 - xx_) / 40.0, (yy_ - 380) / 40.0, (1700 - yy_) / 40.0]), 0, 1)
    m = gaussian_filter(m * box, 1.2)[..., None]
    target = np.clip(40.0 + L * 1.4, 0, 95)[..., None] * TINT / lum(TINT[None, None])[0, 0]
    return plate * (1 - 0.85 * m) + target * 0.85 * m


def _night_plate(lit):
    return _reads(lit, night(lit, 24.0))


def _region(n, box, thr=10.0):
    """an edit of D1 composited onto D1 only where it differs from D1, inside box (x0, y0, x1, y1), feathered"""
    d = np.abs(LIT[n] - LIT["D1"]).max(2)
    m = gaussian_filter((gaussian_filter(d, 2) > thr).astype(np.float32), 6)
    m = np.clip(m * 1.6, 0, 1)
    x0, y0, x1, y1 = box
    keep = np.zeros_like(m)
    keep[y0:y1, x0:x1] = 1
    m *= gaussian_filter(keep, 8)
    return m[..., None]


NLIT = {"D0": LIT["D0"], "D1": LIT["D1"]}
for n in CURTAIN_NAMES:
    NLIT["D1" + n] = _curtain(n)
PLATE = {k: _night_plate(v) for k, v in NLIT.items()}
PLATE["D1h"] = _hair_on(PLATE["D1"])
GAP_BOX = (720, 300, 900, 1700)  # D1's slit and the leaf's edge: the only region the eye edits may change
PLATE["D1e"] = PLATE["D1h"]  # Sourabh: no eye in the dark before or after the flash (EG2 not used): the gap stays black
# the lightning-lit versions. With SHD1/SHD2 (lit edits of D1 with the drawn cast shadows in the light wedge from the
# gap) their changed region replaces the extracted shadows; otherwise the extracted masks only take the flash light
# away (QA v11.6 #1: never darker than the unlit room, see frame_at)
_fl = flash_lit(LIT["D1"], 46.0)
FLASH = {"flash1": _fl}
# QA v11.7 #2: the light that throws the shadows comes through the gap: in both shadow flashes the slit (D1's black
# between the frame and the leaf, x 768 to 834) is filled with the corridor's cold light, brightest low, a soft edge
_L1 = lum(LIT["D1"])
_yy, _xx = np.mgrid[0:_L1.shape[0], 0:_L1.shape[1]]
_slit = ((_L1 < 7) & (_xx >= 768) & (_xx <= 834) & (_yy >= 440) & (_yy <= 1570)).astype(np.float32)
_slit = gaussian_filter(_slit, 2.0)[..., None]
_grad = np.clip(0.75 + 0.25 * (_yy - 440) / 1130.0, 0, 1)[..., None]
GAP_LIGHT = _slit * _grad * np.array([205.0, 225.0, 245.0], np.float32)
SHADOW_ON = {"flash1": SHADOW["flash1"]}
def _shd_mask(n):
    """the SHD edit's light and shadow only: the wall left of D1's slit (x 330 to 765, the window and curtain left out:
    SHD2's reaching arm is drawn into the window) and the floor wedge from the gap; feathered"""
    d = np.abs(LIT[n] - LIT["D1"]).max(2)
    m = np.clip((gaussian_filter(d, 6) - 4.0) / 14.0, 0, 1)  # soft: the drawn light falls off, so does the mask
    keep = np.zeros_like(m)
    keep[0:1520, 330:765] = 1
    keep[1480:, 200:1000] = 1
    return (m * gaussian_filter(keep, 20))[..., None]


for k, n in (("flash1", "SHD1"),):
    if n in SHD_NAMES:
        _m = _shd_mask(n)
        # the drawn light and shadow at their own level (cold, desaturated like the flash), over D1's flash: the
        # wedge and the cast shadow are the light; the rest of the room gets the usual flash
        shd = np.clip(desat(LIT[n], 0.55) * COLD * 1.15, 0, 255)
        FLASH[k] = _fl * (1 - _m) + np.maximum(shd, _fl * 0.6) * _m
        SHADOW_ON[k] = None
for k in ("flash1",):  # the gap lit in the shadow flash
    FLASH[k] = FLASH[k] * (1 - _slit) + GAP_LIGHT
# the eye flash: D1 lit; her eye (EG1's gap region) ONLY on the flash's bright frames (level >= 0.9: 4 frames of the
# 2-pulse pattern), an instant (Sourabh)
FLASH["eye"] = flash_lit(LIT["D1"], 40.0)
EYE_C, MOUTH_C = (795.0, 693.0), (798.0, 738.0)  # in EG1 (D1 px)
FLASH["eye_g"] = FLASH["eye"]
if "EG1" in EYE_NAMES:
    _m = _region("EG1", GAP_BOX)
    _eg = flash_lit(LIT["D1"] * (1 - _m) + LIT["EG1"] * _m, 40.0)
    # QA v11.7 #3: the face graded to the lit wall's level (median about 75), only the milky eye stays bright; the
    # mouth darkened so no teeth read
    _wall = np.median(lum(FLASH["eye"])[400:900, 400:700])
    _face = _m[..., 0] > 0.3
    _med = np.median(lum(_eg)[_face]) if _face.any() else 1.0
    _k = np.clip(max(_wall, 60.0) / max(_med, 1.0), 0.2, 1.0)
    _ey = np.exp(-(((_xx - EYE_C[0]) / 11.0) ** 2 + ((_yy - EYE_C[1]) / 9.0) ** 2))[..., None]
    _mo = np.exp(-(((_xx - MOUTH_C[0]) / 13.0) ** 2 + ((_yy - MOUTH_C[1]) / 15.0) ** 2))[..., None]
    _g = (_k * 0.55) * (1 - _ey) + 1.7 * _ey  # v12: her face mostly shadow; only the milky eye reads
    _g = _g * (1 - 0.7 * _mo)
    FLASH["eye_g"] = FLASH["eye"] * (1 - _m) + _eg * _g * _m

# ---------------------------------------------------------------- morning plates: day, the phone's lit screen
for n in MORNING:
    PLATE[n] = day_soft(LIT[n])
SCREEN_Y = {"Y1": [(82, 1403), (210, 1386), (322, 1562), (185, 1588)],
            "Y2": [(82, 1418), (208, 1405), (325, 1572), (190, 1605)]}


def _call_screen(w=300, h=640):
    """our own simple incoming-call screen (no app's look): a dark gradient, a small grey avatar circle, two bars
    standing in for a name, the green and red buttons; nothing readable at the phone's size on the pillow"""
    from PIL import ImageDraw
    im = Image.new("RGB", (w, h))
    g = np.linspace(0, 1, h)[:, None, None]
    arr = (np.array([30.0, 44.0, 70.0]) * (1 - g) + np.array([12.0, 14.0, 22.0]) * g) * np.ones((1, w, 1))
    im = Image.fromarray(arr.astype(np.uint8))
    d = ImageDraw.Draw(im)
    d.ellipse([w / 2 - 46, 120, w / 2 + 46, 212], fill=(150, 156, 170))
    d.rounded_rectangle([w / 2 - 80, 240, w / 2 + 80, 262], radius=10, fill=(210, 215, 225))
    d.rounded_rectangle([w / 2 - 54, 278, w / 2 + 54, 292], radius=7, fill=(120, 126, 140))
    d.ellipse([46, h - 150, 126, h - 70], fill=(220, 60, 55))
    d.ellipse([w - 126, h - 150, w - 46, h - 70], fill=(70, 200, 100))
    return im


CALL_UI = _call_screen()


def _lit_phone(plate, quad):
    """the phone ringing on the pillow: its screen (the dark pixels inside the quad, so his fingers stay) lit a cold
    white, a soft glow on the pillow around it"""
    from PIL import ImageDraw
    h, w = plate.shape[:2]
    m = Image.new("L", (w, h), 0)
    ImageDraw.Draw(m).polygon(quad, fill=255)
    m = np.asarray(m).astype(np.float32) / 255.0 * (lum(plate) < 95)
    m = gaussian_filter(m, 1.5)
    glow = gaussian_filter(m, 28)[..., None]
    # QA v11.6 #6: a faint incoming-call screen, not a flat slab; the pillow glow lifted; fingertips tinted
    from PIL import Image as _I
    co = UI._coeffs([tuple(p) for p in quad], [(0, 0), (CALL_UI.size[0], 0), (CALL_UI.size[0], CALL_UI.size[1]), (0, CALL_UI.size[1])])
    scr = np.asarray(CALL_UI.transform((w, h), _I.PERSPECTIVE, co, resample=_I.BICUBIC)).astype(np.float32)
    scr = scr * 1.25 + 18.0  # a lit screen
    out = plate * (1 - 0.95 * m[..., None]) + scr * 0.95 * m[..., None]
    near = gaussian_filter(m, 40)[..., None]
    out = out + glow * np.array([70.0, 80.0, 95.0]) + near * np.array([14.0, 16.0, 20.0])
    return np.clip(out, 0, 255)


for n in ("YA", "YB", "YC", "Y1"):
    PLATE[n + "g"] = _lit_phone(PLATE[WAKE.get(n, n)], SCREEN_Y["Y1"])
PLATE["Y2g"] = _lit_phone(PLATE["Y2"], SCREEN_Y["Y2"])
for n in ("YA", "YB", "YC"):
    PLATE[n] = PLATE[WAKE[n]]

SCREEN = UI.find_screen(Image.fromarray(LIT["PV"].round().astype(np.uint8)), PV_SEED)
_q0 = np.array(SCREEN, float)
_ux = (_q0[1] - _q0[0] + _q0[2] - _q0[3]); _ux /= np.linalg.norm(_ux)
_uy = (_q0[3] - _q0[0] + _q0[2] - _q0[1]); _uy /= np.linalg.norm(_uy)
_sx, _sy = np.array([-1, 1, 1, -1])[:, None], np.array([-1, -1, 1, 1])[:, None]
_gy = np.array([8.0, 8.0, 22.0, 22.0])[:, None]
SCREEN = [tuple(p) for p in _q0 + _sx * _ux * 19.0 + _sy * _uy * _gy]
_pv = Image.fromarray(PLATE["PV"].round().astype(np.uint8))
PLATE["PV"] = np.asarray(UI.place(_pv, UI.call_log(highlight=0.0), SCREEN)).astype(np.float32)
PLATE["PVh"] = np.asarray(UI.place(_pv, UI.call_log(highlight=0.85), SCREEN)).astype(np.float32)
_q = np.array(SCREEN, float)
_u, _v = 0.5, UI.ROW_Y["Nani"]
NANI_P = tuple((1 - _v) * ((1 - _u) * _q[0] + _u * _q[1]) + _v * ((1 - _u) * _q[3] + _u * _q[2]))

PIM = {k: Image.fromarray(np.clip(v, 0, 255).round().astype(np.uint8)) for k, v in PLATE.items()}
FIM = {k: Image.fromarray(np.clip(v, 0, 255).round().astype(np.uint8)) for k, v in FLASH.items()}
SHD_FLASH = {k for k, v in SHADOW_ON.items() if v is None}
SIM = {}  # the shadow masks in frame space are made per frame by view(); kept here as PIL images
for _k, _v in SHADOW_ON.items():
    if _v is not None:
        SIM[_k + "_im"] = Image.fromarray((np.clip(_v, 0, 1) * 255).astype(np.uint8))

yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
_r2 = ((xx - W / 2) / (W / 2)) ** 2 * 0.55 + ((yy - H / 2) / (H / 2)) ** 2 * 0.45
VIG = (1.0 - 0.36 * np.clip(_r2, 0, 1.6))[..., None]
VIG_DAY = (1.0 - 0.12 * np.clip(_r2, 0, 1.6))[..., None]

# ---------------------------------------------------------------- the night camera: one continuous path on D1
from scipy.interpolate import PchipInterpolator  # noqa: E402
DN = cues.DN
KEYS = [  # (t, zoom, cx, cy) in D1 px
    (0.0, 1.000, 760, 1000), (1.4, 1.015, 765, 1000), (2.2, 1.025, 745, 990),
    (2.9, 1.045, 690, 965),    # a slight pan and tilt toward the curtain (the gust)
    (3.55, 1.060, 855, 1005),  # back to the door and the wall right of it, before the first flash
    (4.9, 1.075, 860, 1012),
    (5.9 + DN, 1.085, 845, 1015),   # the footsteps: the camera holds on the door and creeps toward the gap
    (8.6 + DN, 1.160, 800, 1050),
    (9.1 + DN, 1.220, 805, 980),    # the clink: then a slow eased zoom to very close on the gap
    (C["eye"], 2.35, 798, 720),
    (C["cut"], 2.62, 798, 712),  # QA s8-v5: the zoom keeps creeping to the cut under the bell
]
_kt = [k[0] for k in KEYS]
CAM = [PchipInterpolator(_kt, [k[i] for k in KEYS]) for i in (1, 2, 3)]
JOLT = {0: (2, -1), 1: (-1, 1)}      # the first bell burst
JOLT_YC = {0: (3, -2), 1: (-2, 1)}   # YC: eyes snapping open


def cam(t, name):
    if name in ("D0", "D1"):
        z, cx, cy = (float(f(min(t, C["cut"]))) for f in CAM)
        pass  # v12: no punch-in (already very close); the bell's jolt only
        return z, cx, cy
    if name in ("PV", "PVh"):
        sc = np.mean(SCREEN, 0)
        u = ease_io((t - C["pv_push"]) / 0.9)
        hold = max(0.0, t - C["pv_push"] - 0.9) / (C["y4"] - C["pv_push"] - 0.9)
        z = 1.40 + 0.02 * min(1.0, (t - C["pv"]) / 0.6) + (1.85 - 1.42) * u + 0.04 * hold
        cxy = sc + (np.array(NANI_P) - sc) * u
        return z, float(cxy[0]), float(cxy[1])
    if name in ("YA", "YB", "YC", "Y1"):  # one slow push across the wake (the same drawing, face edits)
        u = (t - C["cut"]) / (C["y2"] - C["cut"])
        return 1.0 + 0.03 * u, 607.5, 1080.0
    start = {"Y2": C["y2"], "Y3": C["y3"], "Y4": C["y4"]}[name]
    nxt = {"Y2": C["y3"], "Y3": C["pv"], "Y4": C["end"]}[name]
    u = (t - start) / (nxt - start)
    return 1.0 + 0.035 * ease_io(u), 607.5, 1080.0


def view(name, im, z, cx, cy):
    s, tx, ty = REG.get(name, [1.0, 0.0, 0.0])
    sc = S0 * z
    hw, hh = W / sc / 2, H / sc / 2
    cx = min(max(cx, hw), im.size[0] - hw)
    cy = min(max(cy, hh), im.size[1] - hh)
    # frame -> reference q -> drawing p = (q - c - t) / s + c (registration about the drawing's centre)
    c0x, c0y = PN.PW / 2, PN.PH / 2
    a = 1 / (sc * s)
    bx = ((cx - W / 2 / sc) - c0x - tx) / s + c0x
    by = ((cy - H / 2 / sc) - c0y - ty) / s + c0y
    return np.asarray(im.transform((W, H), Image.AFFINE, (a, 0, bx, 0, a, by), resample=Image.BICUBIC)).astype(np.float32)



# v12c (Sourabh): her visible time doubled (about 1.3 s), only in lightning light: a pulse (0.4 s), a short dip
# (2 frames, she is gone), a second held pulse (0.7 s), then the decay
EYE_SOFT = ([0.8, 0.77, 0.74, 0.71, 0.68, 0.65, 0.62, 0.6, 0.58, 0.56, 0.54, 0.52] + [0.12, 0.1]
            + [0.72] * 4 + [0.7] * 6 + [0.66] * 6 + [0.6] * 5
            + [0.5, 0.42, 0.34, 0.27, 0.21, 0.15, 0.1, 0.05])
PATTERN = {"flash1": cues.FLASH1, "eye": EYE_SOFT}  # v12: one soft flash (no hard pulses), her face on it at once


def after_dark(t):
    """(v12c, QA s8-v5: the eye flash ends at the room's level: no dip below it, no brightening after)"""
    if t >= C["eye"]:
        return 1.0
    return _after_dark(t)


def _after_dark(t):
    """the eye adjusting after a flash: QA v11.6 #4, eased in over the flash's last 3 frames, then back over 0.5 s"""
    for cue, pat in PATTERN.items():
        e = C[cue] + len(pat) / FPS
        if e - 3 / FPS <= t < e:
            return 1.0 - 0.22 * (t - (e - 3 / FPS)) / (3 / FPS)
        if e <= t < e + cues.AFTER_DARK:
            return 0.78 + 0.22 * (t - e) / cues.AFTER_DARK
    return 1.0


def night_plate_at(t):
    """(plate, next plate, mix): the curtain states dissolve over 4 frames (QA v11.6 #3, region only)"""
    if t < C["d1"]:
        return "D0", None, 0.0
    if t >= C["eye"] + len(cues.FLASH_EYE) / FPS:
        return "D1e", None, 0.0
    if t >= C["clink"]:
        return "D1h", None, 0.0
    seq = [("D1" + n) if (n and n in CURTAIN_NAMES) else "D1" for _, n in CURTAIN_SEQ]
    cur, k = "D1", 0.0
    for i, (t0, _) in enumerate(CURTAIN_SEQ):
        if t >= t0:
            prev = seq[i - 1] if i else "D1"
            u = (t - t0) / (4 / FPS)
            if u < 1.0:
                return prev, seq[i], u
            cur = seq[i]
    return cur, None, 0.0


def frame_at(t):
    cue, name, mode = cues.segment_at(t)
    z, cx, cy = cam(t, name)
    if mode != "day":
        key, key2, u = night_plate_at(t)
        j = JOLT.get(round((t - C["light_up"]) * FPS)) if t >= C["light_up"] else None
        if j:
            cx, cy = cx - j[0] / (S0 * z), cy - j[1] / (S0 * z)
        f = view("D1", PIM[key], z, cx, cy)
        if key2:
            f = f + (view("D1", PIM[key2], z, cx, cy) - f) * u
        if mode in PATTERN:
            n = round((t - C[cue]) * FPS)
            pat = PATTERN[mode]
            lvl = pat[n] if 0 <= n < len(pat) else 0.0
            if lvl > 0:
                # v11.9: her eye is in every lit frame of the eye flash (it fades with the light), dark on the off frames
                lit = view("D1", FIM["eye_g" if (mode == "eye" and lvl >= 0.2) else mode], z, cx, cy)
                if lvl > 1.0 and mode not in SHD_FLASH:  # the drawn SHD light is not pushed past its drawn level
                    lit = np.clip(lit * (1.0 + (lvl - 1.0) * COLD), 0, 255)
                add = np.maximum(lit - f, 0) * min(lvl, 1.0)  # light only adds: nothing goes below the unlit room
                sh = SHADOW_ON.get(mode)
                if sh is not None:  # QA v11.6 #1: the shadow is a hole in the flash's light, never below the room
                    mk = view("D1", SIM[mode + "_im"].convert("RGB"), z, cx, cy)[..., :1] / 255.0
                    add = add * (1 - 0.92 * mk)
                f = f + add
        f = FLOOR + (f - FLOOR) * after_dark(t)
        return f * VIG + FLOOR * 0.25 * (1 - VIG)
    glow = float(np.clip(1 - (t - C["ring_stop"]) / (3 / FPS), 0, 1))  # the screen fades off over 3 frames
    if name == "YC":
        j = JOLT_YC.get(round((t - C["yc"]) * FPS))
        if j:
            cx, cy = cx - j[0] / (S0 * z), cy - j[1] / (S0 * z)
    if glow > 0 and name in ("YA", "YB", "YC", "Y1", "Y2"):
        f = view(name, PIM[name + "g"], z, cx, cy)
        if glow < 1:
            f = view(name, PIM[name], z, cx, cy) * (1 - glow) + f * glow
    else:
        f = view(name, PIM[name], z, cx, cy)
    if name == "PV":
        k = min(1.0, max(0.0, (t - C["pv_push"]) / 0.5))
        if k > 0:
            f = f + (view("PV", PIM["PVh"], z, cx, cy) - f) * k
    return f * VIG_DAY


def finish(f, fi):
    rng = np.random.default_rng(1120_000 + fi)
    sd = 2.6 if fi / FPS >= C["cut"] else 4.0
    return np.clip(f + rng.normal(0, sd, (H, W)).astype(np.float32)[..., None], 0, 255).astype(np.uint8)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--frames")
    args = ap.parse_args()
    OUT.mkdir(exist_ok=True)
    if args.frames:
        d = OUT / "frames" / "v12"
        d.mkdir(parents=True, exist_ok=True)
        for ts in args.frames.split(","):
            fi = round(float(ts) * FPS) if "." in ts else int(ts)
            Image.fromarray(finish(frame_at(fi / FPS), fi)).save(d / f"f{fi:04d}.png")
        return
    n = round(C["end"] * FPS)
    dst = OUT / f"hook-test-{cues.VERSION}c-picture.mp4"
    ff = subprocess.Popen(
        ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
         "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-tune", "grain",
         "-pix_fmt", "yuv420p", "-r", str(FPS), str(dst)], stdin=subprocess.PIPE)
    for fi in range(n):
        ff.stdin.write(finish(frame_at(fi / FPS), fi).tobytes())
        if fi % 90 == 0:
            print(f"frame {fi}/{n}", flush=True)
    ff.stdin.close()
    ff.wait()
    print("wrote", dst)


if __name__ == "__main__":
    main()

