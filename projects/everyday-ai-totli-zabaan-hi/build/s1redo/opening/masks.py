"""Per-frame layer masks of the opening (half res) for gate.py: wall alpha and leaves alpha, frames 0..T_LAND.
Run: .venv-parler/bin/python masks.py <out.npz>"""
import sys, numpy as np
from PIL import Image
import rig
rig._load()
WA, LA = [], []
for f in range(int(np.ceil(rig.T_LAND * rig.FPS))):
    t = f / rig.FPS; m = rig.maps(t)
    if "wall" in m:
        s, o = m["wall"]; tb = rig.blend_start(); k = rig.ease(min(max((t - tb) * rig.FPS / rig.BLEND_FR, 0), 1.0)) if t >= tb else 0
        a = rig._W1.draw(s, o)[..., 3] if k < 1 else rig._W2.draw(s, o)[..., 3]
    else: a = np.zeros((rig.HH, rig.W), np.float32)
    lv = rig.leaves(t, np.zeros((rig.HH, rig.W, 3), np.float32) + 255.0)       # white bg -> 255 where no leaves
    la = 1 - lv.mean(2) / 255.0
    WA.append((np.asarray(Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)).resize((rig.W // 2, rig.HH // 2)))))
    LA.append((np.asarray(Image.fromarray((np.clip(la, 0, 1) * 255).astype(np.uint8)).resize((rig.W // 2, rig.HH // 2)))))
np.savez_compressed(sys.argv[1], wall=np.array(WA), leaves=np.array(LA))
print(len(WA))
