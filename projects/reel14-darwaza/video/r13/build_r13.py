#!/usr/bin/env python3
"""Reel 14 Darwaza r13 (BUILD-R13-BRIEF.md, 2026-12-08) = r12 (build_r12.py, imported unchanged) + Sourabh's r12 notes
+ every art13 / art13b drawing + the r13 sound (sound/r13: new takes, perspective; the flight insert mixed by
video/r13/mix_flight_r13.py into sound/r13/reel-r13-flight.wav).

Clock: r12's, with ONE change, the flight restored (his note 1) at the S3 > S4 hard cut (r12 frame C = 1235):
  r13 f < C            : r12 frame f
  C <= f < C + INS     : the flight insert, local q = f - C (INS = 170 frames, 5.67 s):
                         q  0-19  her at the dusk porch, the plane crossing the sky (r8 scene 4 local 30-49)
                         q 20-40  0.7 s dissolve sky into sky (r8 local 50-70: shot 1's jet out, 1b's in late)
                         q 41-79  the jet above the clouds, sliding (r8 local 71-109)
                         q 80-169 the snowy airport (r8 local 110-199): "Mummy! Pahunch gaya!" DIRECT, lip flap on the
                                  r8 clock (the same take: line 1.0 s after the cut, as the sound kit), snow, breath puffs
  f >= C + INS         : r12 frame f - INS + TRIM (TRIM = 48: her chair shot loses its 1.6 s of listening to line A,
                         which is now his on the airport; it opens 0.5 s before her exhale)
  Net +122 frames (+4.07 s): 4859 > 4981 frames.
Drawings: video/r13/art (looked up before video/r12/art). Every paste is a region patch on the locked hd plate (gain
matched), as r12. Usage (repo root): .venv-parler/bin/python projects/reel14-darwaza/video/r13/build_r13.py <name>
  [--frames a,b,c] (r13 frames) [--video-only]
"""
import importlib.util
import json
import math
import subprocess
import sys
from pathlib import Path

import cv2
import numpy as np
import scipy.ndimage as nd
from PIL import Image, ImageDraw, ImageFilter

HERE = Path(__file__).resolve().parent
PRJ = HERE.parents[1]
ROOT = PRJ.parents[1]
_argv = sys.argv; sys.argv = [sys.argv[0]]
spec = importlib.util.spec_from_file_location("build_r12", PRJ / "video/r12/build_r12.py")
R12 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(R12)
sys.argv = _argv
E, R11, R10, R9, R8 = R12.E, R12.R11, R12.R10, R12.R9, R12.R8
S2, S3, HK = R12.S2, R12.S3, R12.HK
FPS, W, H, CACHE, PW, PH = R8.FPS, R8.W, R8.H, R8.CACHE, R8.PW, R8.PH
ART13, ART12 = HERE / "art", PRJ / "video/r12/art"
AUDIO = PRJ / "sound/r13/reel-r13-flight.wav"
T = R12.T
ease, seq_weight = R12.ease, R12.seq_weight

# ---------------- clock ----------------
C, INS, TRIM = 1235, 170, 48
NF13 = R12.NF12 + INS - TRIM                                  # 4981
DSH = INS - TRIM                                              # 122


def f13_to_r12(f):
    if f < C:
        return f
    if f < C + INS:
        return None
    return f - INS + TRIM


def r12_to_r13(f12):
    return f12 if f12 < C else f12 + DSH


def r12_to_r10(f12):
    return E.pic_map(R12.map12(f12))


# ---------------- art lookup: r13 first, then r12 ----------------
def artpath(aid):
    for d in (ART13, ART12):
        p = d / f"{aid}.png"
        if p.exists():
            return p
    return None


def have(aid):
    return artpath(aid) is not None


def art_rgb(aid):
    k = "art-" + aid
    if k not in CACHE:
        im = Image.open(artpath(aid)).convert("RGB")
        if im.size != (PW, PH):
            im = im.resize((PW, PH), Image.LANCZOS)
        CACHE[k] = np.asarray(im, np.float32)
    return CACHE[k]


R12.have, R12.art_rgb = have, art_rgb
apply_art = R12.apply_art

