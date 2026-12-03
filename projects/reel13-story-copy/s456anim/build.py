#!/usr/bin/env python3
"""Reel 13 Scenes 4, 5, 6 (the second half), step 2 build (copied from s3anim/build.py): approved plates on the
reference times (timing-s456.json), camera moves, soft dissolves, the agents' drawn motion (shots/<id>/seq.json)
swapped in per frame, and motion design that never warps the drawing:
- classroom (day three, dry, sunny): gold sun shafts through the window bars and dust drifting in them, the ceiling
  fans turning (motionfx.Fan), a slow leaf-dapple breathing of the window light (motionfx light), no rain;
- Scene 5 kitchen before dawn: a near-dark grade, the blue gas flame's light breathing, steam off the tawa;
- the white dissolve into Scene 4, the focus pull at the S6-02 cut and the dolly back (02a dissolves into a zoomed
  02b, which pulls back to the deep wide). No end card (dropped by Sourabh 2026-12-02).
Sound: --mix muxes media/half2/HALF2-mix.wav (the final second-half mix); --guide muxes the voice guide instead.
seq.json entries: {"img": "x.png", "from": t} and optionally "fade": s (crossfade from the previous entry over s).
Usage (repo root): .venv-parler/bin/python projects/reel13-story-copy/s456anim/build.py [name] [--mix | --guide]
                   [--from T --to T]  (writes s456anim/out/<name>.mp4)
                   ... build.py --still T [T ...]  (writes out/still-<T>.png, full frames, for checks)"""
import json
import math
import random
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

Image.MAX_IMAGE_PIXELS = None          # the end wide's 4x upscale is large (our own file)

HERE = Path(__file__).parent
PRJ = HERE.parent
sys.path.insert(0, str(PRJ))
import motionfx as mfx  # noqa: E402  (motion design overlays shared with Scenes 1 to 3)
ROOT = PRJ.parents[1]
T = json.load(open(HERE / "timing-s456.json"))
SHOTS, TOTAL = T["shots"], T["total"]


# ------------------------------------------------------------------ notes 2 and 3 (Sourabh 2026-12-02): the end
# No S6-02 wide. The crying close (61) runs on; from END_T0 the camera pulls back, one eased move, into the approved
# end wide (endwide2/ENDWIDE2-B2.png, drawn whole: note 3 rejected the outpaint). The two pictures are registered on
# his head (END_R0: the 61 framing at the pull's start, as a rectangle on the wide's 941 plate: his eyes and face width
# land on the close's), so the close rides the same camera move and dissolves into the wide early in the pull, while
# the framing still lines up; then the pull carries on to the full wide, which holds with small life (fan, dust, blink).
END_FILE = PRJ / "endwide2/ENDWIDE2-B2.png"
END_T0, END_T1 = 42.60, 47.40            # the pull (4.8 s, eased); the wide holds 47.4-48.5
END_DIS = (42.75, 43.75)                 # the match dissolve, close -> wide
END_PW = 941.0                           # END_R0 is in px of the 941 x 1672 plate
END_R0 = (191.4, 684.6, 225.0, 400.0)    # x, y, w, h (9:16): his eye midpoint 308.5,832.5 -> frame 562,710; k 4.8
END = END_FILE.exists()
if END:
    SHOTS = [dict(s, end=TOTAL) if s["id"] == "61" else s for s in SHOTS if s["id"] not in ("62", "63")]
FPS, W, H = 30, 1080, 1920
BOARD = PRJ / "board/frames"
SHOTDIR, HD = HERE / "shots", HERE / "hd"

