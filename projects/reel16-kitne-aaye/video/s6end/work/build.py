"""S6-6, the last picture: 270 frames (scene s6-r5 25.00 to 34.00), 1080x1920, 30 fps, silent. Run from the reel folder:
  build.py prep | build.py frames CACHE a b | build.py encode CACHE OUT | build.py still OUT.png f
Out of the last frame of S6-4b-r3 (same layers) the camera pulls straight back: colour to black and white by 1.20, he stands whole at 2.60, his knees give way,
touch the tile at 3.41 (frame 102), he kneels. Round the doorway only dark. Doorway, wall, tiles, dark, ball = code. The man = close-up > mid > stand on one plate, then seven drawings with one locked head."""
import os,sys,json,subprocess,numpy as np,cv2
from functools import lru_cache
sys.path[:0]=['video/s6last/work','board/work-s6-6']
N=270; F0=77; W,H=1080,1920; D='board/work-s6-6/'; OX,OY=260,60; HD=2600
J=json.load(open(D+'poses.json')); T1=np.array(J['T1']); FLOOR=872; TOPV=78
CELL={'1':2,'2':4,'25':4,'3':4,'35':4,'4':4,'5':4}; CM=21.3                                   # source px per cm of him
ss=lambda t:(lambda t:t*t*(3-2*t))(np.clip(t,0,1))
def last():
    import build_r3 as B; return B.V
# ---- camera. z = frame px per source px; its speed is given by a few points, scaled so that he is 52 % high at 2.60 and he ends kneeling at 26 %
Z0=1.422*1.02*1.07; Z26,ZE=.269,.200
@lru_cache(1)
def track():
    V0=last(); z0,x0,y0=V0.cam(F0); t=np.arange(0,N*4+1)/120.
    def sp(k,v): from_=np.interp(t,k,v); g=np.exp(-.5*(np.arange(-40,41)/13)**2); return np.convolve(np.pad(from_,40,mode='edge'),g/g.sum(),'valid')
    a=sp([0,.12,.95,1.95,2.62,9],[0,0,1,1,0,0]); b=sp([0,1.95,2.75,7.0,8.7,9],[0,0,1,.85,.10,.06]); push=sp([0,.02,.18,9],[.026,.026,0,0])
    I=lambda v:np.r_[0,np.cumsum((v[1:]+v[:-1])/2)/120]; A,B_,P=I(a),I(b),I(push); i=int(2.6*120)
    M=np.array([[A[i],B_[i]],[A[-1],B_[-1]]]); r=np.array([np.log(z0/Z26)+P[i],np.log(z0/ZE)+P[-1]]); c=np.linalg.solve(M,r); L=np.log(z0)+P-c[0]*A-c[1]*B_; print('peak speed',c.round(3),flush=True) if __name__=='__main__' and sys.argv[1]=='prep' else 0
    return z0,x0,y0,np.exp(L[::4])
def cam(f):
    z0,x0,y0,Z=track(); z=float(Z[f]); p=(np.log(z0)-np.log(z))/(np.log(z0)-np.log(ZE)); eye0=(463-y0)*z0; return z,x0+540/z0,eye0+(520-eye0)*p      # z, source x in the middle, screen row of his (and the camera's) eye height
