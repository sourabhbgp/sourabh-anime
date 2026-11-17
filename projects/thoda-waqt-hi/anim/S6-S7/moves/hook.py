"""S6-S7 moves: the hook for the builder (anim/S6-S7/build_s6s7.py). It reads the exported drawings
(<move>/frames/<move>-NN.png + chart.json) and swaps them in for the plates while each move plays; outside a move's
window nothing changes. Usage, in build_s6s7.py after the module is set up (e.g. at the top of main()):

    sys.path.insert(0, str(HERE / "moves")); import hook; hook.install(sys.modules[__name__])   # all ready moves
    # or hook.install(module, only=["walk", "reach"])

What it changes in the builder (and nothing else):
  base_plate(name)   -> the move's drawing on screen at the shot's t (render_shot sets the clock)
  INNER              -> the a > b plate change becomes a hard swap on the move's LAST drawing (= the b plate exactly):
                        walk (the dip), turn (the blink cut), reach (the cut on the action)
  BLINK              -> the turn's blink (TURN_F-2..+1) is dropped: the move's own lids do it (faces.py)
  paint_faces        -> off for the faces a move carries while that move plays (the move pastes the plates' features)
  person_mask        -> S6-01 during the walk: his figure per drawing (the shimmer/rings stay off him)
"""
import json
from pathlib import Path
import numpy as np
from PIL import Image, ImageFilter

HERE = Path(__file__).resolve().parent
READY = HERE / "READY.json"
# which plate names each move replaces, which faces it carries, which INNER entry it replaces
MAP = {
    "walk": dict(names=("S6-01a", "S6-01b"), faces=(), shot=1, inner=("S6-01a", "S6-01b")),
    "feet": dict(names=("S6-02",), faces=(), shot=2, inner=None),
    "turn": dict(names=("S6-04b", "S6-04c"), faces=("him64b", "him64c"), shot=4, inner=("S6-04b", "S6-04c")),
    "reach": dict(names=("S7-01a", "S7-01b"), faces=("him71a", "him71b", "mum71b"), shot=5, inner=("S7-01a", "S7-01b")),
    "lean": dict(names=("S7-03a",), faces=("two73a",), shot=7, inner=None),
    # kvid: the whole S7-01 shot 9.2-12.6 from the new finals P1 > P2 > P3 (two video-model moves, the plates' own faces
    # with lip charts): every plate S7-01 asks for inside the window is the kitchen drawing; the old reach/bite
    # in-betweens are covered by the prefixes; the builder's own faces are off for the whole window
    "kitchen": dict(names=("S7-01a", "S7-01b", "P1", "P2", "P3"), prefixes=("IB:reach", "IB:bite"),
                    faces=("him71a", "him71b", "mum71b"), shot=5, inner=None),
}


class Track:
    def __init__(self, move):
        d = HERE / move / "frames"
        self.move = move
        self.chart = json.loads((d / "chart.json").read_text())
        self.dr = self.chart["drawings"]
        self.f = [x["frame24"] for x in self.dr]
        self.paths = [d / x["plate"] for x in self.dr]
        self._c = {}

    def window(self):
        if "window" in self.chart:                    # kitchen: the chart names its own window (the whole shot)
            return tuple(self.chart["window"])
        return self.f[0] / 24, (self.f[-1] + 1) / 24

    def idx(self, t):
        f = int(np.floor(t * 24 + 1e-6))
        if f < self.f[0]:
            return None
        return max(j for j, fj in enumerate(self.f) if f >= fj)

    def img(self, j):
        if j not in self._c:
            self._c[j] = np.asarray(Image.open(self.paths[j]).convert("RGB"), np.float32)
        return self._c[j]

    def matte(self, j):
        p = self.paths[j].with_name(self.paths[j].stem + "-matte.png")
        k = ("m", j)
        if k not in self._c:
            a = np.asarray(Image.open(p).convert("L"))
            m = Image.fromarray(((a > 20) * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(9)).filter(
                ImageFilter.GaussianBlur(6))
            self._c[k] = np.asarray(m, np.float32) / 255
        return self._c[k]


def install(B, only=None):
    moves = only or json.loads(READY.read_text())["moves"]
    T = {m: Track(m) for m in moves}
    for nm in list(B.CLEAN):                      # warm the person masks from the real plates before anything swaps
        B.person_mask(nm, B.CLEAN[nm])
    now = [None]
    base_plate, render_shot, paint_faces, person_mask = B.base_plate, B.render_shot, B.paint_faces, B.person_mask

    def live(name, t):
        for m, tr in T.items():
            if name in MAP[m]["names"] or name.startswith(MAP[m].get("prefixes", ("\0",))):
                j = tr.idx(t)
                if j is not None and t < tr.window()[1] + 1e-6:
                    return m, tr, j
                if j is not None and m in ("feet", "lean") and MAP[m]["inner"] is None:
                    return m, tr, j                   # one-plate shots: the last drawing holds (feet: the model's end)
        return None

    def _render_shot(s, t):
        now[0] = t
        try:
            return render_shot(s, t)
        finally:
            now[0] = None

    def _base_plate(name):
        if now[0] is not None and not name.startswith("EMPTY:"):
            hit = live(name, now[0])
            if hit:
                return hit[1].img(hit[2])
        return base_plate(name)

    def _paint_faces(name, t, arr):
        hit = live(name, t)
        if hit and (hit[2] < len(hit[1].f) - 1 or hit[0] == "kitchen"):
            return arr                                 # the move carries the plates' own features while it plays
        return paint_faces(name, t, arr)

    def _person_mask(name, clean):
        if now[0] is not None and "walk" in T and name in MAP["walk"]["names"]:
            j = T["walk"].idx(now[0])
            if j is not None and j < len(T["walk"].f) - 1:
                return T["walk"].matte(j)
        return person_mask(name, clean)

    B.render_shot, B.base_plate, B.paint_faces, B.person_mask = _render_shot, _base_plate, _paint_faces, _person_mask
    for m, tr in T.items():
        inn = MAP[m]["inner"]
        if not inn:
            continue
        sh = MAP[m]["shot"]
        end = tr.f[-1] / 24
        if m == "walk":       # vmwalk: v2's held walk poses (IB:walk-*) are replaced whole by the model's walk
            B.INNER[sh] = [(end, "S6-01a", "S6-01b", "hard", 0.0)]
            continue
        B.INNER[sh] = [(end, a, b, "hard", 0.0) if (a, b) == inn else (tt, a, b, k, ln)
                       for tt, a, b, k, ln in B.INNER[sh]]
        if m == "turn":
            for f in range(B.TURN_F - 2, B.TURN_F + 2):
                B.BLINK.pop(f, None)
    return T
