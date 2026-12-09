#!/usr/bin/env python3
"""Reel 14 Darwaza r14n package n9 (R14N-S9-BRIEF.md): scene 9 shorter and alive.

Base: video/r14m/parts/s9/render_s9m.py (r14m's scene 9 = the r14l chain + its features), imported; step 0 re-rendered
it unchanged against r14m (mean 1.83). Frames are numbered on the r14l clock inside (x); r14m frame = x - 12.

What changes (r14l x / r14m frame):
  HER face x [2418, 2641) / [2406, 2629):
    - mouth re-charted on the voice stem (S-n3): open (the plate) on every loud open vowel, mid and closed alternate on
      the rest, so the mouth changes at least every 4 frames; closed on the B of "Beta", the m of "aaram", the b of
      "bajana"
    - (her free hand on the pallu was REJECTED by Sourabh 2026-12-09, wrong hand turn: removed; her hand stays out of
      frame as in r14m)
    - a 1 s cutaway x [2567, 2597): the shut front door with scene 8's small dusty school shoes at its foot (door-day3a, redrawn from scratch at child scale after the first insert was rejected) (her eyes went to the
      door at 2558), her voice runs on; back on her face for "...ram se bajana!" with the soft push into her face
  HIS close x [2641, 2744) / [2629, 2732), then the scene cuts to scene 10 (r14m 2875):
    - eyes: normal, mid (2651, the dawning), the "...Mummy?" with a rounded "oo" on "Mu" (n-9), closed on both m
    - the line goes dead (disconnect tone from r14m 2690): eyes go wide (x 2704), the phone hand drops (x 2710 slip, 2714 collar,
      2716 chest, 2718 bottom edge, 2719 gone; one revealed under-layer, so the ear never changes), stunned hold
  Her line "Rakhti hoon..." and the colleague wide are cut (r14m [2732, 2875), picture and audio, by the integrator).

Usage (repo root): .venv-parler/bin/python projects/reel14-darwaza/video/r14n/parts/n9/render_n9.py <outdir> <a> <b>
  a, b: r14m frames; writes f<r14m>.png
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
sys.argv = [sys.argv[0], "/tmp", "0", "0"]
spec = importlib.util.spec_from_file_location("render_s9m", PRJ / "video/r14m/parts/s9/render_s9m.py")
M = importlib.util.module_from_spec(spec)
spec.loader.exec_module(M)
R8, R10, R13, L = M.R8, M.R10, M.R13, M.L
SHIFT = 12                                     # r14m = r14l - 12 here
FN = PRJ / "art/r14n-s9/feat"
CACHE = {}


def img(n):
    if n not in CACHE:
        CACHE[n] = np.asarray(Image.open(FN / f"{n}.png").convert("RGB"), np.float32)
    return CACHE[n]


def msk(n, blur=0):
    k = "m-" + n
    if k not in CACHE:
        CACHE[k] = (np.asarray(Image.open(FN / f"{n}.png").convert("L"), np.float32) / 255.0)[..., None]
    return CACHE[k]


def ranges(spec, default):
    d = {}
    for a, b, v in spec:
        for x in range(a, b + 1):
            d[x] = v
    return lambda x: d.get(x, default)


# ---------------- her mouth: charted on stems-r14k-voice.wav (r14l clock), 0 closed, 1 mid, 2 open ----------------
# open on the loud open vowels (above about -12.5 dB), mid on the rest of the voiced frames, closed on the stops and
# the labials; no shape held more than 4 frames while she talks (tools/chart_her.py prints the levels it read)
HER_CHART = ranges([
    (2418, 2423, 0),                                                          # B (lips shut before the burst)
    (2424, 2427, 1), (2428, 2430, 2), (2431, 2432, 1), (2433, 2433, 0),       # Be- | t
    (2434, 2437, 2), (2438, 2439, 1), (2440, 2441, 2), (2442, 2444, 1),       # taa! (the laugh in it)
    (2455, 2457, 1), (2458, 2458, 0), (2459, 2459, 1),                        # S-ch (School)
    (2460, 2463, 2), (2464, 2465, 1), (2466, 2467, 0),                        # -ool | k
    (2468, 2469, 2), (2470, 2473, 1), (2474, 2475, 2),                        # ki chhu-
    (2476, 2478, 0), (2479, 2479, 1), (2480, 2482, 2), (2483, 2483, 1),       # tt | -i ho
    (2484, 2486, 2), (2487, 2488, 1), (2489, 2491, 2), (2492, 2493, 1),       # ga- | -yi?
    (2494, 2494, 0), (2495, 2495, 2), (2496, 2497, 1),
    (2518, 2520, 1), (2521, 2521, 0), (2522, 2523, 1), (2524, 2524, 0),       # See- | dh
    (2525, 2526, 1), (2527, 2529, 2), (2530, 2530, 1), (2531, 2531, 0),       # -aa | gh
    (2532, 2534, 1), (2535, 2537, 2), (2538, 2538, 1), (2539, 2541, 2),       # -ar aa-
    (2542, 2542, 1), (2543, 2543, 0), (2544, 2547, 1),                        # n | -a...
    (2560, 2563, 2), (2564, 2567, 1),                                         # aur (then the door insert)
    (2597, 2600, 2), (2601, 2602, 1), (2603, 2606, 2), (2607, 2607, 1),       # ...aa | r | aa-
    (2608, 2611, 2), (2612, 2614, 0),                                         # -a | m (lips shut)
    (2615, 2615, 1), (2616, 2616, 0), (2617, 2617, 1), (2618, 2619, 2),       # s | e
    (2620, 2620, 0), (2621, 2621, 1), (2622, 2623, 2), (2624, 2625, 1),       # b | -a | j
    (2626, 2628, 2), (2629, 2629, 0), (2630, 2633, 1),                        # -aa | n | -aa! (fading)
], 0)
LEAD = 1


def her_mouth(x):
    return HER_CHART(x + LEAD)


DOOR0, DOOR1 = 2567, 2597                     # the cutaway (r14l x), 30 frames
BUMP = (2597, 2641, 0.030)                    # the soft eased push into her face, from the return to her


def her_plate(x):
    base = R8.load("S9-02a")
    s = her_mouth(x)
    p = base if s == 2 else M.img("her-m0" if s == 0 else "her-m1")
    e = M.HER_EYES(x)
    if e != "o":
        m = M.msk("her-eyes-mask")
        p = p * (1 - m) + M.img(M.EYEF[e]) * m
    return p


def her_z(x):
    j = x - M.HER0
    b0, b1, amt = BUMP
    return 1.0 + M.RATE_HER * j + amt * M.ease((x - b0) / (b1 - b0))


DOOR_ANCHOR = (0.35, 0.72)                    # the shoes
DOOR_RATE = 8e-4


def door_plate():
    if "door" not in CACHE:
        im = Image.open(PRJ / "art/r14n-s9/up/door-day3a-hd.png").convert("RGB").resize((R8.PW, R8.PH), Image.LANCZOS)
        CACHE["door"] = np.asarray(im, np.float32)
    return CACHE["door"]


# ---------------- his close ----------------
CL0, CL1 = 2641, 2744                         # r14m [2629, 2732)
EYE_KEYS = [(2641, "n"), (2651, "mid"), (2704, "wide")]
TONE0 = 2702                                  # disconnect tone starts (r14m 2690)
HAND = ranges([(2710, 2713, "his-hand-down"), (2714, 2715, "his-hand-mid0"), (2716, 2717, "his-hand-mid"), (2718, 2718, "his-hand-low"),
               (2719, 2743, "his-hand-gone")], None)
# mouth: 0 closed (04d's lips), 1 parted (the 04c plate), 3 rounded "oo"; picture leads 1 frame
HIS_MOUTH = ranges([(2673, 2677, 3), (2678, 2679, 0), (2680, 2743, 1)], 0)


def his_plate(x):
    base = R8.load("S9-04c")
    st = "n"
    for x0, s in EYE_KEYS:
        if x >= x0:
            st = s
    E = M.his_eyes_plate(st, base)
    U = np.maximum(M.msk("b04c-eyes-mask"), M.msk("b04d-eyes-mask"))
    p = base * (1 - U) + E * U
    mm = M.msk("b04d-mouth-mask")
    s = HIS_MOUTH(x)
    if s == 0:
        p = p * (1 - mm) + (base * (1 - mm) + M.img("b04d-on-b04c") * mm) * mm
    elif s == 3:
        mu = msk("b04c-mouth-u-mask")
        p = p * (1 - mu) + img("b04c-mouth-u") * mu
    h = HAND(x)
    if h:
        m = msk("his-limb-mask")
        p = p * (1 - m) + img(h) * m
    return p


_scene9 = M.R10.scene9                        # r14m's scene9_m


def scene9_n(k):
    x = k + M.K2X
    if k >= 119 and DOOR0 <= x < DOOR1:
        return R10.view(door_plate(), 1.0 + DOOR_RATE * (x - DOOR0), DOOR_ANCHOR, "s9-2")
    if k >= 119 and M.HER0 <= x < M.HER1:
        return R10.view(her_plate(x), her_z(x), M.HER_ANCHOR, "s9-2")
    if k >= 119 and CL0 <= x < CL1:
        return R10.view(his_plate(x), 1.0 + M.RATE_CL * (x - CL0), M.CL_ANCHOR, "s9-4")
    return _scene9(k)


R10.scene9 = scene9_n

if __name__ == "__main__":
    outdir.mkdir(parents=True, exist_ok=True)
    for f in range(A, B):
        x = f + SHIFT
        assert x < CL1, "his close ends at r14m 2732 (the rest of scene 9 is cut)"
        fr = x + M.OFF
        L.R14F.R14E.BR.clear()
        L.R14F.R14E.CUR[0] = L.R14F.R14E.R14D.CUR13[0] = fr
        R13.out(fr).save(outdir / f"f{f:04d}.png")
    print("rendered r14m", A, B, "->", outdir, "(r14n n9)")
