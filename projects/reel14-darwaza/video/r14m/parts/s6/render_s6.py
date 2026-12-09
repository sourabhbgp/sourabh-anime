#!/usr/bin/env python3
"""r14m package s6 (R14M-S6-BRIEF.md): scene 6's hook echo re-cut so it reads as THE SAME DAY seen again, not a replay.

r14l's echo [1635, 1720) is the hook's own frames 11-62 and 95-118 (H1c rising, H3 feet, F1-F12-F2, H5 forehead,
H9F floor face) in the hook's order and framing. The re-cut uses only existing hook drawings (video/hook/src7):
  INS   S1-H7a   outside: the red boy's finger holding the bell (the ring started 2 frames before, on S5's wide)
  FEET  S1-H3a > S1-H3b (slap) > S1-H3c-cm (toe under the runner), much closer on the feet and the rug edge
  FALL  S1-H4F2 > S1-H4F3 > S1-H4F4: the part of the fall the hook never showed, closer, following her head down
  HIT   the fall camera arrives on her face at the floor ON the thud (no cut), decaying jolt, slow push while she cries
The look is r14c's (the levels per hook shot, as the echo had them). Camera views go through the reel's own hook
module (render_r14c > r13 > r8 > build_short_r3), so the drawings and the resampling are the reel's.

Versions (r14l frame clock; the audio is r14l's, unchanged unless the manifest says so):
  a : [1635, 1708) 73 frames, then the boys' shot from r14l 1720 (audio: cut r14l [1708, 1720), see MANIFEST)
  b : [1635, 1720) 85 frames, the F4 hold runs to the boys' shot; audio unchanged

Usage (repo root): .venv-parler/bin/python projects/reel14-darwaza/video/r14m/parts/s6/render_s6.py <a|b> <outdir>
        [--frames k,k,...]   (k = r14l frame numbers; default all of the version's range)
"""
import importlib.util
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
PRJ = HERE.parents[3]
W, H = 1080, 1920

args = sys.argv[1:]
VER, OUT = args[0], Path(args[1])
_argv = sys.argv
sys.argv = [str(PRJ / "video/r14/render_r14c.py")]
_spec = importlib.util.spec_from_file_location("r14c", PRJ / "video/r14/render_r14c.py")
C = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(C)
R13 = C.setup(False)
sys.argv = _argv
HK = R13.R8.HK
LV = json.load(open(PRJ / "video/r14/r14c-levels.json"))["shots"]

A0 = 1635
END = {"a": 1708, "b": 1720}[VER]
T_FEET, T_SLAP, T_CATCH = 1648, 1657, 1664          # r14l's own drawing-to-sound offsets kept (slap 1659, catch 1665)
T_F2, T_F3, T_F4, T_HIT = 1671, 1674, 1677, 1680    # the thud is r14l 1680 (56.00 s), unchanged
JOLT_N, JOLT_DY, JOLT_Z, JOLT_K = 6, 22.0, 0.035, 0.55

# (first frame, sid, r14c level id, camera (z0, z1, fx0, fy0, fx1, fy1), easing)
SHOTS = [
    (A0, "INS", None, (1.30, 1.36, 0.40, 0.46, 0.40, 0.46)),
    (T_FEET, "FEET", "01", (1.55, 1.62, 0.33, 0.74, 0.31, 0.74)),
    (T_F2, "FALL", "02", (1.45, 1.80, 0.30, 0.36, 0.19, 0.66)),   # crash zoom down with her head, lands on HIT
    (T_HIT, "HIT", "02", (1.80, 1.88, 0.19, 0.66, 0.19, 0.665)),
]


def shot(f):
    return max((s for s in SHOTS if s[0] <= f), key=lambda s: s[0])


def nxt(f0):
    return min([s[0] for s in SHOTS if s[0] > f0] + [END])


def drawing(sid, f):
    if sid == "INS":
        return "S1-H7a"
    if sid == "FEET":
        return "S1-H3c-cm" if f >= T_CATCH else "S1-H3b" if f >= T_SLAP else "S1-H3a"
    if sid == "FALL":
        return "S1-H4F4" if f >= T_F4 else "S1-H4F3" if f >= T_F3 else "S1-H4F2"
    return "S1-H4F4"


def cam(f):
    f0, sid, _, (z0, z1, fx0, fy0, fx1, fy1) = shot(f)
    f1 = nxt(f0)
    if sid == "FALL":
        u = ((f - f0 + 1) / (f1 - f0)) ** 2                       # accelerating with the fall, as the hook's H4
    elif sid == "HIT":
        u = (f - f0) / 39.0                                      # the same push rate in a and b (a = b cut at 1708)
    else:
        u = (f - f0) / max(1, f1 - f0 - 1)                       # one steady push per shot
    z, fx, fy = z0 + (z1 - z0) * u, fx0 + (fx1 - fx0) * u, fy0 + (fy1 - fy0) * u
    dy = 0.0
    if sid == "HIT" and f - f0 < JOLT_N:                          # the impact: the hook's decaying jolt
        a = JOLT_K ** (f - f0)
        dy = JOLT_DY * a * (1 if (f - f0) % 2 == 0 else -1)
        z += JOLT_Z * a
    return z, fx, fy, dy


def grade(a, lid):
    if lid is None:
        return a
    p = LV[lid]
    lab = C.to_lab(a)
    L = lab[..., 0] * 2.55
    lab[..., 0] = C.curve(L, p["in_black"], p["in_white"], p["out_black"], p["out_white"], p["gamma"]) / 2.55
    return C.from_lab(lab)


INS_GRADE = {}


def frame(f):
    f0, sid, lid, _ = shot(f)
    pl = HK.load(drawing(sid, f))
    z, fx, fy, dy = cam(f)
    if sid == "FALL" and f == T_HIT - 1:                          # the head drop into the floor: smear along the move
        acc, ws = np.zeros((H, W, 3), np.float32), 0.0
        for j, s in enumerate(np.linspace(0.0, 0.6, 5)):
            u = ((f - f0 + 1 + s) / (T_HIT - f0)) ** 2
            _, _, _, (z0, z1, fx0, fy0, fx1, fy1) = shot(f)
            w = 1.0 if j == 0 else 0.55
            acc += w * np.asarray(HK.view(pl, z0 + (z1 - z0) * u, fx0 + (fx1 - fx0) * u, fy0 + (fy1 - fy0) * u,
                                          0.0, -40.0 * s), np.float32)
            ws += w
        a = acc / ws
    else:
        a = np.asarray(HK.view(pl, z, fx, fy, 0.0, dy), np.float32)
    a = grade(a, lid)
    if sid == "INS" and INS_GRADE:
        a = a * INS_GRADE["gain"] + INS_GRADE["off"]
    return Image.fromarray(np.clip(a + 0.5, 0, 255).astype(np.uint8))


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    g = HERE / "ins-grade.json"
    if g.exists():
        d = json.load(open(g))
        INS_GRADE.update(gain=np.array(d["gain"], np.float32), off=np.array(d["off"], np.float32))
    fr = range(A0, END)
    if "--frames" in args:
        fr = [int(x) for x in args[args.index("--frames") + 1].split(",")]
    for f in fr:
        frame(f).save(OUT / f"f{f:04d}.png")
    print("rendered", VER, len(list(fr)), "->", OUT)


if __name__ == "__main__":
    main()
