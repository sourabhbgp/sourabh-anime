"""Cut-out in-betweens from the approved stills of scene 5 (2x plates, 1882x3344). One limb or body = one layer, cut from ONE still, moved by a smooth
field through hand-set points (RBF), laid over a plate of the same shot. Never two drawings mixed (no ghosts); everything outside the layer stays the still's own pixels."""
import cv2, numpy as np, os
from scipy.interpolate import RBFInterpolator
cv2.setNumThreads(3); H,W=3344,1882; F='board/frames/S5-'; O='video/s5r2/work/mid/'
OLD='video/s5r1/work/mid/'
def rd(n): im=cv2.imread(next((d+n+'.png' for d in (O,OLD) if os.path.exists(d+n+'.png')),F+n+'.png')); assert im is not None,n; return im
def wr(n,im): cv2.imwrite(O+n+'.png',np.clip(im,0,255).round().astype(np.uint8),[16,1])
def poly(p,s=0):
    m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[np.int32(p)],255); return cv2.GaussianBlur(m,(0,0),s) if s else m
def cut(S,P,p,th=16,close=9,keep=1,soft=.8,fill=True,mn=4000,grow=0,z=None):
    """matte: inside polygon p, where still S differs from the plate P (holes filled), one soft pixel at the edge"""
    d=(np.abs(S.astype(np.int16)-P).max(2)>th).astype(np.uint8)&((poly(p) if z is None else z)>0); d=cv2.morphologyEx(d,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(close,close)))
    if fill:
        c,l,st,_=cv2.connectedComponentsWithStats(1-d); d[np.isin(l,[i for i in range(1,c) if st[i,4]<mn])]=1
    c,l,st,_=cv2.connectedComponentsWithStats(d); o=sorted(range(1,c),key=lambda i:-st[i,4])[:keep]; d=np.isin(l,o).astype(np.uint8)
    if grow: d=cv2.dilate(d,cv2.getStructuringElement(2,(2*grow+1,)*2))
    return cv2.GaussianBlur(d.astype(np.float32),(0,0),soft)
def field(src,dst,box,sm=0.):
    """picture position in the moved layer -> where to read in the still (inverse map), on a coarse grid"""
    src,dst=np.float64(src),np.float64(dst); q=RBFInterpolator(dst/300,src-dst,kernel='thin_plate_spline',smoothing=sm); x0,y0,x1,y1=box; g=8
    nx,ny=(x1-x0+g-1)//g,(y1-y0+g-1)//g; X,Y=np.meshgrid(x0+(np.arange(nx)+.5)*g-.5,y0+(np.arange(ny)+.5)*g-.5); G=q(np.c_[X.ravel(),Y.ravel()]/300).reshape(ny,nx,2).astype(np.float32)
    G=cv2.copyMakeBorder(G,2,2,2,2,cv2.BORDER_REPLICATE); D=cv2.resize(G,None,fx=g,fy=g,interpolation=cv2.INTER_LINEAR)[2*g:2*g+y1-y0,2*g:2*g+x1-x0]; yy,xx=np.mgrid[y0:y1,x0:x1].astype(np.float32); return xx+D[...,0],yy+D[...,1]
def lay(o,S,a,src,dst,box,sm=0.,clip=None,k=1.):
    """layer (S, matte a) moved src>dst over picture o, inside box"""
    x0,y0,x1,y1=box; u,v=field(src,dst,box,sm); pm=S.astype(np.float32)*a[...,None]; q=cv2.remap(pm,u,v,cv2.INTER_CUBIC,borderMode=0); m=cv2.remap(a.astype(np.float32),u,v,cv2.INTER_CUBIC,borderMode=0).clip(0,1)
    if clip is not None: c=clip[y0:y1,x0:x1]; q*=c[...,None]; m=m*c
    o=o.astype(np.float32).copy(); o[y0:y1,x0:x1]=o[y0:y1,x0:x1]*(1-m[...,None])+q; return o.clip(0,255)
def rot(p,c,deg):
    t=np.deg2rad(deg); p=np.float64(p)-c; return np.c_[p[:,0]*np.cos(t)-p[:,1]*np.sin(t),p[:,0]*np.sin(t)+p[:,1]*np.cos(t)]+c      # + = clockwise on screen
def mix(a,b,m): m=m[...,None] if m.ndim==2 else m; return a*(1-m)+b*m
def ell(r): return cv2.getStructuringElement(2,(2*r+1,2*r+1))
def inked(S,m,solid=None,line=6,dark=78,ink=105,op=3,mn=300,soft=.9,zone=None,warm=False):
    """matte again from its coloured areas + its own outline: old lines of the room or of other limbs that touch the outline fall off"""
    d=(m>.5).astype(np.uint8); lum=S.max(2); c=d&(lum>dark).astype(np.uint8); c=c&(S[...,2].astype(int)>S[...,0]+20).astype(np.uint8) if warm else c; c=cv2.morphologyEx(c,cv2.MORPH_OPEN,ell(op)); c=c|(0 if solid is None else (solid>0).astype(np.uint8))
    n,l,st,_=cv2.connectedComponentsWithStats(c); c=np.isin(l,[i for i in range(1,n) if st[i,4]>mn]).astype(np.uint8); g=c|(cv2.dilate(c,ell(line))&(lum<ink).astype(np.uint8)); g=g if zone is None else g&(zone>0)
    n,l,st,_=cv2.connectedComponentsWithStats(1-g); g[np.isin(l,[i for i in range(1,n) if st[i,4]<1500])]=1
    g=cv2.morphologyEx(g.astype(np.uint8),cv2.MORPH_OPEN,ell(3)); return cv2.GaussianBlur((cv2.GaussianBlur(g.astype(np.float32),(0,0),1.6)>.5).astype(np.float32),(0,0),soft)
