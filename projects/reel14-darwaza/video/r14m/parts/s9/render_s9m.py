#!/usr/bin/env python3
"""Reel 14 Darwaza r14m package s9 (R14M-S9-BRIEF.md): scene 9, the swipe point. Renders r14l frames [a, b).

Base: the r14l chain (video/r14/render_r14l.py), imported unchanged; scene 9 r14l frame x = chain (r14f) frame x + 603
for x in [2294, 2887) (step 0: re-rendered unchanged, codec-level equal to r14l). Only R10.scene9 / R10.plate9 are
wrapped, so push, snow, light and every later step of the chain run as built.

What changes (r14l frames):
  [2343, 2418) corridor, his line: as r14l + one blink at the pause "...hoon. | Kaisi ho?" (2390-2393), eyes only.
  [2418, 2641) HER face (Mummy 68, lost look, bump, phone) carries her WHOLE line (was 2418-2500 + the corridor
               2500-2652): lip sync charted on the voice stem (closed = r13 S9-02a-m1 with its own closed jaw, mid =
               r13 S9-02a-m2 with its own jaw, open = the plate; one lower-face mask), a happy blink after "gayi?",
               a blink that turns her eyes to the front door at "aur ghanti...", the slow push matched to the old
               shot (6e-4 / frame) plus one soft eased push into her face on "ghanti aaram se bajana".
  [2641, 2857) HIS close, locked on the S9-04c head (the 04a > 04c whole-drawing dissolve is gone): features only.
               Eyes widen over ~1 s in the silence (normal > mid > wide), "...Mummy?" charted (closed m, mid u, closed
               mm, parted y), lips stay parted under "Rakhti hoon", one slow blink at "Beta. |" (the shock settles),
               eyes and mouth change to S9-04d (sad, lips closed) on "bahut kaam hai" (2801, through one half-lid frame). Push rate as the old close.
  [2857, 2887) colleague wide: unchanged (not in the clip).
Feature plates: art/r14m-s9/feat (registered on the locked plates by art/r14m-s9/prep notes in MANIFEST.md).

Usage (repo root): .venv-parler/bin/python projects/reel14-darwaza/video/r14m/parts/s9/render_s9m.py <outdir> <a> <b>
  [--old]  (--old: the r14l chain unchanged)   writes f<x>.png named by r14l frame x
"""
import importlib.util
import sys
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
PRJ = HERE.parents[3]
args = sys.argv[1:]
outdir, A, B = Path(args[0]), int(args[1]), int(args[2])
use_old = "--old" in args
sys.argv = [sys.argv[0], "/tmp", "0", "0"]
spec = importlib.util.spec_from_file_location("render_r14l", PRJ / "video/r14/render_r14l.py")
L = importlib.util.module_from_spec(spec)
spec.loader.exec_module(L)
R13, R10, R8 = L.R13, L.R10, L.R8
OFF = 603                                   # chain frame = r14l frame + OFF (scene 9)
K2X = 2299                                  # scene 9 local k = r14l x - K2X for x >= 2358
FEAT = PRJ / "art/r14m-s9/feat"
CACHE = {}


def img(n):
    if n not in CACHE:
        CACHE[n] = np.asarray(Image.open(FEAT / f"{n}.png").convert("RGB"), np.float32)
    return CACHE[n]


def msk(n):
    k = "m-" + n
    if k not in CACHE:
        CACHE[k] = (np.asarray(Image.open(FEAT / f"{n}.png").convert("L"), np.float32) / 255.0)[..., None]
    return CACHE[k]


def ease(u):
    u = min(max(u, 0.0), 1.0)
    return u * u * (3 - 2 * u)


def ranges(spec, default):
    """[(a, b, v)] inclusive r14l frames -> dict"""
    d = {}
    for a, b, v in spec:
        for x in range(a, b + 1):
            d[x] = v
    return lambda x: d.get(x, default)


# ---------------- her line, charted on stems-r14k-voice.wav (r14l clock): 0 closed, 1 mid, 2 open ----------------
HER_CHART = ranges([
    (2424, 2433, 1), (2434, 2441, 2), (2442, 2446, 1),                       # Be-taa!
    (2454, 2481, 1), (2482, 2486, 2), (2487, 2488, 1), (2489, 2494, 2), (2495, 2499, 1),   # School ki chhutti ho gayi?
    (2512, 2524, 1), (2525, 2530, 2), (2531, 2532, 1), (2533, 2537, 2), (2538, 2538, 1),   # Seedha ghar
    (2539, 2542, 2), (2543, 2544, 1), (2545, 2548, 2), (2549, 2551, 1),                    # aana...
    (2560, 2563, 2), (2564, 2571, 1), (2572, 2574, 2), (2575, 2591, 1),                    # aur ghanti
    (2592, 2600, 2), (2601, 2601, 1), (2602, 2609, 2), (2610, 2614, 0),                    # aaram (m closed)
    (2615, 2619, 1), (2620, 2621, 0), (2622, 2623, 2), (2624, 2624, 1),                    # se b(closed)a
    (2625, 2628, 2), (2629, 2631, 1), (2632, 2636, 2), (2637, 2640, 1),                    # jaana!
], 0)
# consonant breaks inside long mid runs (k, l-k, tt, dh, t, the glottal stop before "aaram"): the lips meet for a
# frame, so no mouth shape holds still for more than about 0.4 s while she talks
_BREAKS = {2458, 2467, 2476, 2477, 2523, 2580, 2590}
_chart0 = HER_CHART
HER_CHART = lambda x: 0 if x in _BREAKS else _chart0(x)        # noqa: E731
LEAD = 1                                                                     # picture leads the sound by 1 frame


def her_mouth(x):
    return HER_CHART(x + LEAD)


