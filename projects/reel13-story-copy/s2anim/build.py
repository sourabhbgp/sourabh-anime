#!/usr/bin/env python3
"""Reel 13 Scene 2, step 2 build (copied from s1anim/build.py): approved plates on the approved audio
(media/s2/S2-mix.wav), camera moves, soft dissolves, the agents' drawn motion (shots/<id>/seq.json) swapped in per
frame, the motion design overlays from ../motionfx.py (rain on the reel's rain clock: Scene 1 + the 1.0 s day-two
transition; drops, bars, sill, fans, window light, dust, micro drift; FX table below), and the
white flash at the end (26.2 to 26.5, the reference's 54.1). Shots without a seq.json fall back to their plates
(crossfaded where a shot has two).
Usage (repo root): .venv-parler/bin/python projects/reel13-story-copy/s2anim/build.py [name]   (writes s2anim/out/<name>.mp4)"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import motionfx as mfx  # noqa: E402  (motion design overlays, shared with Scene 3)

HERE = Path(__file__).parent
PRJ = HERE.parent
ROOT = PRJ.parents[1]
T = json.load(open(HERE / "timing-s2.json"))
SHOTS, TOTAL = T["shots"], T["total"]
FPS, W, H = 30, 1080, 1920
AUDIO = ROOT / T["audio"]
RAIN_T0 = T["rain_clock"]          # reel time of Scene 2's 0.0: the rain streaks run on Scene 1's clock
BOARD = PRJ / "board/frames"
SHOTDIR, HD = HERE / "shots", HERE / "hd"
FLASH = (25.95, 26.42)             # picture blooms to near white (the reference peaks about 228), held only the last 2
FLASH_LEVEL = 232                  # frames; Scene 3 then comes DOWN from this level into the kitchen (fix 1, TECH #1)

# id: zoom start, zoom end, focus x, focus y, dissolve frames INTO this shot (0 = hard cut)
MOVE = {
    "01": (1.00, 1.05, 0.50, 0.45, 0),   # the transition already dissolves into this first frame
    "02": (1.00, 1.04, 0.42, 0.40, 3),   # toward the two boys
    "03": (1.00, 1.05, 0.62, 0.30, 0),   # hard cut on the bench scrape, push toward KID2
    "04": (1.00, 1.08, 0.40, 0.40, 3),   # 8 s high wide: slow push toward the boy at the back-left desk (he gets isolated)
    "05": (1.00, 1.04, 0.50, 0.42, 4),   # close on his face and the tin
    "06": (1.00, 1.08, 0.60, 0.42, 3),   # (3 frames: a shorter double face, fix 1 VISUAL #16) profile at the window: slow push in like the reference, into the white
}
# plate fallback when a shot has no seq.json: (plate, time it takes over, crossfade s)
PLATES = {
    "01": [("S2-01a", 0.0, 0), ("S2-01b", 1.0, 0.3)],
    "03": [("S2-03a", 4.93, 0), ("S2-03b", 5.4, 0.2)],
    "04": [("S2-04a", 7.2, 0), ("S2-04b", 8.6, 0.6)],
    "05": [("S2-05a", 15.27, 0), ("S2-05b", 17.45, 0.4)],
}
# motion design overlays per shot (motionfx.py, plate space, fractions of the frame). Glass boxes = v1's rain boxes
# (the mask keeps only bright glass inside them); fans turn; cloud light drifts from the windows; dust in the window
# light; the close window in 06: stronger rain, drops sliding down the bars, splashes on the sill; micro drift on the
# emotional closes (05 the bite and the lid, 06 the window). 04's big near fan stays still (see HALF1-MOTION-NOTES.md).
FX = {
    "01": mfx.Shot(seed=21, light=0.07, light_side="topleft", glass_light=0),
    "02": mfx.Shot(seed=22, glass=[(0.0, 0.03, 0.20, 0.50), (0.23, 0.20, 0.31, 0.45)],
                   fans=[mfx.Fan((0.66, 0.11), 0.28, phase=0.4)], motes=[(0.06, 0.14, 0.48, 0.42)], n_motes=14),
    "03": mfx.Shot(seed=23, glass=[(0.0, 0.0, 0.14, 0.28), (0.27, 0.15, 0.34, 0.42)],
                   fans=[mfx.Fan((0.667, 0.09), 0.27, phase=1.3)], motes=[(0.10, 0.10, 0.60, 0.40)], n_motes=10),
    "04": mfx.Shot(seed=24, glass=[(0.0, 0.25, 0.22, 0.50), (0.27, 0.26, 0.38, 0.41)], glass_lum=80),
    "05": mfx.Shot(seed=25, glass=[(0.0, 0.02, 0.20, 0.55), (0.22, 0.18, 0.31, 0.45)],
                   fans=[mfx.Fan((0.66, 0.085), 0.27, phase=0.9,   # cut: the light front blade the mask missed (fix 1)
                                 cut=[[(903 / 1440, 293 / 2559), (970 / 1440, 303 / 2559), (912 / 1440, 390 / 2559),
                                       (846 / 1440, 388 / 2559)]])],
                   motes=[(0.04, 0.10, 0.40, 0.42)], n_motes=12, drift=3.0),
    "06": mfx.Shot(seed=26, glass=[(0.0, 0.0, 0.40, 0.78)], rain_alpha=0.7, drops=0,
                   bars=[(0.090, 0.05, 0.090, 0.82, 0.020), (0.188, 0.05, 0.188, 0.76, 0.016),
                         (0.243, 0.08, 0.243, 0.72, 0.010), (0.318, 0.10, 0.318, 0.69, 0.010)],
                   sill=[(0.0, 0.83), (0.37, 0.69), (0.40, 0.71), (0.0, 0.885)], drop_size=1.3,
                   fans=[mfx.Fan((0.72, 0.13), 0.25, phase=1.7)], motes=[(0.40, 0.17, 0.95, 0.34)], n_motes=12,
                   drift=3.0),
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
            out[s["id"]] = [(upscale(SHOTDIR / s["id"] / e["img"]), e["from"]) for e in sorted(json.load(open(f)), key=lambda e: e["from"])]
    return out


SEQ = {}
PLATE_HD = {}


def base(s, t):
    sid = s["id"]
    if sid in SEQ:
        cur = [p for p, at in SEQ[sid] if at <= t + 0.5 / FPS] or [SEQ[sid][0][0]]
        return load(cur[-1])
    poses = PLATES.get(sid, [(s["plates"][0], s["start"], 0)])
    im = load(PLATE_HD[poses[0][0]])
    for name, at, x in poses[1:]:
        if t >= at:
            nxt = load(PLATE_HD[name])
            im = nxt if not x else Image.blend(im, nxt, ease((t - at) / x))
    return im


# S2-04 (fix 1, VISUAL #18): the big near fan turns (fix1/fan04.py): its drawn right blade is cut out and repeated on
# an affine fit of the fan's plane, same speed and shutter as every motionfx fan; the ceiling under the drawn blades is
# a Codex blade-free edit (fix1/fanspin-a.png); the housing stays on top. The far small fan stays still (too small).


def fan04(im, t):
    """the near fan of S2-04 turns (fix1/fan04.py: layer(t) at board size over the top band)."""
    global _F04
    if _F04 is None:
        sys.path.insert(0, str(HERE / "fix2"))    # fix 2: flat plane, fast, soft (fix1/fan04.py was a slab)
        import fan04 as _f
        _F04 = _f
    lay = _F04.layer(t)
    W_, H_ = im.size
    sc = W_ / 941
    lay = lay.resize((W_, round(lay.size[1] * sc)), Image.LANCZOS)
    out = im.copy()
    out.paste(lay, (0, 0), lay)
    return out


_F04 = None


def render(s, t):
    """One frame of shot s at scene time t: drawing -> motion design overlays (plate space) -> camera."""
    z0, z1, fx, fy, _ = MOVE[s["id"]]
    a, b = s["start"] - 0.2, s["end"] + 0.2
    z = z0 + (z1 - z0) * ease((t - a) / (b - a))
    fxs = FX.get(s["id"])
    im = base(s, t)
    if s["id"] == "04":
        im = fan04(im, t)
    if fxs is None:
        return view(im, z, fx, fy)
    im = fxs.apply(im, t - s["start"], rain_t=RAIN_T0 + t)
    if fxs.drift:                                   # handheld micro drift needs a little room: +1% zoom
        z += 0.01
        dx, dy = fxs.drift_at(t)
        fx, fy = fx + dx / (W * z), fy + dy / (H * z)
    return view(im, z, fx, fy)


WHITE = Image.new("RGB", (W, H), (FLASH_LEVEL,) * 3)


def main():
    global SEQ
    name = sys.argv[1] if len(sys.argv) > 1 else "s2-step2"
    for s in SHOTS:
        for p in s["plates"]:
            PLATE_HD[p] = upscale(BOARD / f"{p}.png")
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
        if t >= FLASH[1]:
            ff.stdin.write(WHITE.tobytes())
            continue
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
        if t > FLASH[0]:
            frame = Image.blend(frame, WHITE, ease((t - FLASH[0]) / (FLASH[1] - FLASH[0])))
        ff.stdin.write(frame.tobytes())
    ff.stdin.close()
    ff.wait()
    print(dst)


if __name__ == "__main__":
    main()
