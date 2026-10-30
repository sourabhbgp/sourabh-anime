"""Render the hook v11.5 picture (= v11.4's; only the sound changed) (1080x1920, 30 fps) on the cues_v115.py clock: render_v113.py plus the QA v11.3 fixes
(D1's two-panel door detail on the SH leaf, SH framed so the claw clears the icons, the reads lifted in the dark, the
bell punch-in, the PV bottom strip; earlier: the SH set, the younger Beta Y1..Y4, the call log on PV).
Rules: every drawing change is a hard cut; camera moves are slow pushes on one drawing (whole-frame scale + shift);
lightning = the drawn panel brightened cold and hard in pulses; the dark frames are the same panel graded down.
Grade (critic section 4): blacks luma 6 to 8, mids about 18 to 22, saturation 0.6 toward teal-grey, decor crushed,
vignette (corners about -0.6 stop), grain 4; after a flash the dark comes back a little darker for 0.5 s. The
morning: light and natural. Nani never appears (only her shadow, in the flashes of SH1 and SH2).
  .venv-parler/bin/python projects/everyday-ai-nani-ghost-hi/hook-test/v11/render_v115.py
  .venv-parler/bin/python projects/everyday-ai-nani-ghost-hi/hook-test/v11/render_v115.py --frames 0,42,1.5
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).parent))
import cues_v115 as cues  # noqa: E402
import panels_v115 as PN  # noqa: E402
import ui_v112 as UI  # noqa: E402

C, FPS = cues.C, cues.FPS
OUT = cues.P / "out"
W, H = 1080, 1920
S0 = H / PN.PH
REG = json.loads((Path(__file__).parent / "register_v115.json").read_text())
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


NAMES = ["D0", "D1", "W1", "SH1", "SH2", "SH3", "SH4", "Y1", "Y2", "Y3", "Y4", "PV"]
LIT = {n: PN.load(n) for n in NAMES}
# QA v11.3 #1: D0/D1 draw a two-panel door, the SH set a flat slab. D1's leaf detail (its own light / a 20 px blur of
# it: the panel mouldings, as a ratio) is mapped in perspective onto the SH leaf, the handle and the leaf edges left
# out; the SH plates are registered within 4 px, so one mapping serves all four, lit and dark alike.
D1_LEAF = [(850, 424), (1180, 490), (1180, 1500), (850, 1600)]  # TL, TR, BR, BL of the leaf face (drawing px)
SH_LEAF = [(740, 430), (1000, 484), (1000, 1530), (740, 1610)]
D1_HANDLE = (845, 950, 965, 1115)


def _door_detail():
    from scipy.ndimage import gaussian_filter
    L = lum(LIT["D1"])
    r = np.clip(L / np.maximum(gaussian_filter(L, 20), 1e-3), 0.6, 1.5)
    x0, y0, x1, y1 = D1_HANDLE
    r[y0:y1, x0:x1] = 1.0
    m = Image.new("L", (LIT["D1"].shape[1], LIT["D1"].shape[0]), 0)
    from PIL import ImageDraw, ImageFilter
    c = np.mean(D1_LEAF, 0)
    ImageDraw.Draw(m).polygon([tuple(c + (np.array(p) - c) * 0.94) for p in D1_LEAF], fill=255)
    m = np.asarray(m.filter(ImageFilter.GaussianBlur(6))).astype(np.float32) / 255.0
    r = 1.0 + (r - 1.0) * m
    co = UI._coeffs(SH_LEAF, D1_LEAF)  # output (SH) px -> input (D1) px
    rim = Image.fromarray(((r - 0.5) * 200).clip(0, 255).astype(np.uint8))
    w, h = LIT["SH3"].shape[1], LIT["SH3"].shape[0]
    rw = np.asarray(rim.transform((w, h), Image.PERSPECTIVE, co, resample=Image.BICUBIC, fillcolor=100)).astype(np.float32)
    return rw / 200.0 + 0.5


_DD = _door_detail()
for n in ("SH1", "SH2", "SH3", "SH4"):
    LIT[n] = np.clip(LIT[n] * _DD[..., None], 0, 255)
PLATE = {n: night(LIT[n]) for n in ("D0", "D1", "SH1", "SH2", "SH3", "SH4")}
PLATE["W1"] = night(LIT["W1"], 18.0)
for n in ("Y1", "Y2", "Y3", "Y4", "PV"):
    PLATE[n] = day_soft(LIT[n])
# PV (his right hand, matching Y3/Y4): our call-log UI mapped onto the drawn blank screen, grown about 10 px past
# the drawn screen's edge (QA v11.2: no white strip), then a version with the soft highlight on the Nani row
SCREEN = UI.find_screen(Image.fromarray(LIT["PV"].round().astype(np.uint8)), PV_SEED)
_q0 = np.array(SCREEN, float)  # TL, TR, BR, BL: grown outward 19 px across and 6 px along the screen (the drawn
_ux = (_q0[1] - _q0[0] + _q0[2] - _q0[3]); _ux /= np.linalg.norm(_ux)  # screen's light rim has a soft gradient the
_uy = (_q0[3] - _q0[0] + _q0[2] - _q0[1]); _uy /= np.linalg.norm(_uy)  # colour flood stops short of)
_sx, _sy = np.array([-1, 1, 1, -1])[:, None], np.array([-1, -1, 1, 1])[:, None]
_gy = np.array([8.0, 8.0, 22.0, 22.0])[:, None]  # QA v11.3 #4: 8 px at the top, 22 px at the bottom (no grey strip)
SCREEN = [tuple(p) for p in _q0 + _sx * _ux * 19.0 + _sy * _uy * _gy]
_pv = Image.fromarray(PLATE["PV"].round().astype(np.uint8))
PLATE["PV"] = np.asarray(UI.place(_pv, UI.call_log(highlight=0.0), SCREEN)).astype(np.float32)
PLATE["PVh"] = np.asarray(UI.place(_pv, UI.call_log(highlight=0.85), SCREEN)).astype(np.float32)
_q = np.array(SCREEN, float)
_u, _v = 0.5, UI.ROW_Y["Nani"]
NANI_P = tuple((1 - _v) * ((1 - _u) * _q[0] + _u * _q[1]) + _v * ((1 - _u) * _q[3] + _u * _q[2]))
# QA v11.2: no light bar on the floor in the dark frames. Every SH dark plate has its drawn light held down to the
# room's own level (a soft knee at luma 22, max about 26: the slit's light, the floor bar and the moon patch vanish
# into the dark between flashes; the room's mids stay). SH4 keeps its pale hair strands at the gap: only its floor
# (below the door's foot) is held down.
TEAL = np.array([0.62, 1.0, 1.22], np.float32)  # v11.5: the knee's colour is the dark plates' own teal (SH4: R < G < B)


def _knee(a, kn=22.0):
    L = lum(a)[..., None]
    out = a * np.minimum(1.0, (kn + 4.0 * np.tanh((L - kn) / 4.0)) / np.maximum(L, 1e-3))
    # whatever was a light source also loses its colour (no warm patch left on the floor): the room's teal-grey
    m = np.clip((L - min(16.0, kn - 6.0)) / 10.0, 0, 1)
    grey = lum(out)[..., None] * TEAL / lum(TEAL[None, None])[0, 0]
    return out * (1 - m) + grey * m


for n in ("SH1", "SH2", "SH3", "SH4"):  # QA v11.3 #5: the room a little up (mean about 22, was 15)
    PLATE[n] = night(LIT[n], 31.0)
for n in ("SH1", "SH2", "SH3"):  # v11.5 (QA v11.4 #1): the knee at 34, not 22: below it the room keeps its teal
    PLATE[n] = _knee(PLATE[n], 34.0)  # (at 22 the whole room was greyed, and the 6.8 cut to SH4 jumped grey -> blue)
_fm = np.clip((np.arange(PLATE["SH4"].shape[0]) - 1500.0) / 100.0, 0, 1)[:, None, None]
_k4 = _knee(PLATE["SH4"])
_k4 = lum(_k4)[..., None] * TEAL / lum(TEAL[None, None])[0, 0]  # the floor fully teal (no warm cast)
PLATE["SH4"] = PLATE["SH4"] * (1 - _fm) + _k4 * _fm


def _reads(n):
    """QA v11.3 #5: the reads in the dark lifted to luma about 70 to 90 with a soft mask (the door's edges and
    mouldings, the handle, the gap's edge, SH4's hair strands): the drawing's own local highlights inside the door
    area; the rest of the room stays dark"""
    from scipy.ndimage import gaussian_filter
    L = lum(LIT[n])
    hi = L - gaussian_filter(L, 10)
    m = np.clip((hi - 3.0) / 7.0, 0, 1)
    h, w = L.shape
    yy_, xx_ = np.mgrid[0:h, 0:w]
    box = np.clip(np.minimum.reduce([(xx_ - 660) / 40.0, (1060 - xx_) / 40.0, (yy_ - 380) / 40.0, (1700 - yy_) / 40.0]), 0, 1)
    m = gaussian_filter(m * box, 1.2)[..., None]
    target = np.clip(40.0 + L * 1.4, 0, 95)[..., None] * TINT / lum(TINT[None, None])[0, 0]
    return PLATE[n] * (1 - 0.85 * m) + target * 0.85 * m


for n in ("SH1", "SH2", "SH3", "SH4"):
    PLATE[n] = _reads(n)
PIM = {k: Image.fromarray(v.round().astype(np.uint8)) for k, v in PLATE.items()}
FIM = {k: Image.fromarray(flash_lit(LIT[k], m).round().astype(np.uint8)) for k, m in (("SH1", 28.0), ("SH2", 28.0), ("SH3", 22.0))}

yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
_r2 = ((xx - W / 2) / (W / 2)) ** 2 * 0.55 + ((yy - H / 2) / (H / 2)) ** 2 * 0.45
VIG = (1.0 - 0.36 * np.clip(_r2, 0, 1.6) / 1.0)[..., None]  # corners about 0.64 (-0.6 stop)
VIG_DAY = (1.0 - 0.12 * np.clip(_r2, 0, 1.6))[..., None]

SLIT = (740.0, 1000.0)  # the door slit in D1 (drawing px)
GAP = (760.0, 1050.0)   # the gap in the SH set (SH4's hair strands low at its edge)
SH_CX = 1060.0           # QA v11.3 #2: framed into the 220 px extension so SH2's claw ends left of x 920
JOLT = {0: (2, -1), 1: (-1, 1)}  # frames after the first bell burst: the frame jolts 1 to 2 px


def cam(t, name):
    """(zoom, cx, cy) in the drawing's px"""
    if name in ("D0", "D1"):  # one very slow push on the slit
        return 1.0 + 0.012 * t, SLIT[0], SLIT[1]
    if name == "W1":
        u = (t - C["w1"]) / (C["sh3a"] - C["w1"])
        return 1.0 + 0.02 * u, 720.0, 1080.0
    if name.startswith("SH"):
        z0 = 1.0 + 0.012 * t
        if t < C["silence"]:  # the same slow push continues; framed right so the shadow on the wall clears the icons
            return z0, SH_CX, GAP[1]
        # the silence, the whisper and the bell: a creeping push toward the gap, slowly accelerating
        zs = 1.0 + 0.012 * C["silence"]
        u = (t - C["silence"]) / (C["cut"] - C["silence"])
        e = ease_io(min(1.0, u * 1.5))
        z = zs + 0.05 * u + 0.08 * u * u
        if t >= C["light_up"]:  # QA v11.3 #7: the bell lands on a punch-in (a cut to a 1.15x tighter frame on the gap)
            z *= 1.15
        return z, SH_CX + (GAP[0] - SH_CX) * e, GAP[1] + 60 * u
    if name in ("PV", "PVh"):  # 0.6 s on the list, then a slow push onto the Nani row, held creeping to Y4
        sc = np.mean(SCREEN, 0)
        u = ease_io((t - C["pv_push"]) / 0.9)
        hold = max(0.0, t - C["pv_push"] - 0.9) / (C["y4"] - C["pv_push"] - 0.9)
        z = 1.40 + 0.02 * min(1.0, (t - C["pv"]) / 0.6) + (1.85 - 1.42) * u + 0.04 * hold
        cxy = sc + (np.array(NANI_P) - sc) * u
        return z, float(cxy[0]), float(cxy[1])
    start = {"Y1": C["cut"], "Y2": C["y2"], "Y3": C["y3"], "Y4": C["y4"]}[name]  # morning: small slow pushes
    nxt = {"Y1": C["y2"], "Y2": C["y3"], "Y3": C["pv"], "Y4": C["end"]}[name]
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
    """1.0, or a little darker for 0.5 s after a flash's pattern ends (the eye adjusting)"""
    for cue, pat in PATTERN.items():
        e = C[cue] + len(pat) / FPS
        if e <= t < e + cues.AFTER_DARK:
            return 0.78 + 0.22 * (t - e) / cues.AFTER_DARK
    return 1.0