# id: zoom start, zoom end, focus x, focus y, dissolve frames INTO this shot (0 = hard cut).
# Optional 6th item: (t_from, t_to) for the move (default: the shot plus 0.2 s each side);
# optional 7th: (focus x end, focus y end) when the focus travels with the move.
MOVE = {
    "41": (1.00, 1.04, 0.55, 0.50, 0),   # two-shot: the reference almost holds; slow drift in between them
    "42": (1.00, 1.05, 0.50, 0.58, 4),   # top view on the gamchha: push on the food as the lid comes off
    "43": (1.00, 1.03, 0.55, 0.50, 4),   # two-shot again: almost still (the bully's sit-back carries it)
    "44": (1.00, 1.05, 0.45, 0.33, 4),   # close over the bully's shoulder: slow push to his face
    "51": (1.00, 1.03, 0.50, 0.55, 6),   # dark, low, counter height: almost still on the hands and the clock
    "52": (1.00, 1.04, 0.32, 0.55, 4),   # her face by the flame: slow push
    "53": (1.00, 1.04, 0.55, 0.58, 4),   # the tawa, the clock beside: slow push, the flip
    "61": (1.36, 1.45, 0.47, 0.57, 6, (30.3, 42.77)),   # 12 s close, framed like the reference (fix 1, VISUAL #1, DRAW): head ~40% of the width, fan out of frame, slow push
    "62": (1.03, 1.00, 0.50, 0.45, 4, (42.6, 44.9)),            # two-shot: starts to pull back (dolly begins 139.9)
    "63": (2.60, 1.00, 0.54, 0.47, 6, (44.6, 47.0), (0.50, 0.50)),  # 02b from close on the pair back to the deep wide
}
# fix 1 (VISUAL #3, TECH #3, #5): 63 starts on the framing fit63.py found (both heads of 02b on 02a's heads at the
# join), dissolves in over 6 frames inside the pull back (was 24 frames, unregistered: four heads), and settles by
# 47.0 so the last wide holds 1.5 s (VISUAL #7). Its plate is upscaled to 2880 wide (sharp at the 2.5 zoom).
_FIT = HERE / "fit63.json"
if _FIT.exists():
    _f = json.load(open(_FIT))
    MOVE["63"] = (_f["z"], 1.00, _f["fx"], _f["fy"], 6, (44.6, 47.0), (0.50, 0.50))
HDW = {"63": 2880}                    # HD width per shot (default 1440)
WHITE_IN = 0.35                       # white dissolve into Scene 4 (ref 96.0-96.25)
WHITE = (226, 224, 218)               # fix 1 (VISUAL #9): the flash peaks at luma ~225, not 248 (join_full.py uses the same)
FOCUS_PULL = ("62", 0.30, 7.0)        # first frames of S6-02 soft (blur radius px at 1080) clearing over 0.30 s
# plate fallback while a shot has no seq.json: (plate, time it takes over, crossfade s)
PLATES = {
    "41": [("S4-01a", 0.0, 0), ("S4-01b", 4.3, 0.3), ("S4-01c", 7.4, 0.4)],
    "42": [("S4-02a", 8.2, 0), ("S4-02b", 8.7, 0.4)],
    "43": [("S4-03a", 10.3, 0), ("S4-03b", 13.05, 0.3)],
    "44": [("S4-04a", 15.37, 0), ("S4-04b", 17.3, 0.3)],
    "51": [("S5-01a", 21.43, 0), ("S5-01b", 22.4, 0.7)],
    "53": [("S5-03a", 26.47, 0), ("S5-03b", 29.2, 0.15), ("S5-03c", 29.6, 0.15)],
    "61": [("S6-01a", 30.5, 0), ("S6-01b", 32.6, 1.5), ("S6-01c", 36.8, 0.25), ("S6-01d", 37.5, 0.25)],
}


# ------------------------------------------------------------------ motion design tables
def _class(seed, fans=(), motes=(), n=0, drift=0.0, light=0.05, side="left"):
    """sunny classroom: no glass rain; the window light breathes like leaves moving in front of the sun"""
    return mfx.Shot(seed=seed, glass=(), rain_alpha=0, far_alpha=0, drops=0, light=light, light_side=side,
                    glass_light=0.0, motes=motes, n_motes=n, fans=fans, drift=drift, wind=(0.05, 0.02))


def _hubcut(lx, ly, rod, collar, btop, bbot, m=5, W=1440.0, H=2561.0):
    """Fan cut polygons that trim the static hub mask back to the drawn rod and bell (HD plate px, 1440 wide).
    On these sunlit warm ceilings motionfx's warm-body hub test takes the ceiling too and grows into a rectangle above
    the housing, which hid a blade swinging to the back (it floated, cut off above the bell). With cut_hub=True the
    ceiling beside the bell and rod is cut from the static mask (and filled), so the blade passes behind the rod."""
    rl, rr = rod
    cy0, cl, cr = collar
    ty, tl, tr = btop
    by, bl, br = bbot
    top, hi = ly - 104, ly - 140
    L = [(lx - 76, top), (lx - 27, top), (lx - 27, hi), (rl - m, hi), (rl - m, cy0 - m), (cl - m, cy0), (tl - m, ty),
         (bl - m, by), (lx - 76, by)]
    R = [(lx + 76, top), (lx + 27, top), (lx + 27, hi), (rr + m, hi), (rr + m, cy0 - m), (cr + m, cy0), (tr + m, ty),
         (br + m, by), (lx + 76, by)]
    return [[(x / W, y / H) for x, y in q] for q in (L, R)]


