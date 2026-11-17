"""Thoda Waqt S3 v5g = v5f with ONE change (worker fixq, 2026-11-18; FIX-BRIEF-FINALQA.md, QA-FULL-FINAL #2):

  S3-08a/b (film 1:35.4 to 1:38.4, and every closed frame of his talk): friend B's CLOSED mouth was a faint 1-2 px
  stroke set back from the profile edge (read as no mouth). New closed state friends/mouths/B08-0-v5g.png: a Codex
  features-only edit of his face crop (friends/work/fixq/, job B08-closed-v2), from which only the mouth is pasted
  (the old mouth area, right of the plate's own profile; in the lip-line rows up to the outline, where Codex's profile
  = the plate's within 1 px): a firm lip line from the profile edge with the lip notch, a soft lower-lip shadow, the
  old pale fill patch gone, skin matched to the plate. Head, eyes, outline, friend A (open eyes): plate pixels.
  His other states (slight, aa, his drawn mouth) and every chart unchanged.

Output by splice from v5f: only the GOPs holding shot 10 re-encoded, every other GOP and the audio v5f's bytes.
  .venv-parler/bin/python build_slideshow_v5g.py [--fps 24|30] [--strip T0 T1 DIR]
"""
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import build_slideshow_v5f as V5F              # noqa: E402

FR = sys.modules["friends"]
FR.META["B08"]["files"][0] = "B08-0-v5g.png"
FR._patch.clear()

b = V5F.b
RFPS = b.RFPS
frame = b.frame
OLD = HERE / ("S3-slideshow-v5f.mp4" if RFPS == 24 else f"S3-slideshow-v5f-{RFPS}fps.mp4")
OUT = HERE / ("S3-slideshow-v5g.mp4" if RFPS == 24 else f"S3-slideshow-v5g-{RFPS}fps.mp4")
SH10 = next(s for s in b.SHOTS if "S3-08a" in s.get("plates", s.get("ids", [])))


def window():
    """Shot 10's whole span with both joins (B is on screen only there)."""
    return SH10["start"] - 0.5, SH10["end"] + 0.5


VIS = (28.75, 34.45)            # S3-08a/b on screen (friends/README.md), the joins included


def changed_frames():
    """Only the frames that can differ from v5f: S3-08a/b on screen AND B in his closed state (other states and the
    rest of the scene paint exactly as v5f; a re-render of other frames is not v5f's bytes, e.g. f685-688)."""
    a, z = window()
    return [n for n in range(max(0, int(a * RFPS) - 1), int(z * RFPS) + 2)
            if VIS[0] - 1e-6 <= n / RFPS < VIS[1] + 1e-6 and FR.state_at("B08", n / RFPS) == 0]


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
    old = {n: f for n, f in zip(range(ns[0], ns[-1] + 1), Q.decode(OLD, ns[0], ns[-1]))}
    new, diff = {}, {}
    for n in ns:
        img = frame(n / RFPS)
        diff[n] = round(float(np.abs(img.astype(np.int16) - old[n]).mean()), 2)
        new[n] = img
    print("diff vs v5f per frame (>1):", {k: v for k, v in diff.items() if v > 1})
    info = Q.splice(OLD, new, OUT)
    (HERE / "work").mkdir(exist_ok=True)
    (HERE / "work" / f"v5g-splice-{RFPS}.json").write_text(json.dumps(dict(info, diff=diff), indent=1, default=str))
    print("wrote", OUT)


if __name__ == "__main__":
    main()
