"""snap2.py CACHE a b [half] : snap-r2, frames a..b-1 of the hook (135 frames, 30 fps). Run from the reel folder.
0-39 scene 5's first shot (as r1) | 40-58 him, "Dikhta nahi?" | 59-87 her: flinch, hurt, the ball leaves her hand | 88-117 the floor | 118-134 the same pictures backwards."""
import sys,os; sys.path[:0]=['video/s5r2/work','video/hook-r2/work','video/s6floor/work']
import numpy as np,cv2,her,importlib.util
from functools import lru_cache
from scipy.interpolate import RBFInterpolator
sp=importlib.util.spec_from_file_location('s5b','video/s5r2/work/build.py'); S5=importlib.util.module_from_spec(sp); sp.loader.exec_module(S5)
sp=importlib.util.spec_from_file_location('s6b','video/s6floor/work/build.py'); FL=importlib.util.module_from_spec(sp); sp.loader.exec_module(FL)
W3='board/work-hook3/'; N,HIM,HER,FLOOR,BACK=135,40,59,88,118
pick=lambda T,f:[v for t,v in T if t<=f][-1]
def shoot(im,s,x0,y0,out,dx=0,dy=0):
    h,w=im.shape[:2]; cw=w/s; ch=cw*16/9; k=2160/cw; a,b=x0*(w-cw)-dx,y0*(h-ch)-dy
    big=cv2.warpAffine(im,np.float32([[k,0,-a*k],[0,k,-b*k]]),(2160,3840),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); return cv2.resize(big,out,interpolation=cv2.INTER_AREA)
# ---- the ball: the film's own ball (s6floor), in the colours of the one she holds
A1=her.D('n1-a'); LIT=np.median(A1[790:830,700:740].reshape(-1,3),0); FL.LIT[:]=LIT; FL.SHD[:]=np.float32([78,158,189])*.5+LIT*.36
# ---- HIM: one drawing, only the lower lip and the chin move
@lru_cache(8)
def him(o):
    im=cv2.imread(W3+'him-b.png')
    if o>=1: return im
    q=1-o; lip=[(420,905),(465,917),(510,908),(524,880),(425,880)]; mid=[(415,850),(510,838)]; up=[(380,821),(430,812),(470,812),(498,824),(405,800),(460,796)]; chin=[(460,958),(420,935),(500,945)]
    fix=[(300,760),(300,840),(345,890),(380,935),(620,760),(600,840),(570,900),(545,945),(460,1010),(540,1000),(380,1000),(300,1000),(640,1000),(300,700),(460,700),(640,700),(360,780),(520,780)]
    d=np.float64(up+[(x,y-58*q) for x,y in lip]+[(x,y-26*q) for x,y in mid]+[(x,y-13*q) for x,y in chin]+fix); s=np.float64(up+lip+mid+chin+fix)
    x0,y0,w,h=300,700,340,310; X,Y=np.meshgrid(np.arange(w),np.arange(h)); v=RBFInterpolator(d/100,s-d,smoothing=1e-4)(np.c_[X.ravel()+x0,Y.ravel()+y0]/100).reshape(h,w,2)
    e=np.minimum.reduce([X,Y,w-1-X,h-1-Y]); v*=np.clip(e/14,0,1)[...,None]
    r=im.copy(); r[y0:y0+h,x0:x0+w]=cv2.remap(im,np.float32(X+x0+v[...,0]),np.float32(Y+y0+v[...,1]),cv2.INTER_CUBIC); return r
OPEN=[(40,1.),(44,.75),(46,.5),(49,.8),(51,1.),(56,.7),(58,.55)]                                      # Di-kh-ta na-hi, by the loudness of the word
# ---- HER
_D=her.D.__wrapped__
@lru_cache(12)
def D3(n):
    if n not in ('fl-a','op-b','n2-a','h-a'): return _D(n)
    a=cv2.imread((W3 if n in ('fl-a','op-b') else her.W)+n+'.png').astype(np.float32); b=_D('n1-a'); assert a.shape==b.shape                    # its colours set to the plate, broad
    w=(np.abs(cv2.GaussianBlur(b-a,(0,0),1)).max(2)<20).astype(np.float32); k=cv2.GaussianBlur(w,(0,0),30)[...,None]+.02; return a+np.clip(cv2.GaussianBlur((b-a)*w[...,None],(0,0),30)/k,-16,16)
