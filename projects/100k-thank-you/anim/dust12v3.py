"""v3: the slam cloud of anim/A1/build3.py (anim/cloud3.py), carried on over A2 and eroding away. Same API as dust12.py.
layer(f) = premultiplied yuv (Y, U, V planes) and alpha (full, half) for film frame f. Nothing after frame END."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from cloud3 import *
START, END = 46, 86
def layer(f):
    if not START <= f < END: return None
    L = cloud.layer(f, 'front')*float(np.clip((END-f)/5, 0, 1)); a = np.clip(L[...,3]/255, 0, 1); r, g, bl = L[...,0], L[...,1], L[...,2]
    l = .2126*r+.7152*g+.0722*bl; y = 16*a+l*219/255; u = 128*a+(bl-l)/1.8556*224/255; v = 128*a+(r-l)/1.5748*224/255
    h = lambda p: p.reshape(H//2, 2, W//2, 2).mean((1, 3))
    return y, h(u), h(v), a, h(a)
def over_yuv(buf, f):
    L = layer(f)
    if L is None: return buf
    y, u, v, a, ha = L; n = W*H; o = np.asarray(buf, np.float32).copy()
    for (s, e), p, al in (((0,n),y,a), ((n,n+n//4),u,ha), ((n+n//4,n+n//2),v,ha)): o[s:e] = o[s:e]*(1-al.ravel())+p.ravel()
    return np.clip(np.rint(o), 0, 255).astype(np.uint8)
