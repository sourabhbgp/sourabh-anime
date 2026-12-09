#!/usr/bin/env python3
"""r14n package nearly: cab wave (S1), airport head (S15), Mummy 55 phone lower (S4), rebuilt in the r14l chain
(video/r14/render_r14l.py renders everything else: camera push, leaf light, snow, puffs, cuts). Only plates change:
  cab  r14m 606-654 (chain +356): ONE locked plate S3-04f for head and body. Mouth charted per frame on the voice stem
       (closed = the chain's 04g patch, mid = CAB-mid layer, open = 04f): MOUTH_CAB. The wave as arm-only layers from
       the approved w1/w2/w3 drawings (CAB-w*), eased ping-pong on twos, extremes held 3: WAVE.
  air  r14m 909-986 (chain +418): the head lowers 02c > i1 > T (AIR-t on i1) > i2 > 02b on twos, 919-926, whole
       registered drawings (the body is identical in all), so no feathered ghost of the old head; 927 on: as built.
  m55  r14m 1364-1520 (chain +479): her phone comes down as in-place arm drawings on the talking plate (her own
       mouth chart, mouth54, runs on): A1 1507-08, A2 1509-10, A3 (= 04c's arm) 1511; 04c (eyes on the phone) from
       1512 as built. Replaces the 2-frame dissolve 1507-1508.
  all: the step 0 per-channel grade (work/grade-<shot>.json) so the cuts match r14m.
Usage (repo root): .venv-parler/bin/python .../tools/render_nearly.py <outdir> <shot> <a> <b> [--plain]
       renders r14m frames [a, b) of <shot> (cab|air|m55) as f<r14m>.png
"""
import importlib.util
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
PRJ = HERE.parents[4]
R14 = PRJ / "video/r14"
LAY = PRJ / "art/r14n-nearly/layers"
WORK = HERE.parent / "work"
args = sys.argv[1:]
outdir, SHOT, A, B = Path(args[0]), args[1], int(args[2]), int(args[3])
PLAIN = "--plain" in args
OFF = {"cab": 356, "air": 418, "m55": 479}[SHOT]
sys.argv = [sys.argv[0], str(outdir), "0", "0"]
spec = importlib.util.spec_from_file_location("render_r14l", R14 / "render_r14l.py")
L = importlib.util.module_from_spec(spec)
spec.loader.exec_module(L)
R8, R13 = L.R8, L.R13
R9 = R13.R9
E = L.R14F.R14E
R14D = E.R14D
CURM = [0]
_LC = {}


def layer(i):
    if i not in _LC:
        a = np.asarray(Image.open(LAY / f"{i}.png"), np.float32)
        _LC[i] = (a[..., :3], a[..., 3:] / 255.0)
    return _LC[i]


def lay(p, i):
    rgb, al = layer(i)
    return p * (1 - al) + rgb * al


def raw(path):
    k = "raw-" + path
    if k not in _LC:
        _LC[k] = np.asarray(Image.open(PRJ / path).convert("RGB"), np.float32)
    return _LC[k]


# ---------------- cab ----------------
# voice stem dB per frame (stems-r14k-voice.wav = r14m clock here): 606-613 soft laugh, 614 "Bil-", 618 "-kul nahi!",
# 633 "Jab tak..."; closed on the B of Bilkul (612-613), the k (616-617), the pause (631-632), the b of Jab (637).
DB_CAB = {596: -13, 597: -11, 598: -12, 599: -16, 600: -17, 601: -21, 602: -28, 603: -31, 604: -37, 605: -38, 606: -36,
          607: -33, 608: -30, 609: -29, 610: -30, 611: -30, 612: -32, 613: -34, 614: -14, 615: -9, 616: -22, 617: -31,
          618: -10, 619: -13, 620: -18, 621: -21, 622: -23, 623: -22, 624: -11, 625: -15, 626: -16, 627: -13, 628: -12,
          629: -14, 630: -19, 631: -24, 632: -30, 633: -18, 634: -14, 635: -8, 636: -8, 637: -15, 638: -14, 639: -14,
          640: -13, 641: -12, 642: -13, 643: -16, 644: -17, 645: -20, 646: -22, 647: -27, 648: -31, 649: -35, 650: -37,
          651: -38, 652: -40, 653: -39, 654: -36, 655: -36}
MOUTH_CAB = {}
for _f in range(606, 655):
    _v = max(DB_CAB[_f], DB_CAB[_f + 1])                       # 0 to 1 frame lead
    MOUTH_CAB[_f] = "C" if _v < -27 else "O" if _v >= -11 else "M"
