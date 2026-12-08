"""r7 in-place paste: register a Codex edit to its plate, paste only the changed region inside a zone, soft edge.
usage: paste.py plate raw zone(x0,y0,x1,y1) out [--thr 30] [--grow 14] [--feather 9] [--noalign] [--exclude x0,y0,x1,y1 ...]
Writes out, out-mask.png; prints the diff outside the zone (must be 0)."""
import sys, argparse, numpy as np, cv2
ap=argparse.ArgumentParser(); ap.add_argument('plate'); ap.add_argument('raw'); ap.add_argument('zone'); ap.add_argument('out')
ap.add_argument('--thr',type=int,default=30); ap.add_argument('--grow',type=int,default=14); ap.add_argument('--feather',type=int,default=9)
ap.add_argument('--noalign',action='store_true'); ap.add_argument('--exclude',action='append',default=[]); ap.add_argument('--close',type=int,default=25); ap.add_argument('--solid',action='store_true'); ap.add_argument('--add',action='append',default=[]); ap.add_argument('--color',action='store_true'); ap.add_argument('--fill',action='store_true',help='fill holes in mask')
a=ap.parse_args()
P=cv2.imread(a.plate); R=cv2.imread(a.raw)
if R.shape!=P.shape: R=cv2.resize(R,(P.shape[1],P.shape[0]),interpolation=cv2.INTER_LANCZOS4)
x0,y0,x1,y1=map(int,a.zone.split(','))
if not a.noalign:
    # register on everything OUTSIDE the zone (the part that should not change)
    g1=cv2.cvtColor(P,cv2.COLOR_BGR2GRAY).astype(np.float32); g2=cv2.cvtColor(R,cv2.COLOR_BGR2GRAY).astype(np.float32)
    m=np.ones_like(g1,np.uint8); m[y0:y1,x0:x1]=0
    W=np.eye(2,3,dtype=np.float32)
    try:
        _,W=cv2.findTransformECC(g1,g2,W,cv2.MOTION_AFFINE,(cv2.TERM_CRITERIA_EPS|cv2.TERM_CRITERIA_COUNT,200,1e-6),m,5)
        R=cv2.warpAffine(R,W,(P.shape[1],P.shape[0]),flags=cv2.INTER_LANCZOS4|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
    except cv2.error as e: print('ECC failed',e)
    print('affine',np.round(W,4).tolist())
    # colour match: per-channel gain/offset fitted outside the zone near it
    ring=np.zeros(P.shape[:2],bool); pad=60
    ring[max(0,y0-pad):y1+pad,max(0,x0-pad):x1+pad]=True; ring[y0:y1,x0:x1]=False
    for c in (range(3) if a.color else []):
        p=P[...,c][ring].astype(float); r=R[...,c][ring].astype(float)
        if len(p)>1000:
            A=np.vstack([r,np.ones_like(r)]).T; g,o=np.linalg.lstsq(A,p,rcond=None)[0]
            R[...,c]=np.clip(R[...,c]*g+o,0,255)
if not a.color and not a.noalign:
    # offset-only match from everything outside the zones (robust median)
    out=np.ones(P.shape[:2],bool); out[y0:y1,x0:x1]=False
    for e in a.add:
        ex0,ey0,ex1,ey1=map(int,e.split(',')); out[ey0:ey1,ex0:ex1]=False
    off=np.median(P[out].astype(float)-R[out].astype(float),0); print('offset',off)
    R=np.clip(R.astype(float)+off,0,255).astype(np.uint8)
D=np.abs(P.astype(int)-R.astype(int)).max(2)
M=(D>a.thr).astype(np.uint8)
Z=np.zeros_like(M); Z[y0:y1,x0:x1]=1
for e in a.add:
    ex0,ey0,ex1,ey1=map(int,e.split(',')); Z[ey0:ey1,ex0:ex1]=1
for e in a.exclude:
    ex0,ey0,ex1,ey1=map(int,e.split(',')); Z[ey0:ey1,ex0:ex1]=0
M=M*Z
if a.solid:
    M=cv2.erode(Z,np.ones((a.feather*4+1,)*2,np.uint8)); a.grow=0
M=cv2.morphologyEx(M,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
M=cv2.morphologyEx(M,cv2.MORPH_CLOSE,np.ones((a.close,a.close),np.uint8))
if a.fill:
    cs,_=cv2.findContours(M,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE); cv2.drawContours(M,cs,-1,1,-1)
M=cv2.dilate(M,np.ones((a.grow*2+1,)*2,np.uint8))*Z
F=cv2.GaussianBlur(M.astype(np.float32),(0,0),a.feather)*Z
O=(P*(1-F[...,None])+R*F[...,None]).round().astype(np.uint8)
cv2.imwrite(a.out,O); cv2.imwrite(a.out.replace('.png','-mask.png'),(F*255).astype(np.uint8))
out=np.abs(O.astype(int)-P.astype(int)).max(2); outside=out*(1-Z)
print('changed px',int((out>8).sum()),'outside zone max diff',int(outside.max()))