# hub (fractions of the plate), reach (blade tip distance / plate width); the rod / collar / bell outlines measured on
# the HD plates (axis 977,282 for S4-01*/03*, 960,263 for S6-02a); checked with 12-frame hub sheets (out/p2-fanz2-*)
_CUT4 = _hubcut(977, 282, (966, 977), (210, 959, 985), (217, 948, 996), (262, 936, 1007))
_CUT6 = _hubcut(960, 263, (948, 961), (198, 943, 967), (205, 932, 978), (253, 918, 995))
FANS = {
    "41": [mfx.Fan(hub=(0.665, 0.085), reach=0.24, cut=_CUT4, cut_hub=True)],
    "43": [mfx.Fan(hub=(0.665, 0.085), reach=0.24, cut=_CUT4, cut_hub=True, phase=1.1)],
    # 61: the fan fit fails (the ceiling fill leaves white strokes by the rod, the light blades come out thin; a 12 s
    # close on his face with the fan soft behind): left still
    "62": [mfx.Fan(hub=(0.655, 0.075), reach=0.22, cut=_CUT6, cut_hub=True)],
    # 63 (fix 1, VISUAL #7): the deep wide's fan turns through the pull back and the held last wide (S6-02b open,
    # axis 961,262 on the 1440 HD; bell 203-247, flat housing to 305; blades leave the housing at ~255)
    "63": [mfx.Fan(hub=(961 / 1440, 262 / 2559), reach=0.215, phase=0.6,
                   cut=_hubcut(961, 262, (954, 967), (195, 951, 971), (203, 946, 975), (247, 926, 999), H=2559.0),
                   cut_hub=True)],
}
FX = {
    "41": _class(41, FANS["41"], motes=[(0.05, 0.20, 0.55, 0.62)], n=16),
    "42": _class(42, light=0.06, side="topleft"),
    "43": _class(43, FANS["43"], motes=[(0.05, 0.20, 0.55, 0.62)], n=16),
    "44": _class(44, motes=[(0.02, 0.02, 0.60, 0.40)], n=12, drift=2.0),
    "61": _class(61, (), motes=[(0.02, 0.12, 0.45, 0.55)], n=14, drift=3.0),
    "62": _class(62, FANS["62"], motes=[(0.02, 0.15, 0.40, 0.60)], n=14),
    "63": _class(63, FANS["63"], motes=[(0.05, 0.25, 0.45, 0.70)], n=18),
}
# gold sun shafts in the air through the barred windows: polygon (fractions) where the shafts show, the direction
# the light travels (degrees, 0 = to the right, 90 = straight down), the bar spacing across the shafts (fraction of
# the plate width), strength. Fixed bars (the window does not move); only the strength breathes slowly (leaves).
SUN = {
    "41": dict(poly=[(0.12, 0.06), (0.42, 0.06), (0.80, 0.42), (0.60, 0.50), (0.12, 0.50)], ang=36, period=0.075, k=0.16),
    "43": dict(poly=[(0.12, 0.06), (0.42, 0.06), (0.80, 0.42), (0.60, 0.50), (0.12, 0.50)], ang=36, period=0.075, k=0.16),
    "44": dict(poly=[(0.25, 0.00), (0.75, 0.00), (0.75, 0.22), (0.25, 0.30)], ang=40, period=0.10, k=0.12),
    "61": dict(poly=[(0.20, 0.04), (0.62, 0.04), (0.62, 0.30), (0.20, 0.40)], ang=40, period=0.085, k=0.12),
    "62": dict(poly=[(0.12, 0.10), (0.40, 0.10), (0.80, 0.40), (0.55, 0.47), (0.12, 0.47)], ang=36, period=0.07, k=0.16),
    "63": dict(poly=[(0.10, 0.12), (0.35, 0.12), (0.85, 0.55), (0.60, 0.62), (0.10, 0.62)], ang=34, period=0.055, k=0.16),
}
SUN_COL = np.array([255, 196, 120], np.float32)
# Scene 5: near-dark grade (gain, gamma: > 1 crushes the darks, vignette strength)
GRADE = {"51": (0.80, 1.18, 0.35), "52": (0.82, 1.15, 0.35), "53": (0.82, 1.15, 0.30)}
# the blue gas flame's light: centre, radius (fractions), strength of the breathing
FLAME = {"51": (0.93, 0.33, 0.22, 0.10), "52": (0.85, 0.82, 0.30, 0.12), "53": (0.50, 0.74, 0.30, 0.10)}
# steam rising off the tawa (soft wisps scrolling up, low alpha): (x0, y0, x1, y1, alpha, colour)
STEAM = {
    "52": (0.60, 0.55, 1.00, 0.82, 0.10, (150, 160, 182)),
    "53": (0.38, 0.40, 0.80, 0.62, 0.12, (160, 168, 188)),
}


def ease(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)


