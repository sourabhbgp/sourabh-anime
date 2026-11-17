"""Thoda Waqt S1 motion v13 = v12 with ONE change (worker fixq, 2026-11-18; FIX-BRIEF-FINALQA.md, QA-FULL-FINAL #3):

  #3 the shot 13 > 14 join (top view > hands insert, centre 29.0) was a 1.0 s dissolve (28.5 to 29.5) that laid a
     giant hand and knee over the small kneeling figure. Now a 5-frame soft cut on the same centre: shot 14's weight
     eases in over 28.896 to 29.104 (24 fps: f694-f698 mixed, top view clean to f693, hands clean from f699; 30 fps
     the same clock). Every shot's span, camera and timing are v12's (vA.JOINS untouched), only the mix weights inside
     the old dissolve change. Same length; audio is v12's bytes (splice).

  python build_motion_v13.py [--fps 30]   -> ../S1-motion-v13.mp4 (or ../S1-motion-v13-30fps.mp4)
"""
import json, sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import build_motion_v12 as V12           # noqa: E402

B, vA = V12.B, V12.vA
RFPS = B.RFPS
JOIN_C = 29.0
OLD_X = 1.0
SOFT = 5 / 24                            # the new soft cut, centred on the old join centre

_active = B.active


def active(t):
    act = _active(t)
    tt = min(t, vA.SCENE_END - 1e-6)
    if not (JOIN_C - OLD_X / 2 <= tt < JOIN_C + OLD_X / 2):
        return act
    a = [x for x in act if abs(x[0]["end"] - JOIN_C) < 1e-6]
    b = [x for x in act if abs(x[0]["start"] - JOIN_C) < 1e-6]
    if not a and not b:
        return act
    k = vA.ease("inout", float(np.clip((tt - (JOIN_C - SOFT / 2)) / SOFT, 0, 1)))
    out = []
    if a and k < 1 - 1e-4:
        out.append((a[0][0], 1 - k, a[0][2]))
    if b and k > 1e-4:
        out.append((b[0][0], k, b[0][2]))
    return out


B.active = active
frame = B.frame
OLD = HERE.parent / ("S1-motion-v12.mp4" if RFPS == 24 else f"S1-motion-v12-{RFPS}fps.mp4")
OUT = HERE.parent / ("S1-motion-v13.mp4" if RFPS == 24 else f"S1-motion-v13-{RFPS}fps.mp4")
WIN = (JOIN_C - OLD_X / 2, JOIN_C + OLD_X / 2)


def changed_frames():
    return list(range(int(WIN[0] * RFPS) - 1, int(WIN[1] * RFPS) + 2))


def main():
    sys.path.insert(0, str(HERE.parents[1] / "JOIN"))
    import qafix_tools as Q
    ns = changed_frames()
    old = {n: f for n, f in zip(range(ns[0], ns[-1] + 1), Q.decode(OLD, ns[0], ns[-1]))}
    new, diff = {}, {}
    for n in ns:
        img = frame(n / RFPS)
        diff[n] = round(float(np.abs(img.astype(np.int16) - old[n]).mean()), 2)
        new[n] = img
    print("diff vs v12 per frame:", diff)
    info = Q.splice(OLD, new, OUT)
    d = HERE / "work" / "v13"
    d.mkdir(parents=True, exist_ok=True)
    (d / f"splice-{RFPS}.json").write_text(json.dumps(dict(info, diff=diff), indent=1, default=str))
    print("wrote", OUT)


if __name__ == "__main__":
    main()
