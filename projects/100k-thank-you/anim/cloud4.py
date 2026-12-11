"""v4 cloud. Up to film frame 23 = cloud3 exactly. After it: the burst tears apart low, a see-through wind-torn cloud climbs to about 60 %,
and one fast gust crosses the lens right to left (full only around 53/54, where A1 becomes A2)."""
from cloud3 import *
import cloud3 as c3
SWAP, END = 54, 86
_T = [noise(1024, 1024, 310+i, o) for i, o in enumerate((((3,1),(6,.6),(12,.4),(24,.25),(48,.15)), ((5,1),(10,.7),(20,.5),(40,.35),(80,.22)), ((2,1),(4,.5),(8,.25))))]
_T = [np.clip((t-t.mean())/(4*t.std())+.5, 0, 1).astype(np.float32) for t in _T]
def tex(i, x, y): return cv2.remap(_T[i], np.mod(x, 1024).astype(np.float32), np.mod(y, 1024).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP)
A_ = np.radians(17); U_, V_ = X*np.cos(A_)+Y*np.sin(A_), -X*np.sin(A_)+Y*np.cos(A_)      # wind axis: to the left and a little up
def wisps(f, speed=15., seed=0.):
    """0..1 torn streaks blowing left; long along the wind, fine across it"""
    o = speed*f; w = (tex(2, X*.5+o*.3+seed, Y*.5+f*3)-.5); w2 = tex(1, X*.9+o*.8, Y*.9+f*4+seed)-.5
    a = tex(0, (U_+o)*.36+w*150, V_*.95+w*210+w2*50+seed); b = tex(1, (U_+o*1.7)*.42+w2*60, V_*1.5+w*190+seed*2)
    return np.clip(.62*a+.38*b, 0, 1)
SH, MID, LIT = (np.array(c, np.float32) for c in ((168,98,54),(226,158,90),(255,216,142)))
def tint(w, thick):
    """thin dust glows gold (sun behind), thick dust goes amber"""
    k = np.clip(.15+.95*ss(.28, .78, w)-.25*thick, 0, 1)[...,None]; c = np.where(k < .5, SH+(MID-SH)*k*2, MID+(LIT-MID)*(k-.5)*2)
    return np.clip(c*(.90+.06*DARK)+GLOW*.75*(1-c/255*.55), 0, 255)
def put_(b, c, a):
    a = a[...,None].astype(np.float32); b *= 1-a; b[...,:3] += c*a; b[...,3:] += 255*a
_r = np.random.default_rng(9); GR = [(_r.uniform(0, W+300), _r.uniform(.28, .92)*H, _r.uniform(16, 44), _r.uniform(1., 2.6), _r.uniform(.35, .9), _r.uniform(0, 6)) for _ in range(150)]
class Cloud4(c3.Cloud):
    def __init__(s):
        super().__init__(41); s.full = s.bil; s.early = [p for p in s.bil if p[3] < tau(23)]
    def clear(s, f, p, x, y): return 0 if f <= 23 else .62*ss(23, 36, f+3*(p-.5))
    def layer(s, f, part='front'):
        if f <= 23: return c3.cloud.layer(f, part)
        b = np.zeros((H, W, 4), np.float32); t = (f-23)/30
        kp = 1-ss(29, 45, f)                                  # the first burst: stays low, tears, thins out
        if kp > 0:
            s.bil = [(x, max(y, 900-160*p) if 0 else y, R, t0, k, rot, p, yt) for x, y, R, t0, k, rot, p, yt in s.early]
            g = np.zeros((H, W, 4), np.float32); s.draw(g, 23+(f-23)*.55, part); a = g[...,3:]/255; g[...,:3] = g[...,:3]*(.86+.06*DARK)+a*GLOW*(1-g[...,:3]/255*.55)
            r = ss(23, 33, f); w = wisps(f, 13, 70); n = tex(2, X*.6+9*f, Y*.6)-.5
            g = cv2.remap(g, (X+r*(260*(w-.5)+70*n+20*t*30*.5)).astype(np.float32), (Y+r*(130*(w-.5)+60*n)).astype(np.float32), cv2.INTER_LINEAR)
            b = g*(((1-r)+r*ss(.22, .66, w)*.9)*kp*(1-.30*r))[...,None]
        if part == 'back': return b.astype(np.float32)
        w = wisps(f); n = tex(2, X*.42+6*f, Y*.30+90)
        # the wide cloud: a soft torn top that climbs to y = .40 H, see-through
        top = GY-30-1020*(1-np.exp(-2.7*t)); up = ss(top-120, top+300, Y+420*(n-.5)+200*(w-.5)); low = 1-ss(GY+60+150*min(1, t*2), GY+330+200*min(1, t*2), Y+120*(n-.5))
        base = ss(.30, .76, w)**1.2*(.65+1.1*ss(-.25, .25, n))*up*low; amt = ss(23, 31, f)*(1-.15*ss(38, 47, f)); amt *= 1-.70*ss(SWAP, 60, f)-.30*ss(60, 80, f)
        if f >= SWAP: base = base*(1-ss(58, 66, f)*np.exp(-(((X-.5*W)/(.36*W))**2+((Y-.34*H)/(.25*H))**2)**2))
        q_ = wisps(f, 24, 250); base = base*(.22+1.0*ss(.34, .70, q_))
        if f >= SWAP: base = base*ss(.36, .72, q_)
        hug = np.exp(-((Y-GY-10)/150)**2)*ss(.35, .75, w)*(.3+.7*ss(.3,.7,q_))*(1-ss(30, 46, f))*ss(23, 27, f)
        a = .84*(1-np.exp(-(1.55*base+.7*hug)*amt*1.25)); put_(b, tint(.55*w+.45*q_, a), a)
        # the gust across the lens
        if 45 <= f <= 68:
            g = wisps(f, 62, 400); m = tex(2, (X+40*f)*.5, Y*.55)-.5; e = X+520*(g-.5)+300*m+.30*(Y-H/2)
            xl = W+620-(f-48.7)/4.4*(W+1700); xt = W+760-(f-SWAP+.2)/5.6*(W+1700)
            c = ss(xl-320, xl+320, e)
            if f >= SWAP: c = c*(1-ss(xt-330, xt+330, e))
            solid = 1. if f in (SWAP-1, SWAP) else .88+.12*ss(.2, .6, g)
            if f in (SWAP-1, SWAP): c = np.ones_like(c)
            put_(b, tint(.5+(g-.5)*.70-.02, .25*c)*.91, np.clip(c*solid, 0, 1))
        # fine grit, drawn as short streaks
        kg = ss(23, 30, f)*(1-.75*ss(58, 76, f))*float(np.clip((END-f)/6, 0, 1)); sp = 1+1.1*np.exp(-((f-54)/5.)**2); L = np.zeros((H, W), np.float32)
        for x0, y0, v, r, al, ph in GR:
            d = v*f+v*1.1*8.86*(0.5*(1+np.tanh((f-54)/4.4))); x = (x0-d)%(W+300)-150; y = y0-.22*d%160+14*np.sin(ph+.2*f); ln = v*.55*sp
            cv2.line(L, (int(x*8), int(y*8)), (int((x+ln)*8), int((y+ln*.3)*8)), float(al), max(1, int(round(r*.8))), cv2.LINE_AA, 3)
        L = np.clip(cv2.GaussianBlur(L, (0, 0), .8)*kg*.8, 0, 1); put_(b, np.array([255,230,164], np.float32), L)
        return (b*float(np.clip((END-f)/8, 0, 1))).astype(np.float32)
cloud = Cloud4()
