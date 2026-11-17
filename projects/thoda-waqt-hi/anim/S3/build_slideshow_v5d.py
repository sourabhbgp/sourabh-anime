"""Thoda Waqt S3 v5d = v5c with QA blockers B5 and B6 fixed (worker qafix, 2026-11-17; anim/JOIN/QA-S1-S5.md,
QA-FIX-BRIEF-DISSOLVES.md). Two soft cuts that put a face/body over another become HARD CUTS; the joins stay in
build_slideshow_v5.JOINS (every shot's span and camera unchanged), only the mixing inside their windows is a step:

  B5 shot 4 > 5 (S3-03 > S3-03c, soft cut 10.00, 8 fr): S3-03c from f240 (10.000), eyes shut in both (the blink).
  B6 shot 8 > 9 (the walk to the bench > seated, soft cut 22.60, 8 fr): the seated shot from f542 (22.583), on the
     last step (his front foot lands f540-541).
30 fps takes the covering time.

Output by splice (anim/JOIN/qafix_tools.splice): the windows' frames rendered by v5c's builder with this patch, the
GOPs that hold them re-encoded, every other GOP and the audio v5c's bytes.
  .venv-parler/bin/python build_slideshow_v5d.py [--fps 24|30]  -> S3-slideshow-v5d.mp4 / S3-slideshow-v5d-30fps.mp4
"""
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import build_slideshow_v5 as b                 # noqa: E402  (v5c; parses --fps; its main() is not run)

RFPS = b.RFPS
HARD = {10.0: (240 - 0.5) / 24, 22.6: (542 - 0.5) / 24}   # join centre -> cut time (first new frame at 24 fps)
_frame = b.frame


def frame(t):
    t = min(t, b.SCENE_END - 1e-6)
    for c, cut in HARD.items():
        x = b.xd(c)
        if c - x / 2 <= t < c + x / 2:
            s = [s for s in b.SHOTS if abs((s["end"] if t < cut else s["start"]) - c) < 1e-6]
            assert len(s) == 1, (t, c)
            return np.clip(b.render_shot(s[0], t) + 0.5, 0, 255).astype(np.uint8)
    return _frame(t)


b.frame = frame
OLD = HERE / ("S3-slideshow-v5c.mp4" if RFPS == 24 else f"S3-slideshow-v5c-{RFPS}fps.mp4")
OUT = HERE / ("S3-slideshow-v5d.mp4" if RFPS == 24 else f"S3-slideshow-v5d-{RFPS}fps.mp4")


def changed_frames():
    out = []
    for c in HARD:
        x = b.xd(c)
        assert x > 0, c
        out += range(int((c - x / 2) * RFPS) - 1, int((c + x / 2) * RFPS) + 2)
    return out


def main():
    sys.path.insert(0, str(HERE.parent / "JOIN"))
    import qafix_tools as Q
    ns = changed_frames()
    new, diff = {}, {}
    for n in ns:
        img = frame(n / RFPS)
        o = Q.decode(OLD, n, n)[0]
        diff[n] = round(float(np.abs(img.astype(np.int16) - o).mean()), 2)
        new[n] = img
    print("diff vs old per frame:", diff)
    info = Q.splice(OLD, new, OUT)
    (HERE / "work").mkdir(exist_ok=True)
    (HERE / "work" / f"v5d-splice-{RFPS}.json").write_text(json.dumps(dict(info, diff=diff), indent=1, default=str))
    print("wrote", OUT)


if __name__ == "__main__":
    main()
