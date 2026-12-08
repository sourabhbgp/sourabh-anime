import cv2, numpy as np, sys
from pathlib import Path
def st(p):
    im=cv2.imread(str(p)); 
    if im is None: return None
    s=cv2.resize(im,(270,480),interpolation=cv2.INTER_AREA); rgb=s[...,::-1].astype(np.float32)
    Y=0.2126*rgb[...,0]+0.7152*rgb[...,1]+0.0722*rgb[...,2]; p1,p5,p95,p99=np.percentile(Y,[1,5,95,99])
    sat=cv2.cvtColor(s,cv2.COLOR_BGR2HSV)[...,1].mean()
    return f"{Y.mean():6.0f}{p1:5.0f}{p5:5.0f}{p95:5.0f}{p99:5.0f}{p95-p5:5.0f}{sat:5.0f}"
print(f"{'plate':34}{'mean':>6}{'p1':>5}{'p5':>5}{'p95':>5}{'p99':>5}{'spr':>5}{'sat':>5}")
for p in sys.argv[1:]:
    r=st(p); print(f"{Path(p).parent.name+'/'+Path(p).name:34}{r}")
