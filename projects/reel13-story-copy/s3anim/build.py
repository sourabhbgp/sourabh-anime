#!/usr/bin/env python3
"""Reel 13 Scene 3, step 2 build (copied from s2anim/build.py): approved plates on the Scene 3 mix
(media/s3/S3-mix.wav), camera moves, soft dissolves, the agents' drawn motion (shots/<id>/seq.json) swapped in per
frame, rain on the window glass (dark blue night glass, masked by colour inside boxes), the stove flame's light and
rising steam (light overlays, no part warps). The bulb does NOT flicker (measured on the reference: frame-to-frame
brightness steps under 0.3 of 255). Shots without a seq.json fall back to their plates (crossfaded where a shot has
two; shot 04's tears fade in from the dry pre-tears plate 20.2 to 21.7, as the reference fills them over ~1.5 s).
seq.json entries: {"img": "x.png", "from": t} and optionally "fade": s (crossfade from the previous entry over s).
Usage (repo root): .venv-parler/bin/python projects/reel13-story-copy/s3anim/build.py [name]   (writes s3anim/out/<name>.mp4)"""
import json
import math
import random
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = Path(__file__).parent
PRJ = HERE.parent
sys.path.insert(0, str(PRJ))
import motionfx as mfx  # noqa: E402  (motion design overlays shared with Scenes 1 and 2)
ROOT = PRJ.parents[1]
T = json.load(open(HERE / "timing-s3.json"))
SHOTS, TOTAL = T["shots"], T["total"]
FPS, W, H = 30, 1080, 1920
AUDIO = ROOT / T["audio"]
RAIN_T0 = T["rain_clock"]          # reel time of Scene 3's 0.0 (Scene 1 28.0 + transition 1.0 + Scene 2 26.5)
BOARD = PRJ / "board/frames"
SHOTDIR, HD = HERE / "shots", HERE / "hd"

# id: zoom start, zoom end, focus x, focus y, dissolve frames INTO this shot (0 = hard cut)
MOVE = {
    "01": (1.00, 1.04, 0.48, 0.50, 0),   # dark wide: almost still (the reference holds), drifts in between her and the door
    "02": (1.00, 1.06, 0.62, 0.40, 4),   # over his shoulder: the reference pushes in toward her as she turns
    "03": (1.00, 1.07, 0.50, 0.36, 2),   # (2 frames: no floating double face, fix 1 VISUAL #16)   # 10 s close on Maa: slow push into the cloudy eyes
    "04": (1.00, 1.06, 0.42, 0.55, 6),   # 9 s close on the boy: slow push to his eyes while they fill
    "05": (1.00, 1.04, 0.45, 0.60, 2),   # (2 frames: no giant eyes over the bundle, fix 1 VISUAL #16)   # the hands and the tiffin
    "06": (1.00, 1.05, 0.55, 0.45, 4),   # her hand finds his cheek
    "07": (1.07, 1.00, 0.70, 0.60, 6),   # from the doorway: slow pull back, she is left alone and small
}
# plate fallback when a shot has no seq.json: (plate, time it takes over, crossfade s). A plate with "/" is a path
# under the project folder; otherwise board/frames/<name>.png.
PLATES = {   # retimed scene (24.5 s); only used where a shot has no seq.json
    "01": [("S3-01a", 0.0, 0), ("S3-01b", 2.3, 0.5)],
    "03": [("S3-03a", 6.75, 0), ("S3-03b", 10.0, 0.2)],
    "04": [("art/s3/edits/pre-tears/S3-04a", 13.1, 0), ("S3-04a", 13.2, 1.3), ("S3-04b", 15.1, 0.2)],
}
# rain on the window glass: boxes as fractions of the frame (x0, y0, x1, y1); inside them the mask keeps only the
# blue night glass (and the rain outside the open door in 01), not bars, curtain or wall
RAIN = {
    "01": [(0.39, 0.29, 0.52, 0.47), (0.03, 0.27, 0.17, 0.78)],
    "02": [(0.31, 0.22, 0.42, 0.46)],
    "03": [(0.08, 0.20, 0.26, 0.46)],
    "04": [(0.23, 0.19, 0.42, 0.35)],
    "05": [(0.31, 0.22, 0.42, 0.46), (0.025, 0.25, 0.075, 0.53)],
    "06": [(0.31, 0.22, 0.42, 0.40)],
    "07": [(0.26, 0.32, 0.44, 0.51)],
}
RAIN_ALPHA = {}                     # (old own rain, replaced by motionfx: FX below)
# motionfx: rain on the dark night glass (far rain, streaks, drops that bead and slide), a few dust motes in the bulb
# light, a very small handheld drift on the closes. No cloud light (night) beyond a faint shimmer on the glass.
def _fx(seed, glass, drift=0.0, motes=(), n=0):
    return mfx.Shot(seed=seed, glass=glass, glass_lum=15, rain_alpha=0.5, far_alpha=0.3, drops=0.7, light=0.0,
                    glass_light=0.06, motes=motes, n_motes=n, drift=drift)


