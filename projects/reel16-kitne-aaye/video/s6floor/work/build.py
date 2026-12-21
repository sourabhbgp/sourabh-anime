"""S6-5, the floor: 78 frames (scene frames 657 to 734), 1080x1920, 30 fps. Run from the reel folder:
  build.py frames CACHE a b | build.py encode CACHE OUT | build.py sheet OUT.jpg f f f ...
Every frame = one fixed still (feet, room) + the hems as one cloth layer + the ball and its shadow in code + one even push."""
import sys, os, subprocess, numpy as np, cv2
cv2.setNumThreads(2); O='video/s6floor/work/'; W,H,N=1882,3344,78; K=W/1080
HIT=[6,25,39,49,56]; ROLL_END=70                                  # sound: 22.10 22.73 23.19 23.52 23.76, roll out 24.23; frame = round(s*30) - 657
FX=[56,53,50.7,49.1,47.9]; FY=[55,58,60,61.5,62.5]; END=(46,64); HY=8.
G=9000/900*K                                                      # px per frame^2 at 55 % down
DIA=151*K/(55-HY)                                                 # ball width per % below the horizon (151 px of 1080 at the first landing)
SH=lambda y:(y-HY)/(55-HY)
def ground(t):
    if t<=HIT[0]: return FX[0],FY[0]
    for i in range(4):
        if t<=HIT[i+1]: p=(t-HIT[i])/(HIT[i+1]-HIT[i]); return FX[i]+(FX[i+1]-FX[i])*p, FY[i]+(FY[i+1]-FY[i])*p
    p=min(1,(t-56)/(ROLL_END-56)); e=1-(1-p)**1.6; return FX[4]+(END[0]-FX[4])*e, FY[4]+(END[1]-FY[4])*e
def height(t):
    if t<6: d=6-t; v0=(1000*K+.5*G*25)/5; return v0*d-.5*G*d*d       # enters over the top edge on frame 1
    for i in range(4):
        if t<HIT[i+1]: a,b=HIT[i],HIT[i+1]; return .5*G*(t-a)*(b-t)*SH(ground(t)[1])
    return 0.
def rot(ax,a):
    ax=np.array(ax,float); ax/=np.linalg.norm(ax); x,y,z=ax; C=np.array([[0,-z,y],[z,0,-x],[-y,x,0]]); return np.eye(3)+np.sin(a)*C+(1-np.cos(a))*C@C
def cm(x,y): Z=112000/(y/100*1672-134); return (x/100-.5)*941*Z/2000, Z          # the camera of board/work-s65/guide2.py
def spins():                                                      # orientation on a 1/8 frame grid, walked back from the resting pose
    R0=rot((0,0,1),.12)@rot((0,1,0),YAW)@BASE; ts=np.arange(0,78*8+1)/8; R=[None]*len(ts); R[-1]=R0
    for i in range(len(ts)-1,0,-1):
        t=ts[i]-1/16; (x0,z0),(x1,z1)=cm(*ground(ts[i-1])),cm(*ground(ts[i])); vx,vz=x1-x0,z0-z1; r=4.7
        if t<6: dR=rot((.5,.2,-.8),.13/8)
        else: a=np.hypot(vx,vz)/r*(1 if t>=56 else 1.25); dR=rot((vz,0,-vx),a) if a>1e-9 else np.eye(3)
        R[i-1]=dR.T@R[i]
    return R