# ---- the way down, on twos. How far the crown has sunk (sheet px of 790), and which drawing
NAT={'1':0,'2':25,'25':57,'3':107,'35':149,'4':190,'5':252}
def sink(f):
    f=2*(f//2)
    if f<=78: return '1',0.
    y=190*((f-78)/24)**1.9 if f<=102 else 190+62*(1-(1-min(1,(f-102)/11))**2.2)
    k=min(NAT,key=lambda k:abs(NAT[k]-y)) if f<102 else ('4' if f<105 else '5'); return k,y-NAT[k]
def shake(f):
    a=1-ss((f-96)/14); V=last(); g=((min(F0+f,95)-49)/28)**1.3; q=F0+f; x=(np.sin(q*2.45)+.55*np.sin(q*1.31+1)+.35*np.sin(q*3.9+2))/1.5; y=(np.sin(q*2.05+.7)+.5*np.sin(q*3.3+2.2))/1.5; j=(np.sin(q*2.8+.4)+.6*np.sin(q*1.7))/1.6; return 2.6*x*a,2.2*y*a,float(np.clip(1.6*(1+j),0,3))
# ---- the man, standing: canvas = plate of the close-up + (260, 60), premultiplied
@lru_cache(1)
def below(): return np.load(D+'c/below.npy',mmap_mode='r')
@lru_cache(5)
def close(j):                                                       # chest up with the last face, jaw j source px lower
    V=last(); k=('D','D',0.,0.,0.,float(j)); hc,ha=V.head(k); nc,na=V.neck(); u,c=V.cloths(); g=V.drain(F0); A=V.A; p=A.over(A.pm(A.grey(hc,g),ha),A.over(c,A.over(A.pm(A.grey(nc,g),na),u))); C=np.zeros((HD,2900,4),np.float32); q=p[:HD-OY]; C[OY:OY+len(q),OX:OX+2508]=q; return C
@lru_cache(1)
def seams():
    X=np.arange(2900)-OX; Y=np.arange(HD)[:,None]-OY; s=np.interp(X,[-300,250,700,1300,1560,1650,3000],[2190,2190,2190,2190,2100,1880,1880])[None]; f=lambda v:np.clip(v/14+.5,0,1).astype(np.float32)[...,None]; return f(s-Y),f(2486.-Y+0*s)
@lru_cache(2)
def standing(j,k):                                                   # k 0 = all of the close-up .. 1 = the seam high on the sleeve
    w1,w0=seams(); w=w0*(1-k)+w1*k; o=np.array(below(),np.float32); o[:HD]=close(j)*w+o[:HD]*(1-w); return o
@lru_cache(6)
def mip(j,n):
    o=standing(j,1.); return cv2.resize(o,None,fx=1/n,fy=1/n,interpolation=cv2.INTER_AREA)
@lru_cache(3)
def pose(k): return np.load(D+f'c/p{k}.npy').astype(np.float32)
def man(f,ow,oh,ss_):
    """premultiplied picture of him, ss_ x frame size"""
    z,xc,ey=cam(f); sx,sy,j=shake(f); m=z/Z0; sx=(sx*m+9*m); sy*=m; k,dy=sink(f)
    X=((np.arange(ow)+.5)/ss_-540-sx)/z+xc; Y=((np.arange(oh)+.5)/ss_-ey-sy)/z+463                       # source px
    cx,cy=X*2+OX,Y*2+OY; v=(cy-T1[1,2])/T1[1,1]/2                                               # canvas; sheet px (0 to 941)
    if dy:
        a,b={'1':(560,832),'2':(560,832),'25':(590,835),'3':(620,840),'35':(660,845),'4':(700,868),'5':(700,868)}[k]; s=np.array([-900.,a,b,2000.]); d=s+dy*np.array([1,1,0,0]); v=np.interp(v,d,s)
    if k=='1':
        jj=round(j) if f<78 else 1; kk=round(float(np.clip((f-1)/4,0,1)),3); cy=v*2*T1[1,1]+T1[1,2]; n=1 if z>.75 else 2 if z>.36 else 3
        S=(standing(jj,kk) if kk<1 else standing(jj,1.)) if n==1 else mip(jj,n); mx,my=(cx+.5)/n-.5,(cy+.5)/n-.5
    else: S=pose(k); mx=(cx-T1[0,2])/T1[0,0]-(CELL[k]-2)*2; my=v*2
    mx=np.repeat(np.float32(mx)[None],oh,0); my=np.repeat(np.float32(my)[:,None],ow,1); return cv2.remap(S,mx,my,cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT,borderValue=0)
# ---- the place: passage wall, skirting, tiles, behind him; the opening; the dark. True places in cm, his feet = depth 0
WALL,DOOR=150.,-42.; HW,TOP=47.,207.; EYE=(3750-463)/CM
def stage(f):
    z,xc,ey=cam(f); d=150*Z0/z; at=lambda e:z*CM*d/(d+e); y=np.arange(H)[:,None]+.5; x=np.arange(W)[None]+.5; x0=540+2*z*CM
    m=z/Z0; blur=60*m**2.3; zw=at(WALL); yb=ey+EYE*zw; ys=yb-9*zw
    u=(x-x0)/(HW*zw); wall=206+22*np.sin(np.clip(u,-1.6,1.6)*np.pi/3.2); wall=wall*(1-.16*np.clip((ey+20*zw-y)/(95*zw),0,1.3)**2); sk=max(.8,blur*.8)
    c=lambda v,s:np.clip(v/max(s,1.)+.5,0,1); g=wall*(1-c(y-ys,sk*2))+104*c(y-ys,sk*2)
    ze=np.maximum((y-ey)/(EYE*CM),1e-4)*CM; e=d*z*CM/ze-d; fl=np.interp(e,[-60,0,150],[150,146,132]); xcm=(x-x0)/ze; lw=1.2
    j1=np.abs((xcm+22)%60-30)*ze; k1=np.clip(lw/2+.5-j1,0,1)
    k2=np.zeros_like(y)
    for q in (-28.,32.,92.): k2=np.maximum(k2,np.clip(lw/2+.5-np.abs(y-(ey+EYE*at(q))),0,1))
    fl=fl-38*np.maximum(k1,k2)*np.clip(1.4-blur*.25,0,1); on=c(y-yb,sk*1.2); g=g*(1-on)+fl*on
    zn=at(DOOR); hw,yt,yl=HW*zn,ey-(TOP-EYE)*zn,ey+EYE*zn; dx=np.abs(x-x0)-hw; dy=np.maximum(yt-y,y-yl); sd=max(1.,blur*.5); inn=c(-dx,sd)*c(-dy,sd)
    # the opening: sides and top end at the wooden frame (a dim strip, 6 cm), below there is no edge: the lit tiles run out into the dark
    dist=np.maximum(dx,yt-y)/zn; lo=np.maximum(y-yl,0)/zn; rim=np.clip(dist/ .9,0,1); fr=np.where(dist<6.,64-3.*dist,0)*c((6.-dist)*zn,sd*1.5)*(.35+.65*rim)+34*np.exp(-np.maximum(dist-6.,0)/7.)*c((dist-6.)*zn,sd*1.5)
    side=c(-dx,sd)*c(y-yt,sd); fade=np.exp(-(lo/9.)**1.5); dark=9+np.where(dist>0,fr,0)*np.exp(-(lo/8.)**1.5); inn=side*fade
    return g.astype(np.float32),inn.astype(np.float32),dark.astype(np.float32),(z,d,ey,x0,at)
@lru_cache(1)
def ball():
    im=cv2.imread('board/refs/s6/src-ball.png').astype(np.float32); b=im[4:12,4:12].reshape(-1,3).mean(0); m=(np.abs(im-b).max(2)>28).astype(np.uint8); n,l,s,_=cv2.connectedComponentsWithStats(m); i=1+np.argmax(s[1:,4]); x,y,w,h,_=s[i]; r=(w+h)/4-1; yy,xx=np.mgrid[0:im.shape[0],0:im.shape[1]]; a=np.clip(r-np.hypot(xx-x-w/2+.5,yy-y-h/2+.5)+.5,0,1); return (im@np.float32([.114,.587,.299])),a.astype(np.float32),(x+w/2,y+h/2,r)
BALL=(-35.,-22.,4.3)                                                    # cm: to his right, toward us, radius
BACK=.9                                                                # the light is behind him
def grade(Y): return np.interp(Y,[0,40,110,180,235,255],[4,22,80,150,230,248])
@lru_cache(1)
def hall(): return last().A.bg()
def frame(f,big=False):
    z,xc,ey=cam(f); q=2; p=man(f,W*q,H*q,q); p=cv2.resize(p,(W,H),interpolation=cv2.INTER_AREA); a=np.clip(p[...,3:],0,1); g,inn,dark,(z,d,ey,x0,at)=stage(f)
    # shadows on the tile, ball
    def soft(cx,cy,rx,ry,k): y=np.arange(H)[:,None]+.5; x=np.arange(W)[None]+.5; return 1-k*np.exp(-(((x-cx)/rx)**2+((y-cy)/ry)**2)**1.0*1.2)
    n=float(ss((sink(f)[1]+NAT[sink(f)[0]]-107)/83)); s0=at(0); yf=ey+EYE*s0
    for cx,rx,k,w in ((-15.,13.,.42,1-n),(8.,14.,.42,1-n),(-1.,34.,.5,n)):
        if w>0: g=g*soft(x0+(cx-2)*s0,yf-2.2*s0*(1-.5*n),rx*s0,max(2.,2.4*s0),k*w)
    bx,be,br=BALL; sb=at(be); X,Y=x0+bx*sb,ey+EYE*sb-br*sb*.92
    if Y-br*sb<H and z<.6:
        g=g*soft(X+.8*sb,Y+br*sb*.9,br*1.35*sb,max(1.5,1.3*sb),.55); im,al,(u,v,r)=ball(); k=br*sb/r; M=np.float32([[k*4,0,(X-u*k)*4],[0,k*4,(Y-v*k)*4]]); x1,y1=int(X-br*sb-4),int(Y-br*sb-4); n_=int(2*br*sb+9); M[:,2]-=(x1*4,y1*4)
        t=cv2.warpAffine(cv2.GaussianBlur(np.dstack([im*al,al]),(0,0),max(.1,.35/(k*4))),M,(n_*4,n_*4),flags=cv2.INTER_LINEAR); t=cv2.resize(t,(n_,n_),interpolation=cv2.INTER_AREA); y2,x2=min(H,y1+n_),min(W,x1+n_); y0_,x0_=max(0,y1),max(0,x1); t=t[y0_-y1:y2-y1,x0_-x1:x2-x1]; g=g.copy(); g[y0_:y2,x0_:x2]=g[y0_:y2,x0_:x2]*(1-t[...,1])+np.minimum(t[...,0]*1.22,245)
    col=1-float(ss(f/36)); t=f/30
    un=p[...,:3]/np.maximum(a,1e-3); lift=1+.16*cv2.GaussianBlur((np.clip((un[...,2]-un[...,0]-22)/20,0,1)*np.clip((un[...,2]-120)/40,0,1)*(a[...,0]>.9)).astype(np.float32),(0,0),.8)      # his skin stays readable in black and white
    place=g*inn+dark*(1-inn); Yb=np.float32([.114,.587,.299])
    if col>0:                                                             # the first 1.2 s: the hall of the close-up gives way to the wall, colour runs out
        zz=z; s=(1+(zz/last().A.Z0-1)*.55)*1.62; b=cv2.warpAffine(hall(),np.float32([[s*.38,0,500-620*s*.76],[0,s*.5,725-590*s]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        w=1-float(ss((t-.15)/1.0)); o=(b*w+(place[...,None])*(1-w))*(1-a)+p[...,:3]; y_=o@Yb; e=1-col; gr=y_*(1-e)+grade(y_*(1-(1-BACK)*a[...,0])*lift)*e; o=(o-y_[...,None])*col+gr[...,None]
    else: o=(grade(place)[...,None]*(1-a)+0) ; m_=np.where(a[...,0]>1e-4,(p[...,:3]@Yb)/np.maximum(a[...,0],1e-4),0); o=o+(grade(m_*BACK*lift)*a[...,0])[...,None]; o=np.repeat(o,3,2)
    r=np.random.default_rng(f).normal(0,.55,(H,W,1)); return np.clip(o+r*(1-col*.9),0,255).round().astype(np.uint8)
if __name__=='__main__':
    m=sys.argv[1]
    if m=='prep':
        import blend_below; track(); [print(f,[round(v,3) for v in cam(f)],sink(f)) for f in (0,15,30,45,60,78,90,100,102,112,150,240,269)]
    elif m=='frames':
        C=sys.argv[2]; os.makedirs(C,exist_ok=True); cv2.setNumThreads(2)
        for f in range(int(sys.argv[3]),int(sys.argv[4])): cv2.imwrite(f'{C}/{f:04d}.png',frame(f),[cv2.IMWRITE_PNG_COMPRESSION,1])
    elif m=='still':
        for f in sys.argv[3:]: cv2.imwrite(sys.argv[2]%int(f) if '%' in sys.argv[2] else sys.argv[2],frame(int(f)))
    else:
        C,o=sys.argv[2:4]; assert not os.path.exists(o),'never overwrite: '+o
        subprocess.run(['ffmpeg','-v','error','-threads','3','-framerate','30','-i',f'{C}/%04d.png','-frames:v',str(N),'-vf','scale=out_color_matrix=bt709:in_range=pc:out_range=tv:flags=lanczos+accurate_rnd+full_chroma_int+full_chroma_inp','-c:v','libx264','-preset','slow','-crf','14','-threads','3','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',o],check=True)