FX = {sid: _fx(30 + int(sid), RAIN[sid]) for sid in RAIN}
FX["03"] = _fx(33, RAIN["03"], drift=3.0)
FX["04"] = _fx(34, RAIN["04"], drift=3.0, motes=[(0.45, 0.05, 0.95, 0.35)], n=8)
FX["05"] = _fx(35, RAIN["05"], drift=2.0)
FX["06"] = _fx(36, RAIN["06"], drift=2.0, motes=[(0.30, 0.10, 0.70, 0.35)], n=8)
# the bulb: steady (the reference does not flicker), but its warm pool breathes very slowly (about +-2%, 0.2-0.4 Hz)
BULB = {"01": (0.665, 0.234, 0.45), "02": (0.464, 0.222, 0.55), "03": (0.899, 0.256, 0.60), "04": (0.82, 0.197, 0.60),
        "05": (0.465, 0.22, 0.55), "06": (0.486, 0.226, 0.55), "07": (0.572, 0.272, 0.45)}
# the stove flame's light (01 only: the one shot with a burning flame in view): centre and radius as fractions of the
# frame; the light breathes like a gas flame and drops when she turns the knob down (2.0 to 2.6, the burner sound falls)
FLAME = {"01": (0.785, 0.49, 0.30), "07": (0.49, 0.50, 0.12)}
FLAME_DOWN = (2.0, 2.6, 0.90)       # from, to, light level after the turn-down
# steam rising off the pan (soft wisps scrolling up, low alpha) over the plate's painted steam: (x0, y0, x1, y1, alpha)
STEAM = {
    "01": (0.70, 0.30, 0.90, 0.50, 0.16),
    "07": (0.42, 0.40, 0.58, 0.50, 0.14),
}


def ease(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)