# ---------------- plates replaced at the loader (art13 / art13b) ----------------
_load12 = R8.load                                             # r12's loader (bump ledger etc.)
_load0 = R12._load0                                           # the raw hd plates
# art13b #1: Beta 30 exhausted, every frame of him in scene 5 (the drawing has the plate's own id)
EXH = [n for n in ("S5-02a", "S5-02b", "S5-02c", "S5-03a", "S5-03b", "S5-03i", "S5-03c") if (ART13 / f"{n}.png").exists()]
# art13: grey streaks (#8 #27), wet tease (#11), the peak face (#11), the eye line (#42), the lamp-locked boys plates
SWAP13 = {"S3-02f": "S3-02f-gr", "S9-04a": "S9-04a-gr", "S9-04b": "S9-04b-gr", "S9-04c": "S9-04c-gr",
          "S9-04d": "S9-04d-gr", "S3-03b": "S3-03b-wet", "S3-03b-m-closed": "S3-03b-m-closed-wet",
          "S3-05c-cu": "S3-05c-cu-pk", "S10-16a": "S10-16a-e", "S10-16b": "S10-16b-e", "S10-17": "S10-17-e",
          "S10-15": "S10-15-sb"}
SWAP13 = {a: b for a, b in SWAP13.items() if (ART13 / f"{b}.png").exists()}


def load13(name):
    if name in EXH:
        k = "x13-" + name
        if k not in CACHE:
            CACHE[k] = apply_art(_load12(name), name, "x13-" + name, minpix=150, grow=10)
        return CACHE[k]
    if name in SWAP13:
        k = "s13-" + name
        if k not in CACHE:
            CACHE[k] = apply_art(_load12(name), SWAP13[name], "s13-" + name, minpix=150, grow=10)
        return CACHE[k]
    return _load12(name)


R8.load = load13
R9.load = load13
R10.load = load13
S3.load = load13
R12.load12 = load13

# the S3-02f breath drawing (r12) gets the grey streak too: its art is replaced by art13's -br-gr
_art_rgb0 = art_rgb
if have("S3-02f-br-gr"):
    def art_rgb(aid):                                          # noqa: F811
        return _art_rgb0("S3-02f-br-gr" if aid == "S3-02f-br" else aid)
    R12.art_rgb = art_rgb

# the S10-17 sob drawing on the new eye line (art13 #42)
if have("S10-17-sob-e"):
    _art_rgb1 = R12.art_rgb

    def art_rgb2(aid):
        return _art_rgb1("S10-17-sob-e" if aid == "S10-17-sob" else aid)
    R12.art_rgb = art_rgb2

# ---------------- scene 2: the switch is the brass box from the start (art13 #4) ----------------
_s2load = S2.load
S2SW = {"S2-02a": "S2-02a-sw", "S2-02b": "S2-02b-sw", "S2-03a": "S2-03a-sw", "S2-03b": "S2-03b-sw",
        "S2-03-plate": "S2-03-plate-sw"}


def s2load13(name):
    if name in S2SW and have(S2SW[name]):
        k = "s2sw-" + name
        if k not in CACHE:
            b = _s2load(name)
            if b.shape[:2] != (PH, PW):                       # the S2 plates are 2557 tall: paste on a 2559 copy
                big = cv2.resize(b, (PW, PH), interpolation=cv2.INTER_CUBIC)
                d = apply_art(big, S2SW[name], "s2sw-" + name, minpix=150, grow=10) - big
                b = b + cv2.resize(d, (b.shape[1], b.shape[0]), interpolation=cv2.INTER_AREA)
            else:
                b = apply_art(b, S2SW[name], "s2sw-" + name, minpix=150, grow=10)
            CACHE[k] = b
        return CACHE[k]
    return _s2load(name)


S2.load = s2load13

# ---------------- scene 3: trolley step + tug (#7), the cab wave (#12) ----------------
FR = R8.FR
_plate3 = R8.plate3


