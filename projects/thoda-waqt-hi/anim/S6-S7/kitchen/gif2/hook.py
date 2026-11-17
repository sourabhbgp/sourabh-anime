"""gif2 hook for the builder (anim/S6-S7/build_s6s7.py): S7-01 inside 9.0-12.6 = the approved gif2 frames
(kitchen/gif2/frames24/NNNN.png + chart.json, 941x1672 = plate size, 24 fps, scene clock). It is moves/hook.py's own
"kitchen" move (plates S7-01a/S7-01b/P1/P2/P3 and the IB:reach/IB:bite in-betweens -> the gif2 frame on screen;
the builder's own faces him71a/him71b/mum71b OFF for the whole window: gif2 carries both faces and lip sync), with the
Track reading gif2/frames24 instead of moves/kitchen/frames. After 12.6 (the shot's soft out) S7-01a holds gif2's last frame.
    sys.path.insert(0, str(HERE / "kitchen" / "gif2")); import hook as kgif2; kgif2.install(module, only=["kitchen"])
"""
import importlib.util, json
from pathlib import Path

HERE = Path(__file__).resolve().parent
FR = HERE / "frames24"
_spec = importlib.util.spec_from_file_location("moves_hook", HERE.parents[1] / "moves" / "hook.py")
MH = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(MH)


class GifTrack(MH.Track):
    def __init__(self, move):
        self.move = move
        self.chart = json.loads((FR / "chart.json").read_text())
        self.dr = self.chart["drawings"]
        self.f = [x["frame24"] for x in self.dr]
        self.paths = [FR / x["plate"] for x in self.dr]
        self._c = {}


def install(B, only=None):
    only = list(only or ["kitchen"])
    orig = MH.Track
    MH.Track = lambda m: GifTrack(m) if m == "kitchen" else orig(m)
    try:
        T = MH.install(B, only=only)
    finally:
        MH.Track = orig
    if "kitchen" in only and hasattr(B, "V3FILES"):          # the soft out after 12.6 holds gif2's last frame
        B.V3FILES["S7-01a"] = FR / T["kitchen"].dr[-1]["plate"]
        B._pl.pop("S7-01a", None)
    return T