def upscale(src):
    out = HD / src.parent.name / (src.stem + "-hd.png")
    if out.exists() and out.stat().st_mtime >= src.stat().st_mtime:
        return out
    out.parent.mkdir(parents=True, exist_ok=True)
    tmp = out.parent / src.name
    tmp.write_bytes(src.read_bytes())
    for _ in range(3):
        subprocess.run(["zsh", str(ROOT / "scripts/upscale_art.sh"), str(tmp)], capture_output=True)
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
            out[s["id"]] = [(upscale(SHOTDIR / s["id"] / e["img"]), e["from"], e.get("fade", 0))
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


# rain: streak layer pre-drawn once at the plate's HD size, scrolled down over time (Scene 1's seed and speed)
RNG = random.Random(13)
RAIN_TILE = None


def rain_tile(w, h):
    tile = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(tile)
    for _ in range(int(w * h / 2600)):
        x, y = RNG.uniform(0, w), RNG.uniform(0, h)
        ln = RNG.uniform(18, 46)
        d.line([(x, y), (x - ln * 0.12, y + ln)], fill=RNG.randint(60, 150), width=1)
    return tile.filter(ImageFilter.GaussianBlur(0.6))


GLASS = {}


def glass_mask(sid, im):
    key = (sid, id(im))
    if key not in GLASS:
        if len(GLASS) > 40:
            GLASS.clear()
        w, h = im.size
        a = np.asarray(im, dtype=np.float32)
        r, g, b = a[..., 0], a[..., 1], a[..., 2]
        box = np.zeros((h, w), np.float32)
        for x0, y0, x1, y1 in RAIN[sid]:
            box[int(y0 * h):int(y1 * h), int(x0 * w):int(x1 * w)] = 1
        glass = np.clip((b - r - 12) / 30, 0, 1) * np.clip((b - g + 5) / 20, 0, 1) * box   # blue night glass only
        GLASS[key] = Image.fromarray((glass * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(2))
    return GLASS[key]


def rain(sid, im, t):
    global RAIN_TILE
    if sid not in RAIN:
        return im
    w, h = im.size
    if RAIN_TILE is None or RAIN_TILE.size != (w, h):
        RAIN_TILE = rain_tile(w, h)
    off = int((RAIN_T0 + t) * 900) % h
    streaks = np.roll(np.asarray(RAIN_TILE), off, axis=0).astype(np.float32)
    k = RAIN_ALPHA.get(sid, 0.45)
    alpha = Image.fromarray((streaks * np.asarray(glass_mask(sid, im), dtype=np.float32) / 255 * k).astype(np.uint8))
    return Image.composite(Image.new("RGB", im.size, (170, 188, 220)), im, alpha)


def noise1(t, seed):
    """smooth 1-D value noise in -1..1 (sum of incommensurate sines: no loop the eye can catch)"""
    return (math.sin(t * 7.3 + seed) * 0.5 + math.sin(t * 12.1 + seed * 2.1) * 0.3 + math.sin(t * 19.7 + seed * 3.7) * 0.2)


RADIAL = {}


def flame(sid, im, t):
    if sid not in FLAME:
        return im
    w, h = im.size
    if (sid, w) not in RADIAL:
        cx, cy, rad = FLAME[sid]
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
        d = np.sqrt(((xx - cx * w) / (rad * w)) ** 2 + ((yy - cy * h) / (rad * w)) ** 2)
        RADIAL[(sid, w)] = np.clip(1 - d, 0, 1) ** 1.5
    a, b, lo = FLAME_DOWN
    level = 1 - (1 - lo) * ease((t - a) / (b - a)) if sid == "01" else 1.0
    gain = level * (1 + 0.035 * noise1(t, 1.3) * (1.0 if t < a else 0.5))
    m = 1 + (gain - 1) * RADIAL[(sid, w)][..., None]
    return Image.fromarray(np.clip(np.asarray(im, dtype=np.float32) * m, 0, 255).astype(np.uint8))


BULBMAP = {}


def bulb(sid, im, t):
    if sid not in BULB:
        return im
    w, h = im.size
    if (sid, w) not in BULBMAP:
        cx, cy, rad = BULB[sid]
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
        d = np.sqrt(((xx - cx * w) / (rad * w)) ** 2 + ((yy - cy * h) / (rad * w)) ** 2)
        BULBMAP[(sid, w)] = (np.clip(1 - d, 0, 1) ** 1.2)[..., None]
    seed = int(sid) * 1.7
    g = 0.02 * (0.6 * math.sin(t * 1.9 + seed) + 0.4 * math.sin(t * 1.13 + 2 * seed))
    return Image.fromarray(np.clip(np.asarray(im, dtype=np.float32) * (1 + g * BULBMAP[(sid, w)]), 0, 255).astype(np.uint8))


STEAM_TILE = {}


def steam(sid, im, t):
    if sid not in STEAM:
        return im
    w, h = im.size
    x0, y0, x1, y1, k = STEAM[sid]
    bw, bh = int((x1 - x0) * w), int((y1 - y0) * h)
    if sid not in STEAM_TILE:
        rng = random.Random(7)
        tile = Image.new("L", (bw, bh * 2), 0)
        d = ImageDraw.Draw(tile)
        for _ in range(26):                      # soft blobs in a wavy column, tiled twice for the scroll
            y = rng.uniform(0, bh * 2)
            x = bw / 2 + math.sin(y / bh * 5.0 + rng.uniform(-1, 1)) * bw * 0.22
            r = rng.uniform(0.06, 0.14) * bw
            d.ellipse([x - r, y - r * 1.6, x + r, y + r * 1.6], fill=rng.randint(90, 200))
        tile = tile.filter(ImageFilter.GaussianBlur(bw * 0.05))
        yy, xx = np.mgrid[0:bh, 0:bw].astype(np.float32)
        fall = np.clip(yy / bh * 1.6, 0, 1) * np.clip(1 - np.abs(xx / bw - 0.5) * 2, 0, 1)   # fades out as it rises
        STEAM_TILE[sid] = (np.asarray(tile, dtype=np.float32), fall)
    tile, fall = STEAM_TILE[sid]
    off = int(t * bh * 0.35) % bh                 # rises about a third of the box a second
    a = tile[bh - off:2 * bh - off] if off else tile[bh:2 * bh]
    alpha = a / 255 * fall * k
    out = np.asarray(im, dtype=np.float32).copy()
    reg = out[int(y0 * h):int(y0 * h) + bh, int(x0 * w):int(x0 * w) + bw]
    reg += (np.array([215, 205, 190], np.float32) - reg) * alpha[..., None]
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))


# S3-07: the boy pulls the door shut as he leaves (fix 1, VISUAL #8, TECH #11). From the squeak the drawings' own
# door (door1, a second wood texture) is replaced by the plate's door, and ONE leaf (the Codex key with the door far
# closed, fix1/door07/key.png) is laid over it as a rigid layer hinged at the left: its free edge eases from the plate's
# edge to the key's edge, the leaf texture compressed to fit (a flat panel turning toward us), ending before it shuts.
# Board px (941 wide); the build scales to the HD plate.
DOOR07 = {"t0": 23.7, "t1": 25.2, "xfade": 0.13, "drawn": 216, "x0": 165}
if (HERE / "fix1/door07/r-key.png").exists():           # the Codex key: door far closed, seen face-on
    DOOR07.update(key=HERE / "fix1/door07/r-key.png", face=515, edge=515, x1=515)   # measured edge + warm rim
