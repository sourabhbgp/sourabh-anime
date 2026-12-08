#!/usr/bin/env python3
"""Reel 14 Darwaza r14h (BUILD-R14H-FINAL-BRIEF.md, 2026-12-09): scene 10 "lost mind" redraws on the r14f chain.

Base: render_r14f.py (r13 build + trolley revert + r14d scene 5 + r14e chair + r14f s9 mouth), r14f frame numbers
(r14g = r14f minus [3720, 3777): render here, splice at r14g numbers = r14f - 57 after 3777).
Only her drawings change (director/R14-DEMENTIA-PLAN.md, art/r14/s10a + s10b NOTES): every redrawn id is looked up
first in the new drawings, so the whole r10-r13 scene 10 logic (clock, cuts, switches, lip flap states on the
EXISTING audio LIP10M, arm/head/finger in-betweens, sob pastes on Beta) runs unchanged on them:
  plates (load, -hd.png): video/r14/src-s10/   (scripts/upscale_art.sh from video/r14/art/<id>.png)
  art (apply_art / whole): video/r14/art/<id>.png for the ids in NEW_ART
Logic changes: S10-11b now has a drawn round mouth (11b-o), so m10 uses it (r10 had none for 11b); S10-16a/16b/17
plates = the new -e drawings (r13's swap dropped); S10-15 = plate + her mouth flap only (no pallu wipe: not redrawn).

Usage (repo root): .venv-parler/bin/python projects/reel14-darwaza/video/r14/render_r14h.py <outdir> <a> <b> [--old]
  renders r14f frames [a, b)   (--old: the r14f chain unchanged, to prove the base)
"""
import importlib.util
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
args = sys.argv[1:]
outdir, a, b = Path(args[0]), int(args[1]), int(args[2])
use_old = "--old" in args
sys.argv = [sys.argv[0], "/tmp", "0", "0"]
spec = importlib.util.spec_from_file_location("render_r14f", HERE / "render_r14f.py")
R14F = importlib.util.module_from_spec(spec)
spec.loader.exec_module(R14F)
R13 = R14F.R13
R8, R10 = R13.R8, R13.R10
SRC10, ART14 = HERE / "src-s10", HERE / "art"

NEW_PLATES = sorted(p.name[:-7] for p in SRC10.glob("*-hd.png"))
NEW_ART = ["S10-11-a1", "S10-11-a2", "S10-11-a3", "S10-11-h1", "S10-11-h2", "S10-12a-f1", "S10-12a-f2", "S10-12a-f3",
           "S10-12b-n"]
NEW_ART += [x.strip() for x in (HERE / "s10b-art.txt").read_text().split()] if (HERE / "s10b-art.txt").exists() else []
NEW_ART = [x for x in NEW_ART if (ART14 / f"{x}.png").exists()]

if not use_old:
    R8.SRCS.insert(0, SRC10)
    _artpath = R13.artpath

    def artpath14h(aid):
        if aid in NEW_ART:
            return ART14 / f"{aid}.png"
        return _artpath(aid)

    R13.artpath = artpath14h
    for key in list(R8.CACHE):                                   # nothing of scene 10 may come from an earlier load
        if any(n in key for n in NEW_PLATES + NEW_ART):
            del R8.CACHE[key]

    if "S10-11b-o" in NEW_PLATES:
        def m10_14h(base, states, k):
            return R10.mouth(base, states, k, base + "-a", base + "-o", R10.MBOX.get(base))
        R10.m10 = m10_14h

    # S10-16a/16b/17: the new -e drawings ARE the plates (src-s10/S10-16a-hd.png = art S10-16a-e upscaled), so the
    # r13 swap (paste -e over the OLD plate by a diff mask) is dropped: the frame is the new drawing, nothing old.
    for n in ("S10-16a", "S10-16b", "S10-17"):
        if n in NEW_PLATES:
            R13.SWAP13.pop(n, None)
    # S10-15: her mouth moved in the redraw (s10b NOTES); the pallu-wipe pastes p1-p3 (r13) and w1/w2 (r12) are her
    # OLD look and were not redrawn (s10lost-b RED): dropped. The shot = the plate (+ his sob face, SWAP13) + her flap.
    if "S10-15" in NEW_PLATES:
        R10.MBOX["S10-15"] = (0.42, 0.345, 0.53, 0.40)
        _plate10h = R10.plate10

        def plate10_14h(nm, k):
            if nm == "s10-15":
                return R10.m10("S10-15", R10.LIP10M, k)
            return _plate10h(nm, k)

        R10.plate10 = plate10_14h

if __name__ == "__main__":
    print("new plates:", " ".join(NEW_PLATES), "\nnew art:", " ".join(NEW_ART), flush=True)
    outdir.mkdir(parents=True, exist_ok=True)
    for fr in range(a, b):
        R14F.R14E.BR.clear()
        R14F.R14E.CUR[0] = R14F.R14E.R14D.CUR13[0] = fr
        R13.out(fr).save(outdir / f"f{fr:04d}.png")
    print("rendered", a, b, "->", outdir, "(r14f chain)" if use_old else "(r14h scene 10 lost)")
