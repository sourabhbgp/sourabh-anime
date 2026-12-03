"""42: the dropped middle in-between iM (lid half way between i1 and i2, both hands on it, bare forearms), on Agent B's
clean background CL (work-b/tools/s42.py) so the box, food, cloth and desk never change; timing on twos."""
import json, sys
from fx import *
sys.path.insert(0, str(S4 / "work-b/tools"))
import s42  # noqa  (builds CL, no files written on import)
CL, B2 = s42.CL, s42.B2
H, W = B2.shape[:2]
SH = S4 / "shots/42"
E, info = reg(B2, RAW / "42-iM.png", box(H, W, 0, 1150, W, H))
top = box(H, W, 60, 270, 900, 800) | box(H, W, 0, 0, 210, 600) | box(H, W, 780, 0, W, 540)   # lid, left arm, right arm
m = changed(CL, E, top, thr=40, grow=5, close=14, minsz=800)
D = blend(CL, E, m, 3.0)
assert np.abs(D[960:] - B2[960:]).max() <= 1
save(SH / "iM.png", D)
print("iM", info, "matte", int(m.sum()))
seq = json.load(open(SH / "seq.json"))
if not any(e["img"] == "iM.png" for e in seq):
    T = {"a0.png": 8.2, "i1.png": 8.433, "iM.png": 8.533, "i2.png": 8.633, "b.png": 8.767}
    seq.append({"img": "iM.png", "from": 8.533, "beat": "lid half way between i1 and i2, both hands on it (fix1)"})
    for e in seq:
        e["from"] = T[e["img"]]
    seq.sort(key=lambda e: e["from"])
    json.dump(seq, open(SH / "seq.json", "w"), indent=1)
sheet([load(SH / f"{n}.png") for n in ("i1", "iM", "i2")], (0, 0, 941, 1000), CHK / "f42m.jpg", 0.5)
