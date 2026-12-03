"""43: one more in-between ib0 (torso half risen off his arms) between 'press' and ib1, Agent C's method: an in-place
edit of the press drawing's sit crop, pasted back by difference, the 03a box rigid in place (never Codex's box)."""
import json, os, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[5]
os.chdir(ROOT)
sys.path.insert(0, "projects/reel13-story-copy/s456anim/work-c")
from cw import *  # noqa
from b3 import put_box  # noqa
S4 = ROOT / "projects/reel13-story-copy/s456anim"
SH = S4 / "shots/43"
BOX["fix-sit"] = BOX["sit"]
PR = load(SH / "43-press-p-o.png")
SZ = boxm(400, 560, 941, 1050)
E, info = uncrop(PR, S4 / "work-fix/raw/43-ib0.png", "fix-sit")
print("ib0", info)
BXM = boxm(600, 880, 941, 1030)
m = diffm(PR, E, SZ, thr=22, grow=8, close=8, minsz=400)
m = ndi.binary_fill_holes(m)
A = blend(PR, E, m, 2.5)
A, BM = put_box(A, 0)                        # the 03a box, rigid, in its plate place
far = ~ndi.binary_dilation(m | BM, iterations=12)
assert np.abs(A - PR)[far].max() <= 1
save(SH / "43-ib0-p-o.png", A)
seq = json.load(open(SH / "seq.json"))
if not any(e["img"] == "43-ib0-p-o.png" for e in seq):
    i = next(k for k, e in enumerate(seq) if e["img"] == "43-ib1-p-o.png")
    seq.insert(i, {"img": "43-ib0-p-o.png", "from": 12.933, "beat": "bully ib0 (fix1): torso half risen off his arms"})
    json.dump(seq, open(SH / "seq.json", "w"), indent=1)
c = np.concatenate([PR[560:1120, 380:941], A[560:1120, 380:941], load(SH / "43-ib1-p-o.png")[560:1120, 380:941]], 1)
save(S4 / "work-fix/chk/f43.png", c)
