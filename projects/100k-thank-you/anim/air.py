"""Air for the hero shots: dust streams in 3 depths, near bokeh, tumbling leaves, low dust curls, sun rays, tree sway. One wind direction."""
from fxb import *
def noise(h,w,seed,octs=((8,1),(16,.6),(32,.35),(64,.2))):
    r=np.random.default_rng(seed); o=np.zeros((h,w),np.float32)
    for n,a in octs:
        g=r.random((max(2,h*n//w+1),n)); o+=a*nd.zoom(g,(h/g.shape[0],w/g.shape[1]),order=3,mode='grid-wrap',grid_mode=True)[:h,:w]
    o-=o.min(); return o/o.max()
Y,X=np.mgrid[0:H,0:W].astype(np.float32)
class Stream:
    """n specks blown along dir (+1 = to picture right). avoid = (cx,cy,rx,ry) zone where specks fade out (his eyes)."""
    def __init__(s,n,seed,d,speed,size,amax,y0=0,y1=H,rise=-.06,col=(255,212,122),avoid=None,hard=1.0):
        r=np.random.default_rng(seed); s.n=n; s.M=120; s.x=r.uniform(0,W+2*s.M,n); s.y=r.uniform(y0,y1,n); s.v=speed*r.uniform(.6,1.4,n)*d; s.z=r.uniform(*size,n)
        s.a=amax*r.uniform(.35,1,n); s.p=r.uniform(0,6.28,n); s.w=r.uniform(.7,1.6,n); s.rise=rise; s.col=np.array(col,np.float32); s.y0,s.y1=y0,y1; s.av=avoid; s.speed=speed
    def draw(s,f,t,gust=0):
        for i in range(s.n):
            tr=s.v[i]*(t+gust); x=(s.x[i]+tr)%(W+2*s.M)-s.M; y=s.y0+(s.y[i]-s.y0+s.rise*abs(tr)+0)%(s.y1-s.y0)
            e=min(1,(y-s.y0)/120+.02,(s.y1-y)/120+.02) if (s.y0>0 or s.y1<H) else min(1,(y+60)/60)
            y+=s.speed*.10*np.sin(t*s.w[i]*1.6+s.p[i]); a=s.a[i]*max(e,0)*(.75+.25*np.sin(t*1.3*s.w[i]+s.p[i]*2))
            if s.av:
                q=((x-s.av[0])/s.av[2])**2+((y-s.av[1])/s.av[3])**2; a*=float(np.clip((q-1)/1.2,0,1))
            spot(f,x,y,s.z[i],a,s.col)
class Bokeh:
    """big soft out-of-focus motes near the lens"""
    def __init__(s,n,seed,d,speed=230,rad=(16,46),amax=.2,avoid=None,y=(150,1850)):
        r=np.random.default_rng(seed); s.n=n; s.x=r.uniform(0,W+300,n); s.y=r.uniform(*y,n); s.v=d*speed*r.uniform(.6,1.4,n); s.r=r.uniform(*rad,n); s.a=amax*r.uniform(.4,1,n); s.p=r.uniform(0,6,n); s.av=avoid
    def draw(s,f,t,gust=0):
        for i in range(s.n):
            x=(s.x[i]+s.v[i]*(t+gust))%(W+300)-150; y=s.y[i]-22*t+16*np.sin(t*1.4+s.p[i]); R=s.r[i]; a=s.a[i]
            if s.av:
                q=((x-s.av[0])/(s.av[2]+R))**2+((y-s.av[1])/(s.av[3]+R))**2; a*=float(np.clip((q-1)/.8,0,1))
            x0,x1,y0,y1=int(max(x-R*1.5,0)),int(min(x+R*1.5,W)),int(max(y-R*1.5,0)),int(min(y+R*1.5,H))
            if a<=0 or x0>=x1 or y0>=y1: continue
            yy,xx=np.mgrid[y0:y1,x0:x1]; dd=np.hypot(xx-x,yy-y)/R
            m=(a*np.clip((1.15-dd)/.5,0,1)*(.75+.25*np.clip(dd,0,1)))[...,None]
            f[y0:y1,x0:x1]=f[y0:y1,x0:x1]*(1-m)+np.array([255,208,118])*m
class Curls:
    """low dust smoke along the road, scrolling with the wind"""
    def __init__(s,seed,d,ytop,ybot,speed=150,amax=.3,col=(250,206,132)):
        s.h=int(ybot-ytop); s.n1=noise(s.h,W*2,seed); s.n2=noise(s.h,W*2,seed+1); s.d=d; s.v=speed; s.y=int(ytop); s.a=amax; s.col=np.array(col,np.float32)
        yy=np.linspace(0,1,s.h)[:,None]; s.env=np.clip(yy/.35,0,1)*np.clip((1-yy)/.4,0,1)
    def draw(s,f,t,k=1.0,gust=0):
        a=int(-s.d*s.v*(t+gust))%(2*W); b=int(-s.d*s.v*1.6*(t+gust))%(2*W)
        fr=(-s.d*s.v*(t+gust))%1
        def sc(n,sp):
            p=(-s.d*sp*(t+gust))%(2*W); i=int(p); q=p-i; idx=(np.arange(W)+i)%(2*W); return n[:,idx]*(1-q)+n[:,(idx+1)%(2*W)]*q
        m=np.clip(sc(s.n1,s.v)*sc(s.n2,s.v*1.7)*2.6-.42,0,1)*s.env*s.a*k
        z=f[s.y:s.y+s.h]; mm=m[...,None]*.9; f[s.y:s.y+s.h]=z*(1-mm*.8)+np.array([246,188,104],np.float32)*mm*.8
class Rays:
    """soft sun shafts from one top corner; breathe slowly, additive, weak"""
    def __init__(s,side,amax=.13,cy=-200,spread=1.0):
        cx=W+250 if side=='right' else -250; ang=np.arctan2(Y-cy,(cx-X) if side=='right' else (X-cx)); dist=np.hypot(X-cx,Y-cy)
        s.ang=ang; s.fall=np.clip(1.25-dist/2100,0,1)*np.clip(dist/500,0,1); s.a=amax
    def draw(s,f,t):
        m=np.zeros_like(s.ang)
        for c,w,sp,p in((.45,.045,.9,0),(.66,.07,.7,2),(.86,.04,1.1,4),(1.05,.06,.8,1)):
            m+=np.exp(-((s.ang-c-.012*np.sin(t*.5+p))/w)**2)*(.7+.3*np.sin(t*sp+p))
        f+= (255-f)*(m*s.fall*s.a)[...,None]*np.array([1,.78,.42])
class Leaves:
    """tumbling leaves: a drawn leaf (RGBA premultiplied) squeezed by its spin"""
    def __init__(s,leaf,specs): s.im=Image.fromarray(np.clip(leaf,0,255).astype(np.uint8),'RGBA'); s.sp=specs
    def draw(s,f,t,layer):
        for (lay,t0,x0,y0,vx,vy,size,spin,ph) in s.sp:
            if lay!=layer: continue
            u=t-t0
            if u<0: continue
            x=x0+vx*u+26*np.sin(u*2.6+ph); y=y0+vy*u+34*np.sin(u*2.1+ph*1.7)
            if not(-150<x<W+150): continue
            sx=size/s.im.width; sy=sx*(.22+.78*abs(np.cos(u*spin*.5+ph)))
            L=s.im.resize((max(2,round(s.im.width*sx)),max(2,round(s.im.height*sy))),Image.LANCZOS).rotate(np.degrees(u*spin*.35+ph*2),expand=True,resample=Image.BICUBIC)
            a=np.asarray(L).astype(np.float32); paste(f,a,x-a.shape[1]/2,y-a.shape[0]/2)
def paste(f,pm,x,y,al=1.0):
    x0,y0=int(np.floor(x)),int(np.floor(y)); pm=nd.shift(pm,(y-y0,x-x0,0),order=1); h,w=pm.shape[:2]
    a0,a1,b0,b1=max(0,-y0),min(h,H-y0),max(0,-x0),min(w,W-x0)
    if a0>=a1 or b0>=b1: return
    p=pm[a0:a1,b0:b1]*al; z=f[y0+a0:y0+a1,x0+b0:x0+b1]; f[y0+a0:y0+a1,x0+b0:x0+b1]=z*(1-p[...,3:]/255)+p[...,:3]
class Burst:
    """dust that bursts out from both sides of a sole, rolls along the road and hangs, drifting with the wind"""
    def __init__(s,seed,cx,cy,half,power=1.0,wind=60,n=220,col=(244,196,128)):
        r=np.random.default_rng(seed); s.c=(cx,cy,half,power,wind); s.col=np.array(col,np.float32); s.sp=[]
        for i in range(6):
            nz=noise(160,160,seed+50+i,((4,1),(8,.8),(16,.5),(32,.3))); yy,xx=np.mgrid[-1:1:160j,-1:1:160j]; s.sp.append(np.clip((1-np.hypot(xx,yy))*1.7,0,1)*np.clip(nz*1.9-.55,0,1))
        s.cl=[(-1 if i%2 else 1,r.uniform(.55,1.05),r.uniform(.15,1),r.uniform(.5,1.1),r.uniform(0,.9),i%6,r.uniform(0,.05)) for i in range(26)]
        s.g=[(-1 if i%2 else 1,r.uniform(.9,1.1),r.uniform(40,420),r.uniform(20,260),r.uniform(1.2,3.6),r.uniform(1.0,2.6),r.uniform(0,6)) for i in range(n)]
    def draw(s,f,t,ox=0,oy=0,part='all'):
        if t<0: return
        cx,cy,half,pw,wind=s.c; cx+=ox; cy+=oy
        for n_,(sd,st,d,sz,up_,k,dl) in enumerate(s.cl):
            if part=='front' and n_%4: continue
            u=t-dl
            if u<0: continue
            q=1-np.exp(-4.2*u); x=cx+sd*(half*st+d*330*pw*q)+wind*u*.7; R=(60+210*sz*q)*pw; y=cy-(10+up_*120*q)*pw-R*.12-8*u
            a=.85*min(1,(u+.03)/.07)*np.exp(-u*.85)*(.65+.35*(1-d))
            W2,H2=int(R*2),int(R*1.2)
            if W2<4: continue
            m=np.asarray(Image.fromarray((s.sp[k]*255).astype(np.uint8)).resize((W2,H2),Image.BILINEAR)).astype(np.float32)/255*min(a,.8)*getattr(s,'k',1)
            x0,y0=int(x-W2/2),int(y-H2/2); a0,a1,b0,b1=max(0,-y0),min(H2,H-y0),max(0,-x0),min(W2,W-x0)
            if a0>=a1 or b0>=b1: continue
            m=m[a0:a1,b0:b1,None]; z=f[y0+a0:y0+a1,x0+b0:x0+b1]; f[y0+a0:y0+a1,x0+b0:x0+b1]=z*(1-m)+s.col*m
        if part=='back': return
        for sd,st,vx,vy,r,life,ph in s.g:
            if t>life: continue
            q=1-np.exp(-4.0*t); x=cx+sd*(half*st+vx*pw*q)+wind*t+6*np.sin(ph+3*t); y=cy-vy*pw*q+70*t*t*.35
            spot(f,x,min(y,cy+25),r,.9*(1-t/life)*min(1,t/.04),s.col)
class Sway:
    """a soft foliage region breathes a few px with the wind (far/soft layer only). mask in image px."""
    def __init__(s,img,mask,amp,period=2.6):
        ys,xs=np.where(mask>.01); p=12; s.b=(max(ys.min()-p,0),min(ys.max()+p,img.shape[0]),max(xs.min()-p,0),min(xs.max()+p,img.shape[1])); a,b,c,d=s.b
        s.img=img; s.m=mask[a:b,c:d]; s.src=img[a:b,c:d].copy(); s.amp=amp; s.T=period; s.yy,s.xx=np.mgrid[0:b-a,0:d-c].astype(np.float32)
    def at(s,t,d=1):
        w=2*np.pi/s.T; ph=(s.xx*.006*d+s.yy*.004); dx=s.amp*d*s.m*(.6+.5*np.sin(w*t-ph)+.2*np.sin(2.3*w*t-2*ph)); dy=.45*s.amp*s.m*np.sin(w*t-ph+1.1)
        o=np.stack([nd.map_coordinates(s.src[...,c],[s.yy-dy,s.xx-dx],order=1,mode='nearest') for c in range(3)],-1); a,b,c,d2=s.b; im=s.img.copy(); im[a:b,c:d2]=o; return im
def shake(f,hits,amp=3):
    x=y=0
    for h in hits:
        g=f-h
        if 0<=g<9: x+=amp*np.exp(-g/2.6)*np.sin(g*2.4+1); y+=amp*1.2*np.exp(-g/2.6)*np.cos(g*2.2)
    return x,y
