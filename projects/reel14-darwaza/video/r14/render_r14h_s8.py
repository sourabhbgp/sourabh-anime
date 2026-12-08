#!/usr/bin/env python3
"""Reel 14 Darwaza r14h: scene 8's new shoe beat (director/R14-S8-PLAN.md, LIFT / POLISH / SET, 7.8 s = 234 frames).

The beat replaces r14g frames [2578, 2677) (old S8-02 + S8-03, 3.3 s); it renders as r14h frames [2578, 2812).
Drawings: s8art (art/r14/s8/NOTES.md), video/r14/art/<id>.png > video/r14/src-s8/<id>-hd.png (scripts/upscale_art.sh).
Clock (beat frame j, plan's table; every pose change a hard swap on twos/threes, never a dissolve between poses):
  shot 1 LIFT  j 0-53    S7's last frame (r14g f2577, its push run on) dissolves 0.7 s (j 0-20) onto 1A; the lift
                         1A > 1i1 > 1i2 > 1B on threes from j22 (plan: j12; moved out of the dissolve so the lift reads),
                         the tin knock j25 as the shoes clear the rim, 1B held from j28.
  shot 2 POLISH j 54-149 HARD CUT. 2A; three rubs j60-95 (A > i > B > i on threes); j96 the clean toe (2A-clean, the
                         fist on the toe), blink j102-107 (2A-blink), j108 her eyes lift to the door (2C), held to j149.
  shot 3 SET   j 150-233 soft cut 6 frames (j150-155). 3a the pair coming down (to j155), 3A soles on the tile j156
                         (two taps j156, j159), 3b fingers out j162, 3n the nudge j168-176 (scrape j169), 3d the hand
                         leaving j178-185, 3C the shoes alone j186-233 (the lane J-cut from j219 is in the sound).
Camera: R8.view, the house rate (zrate) per shot, anchors per the plan's eye trace.

Usage (repo root): .venv-parler/bin/python projects/reel14-darwaza/video/r14/render_r14h_s8.py <outdir> [--first N]
  writes f2578..f2811 (r14h numbers) to <outdir>; needs <outdir>/../s7-f2577.png (decoded from r14g)
"""
import importlib.util
import json
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
args = sys.argv[1:]
outdir = Path(args[0])
sys.argv = [sys.argv[0], "/tmp", "0", "0"]
spec = importlib.util.spec_from_file_location("render_r14h", HERE / "render_r14h.py")
RH = importlib.util.module_from_spec(spec)
spec.loader.exec_module(RH)
R8 = RH.R8
W, H, PW, PH = R8.W, R8.H, R8.PW, R8.PH
SRC = HERE / "src-s8"
IDS = json.loads((HERE / "s8-ids.json").read_text())         # logical name -> drawing id (s8art's ids)
B0, NB = 2578, 234
CACHE = {}


def plate(name):
    aid = IDS[name]
    if aid not in CACHE:
        im = Image.open(SRC / f"{aid}-hd.png").convert("RGB")
        if im.size != (PW, PH):
            im = im.resize((PW, PH), Image.LANCZOS)
        CACHE[aid] = np.asarray(im, np.float32)
    return CACHE[aid]


SHOTS = [("s8n-1", 0, 53, (0.45, 0.40)), ("s8n-2", 54, 149, (0.42, 0.45)), ("s8n-3", 150, 233, (0.42, 0.50))]


def pose(j):
    if j < 54:
        if j < 22:                                              # the lift AFTER the dissolve, so it reads (plan: f12)
            return "1A"
        return ("1i1", "1i2", "1B")[min((j - 22) // 3, 2)]
    if j < 150:
        if j < 60:
            return "2A"
        if j < 96:
            return ("2A", "2i", "2B", "2i")[((j - 60) // 3) % 4]
        if j < 102:
            return "2A-clean"
        if j < 108:
            return "2A-blink" if 103 <= j <= 105 else "2A-clean"
        return "2C"
    if j < 156:
        return "3a"
    if j < 162:
        return "3A"
    if j < 168:
        return "3b"
    if j < 177:
        return "3n"
    if j < 186:
        return "3d"
    return "3C"


def shot_of(j):
    return next(s for s in SHOTS if s[1] <= j <= s[2])


def render_beat(j):
    nm, a, b, anc = shot_of(j)
    z = 1.0 + R8.zrate(b - a + 1) * (j - a)
    return R8.view(plate(pose(j)), z, anc, nm)


def s7(j, last):
    z = 1.0 + 0.0004 * (j + 1)                                  # scene 7's push runs on (its house rate) under the fade
    ax, ay = 0.47 * W, 0.45 * H
    M = np.float32([[z, 0, (1 - z) * ax], [0, z, (1 - z) * ay]])
    return cv2.warpAffine(last, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)


def frame(j, last):
    img = render_beat(j)
    if j < 21:                                                  # the 0.7 s time dissolve (D78 = 21)
        w = (j + 1) / 22
        w = w * w * (3 - 2 * w)
        return s7(j, last) * (1 - w) + img * w
    if 150 <= j < 156:                                          # soft cut 6 frames on her look
        w = (j - 149) / 7
        return render_beat(149) * (1 - w) + img * w
    return img


if __name__ == "__main__":
    last = np.asarray(Image.open(outdir.parent / "s7-f2577.png").convert("RGB"), np.float32)
    outdir.mkdir(parents=True, exist_ok=True)
    n = int(args[args.index("--first") + 1]) if "--first" in args else NB
    log = {}
    for j in range(n):
        Image.fromarray(np.clip(frame(j, last) + 0.5, 0, 255).astype(np.uint8)).save(outdir / f"f{B0 + j:04d}.png")
        log[B0 + j] = pose(j)
    (outdir / "poses.json").write_text(json.dumps(log, indent=0))
    print("rendered beat", B0, B0 + n, "->", outdir)