her.D=D3
BF=[(370,460),(343,450),(305,480),(268,530),(490,460),(520,450),(555,478),(583,518)]; MF=[(416,788),(425,776),(438,773),(452,776),(461,787)]; NF=[(449,690),(460,705)]
EF=[(270,635),(330,572),(371,612),(330,697),(346,648),(345,681),(347,617),(496,610),(540,568),(590,622),(537,691),(525,645),(525,678),(526,614)]
PF=BF+MF+EF+NF; P2=her.BROW2+her.M2+her.EYE2+her.N2
FF=np.maximum(her.FACE,cv2.GaussianBlur(her.near(BF,26).astype(np.float32),(0,0),2)[...,None])
@lru_cache(12)
def flinch(t):                                                                                      # t 0 = flinch, 1 = hurt (n2-a)
    a,b=D3('fl-a'),D3('n2-a'); s,P=(a,PF) if t<.5 else (b,P2)
    if t==0: o=a
    else: o=s.copy(); o[her.BY:her.BY+her.BH,her.BX:her.BX+her.BW]=her.warp(s,P,her.mid(PF,P2,t))
    return her.bare()*(1-FF)+o*FF
REL=76; G=30.5                                                                                      # last frame in her hand; px per frame^2 (ball 184 px = 6.6 cm)
def ball_at(n):                                                                                     # after the release: centre
    return 766-3.5*n,833+.5*G*n*n
@lru_cache(20)
def girl(face,arm,n):
    if arm=='smile': im=her.D('n1-a')
    else:
        im=flinch(face) if face<=1 else her.still(face,'n1-a')
        if arm=='open': im=im*(1-her.ARM)+D3('op-b')*her.ARM
    im=im.clip(0,255).astype(np.float32)
    if n:
        x,y=ball_at(n); r=92.; s=FL.ball(FL.rot((1,.3,.2),.16*n)@FL.BASE,r); S=len(s)/2; yy,xx=np.mgrid[0:len(s),0:len(s)]+.5; e=np.clip(np.hypot(xx-S,yy-S)-(r-6.5),0,1)[...,None]; s[...,:3]=s[...,:3]*(1-e)+FL.INK*s[...,3:]*e; v=G*n; q=min(.12,v/2000); L=np.zeros((her.H+400,her.Wd,4),np.float32); W,H=FL.W,FL.H; FL.W,FL.H=her.Wd,her.H+400
        FL.put(L,s,x,y+r*(1+q),1-.42*q,1+q); FL.W,FL.H=W,H; L=L[:her.H]; im=im*(1-L[...,3:])+L[...,:3]
    return im.clip(0,255).round().astype(np.uint8)
FACE=[(59,0.),(68,.6),(69,.85),(70,1.),(79,2.2),(80,2.4),(81,2.65),(82,2.85),(83,3)]
def push(f): return 1.045+.03*(f-HER)/(FLOOR-1-HER)
JOLT={59:0,60:9,61:15,62:16,63:14,64:12,65:10,66:9,67:8}
def girlcam(im,f,out): j=JOLT.get(f,8); return shoot(im,push(f),.85,.42,out,j,-.35*j)                # she starts back, away from him
def fwd_her(f,out): return girlcam(girl(pick(FACE,f),'open' if f>REL else 'ball',max(0,f-REL)),f,out)
# ---- THE FLOOR: the camera and the window of the film's last ball picture
HIT=[93,105,113]; HX=[57,54.4,52.4]; HY=[55,58,59.8]; END=(50.3,61.6); RE=123; GF=FL.G
@lru_cache(1)
def plate(): im=cv2.imread(W3+'floor-a-2x.png'); return cv2.resize(im,(FL.W,FL.H),interpolation=cv2.INTER_CUBIC)
def ground(t):
    if t<=HIT[0]: return HX[0]+.10*(HIT[0]-t),HY[0]
    for i in range(2):
        if t<=HIT[i+1]: p=(t-HIT[i])/(HIT[i+1]-HIT[i]); return HX[i]+(HX[i+1]-HX[i])*p,HY[i]+(HY[i+1]-HY[i])*p
    p=min(1,(t-HIT[2])/(RE-HIT[2])); e=1-(1-p)**1.6; return HX[2]+(END[0]-HX[2])*e,HY[2]+(END[1]-HY[2])*e
