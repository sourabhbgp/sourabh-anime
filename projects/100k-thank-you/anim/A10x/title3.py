"""End title for A10v3: black layer, then "100K" (gold) and "THANK YOU" (cream). Clip frames (film frame - 754). Used by build3.py."""
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
cv2.setNumThreads(0)
W,H=1080,1920; N=188
F_BLACK,F_100,F_TY,F_SWEEP=53,77,113,104          # film 26.9, 27.7, 28.9, 28.6 s
ease=lambda t: (lambda u:u*u*(3-2*u))(float(np.clip(t,0,1)))
out3=lambda t: 1-(1-float(np.clip(t,0,1)))**3
FD='anim/A10x/fonts/'
STY=dict(cinzel=dict(f='cinzel-var.ttf',w=900,ty=('cinzel-var.ttf',700)),
         bebas=dict(f='bebasneue-regular.ttf',w=None,ty=('bebasneue-regular.ttf',None)),
         oswald=dict(f='oswald-var.ttf',w=700,ty=('oswald-var.ttf',500)),
         mix=dict(f='bebasneue-regular.ttf',w=None,ty=('cinzel-var.ttf',800)))
SS=2
def font(p,w,sz):
    fo=ImageFont.truetype(FD+p,sz)
    if w: fo.set_variation_by_axes([w])
    return fo
def mask(fo,s,track=0,pad=60):
    """tight mask of s; per-letter x advance plus track px"""
    x=0; xs=[]
    for i,c in enumerate(s):
        xs.append(x); x+=fo.getlength(s[:i+1])-fo.getlength(s[:i])+track
    im=Image.new('L',(int(x)+2*pad+200,int(fo.size*1.6)+2*pad)); d=ImageDraw.Draw(im)
    for xx,c in zip(xs,s): d.text((xx+pad,pad),c,font=fo,fill=255)
    a=np.asarray(im); ys=np.where(a.max(1)>0)[0]; xk=np.where(a.max(0)>0)[0]; return a[ys[0]:ys[-1]+1,xk[0]:xk[-1]+1]
def fit(p,w,s,width,tr=0.):
    sz=400
    for _ in range(6): m=mask(font(p,w,sz),s,tr*sz); sz=int(round(sz*width*SS/m.shape[1]))
    return sz
blur=lambda a,s: cv2.GaussianBlur(a,(0,0),s) if s>.15 else a
def gold(m):
    """premultiplied gold letters from a mask (SS px)"""
    h,w=m.shape; a=m.astype(np.float32)/255; y=np.linspace(0,1,h)[:,None]
    st=[0,.28,.60,.82,1]; col=np.array([[255,243,204],[248,212,128],[218,158,66],[176,114,38],[116,66,20]],np.float32)   # light gold to deep gold
    g=np.stack([np.interp(y[:,0],st,col[:,c]) for c in range(3)],-1)[:,None,:].repeat(w,1).astype(np.float32)
    rng=np.random.default_rng(4); n=cv2.GaussianBlur(rng.normal(0,1,(h,w)).astype(np.float32),(0,0),sigmaX=14,sigmaY=.8); g*=(1+.012*n/n.std())[...,None]
    sh=lambda dx,dy: cv2.warpAffine(a,np.float32([[1,0,dx],[0,1,dy]]),(w,h))
    k=max(2,round(h*.010)); top=np.clip(a-sh(0,k),0,1); left=np.clip(a-sh(k*.7,0),0,1); bot=np.clip(a-sh(0,-k*1.3),0,1); rt=np.clip(a-sh(-k,0),0,1)
    dk=np.array([112,58,12],np.float32); g=g+(dk-g)*(.70*blur(bot,.8))[...,None]; g=g+(dk-g)*(.45*blur(rt,.8))[...,None]; hi=np.array([255,250,226],np.float32)
    g=g+(hi-g)*(.95*blur(top,.8))[...,None]; g=g+(hi-g)*(.45*blur(left,.8)*(1-y))[...,None]
    return np.clip(g,0,255),a
