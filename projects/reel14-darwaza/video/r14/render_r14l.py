#!/usr/bin/env python3
"""Reel 14 Darwaza r14l (FIX-R14L-S5-FACE-BRIEF.md, 2026-12-09): her talking mouths re-laid on the locked base face.

His note (r14j 0:47 and the scene 8 gate): "when she is talking the face is not aligned". Cause: the mouth drawings
carried Codex's own jaw, chin and smile folds. Scene 5 swapped whole plates whose mouth box cut the redrawn jaw (the
jaw outline stepped 5 to 19 px on every open mouth); the gate's mouth mask cut through the drawing's own folds (crease
fragments, the closed smile's tail left beside the "oo"). New drawings (art/r14s5/remouth_r14l.py): the base with only
the lips, teeth and mouth interior of each drawing, inside a mask that keeps the base jaw, outline and folds:
  scene 5: S5-04a, S5-04-half, S5-04-laugh on S5-04b; S5-01-open on S5-01   (src-r14l/<id>-r14l-hd.png)
  gate:    S8-04-a, S8-04-o on S8-04 (lost look)                             (src-r14l/<id>-r14l-hd.png)
  scene 9: S9-01s-m1/m2 on S9-01s (Beta 45: his chin line moved with the open mouth), S9-02a-m1/m2 on the S9-02a
           plate (her closed mouths on the open laugh: cheek lines and folds moved), lip-shaped masks
           (src-r14l/<id>-r14l.png, read through the chain's own artpath, so its masks and gains run as before)
The new drawings equal the base outside their mouth, so the gate mouth is a plain plate swap (no auto mask, no gain).
Everything else (clock, lip states, push, cuts, light) is the r14h chain as built.

Usage (repo root): .venv-parler/bin/python projects/reel14-darwaza/video/r14/render_r14l.py <outdir> <a> <b> [--old]
  renders r14f frames [a, b) (the r14h chain numbering for scene 5 and the gate)   (--old: the chain unchanged)
"""
import importlib.util
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
args = sys.argv[1:]
outdir, a, b = Path(args[0]), int(args[1]), int(args[2])
use_old = "--old" in args
sys.argv = [sys.argv[0], str(outdir), "0", "0"] + (["--old"] if False else [])
spec = importlib.util.spec_from_file_location("render_r14h", HERE / "render_r14h.py")
R14H = importlib.util.module_from_spec(spec)
spec.loader.exec_module(R14H)
R13, R8, R10, R14F = R14H.R13, R14H.R8, R14H.R10, R14H.R14F
SRCL = HERE / "src-r14l"
MAP = {"S5-04a": "S5-04a-r14l", "S5-04-half": "S5-04-half-r14l", "S5-04-laugh": "S5-04-laugh-r14l",
       "S5-01-open": "S5-01-open-r14l", "S8-04-a": "S8-04-a-r14l", "S8-04-o": "S8-04-o-r14l"}
USED = {}

if not use_old:
    R8.SRCS.insert(0, SRCL)
    _load = R8.load

    def load_l(name):
        if name in MAP:
            USED[name] = USED.get(name, 0) + 1
            name = MAP[name]
        return _load(name)

    for mod in (R8, R13.R9, R10, R13.S3):
        mod.load = load_l
    R13.R12.load12 = R13.load13 = load_l
    _mouth = R10.mouth

    def mouth_l(base, states, k, a_id=None, o_id=None, box=None):
        if base == "S8-04":                      # whole-plate swap: the new drawing IS the base outside her mouth
            s = R8.st(states, k)
            pick = a_id if s >= 2 else (o_id if s == 1 else None)
            return load_l(pick) if pick else load_l(base)
        return _mouth(base, states, k, a_id, o_id, box)

    R10.mouth = mouth_l
    ART9 = ("S9-01s-m1", "S9-01s-m2", "S9-02a-m1", "S9-02a-m2")
    _artpath = R13.artpath

    def artpath_l(aid):
        if aid in ART9:
            USED[aid] = USED.get(aid, 0) + 1
            return SRCL / f"{aid}-r14l.png"
        return _artpath(aid)

    R13.artpath = artpath_l
    for key in list(R8.CACHE):
        if any(n in key for n in ART9):
            del R8.CACHE[key]

if __name__ == "__main__":
    outdir.mkdir(parents=True, exist_ok=True)
    for fr in range(a, b):
        R14F.R14E.BR.clear()
        R14F.R14E.CUR[0] = R14F.R14E.R14D.CUR13[0] = fr
        R13.out(fr).save(outdir / f"f{fr:04d}.png")
    print("rendered", a, b, "->", outdir, "(chain unchanged)" if use_old else f"(r14l mouths; swaps used {USED})")
