"""The v3 slam cloud, shared by anim/A1/build3.py (the hit) and anim/dust12v3.py (the same cloud over A2).
Drawn billows: shaded, gold-edged (sun behind), eroding instead of fading. All times in film frames; hit = 18."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from air import *
import cv2; cv2.setNumThreads(0)
H1, FX, GY, HALF = 18, 575., 1392., 350.          # hit frame, sole centre x, road line under the sole, half sole
SUN = (.33*W, .30*H)
def ss(a, b, x): t = np.clip((x-a)/(b-a), 0, 1); return t*t*(3-2*t)
def tau(f):
    """seconds since the hit: real speed for 10 frames, then eases to slow motion"""
    u = f-H1+1
    if u <= 0: return 0.
    return (u if u <= 10 else 10+(u-10)*.66)/30
N_ = 300
def _sprite(seed):
    """one soft billow of dust: a few big rounded lobes, lit from behind and above, feathered edge"""
    r = np.random.default_rng(seed); yy, xx = np.mgrid[-1:1:N_*1j, -1:1:N_*1j].astype(np.float32)
    n1, n2 = (nd.gaussian_filter(noise(N_, N_, seed*7+i, ((3,1),(6,.5),(12,.22))), 4)-.5 for i in range(2)); n3 = noise(N_, N_, seed*7+3, ((4,1),(8,.7),(16,.45),(32,.22)))-.5
    x, y = xx+.26*n1, yy+.26*n2; hs = []; dens = np.zeros((N_,N_), np.float32)
    sph = [(0, .06, .50, 0)]+[(d*np.cos(a), d*np.sin(a)*.9, q, z) for a, d, q, z in zip(np.linspace(0, 6.28, 8)[:-1]+r.uniform(-.3,.3,7), r.uniform(.30,.44,7), r.uniform(.30,.42,7), r.uniform(-.05,.16,7))]
    for cx, cy, q, z in sph:
        d = np.hypot(x-cx, y-cy)/q; dens = np.maximum(dens, np.clip(1.25-d, 0, 1)); hs.append(z+q*np.sqrt(np.maximum(1-(d/1.25)**2, 0)))
    k = 11.; hh = np.log(sum(np.exp(k*h) for h in hs))/k; hh = nd.gaussian_filter(hh+.10*n3, 6)
    gy, gx = np.gradient(hh, 2/N_); nz = 1/np.sqrt(1+gx*gx+gy*gy); df = (gx*-.30+gy*.80)*-nz*-1
    df = (gx*.28+gy*.82)*nz*.75+.25*nz; D = nd.gaussian_filter(dens, 5)*1.35+.42*n3-.14
    edge = np.clip(1-np.hypot(xx, yy), 0, 1); D = np.minimum(D, edge*3.2-.12)
    sh, mid, li, rim = (np.array(c, np.float32) for c in ((164,104,66),(218,156,94),(252,204,128),(255,240,188)))
    m = ss(-.45, .95, df)[...,None]; c = np.where(m < .5, sh+(mid-sh)*m*2, mid+(li-mid)*(m-.5)*2)
    e = (np.clip(1-np.maximum(D, 0)/.75, 0, 1)**1.3*ss(.25, -.8, yy))[...,None]*.80; c = c*(1-e)+rim*e
    return np.dstack([c, D]).astype(np.float32)
SP = [_sprite(900+i) for i in range(9)]
def puff3(buf, k, x, y, R, rot, th, al, flat=1., lit=1.):
    """one billow over a premultiplied RGBA float buffer. th = erosion (0 whole, 1 gone)"""
    if al <= .01 or th >= 1.05 or R < 6: return
    rx, ry = R, R*flat; x0, x1, y0, y1 = int(max(x-rx*1.1, 0)), int(min(x+rx*1.1, W)), int(max(y-ry*1.1, 0)), int(min(y+ry*1.1, H))
    if x1-x0 < 2 or y1-y0 < 2: return
    s = N_/2; c, sn = np.cos(rot), np.sin(rot)          # out -> sprite
    M = np.float32([[c*s/rx, sn*s/ry, 0], [-sn*s/rx, c*s/ry, 0]]); o = np.array([x0-x, y0-y]); M[:,2] = M[:,:2]@o+s-.5
    q = cv2.warpAffine(SP[k], M, (x1-x0, y1-y0), flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_CONSTANT, borderValue=(0,0,0,-.5))
    a = ss(th*1.15-.45*th, th*1.15+.46+.35*th, q[...,3])*al*(1-ss(.45, 1., th)); a = a[...,None]; z = buf[y0:y1, x0:x1]
    z *= 1-a; z[...,:3] += np.minimum(q[...,:3]*lit, 255)*a; z[...,3:] += 255*a
def _lit(x, y): d = np.hypot((x-SUN[0])/W, (y-SUN[1])/H*1.2); return .80+.30*np.exp(-(d/.45)**2)
class Cloud:
    def __init__(s, seed=41):
        r = np.random.default_rng(seed); s.ring = []; s.bil = []
        for i in range(54):                                # the low ring that shoots out along the road
            th = 2*np.pi*(i+r.uniform(0, 1))/54; side = abs(np.cos(th))
            s.ring.append((th, r.uniform(330, 720)*(.5+.5*side), r.uniform(105, 180)*(.62+.5*side), r.uniform(60, 380), i%9, r.uniform(-.4, .4), r.uniform(0, 1)))
        rows = np.linspace(1960, -170, 9)                  # the billows that climb and fill the picture
        for j, yt in enumerate(rows):
            for c in range(4):
                xt = (c+.5+r.uniform(-.35, .35)+(.25 if j%2 else -.25))/4*W; hi = max(0, (1400-yt)/1400)
                s.bil.append((xt, yt+r.uniform(-60, 60), r.uniform(350, 470)+50*hi, .13+.10*hi+r.uniform(0, .14)+(.10 if yt > 1400 else 0), (j*5+c*3)%9, r.uniform(-.5, .5), r.uniform(0, 1), yt))
        s.bil.sort(key=lambda b: b[7]+200*(b[6]-.5)); s.grit = [(r.uniform(-1, 1), r.uniform(.1, 1), r.uniform(0, 6.28), r.uniform(1.4, 3.4), r.uniform(0, .2)) for _ in range(190)]
    def clear(s, f, p, x, y):
        """erosion while it clears over A2: the middle (his head) opens first, the low corners last"""
        c = np.exp(-(((x-.5*W)/(.55*W))**2+((y-.40*H)/(.34*H))**2)); st = 49+7*p+9*(1-c); return 1.05*ss(st, st+24, f)
    def draw(s, buf, f, part):
        t = tau(f)
        if t <= 0: return
        g_ = max(0, f-50)/30; dr = -22*max(0, t-.4)-210*g_**2; up = 34*max(0, t-.6)+90*g_**2
        for i in range(14):                                 # flat jets squeezed out sideways from under the sole
            sd = -1 if i%2 else 1; fr = i%4 < 2
            if (part == 'front') != fr: continue
            h_ = (i*37%14)/14; q = 1-np.exp(-(6+4*h_)*t); x = FX+sd*(HALF*.72+(300+330*h_)*q)+dr; R = (45+40*h_)+(240+170*h_)*q; y = GY-4+(26 if fr else -30-20*h_)-R*.10-60*q*h_
            puff3(buf, (i*5)%9, x, y, R, -.10*sd, max(.62*ss(.16, .75, t), s.clear(f, h_, x, y)), .95, .30+.12*q, 1.18-.15*q)
        for th, d, R0, rise, k, rot, p in s.ring:
            fr = np.sin(th) > .10
            if (part == 'front') != fr: continue
            q = 1-np.exp(-9.5*t); ri = max(0, t-.16); x = FX+np.cos(th)*(HALF*.93+d*q)+dr; y = GY-2+np.sin(th)*(16+.24*d*q)-rise*(1-np.exp(-1.6*ri))-up
            R = R0*(.36+1.2*(1-np.exp(-8*t))+.75*(1-np.exp(-1.3*ri))); fl = .58+.36*(1-np.exp(-3*ri)); y -= R*fl*.42
            e = max(s.clear(f, p, x, y), .30*ss(.55, 1.2, t) if f < 46 else .30)
            puff3(buf, k, x, y, R, rot+.5*np.cos(th)*q, e, .96, fl, _lit(x, y)*(1.0+.16*np.exp(-t*5)))
        for xt, yt, R0, t0, k, rot, p, _ in s.bil:
            if part == 'back': continue
            u = t-t0
            if u <= 0: continue
            q = 1-np.exp(-4.0*u); x0 = FX+(xt-FX)*.82; ys = GY+(30 if yt < 1400 else 60); x = x0+(xt-x0)*q+dr+14*np.sin(2*t+6*p); y = ys+(yt-ys)*q-up
            R = R0*(.28+.72*(1-np.exp(-3.6*u))); puff3(buf, k, x, y, R, rot+.35*u*(1 if p > .5 else -1), max(s.clear(f, p, x, y), .25*(1-ss(0, .10, u))), ss(0, .07, u), 1-.25*np.exp(-5*u), _lit(x, y))
        if part == 'front':                                 # grains lit by the sun
            kg = 1-ss(64, 84, f)
            for sx, v, ph, rr, dl in s.grit:
                u = t-dl*.4
                if u <= 0: continue
                q = 1-np.exp(-2.6*u); x = FX+np.sign(sx)*(HALF*(.98+.1*abs(sx))+520*abs(sx)*q)+10*np.sin(ph+3*u)-30*u; y = GY-v*1500*q-30*u; a = kg*.9*min(1, u/.04)*(.6+.4*np.sin(ph+5*u))
                R = int(rr*3)+2; x0, x1, y0, y1 = int(max(x-R, 0)), int(min(x+R+1, W)), int(max(y-R, 0)), int(min(y+R+1, H))
                if x0 >= x1 or y0 >= y1 or a <= 0: continue
                yy, xx = np.mgrid[y0:y1, x0:x1]; m = (a*np.exp(-((xx-x)**2+(yy-y)**2)/(rr*rr)))[...,None].astype(np.float32); z = buf[y0:y1, x0:x1]
                z *= 1-m; z += np.array([255,232,160,255], np.float32)*m
    def layer(s, f, part='front'):
        b = np.zeros((H, W, 4), np.float32); s.draw(b, f, part)
        sg = 16*ss(58, 74, f)
        if sg > .6: b = cv2.GaussianBlur(b, (0, 0), sg)
        a = b[...,3:]/255; b[...,:3] = b[...,:3]*(.86+.06*DARK)+a*GLOW*(1-b[...,:3]/255*.55); return b
GLOW = (np.exp(-(((X-SUN[0])/(.62*W))**2+((Y-SUN[1])/(.36*H))**2))[...,None]*np.array([92,66,22], np.float32)).astype(np.float32)
DARK = (1-ss(.25*H, H, Y))[...,None].astype(np.float32)
cloud = Cloud()
