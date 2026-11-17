"""Thoda Waqt S3 v5f = v5e with ONE change (worker s3rev, 2026-11-18; FIX-BRIEF-S3-REVERT.md + Sourabh's clarification):

  S14b shot 3 (film 1:11): her arms + sari no longer SLIDE out as one layer (v5e read as a cutout moving) and do not
       VANISH in one frame either (v5d, the QA error S14). They fade out in place: the 02ab layer (her, the thali
       excluded) dissolves over 02b in 5 frames, 6.0 to 6.25 (24 fps: alphas 5/6 ... 1/6 on f145-f149, clean 02b from
       f150; 30 fps the same clock). Nothing moves. S15 (the plate settle onto the clink) and S13 (the re-crop) kept.

Friend B's mouth in S3-08 (film 1:37) is NOT changed: measured identical in v5d, v5e and the qafix join on every frame
(work/v5f/ proofs), so there is nothing to bring back.

Output by splice from v5e (anim/JOIN/qafix_tools.splice): only the GOPs holding the old slide window re-encoded, every
other GOP and the audio v5e's bytes.
  .venv-parler/bin/python build_slideshow_v5f.py [--fps 24|30] [--strip T0 T1 DIR]
"""
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import build_slideshow_v5e as V5E              # noqa: E402  (v5e: imports v5d -> v5; patches b.render_plate)

b = V5E.b
RFPS = b.RFPS
FADE = (6.0, 6.25)              # her layer's opacity 1 at 6.0 (02ab's last frame) to 0 at 6.25
WIN = (V5E.SLIDE[0] - 0.05, V5E.SLIDE[1] + 0.05)   # frames that differ from v5e (the old slide window)


def fade_alpha(t):
    return float(np.clip(1.0 - (t - FADE[0]) / (FADE[1] - FADE[0]), 0.0, 1.0))


def plate_fade(t):
    L = V5E.layers02()
    a = round(fade_alpha(t), 3)
    key = f"S3-02b#da{a:.3f}"
    if key not in b._cache:
        m = L["mab"] * a
        V5E._put_arr(key, L["b"] * (1 - m) + L["ab"] * m)
    return key


_v5e_render_plate = b.render_plate


def render_plate(name, box, t=None):
    if t is not None and name == "S3-02b" and t < V5E.SLIDE[1]:      # the whole old slide window
        if fade_alpha(t) > 0:
            name = plate_fade(t)
        return V5E._render_plate(name, box, t)        # v5's own render (no slide)
    return _v5e_render_plate(name, box, t)


b.render_plate = render_plate
frame = b.frame
OLD = HERE / ("S3-slideshow-v5e.mp4" if RFPS == 24 else f"S3-slideshow-v5e-{RFPS}fps.mp4")
OUT = HERE / ("S3-slideshow-v5f.mp4" if RFPS == 24 else f"S3-slideshow-v5f-{RFPS}fps.mp4")


def changed_frames():
    return list(range(int(WIN[0] * RFPS) - 1, int(WIN[1] * RFPS) + 2))


def main():
    if "--strip" in sys.argv:
        i = sys.argv.index("--strip")
        t0, t1, d = float(sys.argv[i + 1]), float(sys.argv[i + 2]), Path(sys.argv[i + 3])
        d.mkdir(parents=True, exist_ok=True)
        for n in range(round(t0 * RFPS), round(t1 * RFPS)):
            Image.fromarray(frame(n / RFPS)).save(d / f"f{n:05d}.png")
        return
    sys.path.insert(0, str(HERE.parent / "JOIN"))
    import qafix_tools as Q
    ns = changed_frames()
    new, diff = {}, {}
    for n in ns:
        img = frame(n / RFPS)
        o = Q.decode(OLD, n, n)[0]
        diff[n] = round(float(np.abs(img.astype(np.int16) - o).mean()), 2)
        new[n] = img
    print("diff vs v5e per frame:", diff)
    info = Q.splice(OLD, new, OUT)
    (HERE / "work").mkdir(exist_ok=True)
    (HERE / "work" / f"v5f-splice-{RFPS}.json").write_text(json.dumps(dict(info, diff=diff), indent=1, default=str))
    print("wrote", OUT)


if __name__ == "__main__":
    main()
