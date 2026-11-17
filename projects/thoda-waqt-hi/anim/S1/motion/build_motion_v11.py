"""Thoda Waqt S1 motion v11 = v10 with QA blockers B1-B3 fixed (worker qafix, 2026-11-17; anim/JOIN/QA-S1-S5.md,
QA-FIX-BRIEF-DISSOLVES.md): three face/body-over-body blends become HARD steps. Nothing else changes: the joins'
lengths stay in vA.JOINS (so every shot's visible span and camera is v10's exactly); only the mixing weights inside
these windows are replaced by a step at a frame boundary (first new frame at 24 fps given; 30 fps takes the covering
time).

  B1 shot 6 > 7 (cut-in to his eyes, registered join 12.9, 6 fr): shot 7 from f309 (12.875), shot 6 to f308.
  B2 shot 11, S1-06a > 06b (8 fr fade from 22.60): 06b from f547 (22.792, the fade's centre) as his eyes drop.
  B3 shot 12, the fall: 07a > 07b from f576 (24.000, the fade's centre, on knees_give); 07b > 07c from f586 (24.417);
     the cut on action into the top view (shot 13) from f589 (24.542): 07c held 3 frames, the top view fully in
     before the knee splash 24.57 as before. No ghost in any frame.

Output: built by splicing (anim/JOIN/qafix_tools.splice): only the frames whose picture changes are rendered by this
builder; the GOPs that hold them are re-encoded, every other GOP and the audio are v10's bytes.
  python build_motion_v11.py [--fps 30]            -> ../S1-motion-v11.mp4 (or ../S1-motion-v11-30fps.mp4)
  python build_motion_v11.py --strip               -> before/after strips in anim/JOIN/work/qafix/
"""
import json, sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import build_motion_v10 as V10            # noqa: E402

B, vA = V10.B, V10.vA
RFPS = B.RFPS
FR24 = 1 / 24


def at(n24):
    """The cut time for 'first new frame = n24 at 24 fps' (half a 24 fps frame before it)."""
    return (n24 - 0.5) * FR24


# hard joins: join centre -> cut time
HARD_JOINS = {12.9: at(309), round(vA.FALL_JOIN, 3): at(589)}
# hard swaps inside a shot: shot n -> {fade index: cut time}
HARD_SWAPS = {11: {0: at(547)}, 12: {0: at(576), 1: at(586)}}

_weights = vA.weights


def weights(s, t):
    hs = HARD_SWAPS.get(s["n"])
    if not hs:
        return _weights(s, t)
    w = [1.0] + [0.0] * (len(s["plates"]) - 1)
    for idx, (i, j, st, fr) in enumerate(s["fades"]):
        if idx in hs:
            k = 1.0 if t >= hs[idx] else 0.0
        else:
            k = vA.ease("inout", (t - st) / (fr * vA.FR))
        if k > 0:
            w = [x * (1 - k) for x in w]
            w[j] += k
    return w


vA.weights = weights
_active = B.active


def active(t):
    act = _active(t)
    if len(act) < 2:
        return act
    tt = min(t, vA.SCENE_END - 1e-6)
    for c, x, *_ in vA.JOINS:
        cut = HARD_JOINS.get(round(c, 3))
        if cut is None or not (c - x / 2 <= tt < c + x / 2):
            continue
        keep = [(s, 1.0, tc) for s, k, tc in act if (abs(s["end"] - c) < 1e-6 if tt < cut else abs(s["start"] - c) < 1e-6)]
        assert len(keep) == 1, (t, c)
        return keep
    return act


B.active = active
frame = B.frame
OLD = HERE.parent / ("S1-motion-v10.mp4" if RFPS == 24 else f"S1-motion-v10-{RFPS}fps.mp4")
OUT = HERE.parent / ("S1-motion-v11.mp4" if RFPS == 24 else f"S1-motion-v11-{RFPS}fps.mp4")
# the frames that can change: every blend window of the fixes (24 fps times), with a margin of one frame
WINDOWS = [(12.9 - 3 * FR24, 12.9 + 3 * FR24), (22.60, 22.60 + 8 * FR24),
           (vA.BEAT["knees_give"] - 8 * FR24, vA.FALL_JOIN + 2 * FR24)]


def changed_frames():
    out = []
    for a, b in WINDOWS:
        out += range(int(a * RFPS) - 1, int(b * RFPS) + 2)
    return sorted(set(out))


def main():
    sys.path.insert(0, str(HERE.parents[1] / "JOIN"))
    import qafix_tools as Q
    ns = changed_frames()
    old = {n: f for n, f in zip(range(ns[0], ns[-1] + 1), Q.decode(OLD, ns[0], ns[-1]))}
    new, diff = {}, {}
    for n in ns:
        img = frame(n / RFPS)
        d = float(np.abs(img.astype(np.int16) - old[n]).mean())
        diff[n] = round(d, 2)
        new[n] = img                     # every frame of every blend window (+1 frame margin) is this builder's
    print("diff vs old per frame:", diff)
    print("replaced:", sorted(new))
    info = Q.splice(OLD, new, OUT)
    Path(HERE / "work" / "v11").mkdir(parents=True, exist_ok=True)
    (HERE / "work" / "v11" / f"splice-{RFPS}.json").write_text(json.dumps(dict(info, diff=diff), indent=1, default=str))
    print("wrote", OUT)


if __name__ == "__main__":
    main()