class Title:
    def __init__(s,sty='bebas',w100=.82,wty=.70,cy=.40):
        q=STY[sty]; s.q=q; fz=fit(q['f'],q['w'],'100K',W*w100); m=mask(font(q['f'],q['w'],fz),'100K'); P=240     # room for glow
        m=np.pad(m,P); g,a=gold(m[P:-P,P:-P]); s.g=np.pad(g,((P,P),(P,P),(0,0)),mode='edge'); s.a=m.astype(np.float32)/255; s.h,s.w=s.a.shape; s.ch=(s.h-2*P)/SS; s.y0=H*cy
        s.gl=np.clip(.55*blur(s.a,28)+.55*blur(s.a,90),0,1)
        # THANK YOU: a sprite per letter, spacing opens
        p,w=q['ty']; s.tr0,s.tr1=.07,.17; s.fz=fit(p,w,'THANK YOU',W*wty,s.tr1); fo=font(p,w,s.fz); t='THANK YOU'
        s.L=[]; x=0; asc,desc=fo.getmetrics(); hh=asc+desc
        for i,c in enumerate(t):
            adv=fo.getlength(t[:i+1])-fo.getlength(t[:i])
            if c!=' ':
                im=Image.new('L',(int(adv)+160,hh+160)); ImageDraw.Draw(im).text((80,80),c,font=fo,fill=255); s.L.append((np.asarray(im).astype(np.float32)/255,x,i))
            x+=adv
        b=fo.getbbox('THANKYOU'); s.capt,s.capb=b[1]+80,b[3]+80; s.tw=x; s.n=len(t)
        s.gap=max(70,s.ch*.20); s.ty=s.y0+s.ch/2+s.gap+(s.capb-s.capt)/SS/2
        yy,xx=np.mgrid[0:H,0:W].astype(np.float32); d=np.hypot((xx-W*.5)/(W*.50),(yy-H*.47)/(H*.33)); s.oval=np.exp(-(d**2)*1.3)[...,None]
        s.vig=np.clip(np.hypot((xx-W*.5)/(W*.75),(yy-H*.45)/(H*.62)),0,1.2)[...,None]**2
    def black(s,o,f):
        k=ease((f-F_BLACK)/36.)
        if k<=0: return o
        lum=np.clip(o@np.array([.3,.59,.11],np.float32)/255,0,1)[...,None]
        crush=np.clip(lum/.62,0,1)**.9; crush=1-k*.62*(1-crush)                      # darks fall first: he turns into a shape
        al=k*np.clip(.82-.20*s.oval+.06*s.vig,0,.93); warm=1+k*np.array([.06,-.02,-.14],np.float32)
        p=o*crush; p=p+(lum*255*crush*np.array([1.16,.94,.62],np.float32)-p)*(.42*k); return p*(1-al)*warm   # a little toward one gold tone
    def grow(s,f): return 1+.03*ease((f-F_100)/(2.*(N-1-F_100)))*2 if f>F_100 else 1.
    def draw(s,o,f):
        if f<F_BLACK: return o
        o=s.black(o,f)
        g=s.grow(f)
        if f>=F_100-1:
            t=(f-F_100+1)/27.; al=ease(t); sc=(1+.12*(1-out3(t)))*g; sg=15*(1-out3(t*1.05))**1.2
            M=np.float32([[sc/SS,0,W/2-sc/SS*s.w/2],[0,sc/SS,s.y0-sc/SS*s.h/2]]); wp=lambda x: cv2.warpAffine(x,M,(W,H),flags=cv2.INTER_AREA if 0 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)
            a=blur(wp(s.a),sg); c=blur(wp(s.g*s.a[...,None]),sg)
            # sweep: a soft diagonal band crossing the word once
            u=(f-F_SWEEP)/24.
            if 0<u<1:
                yy,xx=np.mgrid[0:H,0:W].astype(np.float32); p=xx+.35*(yy-s.y0); pos=-.05*W+1.1*W*(u*.6+.4*ease(u)); b=np.exp(-((p-pos)/58.)**2)*np.sin(np.pi*u)**.4
                c=c+(np.array([255,252,236],np.float32)-c)*(b*.80)[...,None]*a[...,None]+0; c=np.minimum(c,255*a[...,None]); gx=1+.5*b
            else: gx=1.
            c=c*(1-(1-ease(t))*np.array([.10,.34,.62],np.float32))          # comes up ember, turns gold
            gl=wp(s.gl)*al*(.85+.15*ease((f-F_100)/60.)); o=o*(1-.45*al*np.clip(blur(a,16)*1.3,0,1))[...,None]          # seat the word on the dark first
            o=o+(gl*gx)[...,None]*np.array([92,54,14],np.float32)
            o=o*(1-(a*al)[...,None])+c*al
        if f>=F_TY-1:
            t=(f-F_TY+1)/27.; al=ease(t); sc=(1+.08*(1-out3(t)))*g; sg=10*(1-out3(t*1.05))**1.2; u=(f-F_TY)/(N-1-F_TY); tr=(s.tr0+(s.tr1-s.tr0)*(1-(1-u)**1.8))*s.fz
            tot=s.tw+tr*(s.n-1); k=sc/SS; yc=s.y0+(s.ty-s.y0)*g; a=np.zeros((H,W),np.float32)
            for m,x,i in s.L:
                x0=(x+tr*i-80-tot/2)*k+W/2; y0=yc-k*(s.capt+s.capb)/2
                a=np.maximum(a,cv2.warpAffine(m,np.float32([[k,0,x0],[0,k,y0]]),(W,H),flags=cv2.INTER_LINEAR))
            a=blur(a,sg); gl=blur(a,22); o=o*(1-.45*al*np.clip(gl*1.2,0,1))[...,None]+(gl*al)[...,None]*np.array([34,26,14],np.float32)
            yy=np.clip((np.arange(H)-(yc-40))/80,0,1)[:,None,None]; col=np.array([255,249,232],np.float32)*(1-yy)+np.array([236,221,190],np.float32)*yy; col=col*(1-(1-al)*np.array([.06,.22,.44],np.float32))
            o=o*(1-(a*al)[...,None])+col*(a*al)[...,None]
        return o
_ng=np.random.default_rng(7).normal(0,1,(H+64,W+64)).astype(np.float32)
def dither(o,f):
    r=np.random.default_rng(f); y,x=r.integers(0,64,2); return o+.9*_ng[y:y+H,x:x+W][...,None]*ease((f-F_BLACK)/36.)
