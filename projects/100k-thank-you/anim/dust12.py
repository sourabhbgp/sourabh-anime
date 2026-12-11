"""The dust A1's foot throws up (class Rise of anim/A1/build.py, same seeds), carried on over A2 so the join reads as one cloud.
layer(f) = premultiplied yuv (Y, U, V planes) and alpha (full, half) for film frame f. Nothing after frame END."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from air import *
H1, CX, CY, START, END = 18, .44*W, 1378., 46, 104
b2 = Burst(22, CX+30, CY, 330, 1.15, wind=-80, n=330)
class Rise:
    def __init__(s, seed):
        r = np.random.default_rng(seed); s.sp = b2.sp
        s.c = [(r.uniform(.05,.98)*W, r.uniform(0,.5), r.uniform(620,1700), r.uniform(140,320), r.uniform(0,.35), i%6, r.uniform(-60,10)) for i in range(26)]
        s.g = [(r.uniform(.1,.95)*W, r.uniform(500,1900), r.uniform(1.4,3.6), r.uniform(0,.35), r.uniform(0,6)) for i in range(240)]
    def draw(s, f, t, ka, kg):
        for x0,d,v,R0,dl,i,wx in s.c:
            u = t-dl
            if u <= 0: continue
            q = 1-np.exp(-1.5*u); x = x0+wx*u*1.6; y = CY+10-v*q*.95-26*u; R = R0*(.45+.8*q); a = ka*.46*min(1,u/.18)*np.exp(-max(0,u-.6)*.6)
            W2,H2 = int(R*2),int(R*1.7); m = np.asarray(Image.fromarray((s.sp[i]*255).astype(np.uint8)).resize((W2,H2),Image.BILINEAR)).astype(np.float32)/255*a
            X0,Y0 = int(x-W2/2),int(y-H2/2); a0,a1,c0,c1 = max(0,-Y0),min(H2,H-Y0),max(0,-X0),min(W2,W-X0)
            if a0 >= a1 or c0 >= c1: continue
            m = m[a0:a1,c0:c1,None]; z = f[Y0+a0:Y0+a1,X0+c0:X0+c1]; f[Y0+a0:Y0+a1,X0+c0:X0+c1] = z*(1-m)+np.array([250,206,132])*m
        for x0,v,r,dl,ph in s.g:
            u = t-dl
            if u <= 0: continue
            q = 1-np.exp(-1.6*u); x = x0+(x0-CX)*.15*q-40*u+8*np.sin(ph+2*u); y = CY-v*q-26*u
            spot(f, x, y, r, kg*.85*min(1,u/.1)*np.exp(-max(0,u-.8)), np.array([255,220,140]))
rise = Rise(5)
def layer(f):
    if not START <= f < END: return None
    k = float(np.clip((END-f)/(END-60), 0, 1)); k = k*k*(3-2*k)
    b, w = np.zeros((H,W,3),np.float32), np.full((H,W,3),255,np.float32); t = (f-H1-2)/30
    for im in (b, w): rise.draw(im, t, .6*k, k)
    a = np.clip(1-(w-b).mean(2)/255, 0, 1); r,g,bl = b[...,0],b[...,1],b[...,2]
    y = 16*a+(.2126*r+.7152*g+.0722*bl)*219/255; l = (.2126*r+.7152*g+.0722*bl)
    u = 128*a+(bl-l)/1.8556*224/255; v = 128*a+(r-l)/1.5748*224/255
    h = lambda p: p.reshape(H//2,2,W//2,2).mean((1,3))
    return y, h(u), h(v), a, h(a)
def over_yuv(buf, f):
    L = layer(f)
    if L is None: return buf
    y,u,v,a,ha = L; n = W*H; o = np.asarray(buf,np.float32).copy()
    for (s,e),p,al in (((0,n),y,a),((n,n+n//4),u,ha),((n+n//4,n+n//2),v,ha)): o[s:e] = o[s:e]*(1-al.ravel())+p.ravel()
    return np.clip(np.rint(o),0,255).astype(np.uint8)