# (v11.2) D2 and D3 were the flash drawings (the bar of light is drawn in them). Inside a flash the dark between pulses is
# their own dark plate with the drawn light clamped (the bar dims to the floor's level, never a second drawing
# blended in: no ghost door); after the flash it is a hard cut back to D1's dark (same door, registered)
BASE = {"SH1": "SH3", "SH2": "SH3"}  # v11.3: inside a flash its own crushed dark, after it SH3's


def frame_at(t):
    cue, name, mode = cues.segment_at(t)
    z, cx, cy = cam(t, name)
    lvl, inside = 0.0, False
    if mode in PATTERN:
        n = round((t - C[cue]) * FPS)
        pat = PATTERN[mode]
        inside = 0 <= n < len(pat)
        lvl = pat[n] if inside else 0.0
    base = name if inside else BASE.get(name, name)
    j = JOLT.get(round((t - C["light_up"]) * FPS)) if name == "SH4" else None
    if j:  # the first bell burst jolts the frame (a whole-frame shift of 1 to 2 px)
        cx, cy = cx - j[0] / (S0 * z), cy - j[1] / (S0 * z)
    f = view(base, PIM[base], z, cx, cy)
    if mode in PATTERN:
        if lvl > 0:
            lit = view(name, FIM[name], z, cx, cy)
            if lvl > 1.0:
                lit = np.clip(lit * (1.0 + (lvl - 1.0) * COLD), 0, 255)
            f = f + (lit - f) * min(lvl, 1.0)
    if name == "PV":  # the soft highlight comes up on the Nani row as the push starts
        k = min(1.0, max(0.0, (t - C["pv_push"]) / 0.5))
        if k > 0:
            f = f + (view("PV", PIM["PVh"], z, cx, cy) - f) * k
    if mode == "day":
        return f * VIG_DAY
    f = FLOOR + (f - FLOOR) * after_dark(t)
    # (v11.3 dimmed SH4 to 0.8 from 7.3: with no picture cut there it read as a one-frame dimming; QA v11.3 #5 wants the
    # dark to read on a phone, so the dimming is gone)
    return f * VIG + FLOOR * 0.25 * (1 - VIG)  # vignette, the corners keep a trace of the floor (never pure black)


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
        d = OUT / "frames" / "v115"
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
