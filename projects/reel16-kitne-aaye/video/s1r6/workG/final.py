"""Painted layers for glide.py. Run from the project root."""
import os,sys,cv2,numpy as np
from glide import *
A_=sys.argv; sys.argv=['x']; sys.path[:0]=['video/hook/work','board/preview']; import build_hook as HK, build_s1 as PV; sys.argv=A_
HK.on[120:124]=np.array([.5,.3,.16,.06])*HK.on[119]; HK.creep[120:]=HK.creep[119]; GL=HK.glow[119]
pic2w=lambda x0,dy=0.:np.array([[31/941,0,x0],[0,-31/941,34.8+dy],[0,0,1.]]); AMB=np.array([67,84,120],np.float32)
def canvas(hook=1):
    p=G+('out/canvas.png' if hook else 'out/canvas-evening.png')
    if os.path.exists(p): return cv2.imread(p)
    w,h=int(round((X1-X0)*R)),int(round((Y1-Y0)*R)); W2C=np.linalg.inv(C2W)
    def tile(lo,up,x0,dy=0.):
        a=cv2.imread(lo).astype(np.float32); b=cv2.resize(cv2.imread(up),(1882,3344),interpolation=cv2.INTER_AREA).astype(np.float32); a=cv2.resize(a,(1882,3344),interpolation=cv2.INTER_CUBIC)
        for q in(a,b): q+=AMB-cv2.GaussianBlur(q,(0,0),150)                          # perfectly even, so the light is ours alone
        q=b*.6+a*.4; return cv2.warpPerspective(q,W2C@pic2w(x0,dy)@np.diag([.5,.5,1]),(w,h),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
    L=tile(O5+'out/woodL-2.png',O5+'out/wL-up.png',-46.5+DX,DY); Rr=tile(O5+'in/woodR-graded.png',O5+'out/wR-realesrgan-x4plus-anime.png',-17.5); X=X0+np.arange(w)/R; Y=Y1-np.arange(h)/R
    # seam: each row of grain changes over at its own place, short, so no line is doubled
    rng=np.random.default_rng(5); sx=np.interp(Y,[10.2,12.2],[.3,-14.6]).astype(np.float32)[:,None]; sx=(sx+cv2.GaussianBlur(rng.normal(0,1,(h,1)).astype(np.float32),(0,0),sigmaX=1,sigmaY=3)*1.4)[:,0]    # above: the wood of the hook's end; below: the evening end of the table; the change runs along the grain
    k=np.clip((X[None,:]-sx[:,None])/.35+.5,0,1)[:,:,None]; C=L*(1-k)+Rr*k
    P=HK.P2.astype(np.float32); m=np.zeros(P.shape[:2],np.float32); m[859:]=1; e=np.minimum.reduce([np.clip((np.arange(941)+.5)/26,0,1)[None,:]*np.ones((1672,1)),np.clip((941-np.arange(941)-.5)/17,0,1)[None,:]*np.ones((1672,1)),np.clip((1672-np.arange(1672)-.5)/48,0,1)[:,None]*np.ones((1,941))]).astype(np.float32); M=W2C@N2W
    hw=cv2.warpPerspective(P,M,(w,h),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); hm=cv2.warpPerspective(ss(0,1,m*e).astype(np.float32),M,(w,h))[:,:,None]
    C[:5]=8; C=C*(1-hm*hook)+hw*hm*hook
    yy,xx=np.meshgrid(Y,X,indexing='ij'); d=np.hypot(xx-CUP[0],(yy-CUP[1])); s=np.exp(-np.clip(d-2.3,0,None)**2/.5)*.55; d2=np.hypot((xx-CUP[0]+1.4),(yy-CUP[1]+1.3)/.95); s=np.maximum(s,.42*(1-ss(2.6,4.6,d2))); C*=(1-s[:,:,None]*np.array([.95,.9,.85],np.float32))    # the cup stands on the wood
    C=C.clip(0,255).astype(np.uint8); cv2.imwrite(p,C); return C
CX,CY,CR,CB,FY=681.,508.,452.,335.,909.    # the cup picture: middle of the rim, its half width and height, middle of the foot
def cup():
    c=cv2.imread(G+'out/cup-2.png').astype(np.float32); bg=np.median(c[:60].reshape(-1,3),0); d=(np.abs(c-bg).max(2)<16).astype(np.uint8); n,l=cv2.connectedComponents(d); o=np.zeros_like(d)
    for q in(l[5,5],l[645,145]): assert q>0; o|=(l==q).astype(np.uint8)
    a=1-o.astype(np.float32); a=cv2.GaussianBlur(cv2.erode(a,np.ones((3,3))),(0,0),.9); c=np.where(cv2.GaussianBlur(a,(0,0),1)[:,:,None]<.98,np.minimum(c,c*.6),c)
    ch=np.zeros(a.shape,np.float32); cv2.ellipse(ch,(681,555),(405,272),0,0,360,1,-1,cv2.LINE_AA); inn=np.zeros(a.shape,np.float32); cv2.ellipse(inn,(681,505),(408,295),0,0,360,1,-1,cv2.LINE_AA); return c,a,cv2.GaussianBlur(ch*inn,(0,0),5)
def sheet():
    S=2; s=cv2.resize(cv2.imread(O5+'out/sheet-up.png'),(941*S,1672*S),interpolation=cv2.INTER_AREA).astype(np.float32); s0=cv2.resize(cv2.imread(O5+'out/sheet-1.png'),(941*S,1672*S),interpolation=cv2.INTER_CUBIC).astype(np.float32); k=ss(150,95,s0.mean(2))[:,:,None]; k=cv2.GaussianBlur(k.astype(np.float32),(0,0),2)[:,:,None]; s=s*k+s0*(1-k)
    s[1182*S:1198*S,256*S:364*S]=s[1182*S:1198*S,366*S:474*S]                        # a faint doubled line of writing
    Q=np.load(O5+'in/sheet-quad.npy'); c=Q.mean(0); v=Q+np.array([[1.2,1.],[-1.2,1.],[-1.3,-1.],[1.3,-1.]])
    p=np.zeros(s.shape[:2],np.float32); cv2.fillConvexPoly(p,(v*S*16).round().astype(np.int32),1,cv2.LINE_AA,4)
    sat=s.max(2)-s.min(2); arm=(sat>38).astype(np.uint8); arm[:,int(330*S):]=0; arm[:860*S]=0; arm[1150*S:]=0; z=np.zeros_like(arm); z[:,:215*S]=arm[:,:215*S]; z=cv2.morphologyEx(z,cv2.MORPH_OPEN,np.ones((9,9),np.uint8)); n,l,st,_=cv2.connectedComponentsWithStats(z); z=(l==1+st[1:,4].argmax()).astype(np.uint8); z=cv2.morphologyEx(z,cv2.MORPH_CLOSE,np.ones((15,15),np.uint8))
    z=cv2.dilate(z,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9))).astype(np.float32); z=cv2.GaussianBlur(z,(0,0),1.0); a=np.maximum(p,z)
    W8=[(x,y) for x,y in Q]; k=2; u0,v0,u1,v1=.485,.035,.985,.365; q=[PV.lerp(W8,u0,v0),PV.lerp(W8,u1,v0),PV.lerp(W8,u1,v1),PV.lerp(W8,u0,v1)]; m=np.asarray(PV.warp(PV.mark(),[(x*S*k,y*S*k) for x,y in q],(941*S*k,1672*S*k))); m=cv2.resize(m,(941*S,1672*S),interpolation=cv2.INTER_AREA).astype(np.float32)[:,:,None]/255
    s*=1-m*(1-np.array([38,30,214],np.float32)/255)
    sh=cv2.GaussianBlur(a,(0,0),5*S); o=np.dstack([s*a[:,:,None],a]); o2=sh*.42
    return o,o2