def upscale(src, width=1440):
    out = HD / src.parent.name / (src.stem + ("-hd.png" if width == 1440 else f"-hd{width}.png"))
    if out.exists() and out.stat().st_mtime >= src.stat().st_mtime:
        return out
    out.parent.mkdir(parents=True, exist_ok=True)
    tmp = out.parent / src.name
    tmp.write_bytes(src.read_bytes())
    for _ in range(3):
        subprocess.run(["zsh", str(ROOT / "scripts/upscale_art.sh"), str(tmp)], capture_output=True)
        hd = out.parent / (src.stem + "-hd.png")
        if width != 1440 and hd.exists():                # upscale_art.sh writes 1440 wide from its 4x: redo wider
            big = out.parent / (src.stem + "-x4.png")
            subprocess.run([str(Path.home() / "tools/realesrgan/realesrgan-ncnn-vulkan"), "-i", str(tmp), "-o", str(big),
                            "-m", str(Path.home() / "tools/realesrgan/models"), "-n", "realesr-animevideov3", "-s", "4"],
                           capture_output=True)
            im = Image.open(big)
            im.resize((width, round(im.size[1] * width / im.size[0])), Image.LANCZOS).save(out)
            big.unlink(missing_ok=True)
        if out.exists():
            break
    tmp.unlink(missing_ok=True)
    if not out.exists():
        raise SystemExit(f"upscale failed: {src}")
    return out


def plate_path(name):
    return PRJ / f"{name}.png" if "/" in name else BOARD / f"{name}.png"


CACHE = {}


def load(path):
    if path not in CACHE:
        if len(CACHE) > 80:
            CACHE.clear()
        CACHE[path] = Image.open(path).convert("RGB")
    return CACHE[path]


def view(im, z, fx, fy):
    iw, ih = im.size
    cw, ch = iw / z, ih / z
    x = min(max(fx * iw - cw / 2, 0), iw - cw)
    y = min(max(fy * ih - ch / 2, 0), ih - ch)
    return im.resize((W, H), Image.BICUBIC, box=(x, y, x + cw, y + ch))


def seqs():
    out = {}
    for s in SHOTS:
        f = SHOTDIR / s["id"] / "seq.json"
        if f.exists():
            out[s["id"]] = [(upscale(SHOTDIR / s["id"] / e["img"], HDW.get(s["id"], 1440)), e["from"], e.get("fade", 0))
                            for e in sorted(json.load(open(f)), key=lambda e: e["from"])]
    return out


SEQ = {}
PLATE_HD = {}


def base(s, t):
    sid = s["id"]
    if sid in SEQ:
        ent = SEQ[sid]
        k = max([i for i, (_, at, _) in enumerate(ent) if at <= t + 0.5 / FPS] or [0])
        im = load(ent[k][0])
        fade = ent[k][2]
        if fade and k > 0 and t < ent[k][1] + fade:
            im = Image.blend(load(ent[k - 1][0]), im, ease((t - ent[k][1]) / fade))
        return im
    poses = PLATES.get(sid, [(s["plates"][0], s["start"], 0)])
    im = load(PLATE_HD[poses[0][0]])
    for name, at, x in poses[1:]:
        if t >= at:
            nxt = load(PLATE_HD[name])
            im = nxt if not x else Image.blend(im, nxt, ease((t - at) / x))
    return im


def noise1(t, seed):
    """smooth 1-D value noise in -1..1 (sum of incommensurate sines: no loop the eye can catch)"""
    return (math.sin(t * 7.3 + seed) * 0.5 + math.sin(t * 12.1 + seed * 2.1) * 0.3 + math.sin(t * 19.7 + seed * 3.7) * 0.2)


def slow1(t, seed):
    return 0.6 * math.sin(t * 0.9 + seed) + 0.4 * math.sin(t * 1.53 + 2.3 * seed)


SUNMAP = {}


def sun(sid, im, t):
    if sid not in SUN:
        return im
    w, h = im.size
    if (sid, w) not in SUNMAP:
        p = SUN[sid]
        m = Image.new("L", (w, h), 0)
        ImageDraw.Draw(m).polygon([(x * w, y * h) for x, y in p["poly"]], fill=255)
        m = np.asarray(m.filter(ImageFilter.GaussianBlur(w * 0.05)), np.float32) / 255
        a = math.radians(p["ang"])
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
        u = (xx * math.cos(a) + yy * math.sin(a)) / w          # along the light
        v = (-xx * math.sin(a) + yy * math.cos(a)) / w         # across the shafts
        bars = (0.5 + 0.5 * np.cos(2 * math.pi * v / p["period"])) ** 2.5   # bright shafts between the bar shadows
        soft = 0.75 + 0.25 * np.cos(2 * math.pi * v / (p["period"] * 3.7) + 1.1)  # uneven shafts (dust, glass)
        x0 = min(x for x, _ in p["poly"])
        fall = np.clip(1.0 - np.clip(xx / w - x0, 0, None) * 1.1, 0.30, 1)   # strongest by the window
        SUNMAP[(sid, w)] = (m * bars * soft * fall)[..., None]
    k = SUN[sid]["k"] * (0.88 + 0.12 * slow1(t, int(sid) * 0.7))
    arr = np.asarray(im, np.float32)
    beam = SUNMAP[(sid, w)] * k
    out = 255 - (255 - arr) * (1 - beam * SUN_COL / 255)    # screen blend: light added, never darkens
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))


