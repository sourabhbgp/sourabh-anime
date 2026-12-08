#!/usr/bin/env python3
"""Reel 14 Darwaza r14d (BUILD-R14D-S5-BRIEF.md, 2026-12-08): scene 5's Mummy at 55b > 62 (his approved redraws).

r14c frames are unchanged in scene 5 (r14c touches only the hook, scene 2 and the S6 echo), so the base here is the
r13 build with the trolley revert (render_r14.py), as r14a/b/c. Only the Mummy plates of scene 5 change:
  S5-01, S5-04a, S5-04b, S5-04c, S5-05, S5-06  > video/r14/src/<id>-hd.png (art/r14s5, scripts/upscale_art.sh)
  s5-1 : S5-01, S5-01-open on her line where it falls on her shot (lip states from sound/r13/stems/voice-s5.wav)
  s5-4 : 04b closed / S5-04-half / 04a open on "Haan haan, tum kaam karo. Main kahan bhaagi ja rahi hoon",
         S5-04-laugh on her soft laugh before "Haan haan" (r12 57.55-58.65 s); 04c where the old build put it (ANS_C, a hard swap now: the old
         4-frame dissolve ghosted two phones), same camera.
  s5-6 : S5-06 (55b) held the first 40 % of the shot, a 0.8 s (24 frame) eased dissolve to S5-06-62 (same pixels
         outside her mask), 62 held to the cut into the hook echo; r12's light drain and motes run on top as before.
Clock, cuts, flare, camera, audio: as r13 (no frame added or dropped).

Usage (repo root): .venv-parler/bin/python projects/reel14-darwaza/video/r14/render_r14d.py <outdir> <a> <b> [--map]
                   [--plain]   (--plain: the r14a/b/c scene 5 as it was, to prove the base)
"""
import importlib.util
import sys
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
SRC = HERE / "src"
args = sys.argv[1:]
outdir, a, b = Path(args[0]), int(args[1]), int(args[2])
show_map, plain = "--map" in args, "--plain" in args
sys.argv = [sys.argv[0], "/tmp", "0", "0"]
spec = importlib.util.spec_from_file_location("render_r14", HERE / "render_r14.py")
R14 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(R14)
R13 = R14.R13
R12, R9, R8, R10, S3, E = R13.R12, R13.R9, R13.R8, R13.R10, R13.S3, R13.E
CACHE, PW, PH, FPS, ease = R8.CACHE, R8.PW, R8.PH, R8.FPS, R12.ease

NEW = ("S5-01", "S5-01-open", "S5-04a", "S5-04b", "S5-04-half", "S5-04-laugh", "S5-04c", "S5-05", "S5-06", "S5-06-62")
_load13 = R8.load


def load14d(name):
    if name in NEW:
        k = "r14d-" + name
        if k not in CACHE:
            im = Image.open(SRC / f"{name}-hd.png").convert("RGB")
            if im.size != (PW, PH):
                im = im.resize((PW, PH), Image.LANCZOS)
            CACHE[k] = np.asarray(im, np.float32)
        return CACHE[k]
    return _load13(name)


# ---------------- clocks ----------------
def k_of(f13):
    """r13 frame -> scene 5 local k (the r9 clock the plates use)"""
    return E.pic_map(R12.map12(f13 - R13.DSH)) - R9.F_S5


S6A, S6B = 2054, 2143                     # r13: S5-06 on screen [S6A, S6B) (cam json), then the hook echo
D6 = 24                                   # 0.8 s
X6 = S6A + round(0.40 * (S6B - S6A))      # the dissolve starts after 40 % of the shot
CUR13 = [0]

# lip states (r12 frames -> local k), raw 0-3 (lipflap), from the r13 stem the build uses
LIP51 = []
R13.inject(LIP51, R9.F_S5, R13.lip_window("voice-s5.wav", 50.0, 52.7))
LIP54 = []
R13.inject(LIP54, R9.F_S5, R13.lip_window("voice-s5.wav", 57.45, 62.45, cap=False))
LAUGH = (k_of(round(57.55 * FPS) + R13.DSH), k_of(round(58.65 * FPS) + R13.DSH))   # local k [a, b)
BR = {}


def st(arr, k):
    return arr[k] if 0 <= k < len(arr) else 0


def _mouths54():
    """local k -> drawing: open (04a) never longer than 4 frames (then 2 half), laugh gaps of <= 2 frames filled"""
    lab = []
    for k in range(len(LIP54)):
        s = LIP54[k]
        if LAUGH[0] <= k < LAUGH[1]:
            lab.append("S5-04-laugh" if s >= 1 else "S5-04b")
        else:
            lab.append(("S5-04b", "S5-04-half", "S5-04a", "S5-04a")[s])
    run, k = 0, 0
    while k < len(lab):
        if lab[k] == "S5-04a":
            run += 1
            if run > 4:
                for j in range(k, min(k + 2, len(lab))):
                    if lab[j] == "S5-04a":
                        lab[j] = "S5-04-half"
                run, k = 0, k + 2
                continue
        else:
            run = 0
        k += 1
    for k in range(LAUGH[0], LAUGH[1]):
        if lab[k] == "S5-04b":
            j = k
            while j < LAUGH[1] and lab[j] == "S5-04b":
                j += 1
            if j - k <= 2 and k > LAUGH[0] and j < LAUGH[1]:
                for i in range(k, j):
                    lab[i] = "S5-04-laugh"
    return lab


M54 = _mouths54()


def mouth54(k):
    return M54[k] if 0 <= k < len(M54) else "S5-04b"


_plate5 = R9.plate5                       # r12's plate5_12 (colleague, screen off over 10 frames, ...)


def plate5_14d(name, k):
    if name == "s5-1":
        aid = "S5-01-open" if st(LIP51, k) >= 2 else "S5-01"
        BR[0] = aid
        return R8.load(aid)
    if name == "s5-4":
        C = R9.ANS_C
        # r12's 4-frame dissolve into 04c showed two phones on the new drawings (ear > lap): a hard swap at ANS_C
        if k >= C:
            BR[0] = "S5-04c"
            return R8.load("S5-04c")
        BR[0] = mouth54(k)
        return R8.load(mouth54(k))
    if name == "s5-6":
        f = CUR13[0]
        u = ease(min(1.0, max(0.0, (f - X6 + 1) / (D6 + 1))))
        BR[0] = f"S5-06 > 62 {u:.2f}"
        if u <= 0:
            return R8.load("S5-06")
        if u >= 1:
            return R8.load("S5-06-62")
        return R8.load("S5-06") * (1 - u) + R8.load("S5-06-62") * u
    if name == "s5-5":
        BR[0] = "S5-05"
    return _plate5(name, k)


if not plain:
    R8.load = R9.load = R10.load = S3.load = R12.load12 = R13.load13 = load14d
    R9.plate5 = plate5_14d

if __name__ == "__main__":
    print("S5-06 dissolve r13", X6, "-", X6 + D6, " laugh k", LAUGH, " ANS_C", R9.ANS_C, flush=True)
    outdir.mkdir(parents=True, exist_ok=True)
    for fr in range(a, b):
        BR.clear()
        CUR13[0] = fr
        R13.out(fr).save(outdir / f"f{fr:04d}.png")
        if show_map:
            print(fr, k_of(fr), BR.get(0, "-"), st(LIP54, k_of(fr)), flush=True)
    print("rendered", a, b, "->", outdir, "(r14b plain)" if plain else "(r14d scene 5 55b > 62)")
