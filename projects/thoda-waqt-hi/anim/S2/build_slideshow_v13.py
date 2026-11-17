"""Thoda Waqt S2 v13 = v12 with QA blocker B4 fixed (worker qafix, 2026-11-17; anim/JOIN/QA-S1-S5.md,
QA-FIX-BRIEF-DISSOLVES.md): the shot 6 > 7 join (14b > 16a, v11 centre 20.17, 8 fr) was a heavy double exposure (two
heads of him, two of her, three of her hands). Now a HARD CUT on the touch: 14b to v12 f457, 16a from f458 (v12
19.0625 = v11 20.229; 30 fps takes the covering time). The join stays in v11's JOINS (both shots' spans and cameras
unchanged); only the mixing inside its window is a step. Everything else is v12.

Output by splice (anim/JOIN/qafix_tools.splice): the window's frames rendered by this builder, the GOP that holds them
re-encoded, every other GOP and the audio v12's bytes.
  .venv-parler/bin/python build_slideshow_v13.py [--fps 24|30]  -> S2-slideshow-v13.mp4 / S2-slideshow-v13-30fps.mp4
"""
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import build_slideshow_v12 as V12            # noqa: E402  (parses --fps)

b = V12.b
RFPS = V12.RFPS
JC = 20.17                                     # v11 join centre (shot 6 > 7)
JX = b.XDS[round(JC, 3)]
CUT_V12 = (458 - 0.5) / 24                     # first 16a frame = v12 f458 at 24 fps
CUT = V12.src_of(CUT_V12)                      # v11 clock
S6, S7 = b.SHOTS[5], b.SHOTS[6]
assert abs(S6["end"] - JC) < 1e-6 and abs(S7["start"] - JC) < 1e-6
_frame = b.frame


def frame11(t):
    if JC - JX / 2 <= t < JC + JX / 2:
        s = S6 if t < CUT else S7
        return np.clip(b.render_shot(s, t) + 0.5, 0, 255).astype(np.uint8)
    return _frame(t)


b.frame = frame11
frame = V12.frame
OLD = HERE / ("S2-slideshow-v12.mp4" if RFPS == 24 else f"S2-slideshow-v12-{RFPS}fps.mp4")
OUT = HERE / ("S2-slideshow-v13.mp4" if RFPS == 24 else f"S2-slideshow-v13-{RFPS}fps.mp4")


def changed_frames():
    a, e = V12.out_of(JC - JX / 2), V12.out_of(JC + JX / 2)
    return list(range(int(a * RFPS) - 1, int(e * RFPS) + 2))


def main():
    sys.path.insert(0, str(HERE.parent / "JOIN"))
    import qafix_tools as Q
    ns = changed_frames()
    old = dict(zip(ns, Q.decode(OLD, ns[0], ns[-1])))
    new, diff = {}, {}
    for n in ns:
        img = frame(n / RFPS)
        diff[n] = round(float(np.abs(img.astype(np.int16) - old[n]).mean()), 2)
        new[n] = img
    print("v11 cut", round(CUT, 4), "diff vs old per frame:", diff)
    info = Q.splice(OLD, new, OUT)
    (HERE / "work").mkdir(exist_ok=True)
    (HERE / "work" / f"v13-splice-{RFPS}.json").write_text(json.dumps(dict(info, diff=diff), indent=1, default=str))
    print("wrote", OUT)


if __name__ == "__main__":
    main()