# eyes: o open (looking up right, the plate), h half, c closed, hl half looking left, l left (at the front door)
HER_EYES = ranges([(2502, 2502, "h"), (2503, 2504, "c"), (2505, 2505, "h"),
                   (2554, 2554, "h"), (2555, 2556, "c"), (2557, 2557, "hl"), (2558, 2640, "l")], "o")
EYEF = {"h": "her-eyes-half", "c": "her-eyes-closed", "l": "her-eyes-left", "hl": "her-eyes-half-left"}
HER0, HER1 = 2418, 2641
HER_ANCHOR = (0.60, 0.38)                    # her face: the push goes into her (r14l s9-2 anchor was 0.52, 0.30)
RATE_HER = 6e-4                              # = r14l's s9-2 push rate (zrate(82) = RATE)
BUMP = (2584, 2641, 0.030)                   # "aaram se bajana": one soft eased push into her face


def her_plate(x):
    base = R8.load("S9-02a")                 # the chain's plate (bump ledger), open laugh
    s = her_mouth(x)
    p = base if s == 2 else img("her-m0" if s == 0 else "her-m1")
    e = HER_EYES(x)
    if e != "o":
        m = msk("her-eyes-mask")
        p = p * (1 - m) + img(EYEF[e]) * m
    return p


def her_z(x):
    j = x - HER0
    b0, b1, amt = BUMP
    return 1.0 + RATE_HER * j + amt * ease((x - b0) / (b1 - b0))


# ---------------- his close: S9-04c locked head ----------------
CL0, CL1 = 2641, 2857
RATE_CL = R8.zrate(204)                      # = r14l's s9-4 push rate
CL_ANCHOR = (0.40, 0.32)                     # r14l's s9-4 anchor
# eye keys: (x_from, state) with soft features dissolves of n frames into each state
# straight swaps (features dissolves doubled the brows: ghosts); the mid drawing is the widening's in-between, the
# half-lid frames are the blink's, and one half-lid frame carries the change into S9-04d's sad eyes
EYE_KEYS = [(2641, "n", 0), (2651, "mid", 0), (2662, "wide", 0), (2747, "half", 0), (2749, "closed", 0),
            (2754, "half", 0), (2756, "n", 0), (2800, "half", 0), (2801, "sad", 0),
            (2836, "half", 0), (2837, "closed", 0), (2839, "half", 0), (2840, "sad", 0)]   # a quick blink after "kaam hai"
EYE_IMG = {"mid": "b04c-eyes-mid", "wide": "b04c-eyes-wide", "half": "b04c-eyes-half", "closed": "b04c-eyes-closed",
           "sad": "b04d-on-b04c"}
# mouth: 0 closed (S9-04d's lips), 1 parted (the 04c plate); 2800-2806 eases to 04d with the eyes
HIS_MOUTH = ranges([(2673, 2678, 1), (2681, 2800, 1)], 0)


def his_eyes_plate(state, base):
    if state == "n":
        return base
    if state == "sad":
        m = msk("b04d-eyes-mask")
        return base * (1 - m) + img("b04d-on-b04c") * m
    return img(EYE_IMG[state])                # full plate = base outside its eye mask


def his_plate(x):
    base = R8.load("S9-04c") if "S9-04c" not in CACHE else CACHE["S9-04c"]
    CACHE["S9-04c"] = base
    # eyes
    cur, prev, w = EYE_KEYS[0][1], None, 1.0
    for i, (x0, st, n) in enumerate(EYE_KEYS):
        if x >= x0:
            prev, cur = (EYE_KEYS[i - 1][1] if i else st), st
            w = 1.0 if n == 0 else min(1.0, (x - x0 + 1) / (n + 1))
    E = his_eyes_plate(cur, base)
    if w < 1.0:
        E = his_eyes_plate(prev, base) * (1 - w) + E * w
    U = np.maximum(msk("b04c-eyes-mask"), msk("b04d-eyes-mask"))
    p = base * (1 - U) + E * U
    # mouth
    mm = msk("b04d-mouth-mask")
    closed = base * (1 - mm) + img("b04d-on-b04c") * mm
    M = closed if HIS_MOUTH(x) == 0 else base   # lips close with 04d's sad eyes at 2801
    return p * (1 - mm) + M * mm


# ---------------- corridor blink (s9-1) ----------------
S01_EYES = ranges([(2390, 2390, "half"), (2391, 2392, "closed"), (2393, 2393, "half")], None)

if not use_old:
    _plate9 = R10.plate9
    _scene9 = R10.scene9

    def plate9_m(nm, k):
        p = _plate9(nm, k)
        if nm == "s9-1" and k >= 59:
            e = S01_EYES(k + K2X)
            if e:
                m = msk("s01-eyes-mask")
                p = p * (1 - m) + img(f"s01-eyes-{e}") * m
        return p

    def scene9_m(k):
        x = k + K2X
        if k >= 119 and HER0 <= x < HER1:
            return R10.view(her_plate(x), her_z(x), HER_ANCHOR, "s9-2")
        if k >= 119 and CL0 <= x < CL1:
            return R10.view(his_plate(x), 1.0 + RATE_CL * (x - CL0), CL_ANCHOR, "s9-4")
        return _scene9(k)

    R10.plate9 = plate9_m
    R10.scene9 = scene9_m

if __name__ == "__main__":
    outdir.mkdir(parents=True, exist_ok=True)
    for x in range(A, B):
        fr = x + OFF
        L.R14F.R14E.BR.clear()
        L.R14F.R14E.CUR[0] = L.R14F.R14E.R14D.CUR13[0] = fr
        R13.out(fr).save(outdir / f"f{x:04d}.png")
    print("rendered r14l", A, B, "->", outdir, "(r14l chain)" if use_old else "(r14m s9)")