u=np.linspace(0,2*np.pi,721)[:-1]; a_,b_=.70,.30
SEAM=np.stack([a_*np.cos(u)+b_*np.cos(3*u),a_*np.sin(u)-b_*np.sin(3*u),2*np.sqrt(a_*b_)*np.sin(2*u)],1)
def look(front,up): f=np.array(front,float); f/=np.linalg.norm(f); up=np.array(up,float); up-=f*(up@f); up/=np.linalg.norm(up); return np.stack([np.cross(up,f),up,f])
YAW=.12
BASE=look((1,.0,.0),(0,.25,1))                                    # the S of S6-3-02 faces us
LIT,SHD,SM,SMS,EDG,INK=[np.float32(c[::-1]) for c in ((212,200,104),(164,157,76),(238,228,212),(203,194,172),(158,138,82),(22,18,14))]
def ball(R,r):                                                    # BGRA float, premultiplied off; r = outer radius in px
    S=int(np.ceil(r))+4; g=(np.arange(2*S*2)+.5)/2-S; X,Y=np.meshgrid(g/r,-g/r); d=np.hypot(X,Y); q=.965
    n=160; h=np.linspace(-1,1,n); hx,hy=np.meshgrid(h,h); hz=np.sqrt(np.clip(1-hx*hx-hy*hy,0,1)); P=np.stack([hx,hy,hz],-1)@R      # to the ball's own axes
    P/=np.maximum(1,np.linalg.norm(P,axis=-1,keepdims=True)); ang=np.arccos(np.clip((P.reshape(-1,3)@SEAM.T).max(1),-1,1)).reshape(n,n).astype(np.float32)
    A=cv2.remap(ang,np.float32((X/q+1)*(n-1)/2),np.float32((Y/q+1)*(n-1)/2),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    px=1/r; st=lambda v,w=px:np.clip(.5+v/w,0,1)[...,None]
    shade=st(np.hypot(X,Y-.75)-1.25,.03); c=LIT*(1+.035*Y[...,None])*(1-shade)+SHD*shade; c=c*(1-st(.118-A))+(EDG*(1-.18*shade))*st(.118-A); c=c*(1-st(.088-A))+(SM*(1-shade)+SMS*shade)*st(.088-A)
    hl=.38*st(1-np.hypot((X+.33)/.17,(Y-.78)/.07),.35); c=c*(1-hl)+np.float32([190,232,238])*hl
    o=st(d-.966); c=c*(1-o)+INK*o; al=st(1-d)
    f=np.dstack([c*al,al]); return cv2.resize(f.astype(np.float32),(2*S,2*S),interpolation=cv2.INTER_AREA)
def put(im,sp,cx,by,sx=1.,sy=1.,w=1.):                             # accumulates premultiplied into im (H,W,4) with weight w; by = bottom
    h=sp.shape[0]; M=np.float32([[sx,0,cx-h/2*sx],[0,sy,by-(h-4)*sy]]); x0,x1=int(max(0,M[0,2]-2)),int(min(W,M[0,2]+h*sx+3)); y0,y1=int(max(0,M[1,2]-2)),int(min(H,M[1,2]+h*sy+3))
    if y1<=y0 or x1<=x0: return
    M[0,2]-=x0; M[1,2]-=y0; im[y0:y1,x0:x1]+=w*cv2.warpAffine(sp,M,(x1-x0,y1-y0),flags=cv2.INTER_LINEAR)
class Set:
    def __init__(s):
        s.b=cv2.imread(O+'S6-5-02.png'); s.u=cv2.imread(O+'under.png'); s.p=cv2.imread(O+'pyj.png',-1).astype(np.float32); s.R=spins()
        rng=np.random.default_rng(5); z=rng.uniform(.45,1,N)*np.where(np.arange(N)%2,1,-1); z[rng.integers(42,78,7)]*=-.4; s.sh=z          # uneven tremble
        y=np.arange(H)/H*100; e=np.clip((y-27)/17,0,1); s.ramp=(e*e*(3-2*e)).astype(np.float32); s.gy,s.gx=np.mgrid[0:1640,0:700].astype(np.float32)
    def hem(s,f):
        if f<42: return s.b.astype(np.float32)
        amp=(.8+1.2*(f-42)/35)*K*s.sh[f]; o=s.b.astype(np.float32); q=s.p[:1640,:700]; l=cv2.remap(q,np.float32(s.gx-(amp*s.ramp[:1640])[:,None]),s.gy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        a=l[...,3:]/255; y0=int(.27*H); t=s.u[y0:1640,:700].astype(np.float32); o[y0:1640,:700]=t*(1-a[y0:])+l[y0:,:,:3]*a[y0:]; return o
    def full(s,f):
        o=s.hem(f); gx,gy=ground(f); h=height(f); r=DIA*(gy-HY)/2; X,Y=gx/100*W,gy/100*H
        k=h/(450*K); a=.50*np.exp(-2.6*k)                          # soft contact shadow, tight when it touches
        if a>.01:
            yy,xx=np.mgrid[int(Y-r):int(Y+r),int(max(0,X-2.4*r)):int(X+2.4*r)].astype(np.float32); w=1.02+.5*k; e=np.hypot((xx-X-.10*r)/(r*w),(yy-Y+.10*r)/(r*.27*w)); m=1/(1+np.exp((e-.88)/(.075+.12*min(k,1.5))))
            sl=o[int(Y-r):int(Y+r),int(max(0,X-2.4*r)):int(X+2.4*r)]; sl*=1-(a*m)[...,None]*np.float32([.86,.90,.94])
        L=np.zeros((H,W,4),np.float32); v=abs(height(f+.25)-height(f-.25))
        if f in HIT: q=[.93,.96,.975,.985,.99][HIT.index(f)]; put(L,ball(s.R[f*8],r),X,Y,1+(1-q)*.55,q)
        else:                                                     # fast = one solid drawing, stretched along the fall (never see-through)
            q=min(.12,max(0,v/K-8)/600); put(L,ball(s.R[f*8],r),X,Y-h+r*q,1-.42*q,1+q)
        A=L[...,3:]; return np.clip(o*(1-A)+L[...,:3],0,255).astype(np.uint8)
def shoot(im,s,cx=.46,cy=.64):
    w=W/s; h=w*16/9; w,h=(H/s*9/16,H/s) if h>H/s else (w,h); k=2160/w; x0,y0=cx*(W-w),cy*(H-h)
    return cv2.resize(cv2.warpAffine(im,np.float32([[k,0,-x0*k],[0,k,-y0*k]]),(2160,3840),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE),(1080,1920),interpolation=cv2.INTER_AREA)
def frame(s,f): return shoot(s.full(f),1.0007+(1.03-1.0007)*f/(N-1))
if __name__=='__main__':
    m,C=sys.argv[1:3]
    if m=='frames':
        os.makedirs(C,exist_ok=True); s=Set()
        for f in range(int(sys.argv[3]),int(sys.argv[4])): cv2.imwrite(f'{C}/{f:04d}.png',frame(s,f),[cv2.IMWRITE_PNG_COMPRESSION,1])
    elif m=='sheet':
        s=Set(); L=[]
        for f in map(int,sys.argv[3:]): i=cv2.resize(frame(s,f),(360,640),interpolation=cv2.INTER_AREA); cv2.putText(i,str(f),(8,26),0,.7,(0,0,200),2); L.append(i)
        while len(L)%6: L.append(np.full_like(L[0],255))
        cv2.imwrite(C,np.vstack([np.hstack(L[i:i+6]) for i in range(0,len(L),6)]))
    else:
        o=sys.argv[3]; assert not os.path.exists(o),'never overwrite: '+o
        subprocess.run(['ffmpeg','-v','error','-threads','3','-framerate','30','-i',f'{C}/%04d.png','-frames:v',str(N),'-vf','scale=out_color_matrix=bt709:in_range=pc:out_range=tv:flags=lanczos+accurate_rnd+full_chroma_int+full_chroma_inp',
            '-c:v','libx264','-preset','slow','-crf','14','-threads','3','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',o],check=True)