def height(t):
    if t<HIT[0]: d=HIT[0]-t; v0=(1000*FL.K+.5*GF*25)/5; return v0*d-.5*GF*d*d
    for i in range(2):
        if t<HIT[i+1]: return .5*GF*(t-HIT[i])*(HIT[i+1]-t)*FL.SH(ground(t)[1])
    return 0.
def spin(f):                                                                                        # turned back from the last picture, 1/8 frame steps
    R=FL.rot((0,0,1),.12)@FL.rot((0,1,0),FL.YAW)@FL.BASE; ts=np.arange(RE*8,round(f*8),-1)/8
    for t1 in ts:
        t0=t1-1/8; (a,za),(b,zb)=FL.cm(*ground(t0)),FL.cm(*ground(t1)); vx,vz=b-a,za-zb; dR=FL.rot((.5,.2,-.8),.13/8) if t1<=HIT[0] else FL.rot((vz,0,-vx),np.hypot(vx,vz)/4.7*(1 if t0>=HIT[2] else 1.25)); R=dR.T@R
    return R
def floor(f,out):
    o=plate().astype(np.float32); gx,gy=ground(f); h=height(f); K,W,H=FL.K,FL.W,FL.H; r=FL.DIA*(gy-FL.HY)/2; X,Y=gx/100*W,gy/100*H; k=h/(450*K); a=.50*np.exp(-2.6*k)
    if a>.01:
        y0,y1,x0,x1=int(Y-r),int(Y+r),int(max(0,X-2.4*r)),int(X+2.4*r); yy,xx=np.mgrid[y0:y1,x0:x1].astype(np.float32); w=1.02+.5*k; e=np.hypot((xx-X-.10*r)/(r*w),(yy-Y+.10*r)/(r*.27*w)); m=1/(1+np.exp((e-.88)/(.075+.12*min(k,1.5))))
        o[y0:y1,x0:x1]*=1-(a*m)[...,None]*np.float32([.80,.84,.80])
    L=np.zeros((H,W,4),np.float32); b=FL.ball(spin(f),r)
    if f in HIT: q=(.93,.96,.975)[HIT.index(f)]; FL.put(L,b,X,Y,1+(1-q)*.55,q)
    else: v=abs(height(f+.25)-height(f-.25)) if f>HIT[0] else height(f-.5)-height(f); q=min(.12,max(0,v/K-8)/600); FL.put(L,b,X,Y-h+r*q,1-.42*q,1+q)
    A=L[...,3:]; o=np.clip(o*(1-A)+L[...,:3],0,255).astype(np.uint8)
    p=1.0007+.0293*(f-FLOOR)/77*2; Z,X0,Y0=1.2,1.5,4.; w=W/Z/p; k=2160/w; x0=(46-(46-X0)/p)/100*W; y0=(64-(64-Y0)/p)/100*H                      # build_r2's window
    return cv2.resize(cv2.warpAffine(o,np.float32([[k,0,-x0*k],[0,k,-y0*k]]),(2160,3840),flags=cv2.INTER_CUBIC),out,interpolation=cv2.INTER_AREA)
# ---- BACKWARDS: which forward frame each frame shows; then her smile comes back
REW=[116,110,104,99,94,90,('d',7),('d',5),('d',3),('h',2.4),('h',1.),('h',0.),('s',),('s',),('s',),('s',),('s',)]
def frame(f,out=(1080,1920)):
    if f<HIM: return shoot(S5.P1(f+3),1.30+.03*f/42,.68,.41,out)
    if f<HER: return shoot(him(pick(OPEN,f)),1.09+.04*(f-HIM)/18,.36,.40,out)
    if f<FLOOR: return fwd_her(f,out)
    if f<BACK: return floor(f,out)
    r=REW[f-BACK]
    if isinstance(r,int): return floor(r,out)
    t=(f-BACK-6)/10; src=int(round(83-t*24)); t=src                                                  # her camera runs back too
    im=girl(3 if r[1]>4 else 2.4,'open',r[1]) if r[0]=='d' else girl(r[1],'ball',0) if r[0]=='h' else girl(1,'smile',0)
    return girlcam(im,t,out) if r[0]!='s' else shoot(im,push(t),.85,.42,out)
if __name__=='__main__':
    C=sys.argv[1]; os.makedirs(C,exist_ok=True); out=(540,960) if 'half' in sys.argv else (1080,1920)
    for f in range(int(sys.argv[2]),int(sys.argv[3])): cv2.imwrite(f'{C}/{f:04d}.png',frame(f,out),[cv2.IMWRITE_PNG_COMPRESSION,1])