# Scene 5: the plates' window (left edge) was drawn with rain; day three is dry. A grey opening on the bright blue
# glass only removes the thin bright streaks and keeps the bars and the leaf shadows (box in plate fractions).
DRY = {"51": (0.0, 0.10, 0.14, 0.44), "52": (0.0, 0.08, 0.15, 0.42), "53": (0.0, 0.10, 0.15, 0.40)}


def dry(sid, im):
    if sid not in DRY:
        return im
    from scipy import ndimage
    w, h = im.size
    x0, y0, x1, y1 = (int(v * s) for v, s in zip(DRY[sid], (w, h, w, h)))
    a = np.asarray(im, np.float32)
    reg = a[y0:y1, x0:x1]
    opened = np.dstack([ndimage.grey_opening(reg[..., c], size=(9, 9)) for c in range(3)])
    opened = np.dstack([ndimage.uniform_filter(opened[..., c], 3) for c in range(3)])
    glass = ((reg[..., 2] > reg[..., 0] + 25) & (reg[..., 2] > 50)).astype(np.float32)
    glass = ndimage.gaussian_filter(ndimage.binary_dilation(glass > 0, iterations=2).astype(np.float32), 1.5)[..., None]
    out = a.copy()
    out[y0:y1, x0:x1] = reg * (1 - glass) + np.minimum(reg, opened) * glass
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))


GMAP = {}


def grade(sid, im):
    if sid not in GRADE:
        return im
    gain, gamma, vig = GRADE[sid]
    w, h = im.size
    if (sid, w) not in GMAP:
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
        d = np.sqrt(((xx / w - 0.5) / 0.75) ** 2 + ((yy / h - 0.5) / 0.75) ** 2)
        GMAP[(sid, w)] = (1 - vig * np.clip(d, 0, 1) ** 2)[..., None]
    a = np.asarray(im, np.float32) / 255
    a = (a ** gamma) * gain * GMAP[(sid, w)]
    return Image.fromarray(np.clip(a * 255, 0, 255).astype(np.uint8))


RADIAL = {}


def flame(sid, im, t):
    if sid not in FLAME:
        return im
    w, h = im.size
    cx, cy, rad, amp = FLAME[sid]
    if (sid, w) not in RADIAL:
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
        d = np.sqrt(((xx - cx * w) / (rad * w)) ** 2 + ((yy - cy * h) / (rad * w)) ** 2)
        RADIAL[(sid, w)] = (np.clip(1 - d, 0, 1) ** 1.5)[..., None]
    gain = 1 + amp * (0.5 + 0.5 * noise1(t, int(sid) * 1.3))
    tint = np.array([0.92, 0.97, 1.10], np.float32)           # the gas flame's light is blue
    m = 1 + (gain * tint - 1) * RADIAL[(sid, w)]
    return Image.fromarray(np.clip(np.asarray(im, np.float32) * m, 0, 255).astype(np.uint8))


STEAM_TILE = {}


def steam(sid, im, t):
    if sid not in STEAM:
        return im
    w, h = im.size
    x0, y0, x1, y1, k, col = STEAM[sid]
    bw, bh = int((x1 - x0) * w), int((y1 - y0) * h)
    if (sid, w) not in STEAM_TILE:
        rng = random.Random(7 + int(sid))
        tile = Image.new("L", (bw, bh * 2), 0)
        d = ImageDraw.Draw(tile)
        for _ in range(26):
            y = rng.uniform(0, bh * 2)
            x = bw / 2 + math.sin(y / bh * 5.0 + rng.uniform(-1, 1)) * bw * 0.22
            r = rng.uniform(0.06, 0.14) * bw
            d.ellipse([x - r, y - r * 1.6, x + r, y + r * 1.6], fill=rng.randint(90, 200))
        tile = tile.filter(ImageFilter.GaussianBlur(bw * 0.05))
        yy, xx = np.mgrid[0:bh, 0:bw].astype(np.float32)
        fall = np.clip(yy / bh * 1.6, 0, 1) * np.clip(1 - np.abs(xx / bw - 0.5) * 2, 0, 1)
        STEAM_TILE[(sid, w)] = (np.asarray(tile, dtype=np.float32), fall)
    tile, fall = STEAM_TILE[(sid, w)]
    off = int(t * bh * 0.35) % bh
    a = tile[bh - off:2 * bh - off] if off else tile[bh:2 * bh]
    alpha = a / 255 * fall * k
    out = np.asarray(im, dtype=np.float32).copy()
    reg = out[int(y0 * h):int(y0 * h) + bh, int(x0 * w):int(x0 * w) + bw]
    reg += (np.array(col, np.float32) - reg) * alpha[..., None]
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))


