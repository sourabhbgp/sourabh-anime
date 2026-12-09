"""Save the plate (before the camera) and the view call (tag, z, anchor) of r14m frames. usage: capture.py <outdir> f1 f2 ..."""
import sys, json; sys.path.insert(0, "/Users/sourabh/Desktop/sourabh-anime/projects/reel14-darwaza/video/r14n/parts/n10/build")
from pathlib import Path
import numpy as np
from PIL import Image
import chain, fmap, s10fix
out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
L = chain.load(); s10fix.install(L)
R10 = L.R10
CAP = []
_view = R10.view
def view_c(arr, z, anc, tag):
    CAP.append((arr.copy(), float(z), tuple(anc), tag)); return _view(arr, z, anc, tag)
R10.view = view_c
log = {}
for fm in map(int, sys.argv[2:]):
    CAP.clear(); fl = fm + 12; ff = fmap.l_to_f(fl); s10fix.CURL[0] = fl
    L.R14F.R14E.BR.clear(); L.R14F.R14E.CUR[0] = L.R14F.R14E.R14D.CUR13[0] = ff
    L.R13.out(ff).save(out / f"r{fm}.png")
    for i, (a, z, anc, tag) in enumerate(CAP):
        Image.fromarray(np.clip(a + .5, 0, 255).astype(np.uint8)).save(out / f"p{fm}-{i}.png")
    log[fm] = [(z, anc, tag, list(a.shape)) for a, z, anc, tag in CAP]
    print(fm, log[fm], "T", L.R13.R12.T[0], flush=True)
json.dump(log, open(out / "capture.json", "w"), indent=1)