def plate3_13(name, k):
    if name == "01a" and have("S3-01a-tg"):
        a = FR["s01a"] + 3 * R8.WALK_N                           # 01a reached (r11 shows the shot from w3)
        if a <= k < a + 14:
            return R8.load("S3-01a")
        if a + 14 <= k < a + 24:
            return apply_art(R8.load("S3-01a"), "S3-01a-st", "S3-01a")
        if k >= a + 24:
            return apply_art(R8.load("S3-01a"), "S3-01a-tg", "S3-01a")
    if name == "05cu" and "S3-05c-cu" in SWAP13 and k >= FR["out"] - 52:
        return R8.cu("S3-05c-cu")                                # the peak face holds (the old catch face would undo it)
    if name == "04fg" and have("S3-04f-w1"):
        base = _plate3(name, k)                                  # the mouth (04f / 04g patch)
        cyc = ("S3-04f-w1", "S3-04f-w2", "S3-04f-w3", "S3-04f-w2")
        aid = cyc[((k - FR["L4"]) // 3) % 4]
        return apply_art(base, aid, "S3-04f-wave", mask_base=R8.load("S3-04f"), box=(0.0, 0.2, 0.40, 0.75))
    return _plate3(name, k)


R8.plate3 = plate3_13

# ---------------- the flight insert (his note 1) ----------------
K0 = 30                                                       # r8 scene 4 local of q = 0
QA = 80                                                       # q of the cut into the airport (r8 local 110)


def _kit_lip():
    """his airport line's lip states from the sound kit's own line (file t 0.5 = the cut = r8 local 110)"""
    raw = json.loads(subprocess.run([sys.executable, str(ROOT / "scripts/lipflap.py"),
                                     str(PRJ / "sound/r13/airport/airport-line.wav"), "30"],
                                    capture_output=True, check=True, text=True).stdout)["states"]
    st = R9.S3.cap_open(raw)
    return [0] * 95 + list(st)                                 # index = r8 local k (k = i + 95)


R8.LIP_4 = _kit_lip()
R8.KG = 110 + 30 + 49                                         # "gaya!" ends (kit: line 1.50-3.06 s, cut at 0.50)


def flight(q):
    T[0] = 1251                                                # layer clock (no layer on these tags)
    R8.CUR[0] = R8.F_S4 + K0 + q
    if q < QA:
        k = K0 + q
        return R8.scene4(R8.F_S4 + k)
    k = 110 + (q - QA)
    return R8.shot4(2, k)


# ---------------- scene 5: exhausted Beta 30 (art13b #1); colleague walk-in (r12) reads r13's w1..w3 ----------------
# (R12.colleague uses have()/art_rgb(): the r13 w1..w3 are found first; its base S5-02b is the exhausted one)

# ---------------- scene 7: her head rising (#22), the slow blink on the floor face (#39) ----------------
_plate7w = R9.plate7w


def plate7w13(k):
    if have("S7-H0-r2") and 18 <= k < 24:                         # H0 > r1 > r2 > H1 on threes (Hi replaced)
        aid = "S7-H0-r1" if k < 21 else "S7-H0-r2"
        return R9.wplate("r13-" + aid, apply_art(R8.load("S7-H0"), aid, "S7-H0r", mask_base=_load0("S7-H0")))
    return _plate7w(k)


R9.plate7w = plate7w13
_plate7c = R9.plate7c
BLINK7 = 220                                                  # S7 local: on the hold after "ungli kyun hata li?"


def plate7c13(k):
    p = _plate7c(k)
    if k >= 205 and have("S7-H3-cu-k2"):
        # a slow sad blink: open > k1 > k2 (held 8) > k1 > open, on threes
        seq = [(BLINK7, "S7-H3-cu-k1"), (BLINK7 + 3, "S7-H3-cu-k2"), (BLINK7 + 14, "S7-H3-cu-k1"), (BLINK7 + 17, None)]
        cur = None
        for s, a in seq:
            if k >= s:
                cur = a
        if cur and k < BLINK7 + 17:
            return apply_art(p, cur, "S7-H3-cu-k", mask_base=R8.load("S7-H3-cu"), box=(0.3, 0.15, 0.75, 0.48))
    return p


R9.plate7c = plate7c13

# ---------------- scene 8: the boys on one locked plate, in-betweens (#19) ----------------
_plate8 = R10.plate8


def plate8_13(nm, k):
    if nm == "s8-5" and have("S8-05b-L"):
        box = (0.0, 0.25, 1.0, 1.0)
        if k < 246:
            return R8.load("S8-05a")
        seq = ["S8-05-j1", "S8-05-j1", "S8-05-j2", "S8-05-j2"]
        aid = seq[k - 246] if k - 246 < 4 else "S8-05b-L"
        return apply_art(R8.load("S8-05a"), aid, "S8-05L", box=box, minpix=800)
    if nm == "s8-6" and have("S8-06b-L"):
        if 395 <= k < 399:
            aid = "S8-06-j1" if k < 397 else "S8-06-j2"
            return apply_art(R8.load("S8-06a"), aid, "S8-06L", box=(0.0, 0.25, 1.0, 1.0), minpix=800)
        if k >= 399:
            return apply_art(R8.load("S8-06a"), "S8-06b-L", "S8-06L", box=(0.0, 0.25, 1.0, 1.0), minpix=800)
    return _plate8(nm, k)


# ---------------- scene 9: re-staged STANDING by the snowy window (his note 3, art13b) ----------------
S9S = have("S9-01s")
LIP9S = []                                                     # filled from the r13 voice stem (his "two minute")
MBOX9S = (0.38, 0.27, 0.62, 0.40)


def s9s_plate(k, face):
    """S9-01s with his mouth on his line (m1 open, m2 half), or a features change (f, b) dissolving on the locked head"""
    base = art_rgb("S9-01s")
    if face is None:
        s = R8.st(LIP9S, k)
        if s >= 2:
            return apply_art(base, "S9-01s-m1", "S9s-m", box=MBOX9S, grow=6, feather=3.0, minpix=50)
        if s == 1:
            return apply_art(base, "S9-01s-m2", "S9s-m", box=MBOX9S, grow=6, feather=3.0, minpix=50)
        return base
    return face


_plate9 = R10.plate9
F9C = dict(f0=207, f1=217, b0=290, b1=300)                    # s9-3 local: smile fades on "Seedha ghar aana", brows up


def plate9_13(nm, k):
    if S9S and nm == "s9-1":
        return s9s_plate(k, None)
    if S9S and nm == "s9-3":
        base = art_rgb("S9-01s")
        fa = apply_art(base, "S9-01s-f", "S9s-face", box=(0.3, 0.15, 0.7, 0.45), minpix=50)
        if k < F9C["f0"]:
            return base
        if k < F9C["f1"]:
            u = (k - F9C["f0"] + 1) / (F9C["f1"] - F9C["f0"] + 1)
            return base * (1 - u) + fa * u
        if k < F9C["b0"]:
            return fa
        fb = apply_art(base, "S9-01s-b", "S9s-face", box=(0.3, 0.15, 0.7, 0.45), minpix=50)
        if k < F9C["b1"]:
            u = (k - F9C["b0"] + 1) / (F9C["b1"] - F9C["b0"] + 1)
            return fa * (1 - u) + fb * u
        return fb
    if nm == "s9-2" and have("S9-02a-m1"):                    # her mouth closes on the B and the ch (#26)
        s = R8.st(R10.LIP9M, k)
        base = R8.load("S9-02a")                               # -bp (r12 bump ledger), the open laugh
        if s >= 2:
            return base
        aid = "S9-02a-m2" if s == 1 else "S9-02a-m1"
        return apply_art(base, aid, "S9-02m", mask_base=base, box=(0.40, 0.33, 0.70, 0.50), minpix=50, grow=8)
    return _plate9(nm, k)


# the standing plate's window: falling snow behind the glass
R12.SNOWBOX["s9-1"] = [(0.0, 0.02, 0.31, 0.80)] if S9S else R12.SNOWBOX["s9-1"]
R12.SNOWBOX["s9-3"] = R12.SNOWBOX["s9-1"]

# ---------------- scene 10 ----------------
_plate10 = R10.plate10
B11 = R10.SW10["b11"]


def plate10_13(nm, k):
    if nm == "s10-11" and have("S10-11-a3") and B11 - 8 <= k < B11:
        # her arm from clasped to "itna sa" (a1 a2 a3 on twos, from 8 frames before 11b), his head turns (h1 h2)
        j = (k - (B11 - 8)) // 2
        p = R8.load("S10-11a")
        if j >= 1:
            p = apply_art(p, ("S10-11-a1", "S10-11-a2", "S10-11-a3")[min(j - 1, 2)], "S10-11arm",
                          mask_base=_load0("S10-11a"), box=(0.12, 0.30, 0.52, 0.58))
        if j >= 2:
            p = apply_art(p, ("S10-11-h1", "S10-11-h2")[min(j - 2, 1)], "S10-11head",
                          mask_base=_load0("S10-11a"), box=(0.50, 0.12, 0.74, 0.32))
        return p
    if nm == "s10-15" and have("S10-15-p3"):
        base = R10.m10("S10-15", R10.LIP10M, k)                 # S10-15-sb (his sob face) with her mouth flap
        off = R12.k10_to_r11(k) - k
        t11 = k + off
        L = 4520                                                # "Ghar jaiye, Beta" (r11 150.67 s)
        # two wipe strokes down his cheek: p1 > p2 > p3 on twos, hold, back up p2 > p1 on twos
        aid = None
        for s0 in (L + 8, L + 52):
            d = t11 - s0
            if 0 <= d < 6:
                aid = ("S10-15-p1", "S10-15-p2", "S10-15-p3")[d // 2]
            elif 6 <= d < 18:
                aid = "S10-15-p3"
            elif 18 <= d < 22:
                aid = ("S10-15-p2", "S10-15-p1")[(d - 18) // 2]
        if aid:
            return apply_art(base, aid, "S10-15-p", mask_base=R8.load("S10-15"), hole=R10.MBOX["S10-15"])
        return base
    return _plate10(nm, k)


R10.plate8, R10.plate9, R10.plate10 = plate8_13, plate9_13, plate10_13

# ---------------- the blind judges' code fixes ----------------
R12.LOCK.discard("s10-14")                                    # judge 1: the wide of the bow was "completely frozen"
_layers = R12.layers


def moth_shadows(arr, t):
    """judge 2: the doorbell wall after his hand leaves was static: two moth shadows from the porch lamp off frame cross
    the wall (soft, 10 % dark, wings flutter)"""
    out = arr
    yy, xx = np.mgrid[0:PH:4, 0:PW:4].astype(np.float32)
    dark = np.zeros_like(xx)
    for i, (per, ph, r) in enumerate(((52.0, 0.0, 70.0), (71.0, 2.4, 55.0))):
        a = 6.283 * t / per + ph
        cx = PW * (0.5 + 0.38 * math.cos(a) + 0.05 * math.sin(t / 5.0 + i))
        cy = PH * (0.32 + 0.20 * math.sin(a * 1.3 + i))
        fl = 0.6 + 0.4 * abs(math.sin(t * 1.7 + i))
        dark = np.maximum(dark, np.exp(-(((xx - cx) / (r * 1.6 * fl)) ** 2 + ((yy - cy) / r) ** 2)))
    d = cv2.resize(cv2.GaussianBlur(dark, (0, 0), 3), (PW, PH))[..., None]
    return out * (1 - 0.10 * d)


def layers13(tag, arr):
    arr = _layers(tag, arr)
    if tag == "s10-13":
        arr = moth_shadows(arr, T[0])
    return arr


R12.layers = layers13

# ---------------- lip flap: the new takes (sound/r13/NEW-TAKES.md) on the scenes' own clocks ----------------
VOX = PRJ / "sound/r13/stems"
TMP = HERE / "work" / "lip"


def lip_window(stem, a, b, cap=True):
    """lip states (r12 frames) for the r13 voice stem over [a, b] s (lipflap on the clipped line)"""
    TMP.mkdir(parents=True, exist_ok=True)
    wav = TMP / f"{stem}-{a:.2f}.wav"
    if not wav.exists():
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{a:.3f}", "-t", f"{b - a:.3f}", "-i", str(VOX / stem),
                        "-ac", "1", str(wav)], check=True)
    raw = json.loads(subprocess.run([sys.executable, str(ROOT / "scripts/lipflap.py"), str(wav), "30"],
                                    capture_output=True, check=True, text=True).stdout)["states"]
    st = R9.S3.cap_open(raw) if cap else raw
    f0 = int(round(a * FPS))
    return {f0 + i: s for i, s in enumerate(st)}


def inject(states, f_scene0_r10, win):
    """write the new states into a scene's local array: r12 frame -> r10 frame -> local"""
    n = 0
    for f12, s in win.items():
        k = r12_to_r10(f12) - f_scene0_r10
        if k < 0:
            continue
        while len(states) <= k:
            states.append(0)
        states[k] = s; n += 1
    return n


LIPLOG = {}
LIPLOG["s5 mummy"] = inject(R9.LIP_5M, R9.F_S5, lip_window("voice-s5.wav", 57.45, 62.45))
LIPLOG["s8 m1-m3"] = inject(R10.LIP8M, R10.F_S8, lip_window("voice-s8.wav", 85.30, 89.40, cap=False))
LIPLOG["s9 mummy"] = inject(R10.LIP9M, R10.F_S9, lip_window("voice-s9.wav", 96.70, 99.50))
LIPLOG["s10 aa-gaya"] = inject(R10.LIP10M, R10.F_S10, lip_window("voice-s10.wav", 117.20, 120.10, cap=False))
_w9 = lip_window("voice-s9.wav", 94.35, 96.75)
LIPLOG["s9 beta (standing)"] = inject(LIP9S, R10.F_S9, _w9)
print("  lip flap (new takes):", LIPLOG, flush=True)

# ---------------- the reel ----------------


def frame13(f):
    f12 = f13_to_r12(f)
    if f12 is None:
        return flight(f - C)
    return R12.frame12(f12)


def out(f):
    a = frame13(f)
    return Image.fromarray(np.clip(a + 0.5, 0, 255).astype(np.uint8))


def main():
    args = sys.argv[1:]
    name = args[0] if args else "r13-test"
    (HERE / "work").mkdir(exist_ok=True)
    if "--frames" in args:
        for f in [int(x) for x in args[args.index("--frames") + 1].split(",")]:
            out(f).save(HERE / "work" / f"{name}-f{f:04d}.png")
        return
    vonly = "--video-only" in args
    dst = HERE / (f"{name}-video.mp4" if vonly else f"{name}.mp4")
    if dst.exists():
        raise SystemExit(f"{dst} exists: new name per render")
    print(f"frames {NF13}  audio {'none' if vonly else AUDIO.name}", flush=True)
    aud = [] if vonly else ["-i", str(AUDIO), "-map", "0:v", "-map", "1:a", "-c:a", "aac", "-b:a", "256k", "-ar", "48000"]
    ff = subprocess.Popen(
        ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
         "-i", "-"] + aud + ["-c:v", "libx264", "-crf", "16", "-preset", "slow", "-pix_fmt", "yuv420p",
                             "-t", f"{NF13 / FPS:.3f}", str(dst)],
        stdin=subprocess.PIPE)
    marks = [r12_to_r13(R12.r11_to_r12(E.r10_to_r11_frame(x))) for x in (R10.F_S8, R10.F_S9, R10.F_S10)]
    log = {}
    for f in range(NF13):
        R8.LOG.clear()
        ff.stdin.write(out(f).tobytes())
        log[f] = [x for v in R8.LOG.values() for x in v]
        if f % 100 == 0:
            print(" ", f, flush=True)
        if f in marks:                                         # one scene at a time in memory (16 GB Mac)
            old = ("S2", "S3", "S4", "S5", "S6", "x13-S5", "s2sw", "s13-S3", "art-S3", "art-S5", "art-S2") + \
                (("S8", "S9", "w03", "art-S9", "art-S8", "s13-S9") if f == marks[-1] else ())
            for kk in [kk for kk in CACHE if isinstance(kk, str) and any(o in kk[:14] for o in old)]:
                del CACHE[kk]
    ff.stdin.close()
    ff.wait()
    json.dump({str(k): v for k, v in sorted(log.items())}, open(HERE / f"{name}-cam.json", "w"))
    print(dst)


if __name__ == "__main__":
    main()
