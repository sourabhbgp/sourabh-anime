"""keys.py: the four key faces on ONE pair of glasses, 2508 px (2x of the source) -> c/K0.png happy, K1 the mouth opens, K2 the eyes die, K3 the smile gone (approved third face). Only registration (< 4 px) and region swaps, nothing redrawn."""
import numpy as np, cv2
f=[cv2.imread(f'c/f{i}-2x.png') for i in range(4)]
def tps(src,dst,w,h,step=16):
    """backward map: for every pixel of the new picture (dst points) where to read in the old (src points)"""
    s=np.float64(src); d=np.float64(dst); U=lambda r2:np.where(r2>0,.5*r2*np.log(r2+1e-12),0)
    n=len(d); K=U(((d[:,None]-d[None])**2).sum(-1))+np.eye(n)*1e-3; P=np.c_[np.ones(n),d]; A=np.zeros((n+3,n+3)); A[:n,:n]=K; A[:n,n:]=P; A[n:,:n]=P.T
    c=np.linalg.solve(A,np.r_[s-d,np.zeros((3,2))]); gx,gy=np.meshgrid(np.arange(0,w+step,step),np.arange(0,h+step,step)); g=np.c_[gx.ravel(),gy.ravel()].astype(float)
    v=U(((g[:,None]-d[None])**2).sum(-1))@c[:n]+np.c_[np.ones(len(g)),g]@c[n:]; v=v.reshape(gx.shape+(2,)).astype(np.float32); big=cv2.resize(v,None,fx=step,fy=step,interpolation=cv2.INTER_LINEAR)
    yy,xx=np.mgrid[0:h,0:w].astype(np.float32); sh=(step-1)/2; M=np.float32([[1,0,-sh],[0,1,-sh]]); big=cv2.warpAffine(big,np.float32([[1,0,sh],[0,1,sh]]),(big.shape[1],big.shape[0]),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP*0,borderMode=cv2.BORDER_REPLICATE) if 0 else big
    X=(xx+.5)/step; Y=(yy+.5)/step; m=cv2.remap(v,xx/step,yy/step,cv2.INTER_LINEAR); return xx+m[...,0],yy+m[...,1]
def warp(im,src,dst):
    x,y=tps(src,dst,im.shape[1],im.shape[0]); return cv2.remap(im,x,y,cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REPLICATE)
# points on the glasses frame, bridge, arm (src px)
G=[(531,455),(533,480),(540,508),(555,522),(585,526),(620,523),(650,512),(662,490),(664,460),(655,440),(630,432),(600,430),(565,434),(540,441),(678,448),(690,445),(705,447),(708,440),(725,427),(755,421),(800,420),(824,432),(822,470),(815,495),(795,506),(755,513),(735,509),(500,456),(515,460)]
def match(a,b,p,r=9,s=8):
    x,y=[int(round(v*2)) for v in p]; ga,gb=[cv2.cvtColor(i,cv2.COLOR_BGR2GRAY) for i in (a,b)]; t=ga[y-r:y+r+1,x-r:x+r+1]; q=cv2.matchTemplate(gb[y-r-s:y+r+s+1,x-r-s:x+r+s+1],t,cv2.TM_CCOEFF_NORMED); _,v,_,l=cv2.minMaxLoc(q); return l[0]-s,l[1]-s,v
def lock(k):
    """f[k] moved so that its glasses lie on those of f0. A thin frame only tells its offset across the line, so an affine-smooth fit of all points"""
    D=np.array([match(f[0],f[k],p) for p in G]); ok=D[:,2]>.6; P=np.float64(G)*2; A=np.c_[np.ones(len(G)),P]
    c,*_=np.linalg.lstsq(A[ok],D[ok,:2],rcond=None); e=np.abs(D[ok,:2]-A[ok]@c); print('f',k,'ok',ok.sum(),'mean offset 2x px',D[ok,:2].mean(0).round(1),'max',np.abs(D[ok,:2]).max(0),'residual',e.mean(0).round(1)); return D,A@c
def poly(P,fe):
    m=np.zeros(f[0].shape[:2],np.float32); cv2.fillPoly(m,[np.int32(np.float64(P)*2)],1); return cv2.GaussianBlur(m,(0,0),fe)[...,None]
FIX=[(395,300),(395,520),(400,690),(470,790),(560,840),(640,890),(830,890),(840,700),(840,560),(840,300),(700,205),(560,205),(440,400),(480,640),(650,800)]     # outside the changed region: stays
def register(k):
    """moves f[k] by the small offset of its glasses (up to 4 src px); the rest of the head stays"""
    D,_=lock(k); A=[];B=[]
    for p,(dx,dy,v) in zip(G,D):
        if v<.6: continue
        A.append((p[0]*2+dx,p[1]*2+dy)); B.append((p[0]*2,p[1]*2))
    A+=[(x*2,y*2) for x,y in FIX]; B+=[(x*2,y*2) for x,y in FIX]; return warp(f[k],A,B)
if __name__=='__main__':
    r=[f[0],register(1),f[2],register(3)]
    MOUTH=[(470,560),(520,535),(600,533),(642,530),(700,530),(745,535),(778,520),(800,520),(800,560),(790,640),(765,740),(715,780),(560,780),(400,692),(430,660)]
    EYES=[(430,455),(500,430),(500,350),(560,240),(690,214),(750,300),(772,372),(777,440),(777,500),(740,525),(700,522),(642,524),(520,527),(465,545),(440,530)]
    m=poly(MOUTH,5); e=poly(EYES,4); K0=r[0].astype(np.float32); K1=K0*(1-m)+r[1]*m; K2=K1*(1-e)+r[2]*e; K3=r[3]
    FACE=[(452,318),(476,300),(530,296),(556,262),(556,232),(600,214),(680,212),(735,235),(764,300),(778,372),(800,400),(845,415),(845,520),(800,540),(792,735),(715,779),(672,781),(652,815),(626,895),(590,895),(560,842),(470,800),(392,745),(400,690),(436,610),(446,520),(420,470),(440,425),(455,380)]
    m=poly(FACE,4); K1=K0*(1-m)+K1*m; K2=K0*(1-m)+K2*m; K3=K0*(1-m)+K3*m          # hair, ear, neck: one drawing for all
    for n,i in (('K0',K0),('K1',K1),('K2',K2),('K3',K3)): cv2.imwrite(f'c/{n}.png',np.clip(i,0,255).round().astype(np.uint8))
