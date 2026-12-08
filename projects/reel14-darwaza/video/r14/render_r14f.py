#!/usr/bin/env python3
"""Reel 14 Darwaza r14f (BUILD-R14F-S9LINE-BRIEF.md): Beta 45's new scene 9 line on his standing shot S9-01s.

Sourabh approved "Mummy, office mein hoon. Kaisi ho?" (take r14v4-s09b-a, 2026-12-09 00:14) for "Mummy, two minute
hain bas.". The r14e chain renders as it is; only his mouth states LIP9S (build_r13.py: m1 open, m2 half, closed =
the plate) are rebuilt from the new take, with r13's own method: scripts/lipflap.py on the r13-chain voice-s9 stem with
the new take (sound/r14/s9-line/work-v4/r14v4-s09b-a/stems/voice-s9.wav, r12 clock), cap_open, injected on the scene's
clock. The window starts on a frame edge (94.10 s = r12 frame 2823; r13 used 94.35 = half a frame) and ends at 96.75 as
r13. The face changes (s9-3: smile, faded smile, brows) are not touched.

Usage (repo root): .venv-parler/bin/python projects/reel14-darwaza/video/r14/render_r14f.py <outdir> <a> <b>
                   [--old]  (--old: r14e as it is, the old mouth)   [--map]  (print r13 frame, old and new state)
"""
import importlib.util
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PRJ = HERE.parent.parent
args = sys.argv[1:]
outdir, a, b = Path(args[0]), int(args[1]), int(args[2])
use_old, show_map = "--old" in args, "--map" in args
sys.argv = [sys.argv[0], "/tmp", "0", "0"]
spec = importlib.util.spec_from_file_location("render_r14e", HERE / "render_r14e.py")
R14E = importlib.util.module_from_spec(spec)
spec.loader.exec_module(R14E)
R13 = R14E.R13
FPS = 30
STEM = PRJ / "sound/r14/s9-line/work-v4/r14v4-s09b-a/stems/voice-s9.wav"
W0, W1 = 94.10, 96.75
TMP = HERE / "work" / "lip14f"


def new_states():
    TMP.mkdir(parents=True, exist_ok=True)
    wav = TMP / f"voice-s9-{W0:.2f}.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{W0:.3f}", "-t", f"{W1 - W0:.3f}", "-i", str(STEM),
                    "-ac", "1", str(wav)], check=True)
    raw = json.loads(subprocess.run([sys.executable, str(R13.ROOT / "scripts/lipflap.py"), str(wav), "30"],
                                    capture_output=True, check=True, text=True).stdout)["states"]
    st = R13.R9.S3.cap_open(raw)
    f0 = int(round(W0 * FPS))
    return {f0 + i: s for i, s in enumerate(st)}


OLD = list(R13.LIP9S)
NEW = []
R13.inject(NEW, R13.R10.F_S9, new_states())
if not use_old:
    R13.LIP9S[:] = NEW


def k_of(fr):
    f12 = R13.f13_to_r12(fr)
    return None if f12 is None else R13.r12_to_r10(f12) - R13.R10.F_S9


if __name__ == "__main__":
    outdir.mkdir(parents=True, exist_ok=True)
    for fr in range(a, b):
        R14E.BR.clear()
        R14E.CUR[0] = R14E.R14D.CUR13[0] = fr
        if show_map:
            k = k_of(fr)
            print(fr, k, R13.R8.st(OLD, k) if k is not None else "-", R13.R8.st(NEW, k) if k is not None else "-",
                  flush=True)
            continue
        R13.out(fr).save(outdir / f"f{fr:04d}.png")
    print("rendered" if not show_map else "mapped", a, b, "->", outdir, "(r14e, old mouth)" if use_old else "(r14f: new s9 line mouth)")