def camera(sid, s, t):
    mv = MOVE[sid]
    z0, z1, fx, fy = mv[:4]
    a, b = mv[5] if len(mv) > 5 else (s["start"] - 0.2, s["end"] + 0.2)
    u = ease((t - a) / (b - a))
    if len(mv) > 6:
        fx, fy = fx + (mv[6][0] - fx) * u, fy + (mv[6][1] - fy) * u
    return z0 + (z1 - z0) * u, fx, fy


def render(s, t):
    sid = s["id"]
    if END and sid == "61" and t >= END_T0:
        return end_render(s, t)
    return render_shot(s, t)


def render_61(s, t):
    return render_shot(s, t)


def render_shot(s, t):
    sid = s["id"]
    z, fx, fy = camera(sid, s, t)
    im = base(s, t)
    fxs = FX.get(sid)
    if fxs is not None:
        im = fxs.apply(im, t - s["start"])
    im = steam(sid, flame(sid, grade(sid, sun(sid, dry(sid, im), t)), t), t)
    if fxs is not None and fxs.drift:            # handheld micro drift needs a little room: +1% zoom
        z += 0.01
        dx, dy = fxs.drift_at(t)
        fx, fy = fx + dx / (W * z), fy + dy / (H * z)
    out = view(im, z, fx, fy)
    if sid == FOCUS_PULL[0] and t < s["start"] + FOCUS_PULL[1]:
        r = FOCUS_PULL[2] * (1 - ease((t - s["start"]) / FOCUS_PULL[1]))
        if r > 0.3:
            out = out.filter(ImageFilter.GaussianBlur(r))
    return out


# ------------------------------------------------------------------ the end: CTA text buttons (Sourabh 2026-12-02)
# Share / Comment / Follow, the reel eight ENDING4 look (projects/everyday-ai-totli-zabaan-hi/build/fix-ending3/
# assemble4.py): rounded pills 520 x 110 (radius 55), stacked and centred, gap 22; Share and Comment white at 92 % with
# #1f1f1f text, Follow deep rose #d6336c with white text; SF Pro Bold 58 px; soft drop shadow. No voice, no icons.
# All three come in TOGETHER with one gentle fade (0.7 s, no pop, no slide, no scale) as the pull back settles, then
# hold to the end. Placed over the back wall between the fan and the pair (frame y 403-777 at the settled wide; the
# heads sit at ~860), inside Instagram's safe area (top 250 px and the right-side buttons kept clear).
CTA_T0, CTA_FADE = 46.35, 0.70
# note 3 end wide (ENDWIDE2-B2): the stack sits on the back wall, under the turning fan (its sweep ends ~y 350) and
# above the two heads (~y 760): y 405-675, over the tube light and the top of the blackboard
CTA_YC, CTA_GAP, CTA_BW, CTA_BH = 540, 12, 440, 82
_CTA = None