else:                                                    # fallback: Agent B's unused bigger swing (door2): front face
    DOOR07.update(key=HERE / "work-b/out07/door2.png", face=232, edge=262, x1=470)   # 0-232, edge face 232-262
_DOOR = {}


def door07(im, t):
    d = DOOR07
    if t < d["t0"]:
        return im
    w, h = im.size
    k = w / 941
    if "key" not in _DOOR:
        _DOOR["key"] = load(upscale(d["key"]))
        _DOOR["plate"] = load(PLATE_HD["S3-07a"])
    key, plate = _DOOR["key"], _DOOR["plate"]
    out = im.copy()
    cut = int(d["drawn"] * k)
    out.paste(plate.crop((0, 0, cut, h)), (0, 0))              # the plate's own door back (no door1 texture)
    u = ease((t - d["t0"]) / (d["t1"] - d["t0"]))
    e = (d["x0"] + (d["x1"] - d["x0"]) * u) * k                 # the free edge now (HD px)
    th0 = (d["edge"] - d["face"]) * k                         # the leaf's edge face narrows as it turns toward us
    th = th0 * (1 - 0.6 * u)
    fw = max(1, int(round(e - th)))
    face = key.crop((0, 0, int(d["face"] * k), h)).resize((fw, h), Image.LANCZOS)
    leaf = Image.new("RGB", (int(round(e)), h))
    leaf.paste(face, (0, 0))
    if th0 >= 1:
        leaf.paste(key.crop((int(d["face"] * k), 0, int(d["edge"] * k), h)).resize((max(1, int(round(e)) - fw), h),
                                                                                  Image.LANCZOS), (fw, 0))
    a = min(1.0, (t - d["t0"]) / d["xfade"])
    if a < 1:                                                  # the first frames: plate leaf into the moving leaf
        leaf = Image.blend(out.crop((0, 0, leaf.size[0], h)), leaf, ease(a))
    out.paste(leaf, (0, 0))
    return out


def render(s, t):
    z0, z1, fx, fy, _ = MOVE[s["id"]]
    a, b = s["start"] - 0.2, s["end"] + 0.2
    z = z0 + (z1 - z0) * ease((t - a) / (b - a))
    sid = s["id"]
    im = base(s, t)
    fxs = FX.get(sid)
    if fxs is not None:
        im = fxs.apply(im, t - s["start"], rain_t=RAIN_T0 + t)
    im = steam(sid, bulb(sid, flame(sid, im, t), t), t)
    if sid == "07":                              # the door closes in front of the rain, steam and light
        im = door07(im, t)
    if fxs is not None and fxs.drift:            # handheld micro drift needs a little room: +1% zoom
        z += 0.01
        dx, dy = fxs.drift_at(t)
        fx, fy = fx + dx / (W * z), fy + dy / (H * z)
    return view(im, z, fx, fy)


FLASH_IN = 6                                 # frames: Scene 2 ends held at FLASH_LEVEL 232 (s2anim/build.py)
FLASH_WHITE = Image.new("RGB", (W, H), (232, 232, 232))


def main():
    global SEQ
    name = sys.argv[1] if len(sys.argv) > 1 else "s3-step2"
    names = {p for s in SHOTS for p in s["plates"]} | {p for v in PLATES.values() for p, _, _ in v}
    for p in names:
        PLATE_HD[p] = upscale(plate_path(p))
    SEQ = seqs()
    print("drawn shots:", sorted(SEQ))
    (HERE / "out").mkdir(exist_ok=True)
    dst = HERE / "out" / f"{name}.mp4"
    ff = subprocess.Popen(
        ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
         "-i", "-", "-i", str(AUDIO), "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "18",
         "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest", str(dst)],
        stdin=subprocess.PIPE)
    for f in range(round(TOTAL * FPS)):
        t = f / FPS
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
        if f < FLASH_IN:                         # come DOWN from Scene 2's near-white flash (fix 1, TECH #1)
            frame = Image.blend(FLASH_WHITE, frame, ease((f + 1) / (FLASH_IN + 1)))
        ff.stdin.write(frame.tobytes())
    ff.stdin.close()
    ff.wait()
    print(dst)


if __name__ == "__main__":
    main()
