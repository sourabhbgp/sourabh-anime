"""dump.py <outdir> <frames...>: save the chain's pre-camera plate (1440x2559) for r14l frames"""
import sys; sys.path.insert(0, "/Users/sourabh/Desktop/sourabh-anime/projects/reel14-darwaza/video/r14m/parts/s10/work")
from pathlib import Path
import numpy as np
from PIL import Image
import chain, fmap
out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
L = chain.load()
R10 = L.R10
cap = {}
_p = R10.plate10
def plate_cap(nm, k):
    a = _p(nm, k); cap["p"] = (nm, k, a); return a
R10.plate10 = plate_cap
for x in sys.argv[2:]:
    fl = int(x); ff = fmap.l_to_f(fl)
    L.R14F.R14E.BR.clear(); L.R14F.R14E.CUR[0] = L.R14F.R14E.R14D.CUR13[0] = ff
    cap.clear(); L.R13.out(ff)
    nm, k, a = cap["p"]
    Image.fromarray(np.clip(a + 0.5, 0, 255).astype(np.uint8)).save(out / f"p{fl:04d}.png")
    print(fl, nm, k, a.shape)