K227=np.diag([941/1080,1672/1920,1.]); S2W=np.linalg.inv(Hz(189))@np.linalg.inv(K227)@np.diag([.5,.5,1.])      # sheet picture -> cm on the wood
rng=np.random.default_rng(16); SP=[(x,y,z,r) for x,y,z,r in zip(np.linspace(-5,-21,8)+rng.uniform(-1.5,1.5,8),rng.uniform(6,20,8),rng.uniform(5,11,8),rng.uniform(.028,.05,8))]
day=lambda f:float(ss(136,143,f)*(1-ss(147,155,f)))
class Final:
    def __init__(s):
        s.wood=canvas(); s.wood2=canvas(0); s.wf=None; s.txt,s.tM=words(); s.cup,s.ca,s.chai=cup(); s.sheet,s.ssh=sheet(); L=HK.A['H2']; a=L['a']; HK.phone(HK.P2.copy(),'H2',119,4.2,.4,(9.,-10.),58); col=np.array([1.,.80,.60],np.float32)
        card=L['card'][:,:,None]; ph=(L['phone']+L['cg'][:,:,None]*col*26*GL*(1-card)-card*np.array([6,14,18],np.float32)*(1-GL)).astype(np.float32); s.ph=np.dstack([ph*(1-card)*a[:,:,None],a]).astype(np.float32); s.pe=(ph*card*a[:,:,None]).astype(np.float32); s.halo=(L['halo'][:,:,None]*col*58*GL).astype(np.float32); s.psh=(.42*L['sh']).astype(np.float32); s.psh[:866]=0
        ys,xs=np.where(a>.5); s.pc=(float(xs.mean()),float(ys.max()*.5+ys.min()*.5)); s.f=None
        lap=HK.P2.copy(); lap[857:]=lap[855:856]; s.lap0=lap
    def PM(s,f):
        k=f%10; on=HK.on[f] if f<145 else 0; M=cv2.getRotationMatrix2D(s.pc,.4*on*HK.JR[k],1.); M[:,2]+=[9*(HK.creep[119]-HK.creep[54])+4.2*on*HK.JX[k],-10*(HK.creep[119]-HK.creep[54])+2.1*on*HK.JY[k]]; return np.vstack([M,[0,0,1]])
    def sample(s,t,jx,jy):
        f=int(round(t)); ob=np.zeros((H,W,3),np.float32); J=np.array([[1,0,jx],[0,1,jy],[0,0,1.]]); T=J@Hz(t); lit=np.zeros((H,W,3),np.float32); em=np.zeros((H,W,3),np.float32); wd=np.zeros((H,W),np.float32)
        if 137.5<t<141:
            if s.wf!=f: s.wf=f; k=float(ss(137,141,f)); s.woodm=cv2.addWeighted(s.wood,1-k,s.wood2,k,0)
        else: s.woodm=s.wood
        if t<141:
            if s.f!=f: s.f=f; q=HK.dust(s.lap0.copy(),f); s.laps=q.clip(0,255).astype(np.float32)
            ob=cv2.warpPerspective(s.laps,J@Hy(t,LAPY)@N2L,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
            one=warp(np.full(s.wood.shape[:2],255,np.uint8),T@C2W,cv2.INTER_LINEAR).astype(np.float32)[:,:,None]/255; ob*=1-one; lit=cv2.warpPerspective(s.woodm,T@C2W,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)*one
        else:
            lit=warp(s.wood2,T@C2W).astype(np.float32)
        if t<139.4:
            M=T@N2W@s.PM(f); b=2.6*float(ss(129,137,t)); B=(lambda a:cv2.GaussianBlur(a,(0,0),b)) if b>.3 else (lambda a:a)
            if getattr(s,'pb',None)!=(f,): s.pb=(f,); s.pl=[B(s.ph),B(s.pe)]
            lit*=1-warp(s.psh,M)[:,:,None]; em+=warp(s.halo,T@N2W,cv2.INTER_LINEAR); p=np.clip(warp(s.pl[0],M),0,255); a=np.clip(p[:,:,3:],0,1); lit*=1-a; ob=ob*(1-a)+p[:,:,:3]; em=em*(1-a)+np.clip(warp(s.pl[1],M),0,255)
        if t>136: wd=np.clip(warp(s.txt,T@s.tM),0,1)*.92; lit*=1-wd[:,:,None]
        o=slide(t)
        if o is not None:
            z=float(np.interp(t,[184,188,189],[2.2,.5,0])); Z=np.array([[1,0,o],[0,1,0],[0,0,1.]])@S2W; sh=warp(s.ssh,T@np.array([[1,0,-.15-z*.5],[0,1,-.2-z*.5],[0,0,1.]])@Z,cv2.INTER_LINEAR)[:,:,None]; lit*=1-sh; em*=1-sh; wd*=1-sh[:,:,0]
            p=warp(s.sheet,J@Hz(t,z)@Z); a=np.clip(p[:,:,3:],0,1); lit*=1-a; wd*=1-a[:,:,0]; em=em*(1-a)+np.clip(p[:,:,:3],0,255)
        if t>131:
            b,_=proj(t,[CUP[0],CUP[1],0]); r,d=proj(t,[CUP[0],CUP[1],CUP[2]]); w=CUP[3]*F/d; k=w/CR; v=.7*(FY-CY)*k+.3*(b[1]-r[1]); r=np.array([b[0]+.3*(r[0]-b[0]),b[1]-v]); M=J@np.vstack([cv2.getAffineTransform(np.float32([(CX,CY),(CX,FY),(CX+CR,CY)]),np.float32([r,b,r+(w,0)])),[0,0,1]]); s.rim=(r,w)
            c=s.cup
            if 190<=f<203:
                yy,xx=np.mgrid[0:1254,0:1254]; q=np.hypot((xx-681)/400.,(yy-565)/262.); k=(f-190)/12.*.85+.15; g=(np.exp(-((q-(.1+k))/.045)**2)-.7*np.exp(-((q-(.02+k))/.05)**2))*s.chai*min(1,(f-189)/2)*(1-k)*40; c=c+g[:,:,None]
            a=np.clip(warp(s.ca,M),0,1)[:,:,None]; c=warp((c*s.ca[:,:,None]).astype(np.float32),M); lit*=1-a; ob=ob*(1-a)+np.clip(c,0,255); wd*=1-a[:,:,0]; em*=1-a
        dd=day(t)
        if dd>.02:
            for x,y,z,r in SP:
                q,d=proj(t,[x,y,z])
                if d<2: continue
                rr=r*F/d*2.6+6; x0,y0=int(q[0]),int(q[1]); n=int(rr*2.6)
                if -n<x0<W+n and -n<y0<H+n:
                    a0,b0,a1,b1=max(0,x0-n),max(0,y0-n),min(W,x0+n),min(H,y0+n)
                    if a1>a0 and b1>b0: yy,xx=np.mgrid[b0:b1,a0:a1]; em[b0:b1,a0:a1]+=(dd*46*np.exp(-(((xx-q[0])**2+(yy-q[1])**2)/(rr*rr))**2))[:,:,None]*np.array([.72,.9,1.])
        return lit,wd,em,ob
    def post(s,im,f):
        if f>131: im=s.steam(im,f)
        return im+(im-cv2.GaussianBlur(im,(0,0),1.1))*.35
    def steam(s,im,f):
        """two clear threads, placed on the picture from the cup's rim: they rise from the chai, curl and lean to the right over the dark wood; they bend away from the slap"""
        h,w=H//2,W//2; D=np.zeros((h,w),np.float32); tt=f/30; lean=float(ss(189,192,f)*(1-ss(193,199,f)))
        b,_=proj(f,[CUP[0],CUP[1],0]); r3,d=proj(f,[CUP[0],CUP[1],CUP[2]]); R_=CUP[3]*F/d; v=.7*(FY-CY)*R_/CR+.3*(b[1]-r3[1]); rc=np.array([b[0]+.3*(r3[0]-b[0]),b[1]-v])
        for (x0c,y0c,dx,dy,ph,g) in ((.30,.18,1.55,-1.15,0.,1.),(.02,-.05,1.15,-1.30,2.4,.8)):
            nx,ny=-dy/np.hypot(dx,dy),dx/np.hypot(dx,dy)
            for u in np.linspace(0,1,200):
                A=(.05+.26*u); c=A*np.sin(u*8.2-tt*3.0+ph)+.35*A*np.sin(u*14.-tt*4.2+ph*2); q=(rc+R_*np.array([x0c+dx*u+nx*c+lean*.5*u,y0c+dy*u*(.75+.25*u)+ny*c-lean*.25*u]))/2
                r=(.028+.062*u)*R_/2*(1+.25*np.sin(u*9-tt*3+ph)); a=g*float(ss(.0,.14,u))*float(np.clip((1-u)/.6,0,1))**1.2; n=int(r*2.6)+2; x0,y0=int(q[0]),int(q[1]); a0,b0,a1,b1=max(0,x0-n),max(0,y0-n),min(w,x0+n),min(h,y0+n)
                if a1>a0 and b1>b0: yy,xx=np.mgrid[b0:b1,a0:a1]; D[b0:b1,a0:a1]=np.maximum(D[b0:b1,a0:a1],a*np.exp(-((xx-q[0])**2+(yy-q[1])**2)/(r*r)))
        l=np.clip(cv2.resize(cv2.GaussianBlur(D,(0,0),1.8),(W,H),interpolation=cv2.INTER_CUBIC)*.60,0,.58)[:,:,None]; return im*(1-l)+np.array([226,240,250],np.float32)*l
