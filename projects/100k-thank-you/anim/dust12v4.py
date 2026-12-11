"""v4 dust over A2. Same API as dust12.py: over_yuv(buf, f), f = film frame. The swap from A1 to A2 is at film frame 54, under the full gust:
A1v4.mp4 already shows A2 + dust from 54, and before 54 this returns A1v4's own frame, so join2's 12-frame dissolve never mixes leg and hair."""
import sys, subprocess; from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from cloud4 import *
A1 = Path(__file__).resolve().parents[1]/'out/clips2/A1v4.mp4'; _a1 = {}
def layer(f):
    if not 46 <= f < END: return None
    L = cloud.layer(f, 'front'); a = np.clip(L[...,3]/255, 0, 1); r, g, bl = L[...,0], L[...,1], L[...,2]
    l = .2126*r+.7152*g+.0722*bl; y = 16*a+l*219/255; u = 128*a+(bl-l)/1.8556*224/255; v = 128*a+(r-l)/1.5748*224/255
    h = lambda p: p.reshape(H//2, 2, W//2, 2).mean((1, 3))
    return y, h(u), h(v), a, h(a)
def over_yuv(buf, f):
    if 46 <= f < SWAP:
        if not _a1:
            b = subprocess.run(['ffmpeg','-v','error','-i',str(A1),'-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-f','rawvideo','-'],capture_output=True).stdout; n = W*H*3//2
            _a1.update({i: np.frombuffer(b[i*n:(i+1)*n], np.uint8) for i in range(46, SWAP)})
        return _a1[f]
    L = layer(f)
    if L is None: return buf
    y, u, v, a, ha = L; n = W*H; o = np.asarray(buf, np.float32).copy()
    for (s, e), p, al in (((0,n),y,a), ((n,n+n//4),u,ha), ((n+n//4,n+n//2),v,ha)): o[s:e] = o[s:e]*(1-al.ravel())+p.ravel()
    return np.clip(np.rint(o), 0, 255).astype(np.uint8)