# by the words ("[laughs] Bil-kul na-hi! Jab tak..."): open only on the laugh and the open "a" (na, Ja, tak); closed on
# B, b and the pauses; mid on i and u
MOUTH_CAB.update({606: "C", 607: "C", 608: "O", 609: "O", 610: "O", 611: "O", 612: "C", 613: "C",
                  614: "M", 615: "M", 616: "M", 617: "C", 618: "M", 619: "M", 620: "M", 621: "M", 622: "M", 623: "M",
                  624: "O", 625: "O", 626: "M", 627: "M", 628: "M", 629: "M", 630: "M", 631: "C", 632: "C",
                  633: "M", 634: "M", 635: "O", 636: "O", 637: "C", 638: "M", 639: "M", 640: "O", 641: "O",
                  642: "M", 643: "M", 644: "M", 645: "M", 646: "M"})
MOUTH_CAB.update({621: "C", 622: "C",                         # "l" to "n" of "Bilkul nahi": a change inside the run
                  630: "C",                                     # the dip after "nahi" begins
                  643: "C"})                                    # the k of "tak"
WAVE_CYC = ["w1", "w1", "w1", "A0", "A0", "w2", "w2", "w3", "w3", "w3", "w2", "w2", "A0", "A0"]


def cab_plate(f):
    """head and body locked on S3-04g (its jaw, hair and eyes on every frame); open = 04f's whole lower face (mouth,
    jaw, chin as one drawing, CAB-open), mid = CAB-mid (drawn on 04g); the wave arm-only on top"""
    s = MOUTH_CAB.get(f, "C")
    p = R8.load("S3-04g").copy()
    if s == "O":
        p = lay(p, "CAB-open")
    elif s == "M":
        p = lay(p, "CAB-mid")
    w = WAVE_CYC[(f - 606) % len(WAVE_CYC)]
    if w != "A0":
        p = lay(p, "CAB-" + w)
    return p


# ---------------- airport ----------------
AIR = {919: "i1", 920: "i1", 921: "T", 922: "T", 923: "i2", 924: "i2", 925: "02b", 926: "02b"}
AIRP = {"i1": "video/r7/src/S4-02c-i1-hd.png", "i2": "video/r7/src/S4-02c-i2-hd.png",
        "02b": "video/r6/src/S4-02b-hd.png", "02c": "video/r6/src/S4-02c-hd.png"}
FORCE = [None]


def air_plate(d):
    if d == "T":
        return lay(raw(AIRP["i1"]).copy(), "AIR-t")
    return raw(AIRP[d]).copy()


# ---------------- m55 ----------------
M55 = {1507: "M55-A1", 1508: "M55-A1", 1509: "M55-A2", 1510: "M55-A2", 1511: "M55-A3"}

if not PLAIN:
    _plate3 = R8.plate3

    def plate3_n(name, k):
        if name == "04fg" and 606 <= CURM[0] <= 654:
            return cab_plate(CURM[0])
        return _plate3(name, k)

    R8.plate3 = plate3_n
    _load = R8.load

    def load_n(name):
        if FORCE[0] is not None and name.startswith("S4-02"):
            return FORCE[0]
        return _load(name)

    R8.load = load_n
    _p42 = R8.plate4_2

    def plate4_2n(k):
        d = AIR.get(CURM[0])
        FORCE[0] = air_plate(d) if d else None
        try:
            return _p42(k)
        finally:
            FORCE[0] = None

    R8.plate4_2 = plate4_2n
    _plate5 = R9.plate5

    def plate5_n(name, k):
        if name == "s5-4" and CURM[0] in M55:
            base = R8.load(R14D.mouth54(k)).copy()
            return lay(base, M55[CURM[0]])
        return _plate5(name, k)

    R9.plate5 = plate5_n

GRADE = json.load(open(HERE / f"grade-{SHOT}.json"))

if __name__ == "__main__":
    outdir.mkdir(parents=True, exist_ok=True)
    for f in range(A, B):
        fr = f + OFF
        CURM[0] = f
        E.BR.clear()
        E.CUR[0] = R14D.CUR13[0] = fr
        im = np.asarray(R13.out(fr), np.float32)
        g = np.stack([im[..., c] * GRADE[c][0] + GRADE[c][1] for c in range(3)], 2)
        Image.fromarray(np.clip(g + 0.5, 0, 255).astype(np.uint8)).save(outdir / f"f{f:04d}.png")
        print(f, fr, MOUTH_CAB.get(f, "") if SHOT == "cab" else AIR.get(f, "") if SHOT == "air" else M55.get(f, ""), flush=True)
