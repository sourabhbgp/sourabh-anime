"""Render the hook v11.6 picture (1080x1920, 30 fps) on the cues_v116.py clock.
Sourabh (v11.5): the night must stay the SAME frame. The night is ONE drawing, D1 (D0 for the shut door at the start, the
same camera; D1's slit is the night's only drawing change). Every beat is a camera move on D1 (slow pushes, a drift
toward the curtain, back to the door, a creep to the gap, a punch-in on the bell) plus light and small composited
regions: the curtain region from CB1..CB3 (curtain-only edits of D1, when drawn), the shadows extracted from SH1/SH2
(their darkness against SH3, the empty frame) laid on D1's lightning-lit version only (they exist only in the flash),
SH4's hair strands moved into D1's gap (from 6.8, in the dark). Morning: YA (asleep) -> YB -> YC (jolt) -> Y1, face
edits of Y1 (Y1 stands in until drawn), the phone's screen lit on the pillow while it rings, until Y2.
Grade as v11.5 (night: floor luma about 6.5, teal-grey, decor crushed, vignette, grain 4; the door's reads lifted).
  .venv-parler/bin/python projects/everyday-ai-nani-ghost-hi/hook-test/v11/render_v116.py [--frames 0,42,1.5]
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).parent))
import cues_v116 as cues  # noqa: E402
import panels_v115 as PN  # noqa: E402
import ui_v112 as UI  # noqa: E402

C, FPS = cues.C, cues.FPS
OUT = cues.P / "out"
W, H = 1080, 1920
S0 = H / PN.PH
REG = json.loads((Path(__file__).parent / "register_v116.json").read_text())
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


SHADOW = {"flash1": _shadow("SH1"), "flash2": _shadow("SH2")}

# ---------------------------------------------------------------- SH4's hair, moved into D1's gap
# In SH4 the strands hang in the slit at x 670 to 730; D1's slit sits 110 px to the right (its leaf is drawn turned less).
HAIR_BOX, HAIR_DX = (668, 1110, 734, 1500), 110


def _with_hair(base):
    x0, y0, x1, y1 = HAIR_BOX
    a4, a3 = LIT["SH4"][y0:y1, x0:x1], LIT["SH3"][y0:y1, x0:x1]
    m = np.clip((lum(a4) - lum(a3) - 5.0) / 12.0, 0, 1)
    m = gaussian_filter(m, 0.8)[..., None]
    out = base.copy()
    out[y0:y1, x0 + HAIR_DX:x1 + HAIR_DX] = out[y0:y1, x0 + HAIR_DX:x1 + HAIR_DX] * (1 - m) + a4 * m
    return out


# ---------------------------------------------------------------- the curtain region (CB1..CB3 onto D1, when drawn)
def _curtain(n):
    d = np.abs(LIT[n] - LIT["D1"]).max(2)
    m = gaussian_filter((gaussian_filter(d, 3) > 10).astype(np.float32), 8)
    m = np.clip(m * 1.6, 0, 1)
    h, w = m.shape
    m[:, 700:] = 0  # the curtain and window are on the left: nothing outside them may change
    return LIT["D1"] * (1 - m[..., None]) + LIT[n] * 0.92 * m[..., None]  # the drawn curtain is a touch brighter than D1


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


NLIT = {"D0": LIT["D0"], "D1": LIT["D1"], "D1h": _with_hair(LIT["D1"])}
for n in CURTAIN_NAMES:
    NLIT["D1" + n] = _curtain(n)
PLATE = {k: _night_plate(v) for k, v in NLIT.items()}
_fl = flash_lit(LIT["D1"], 46.0)
FLASH = {"flash1": _fl * (1 - 0.85 * SHADOW["flash1"][..., None]),
         "flash2": _fl * (1 - 0.88 * SHADOW["flash2"][..., None]),
         "flash3": flash_lit(LIT["D1"], 34.0)}

# ---------------------------------------------------------------- morning plates: day, the phone's lit screen
for n in MORNING:
    PLATE[n] = day_soft(LIT[n])
SCREEN_Y = {"Y1": [(82, 1403), (210, 1386), (322, 1562), (185, 1588)],
            "Y2": [(82, 1418), (208, 1405), (325, 1572), (190, 1605)]}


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
    out = plate * (1 - 0.9 * m[..., None]) + np.array([214.0, 230.0, 255.0]) * 0.9 * m[..., None]
    return np.clip(out + glow * np.array([70.0, 80.0, 95.0]), 0, 255)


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

yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
_r2 = ((xx - W / 2) / (W / 2)) ** 2 * 0.55 + ((yy - H / 2) / (H / 2)) ** 2 * 0.45
VIG = (1.0 - 0.36 * np.clip(_r2, 0, 1.6))[..., None]
VIG_DAY = (1.0 - 0.12 * np.clip(_r2, 0, 1.6))[..., None]

# ---------------------------------------------------------------- the night camera: one continuous path on D1
from scipy.interpolate import PchipInterpolator  # noqa: E402
KEYS = [  # (t, zoom, cx, cy) in D1 px
    (0.0, 1.000, 760, 1000), (1.4, 1.015, 765, 1000), (2.2, 1.025, 745, 990),
    (2.9, 1.045, 690, 965),    # a slight pan and tilt toward the curtain (the gust)
    (3.55, 1.060, 855, 1005),  # back to the door and the wall right of it, before the first flash
    (5.0, 1.075, 865, 1010), (5.6, 1.080, 862, 1012),
    (6.8, 1.100, 815, 1030), (7.3, 1.110, 805, 1040),
    (11.3, 1.250, 800, 1075),  # the creep toward the gap through the silence and the bell
]
_kt = [k[0] for k in KEYS]
CAM = [PchipInterpolator(_kt, [k[i] for k in KEYS]) for i in (1, 2, 3)]
JOLT = {0: (2, -1), 1: (-1, 1)}      # the first bell burst
JOLT_YC = {0: (3, -2), 1: (-2, 1)}   # YC: eyes snapping open


def cam(t, name):
    if name in ("D0", "D1"):
        z, cx, cy = (float(f(min(t, C["cut"]))) for f in CAM)
        if t >= C["light_up"]:  # the bell lands on a punch-in (a cut to a 1.15x tighter frame on the gap)
            z *= 1.15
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



PATTERN = {"flash1": cues.FLASH1, "flash2": cues.FLASH2, "flash3": cues.FLASH3}


def after_dark(t):
    for cue, pat in PATTERN.items():
        e = C[cue] + len(pat) / FPS
        if e <= t < e + cues.AFTER_DARK:
            return 0.78 + 0.22 * (t - e) / cues.AFTER_DARK
    return 1.0


def night_plate_at(t):
    if t < C["d1"]:
        return "D0"
    if t >= C["sh4"]:
        return "D1h"
    for t0, n in reversed(CURTAIN_SEQ):
        if t >= t0:
            return ("D1" + n) if (n and n in CURTAIN_NAMES) else "D1"
    return "D1"


def frame_at(t):
    cue, name, mode = cues.segment_at(t)
    z, cx, cy = cam(t, name)
    if mode != "day":
        key = night_plate_at(t)
        j = JOLT.get(round((t - C["light_up"]) * FPS)) if t >= C["light_up"] else None
        if j:
            cx, cy = cx - j[0] / (S0 * z), cy - j[1] / (S0 * z)
        f = view("D1", PIM[key], z, cx, cy)
        if mode in PATTERN:
            n = round((t - C[cue]) * FPS)
            pat = PATTERN[mode]
            lvl = pat[n] if 0 <= n < len(pat) else 0.0
            if lvl > 0:
                lit = view("D1", FIM[mode], z, cx, cy)
                if lvl > 1.0:
                    lit = np.clip(lit * (1.0 + (lvl - 1.0) * COLD), 0, 255)
                f = f + (lit - f) * min(lvl, 1.0)
        f = FLOOR + (f - FLOOR) * after_dark(t)
        return f * VIG + FLOOR * 0.25 * (1 - VIG)
    ringing = t < C["ring_stop"]
    key = name + ("g" if ringing and name in ("YA", "YB", "YC", "Y1", "Y2") else "")
    if name == "YC":
        j = JOLT_YC.get(round((t - C["yc"]) * FPS))
        if j:
            cx, cy = cx - j[0] / (S0 * z), cy - j[1] / (S0 * z)
    f = view(name, PIM[key], z, cx, cy)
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
        d = OUT / "frames" / "v116"
        d.mkdir(parents=True, exist_ok=True)
        for ts in args.frames.split(","):
            fi = round(float(ts) * FPS) if "." in ts else int(ts)
            Image.fromarray(finish(frame_at(fi / FPS), fi)).save(d / f"f{fi:04d}.png")
        return
    n = round(C["end"] * FPS)
    dst = OUT / f"hook-test-{cues.VERSION}-picture.mp4"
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