def _pills():
    """the three pills as one premultiplied RGBA layer (float, 0-1), the frame's size"""
    from PIL import ImageFont
    ss = 2
    font = ImageFont.truetype("/System/Library/Fonts/SFNS.ttf", 44 * ss)
    font.set_variation_by_name("Bold")
    big = Image.new("RGBA", (W * ss, H * ss), (0, 0, 0, 0))
    y_top = CTA_YC - (3 * CTA_BH + 2 * CTA_GAP) / 2
    for i, (text, fill, alpha, ink) in enumerate([("Share", (255, 255, 255), 0.92, (31, 31, 31)),
                                                 ("Comment", (255, 255, 255), 0.92, (31, 31, 31)),
                                                 ("Follow", (214, 51, 108), 1.0, (255, 255, 255))]):
        x0 = (W - CTA_BW) / 2 * ss
        y0 = (y_top + i * (CTA_BH + CTA_GAP)) * ss
        body = Image.new("RGBA", big.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(body)
        d.rounded_rectangle([x0, y0, x0 + CTA_BW * ss - 1, y0 + CTA_BH * ss - 1], radius=CTA_BH * ss // 2,
                            fill=fill + (round(255 * alpha),))
        hb = font.getbbox("H")
        tw = d.textlength(text, font=font)
        ty = y0 + CTA_BH * ss / 2 - (hb[1] + hb[3]) / 2
        d.text((x0 + (CTA_BW * ss - tw) / 2, ty), text, font=font, fill=ink + (255,))
        big = Image.alpha_composite(big, body)
    a = np.asarray(big).astype(np.float32) / 255
    A = a[..., 3]
    from scipy.ndimage import gaussian_filter
    sh = np.roll(gaussian_filter((A > 0).astype(np.float32), 14 * ss), 6 * ss, 0) * 0.38
    outA = A + sh * (1 - A)
    pm = np.dstack([a[..., :3] * A[..., None], outA])               # premultiplied, the shadow is black
    im = Image.fromarray(np.clip(pm * 255 + 0.5, 0, 255).astype(np.uint8), "RGBa").resize((W, H), Image.LANCZOS)
    return np.asarray(im).astype(np.float32) / 255


def cta(frame, t):
    global _CTA
    if t < CTA_T0:
        return frame
    if _CTA is None:
        _CTA = _pills()
    k = ease((t - CTA_T0) / CTA_FADE)
    f = np.asarray(frame).astype(np.float32)
    out = f * (1 - _CTA[..., 3:] * k) + _CTA[..., :3] * 255 * k
    return Image.fromarray(np.clip(out + 0.5, 0, 255).astype(np.uint8))


# ------------------------------------------------------------------ notes 2/3: the pull back into the end wide
_EC = {}
# a slow sad blink on the held wide (Codex in-place edit of the wide, only his eyes pasted): open, half, closed, half
END_BLINK = [(47.70, 0.5), (47.767, 1.0), (47.867, 1.0), (47.933, 0.5), (48.0, 0.0)]
END_FAN = mfx.Fan(hub=(896 / 1440, 385 / 2559), reach=0.22, hub_r=0.038, phase=0.3,
                  cut=_hubcut(896, 385, (889, 903), (325, 884, 910), (332, 877, 920), (368, 862, 932), H=2559.0),
                  cut_hub=True)
END_FX = _class(64, [END_FAN], motes=[(0.05, 0.20, 0.60, 0.62)], n=18, light=0.04)


def _end_canvas():
    if not _EC:
        big = load(upscale(END_FILE, 2880))
        _EC["canvas"] = big
        _EC["k"] = big.size[0] / END_PW
        bl = HERE / "work-lead/ew2-blink-eyes.png"            # his closed eyes on the wide (endblink_ew2.py)
        _EC["blink"] = load(upscale(bl, 2880)) if bl.exists() else None
        bm = Image.new("L", big.size, 0)                          # the eye band (endblink_ew2.END_EYES), feathered
        ImageDraw.Draw(bm).rectangle([v * _EC["k"] for v in (262, 812, 356, 848)], fill=255)
        _EC["blink_m"] = bm.filter(ImageFilter.GaussianBlur(3 * _EC["k"]))
        fm = Image.new("L", (W, H), 0)                            # the close's soft edge as it shrinks in the frame
        ImageDraw.Draw(fm).rectangle((40, 70, W - 40, H - 70), fill=255)
        _EC["mask"] = fm.filter(ImageFilter.GaussianBlur(28))
    return _EC


def end_cam(t):
    """the camera rectangle on the 2880 canvas: a pure zoom out (log-scale, eased) about the one fixed point that maps
    the head-registered start framing onto the full wide"""
    E = _end_canvas()
    Cw, Ch = E["canvas"].size
    k = E["k"]
    x0, y0, w0 = END_R0[0] * k, END_R0[1] * k, END_R0[2] * k
    w1 = min(Cw - 0.01, (Ch - 0.01) * W / H)
    h1 = w1 * H / W
    x1, y1 = (Cw - w1) / 2, (Ch - h1) / 2
    r = w1 / w0
    px, py = (x1 - x0 * r) / (1 - r), (y1 - y0 * r) / (1 - r)
    u = ease((t - END_T0) / (END_T1 - END_T0))
    w = math.exp(math.log(w0) + (math.log(w1) - math.log(w0)) * u)
    f = w / w0
    x, y = px + (x0 - px) * f, py + (y0 - py) * f
    w = min(w, Cw - 0.01)
    h = w * H / W
    return max(min(x, Cw - w), 0.0), max(min(y, Ch - h), 0.0), w, h


def end_render(s, t):
    E = _end_canvas()
    wide = E["canvas"]
    if E["blink"] is not None:
        a = 0.0
        for at, v in END_BLINK:
            if t + 0.5 / FPS >= at:
                a = v
        if a > 0:
            wide = Image.composite(E["blink"], wide, E["blink_m"].point(lambda p: int(p * a)))
    wide = END_FX.apply(wide, t - END_T0)
    x, y, w, h = end_cam(t)
    out = wide.resize((W, H), Image.BICUBIC, box=(x, y, x + w, y + h))
    al = 1 - ease((t - END_DIS[0]) / (END_DIS[1] - END_DIS[0]))
    if al > 0:
        # the close as it was framed at END_T0 (its drawings, light and drift run on), riding the same zoom
        close = render_61(s, t)
        k = E["k"]
        rx, ry, rw = END_R0[0] * k, END_R0[1] * k, END_R0[2] * k
        sc = W / w
        ox, oy, ow = (rx - x) * sc, (ry - y) * sc, rw * sc
        oh = ow * H / W
        size = (max(2, round(ow)), max(2, round(oh)))
        part = close.resize(size, Image.BICUBIC)
        # soft edge only as wide as the gap the close has opened to the frame edge (none at the start: no pop)
        gap = max(0.0, min(ox, oy, W - ox - ow, H - oy - oh))
        fw = min(28.0, gap)
        if fw >= 1:
            fm = Image.new("L", size, 0)
            ImageDraw.Draw(fm).rectangle((round(fw * 1.5), round(fw * 1.5), size[0] - round(fw * 1.5),
                                          size[1] - round(fw * 1.5)), fill=255)
            m = fm.filter(ImageFilter.GaussianBlur(fw))
        else:
            m = Image.new("L", size, 255)
        out.paste(part, (round(ox), round(oy)), m.point(lambda p: int(p * al)))
    return out


def frame_at(t):
    i = max(j for j, s in enumerate(SHOTS) if s["start"] <= t or j == 0)
    s = SHOTS[i]
    frame = render(s, t)
    if i + 1 < len(SHOTS):
        nx = SHOTS[i + 1]
        d = MOVE[nx["id"]][4] / FPS
        if d and t > nx["start"] - d / 2:
            frame = Image.blend(frame, render(nx, t), ease((t - (nx["start"] - d / 2)) / d))
    if i > 0:
        d = MOVE[s["id"]][4] / FPS
        if d and t < s["start"] + d / 2:
            frame = Image.blend(render(SHOTS[i - 1], t), frame, ease((t - (s["start"] - d / 2)) / d))
    if t < WHITE_IN:
        frame = Image.blend(Image.new("RGB", (W, H), WHITE), frame, ease(t / WHITE_IN))
    return cta(frame, t)


def prep():
    global SEQ
    names = {p for s in SHOTS for p in s["plates"]} | {p for v in PLATES.values() for p, _, _ in v}
    for p in sorted(names):
        PLATE_HD[p] = upscale(plate_path(p))
    SEQ = seqs()
    print("drawn shots:", sorted(SEQ))


def main():
    args = sys.argv[1:]
    prep()
    (HERE / "out").mkdir(exist_ok=True)
    if args and args[0] == "--still":
        for v in args[1:]:
            frame_at(float(v)).save(HERE / "out" / f"still-{float(v):.2f}.png")
        return
    if args and args[0] == "--fans":                     # fan fit check: debug masks + 4 frames of each fan
        for sid, fx in FX.items():
            if fx.fans:
                s = next(x for x in SHOTS if x["id"] == sid)
                im = base(s, s["start"])
                mfx.debug_masks(fx, im).save(HERE / "out" / f"fans-{sid}.jpg", quality=85)
        return
    name = next((a for a in args if not a.startswith("--")), "s456-step2")
    t0 = float(args[args.index("--from") + 1]) if "--from" in args else 0.0
    t1 = float(args[args.index("--to") + 1]) if "--to" in args else TOTAL
    dst = HERE / "out" / f"{name}.mp4"
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
           "-r", str(FPS), "-i", "-"]
    snd = ROOT / T["voice_guide"] if "--guide" in args else PRJ / "media/half2/HALF2-mix.wav" if "--mix" in args else None
    if snd:
        cmd += ["-ss", f"{t0:.3f}", "-i", str(snd), "-map", "0:v", "-map", "1:a",
                "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest"]
    cmd += ["-c:v", "libx264", "-crf", "15", "-tune", "animation", "-pix_fmt", "yuv420p", str(dst)]
    ff = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for f in range(round(t0 * FPS), round(t1 * FPS)):
        ff.stdin.write(frame_at(f / FPS).tobytes())
    ff.stdin.close()
    ff.wait()
    print(dst)


if __name__ == "__main__":
    main()
