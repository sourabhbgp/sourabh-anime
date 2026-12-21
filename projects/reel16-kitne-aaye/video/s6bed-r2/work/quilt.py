"""quilt.py IMG [write]: one patch (bat blade and quilt) from the accepted 1254 px edit, registered on the still, the same pixels on every S6-1 still and in-between.
Without write: only the test sheet."""
import sys,os,glob; sys.path.insert(0,'video/s6bed-r2/work'); import cv2,numpy as np
f32=np.float32; CX,CY,Z=100,1560,1254; IN='video/s6bed/work/'; OUT='video/s6bed-r2/work/'
G=cv2.imread(OUT+'img/guide.png').astype(f32); E0=cv2.imread(sys.argv[1]); print('edit size',E0.shape); E0=cv2.resize(E0,(Z,Z),interpolation=cv2.INTER_CUBIC).astype(f32); O=cv2.imread(IN+'fixed/S6-1-02.png')[CY:CY+Z,CX:CX+Z].astype(f32)
KEEP=np.ones((Z,Z),np.uint8); KEEP[430:1180,0:760]=0                                           # registration looks only at what must not change
g=lambda i:cv2.cvtColor(i.clip(0,255).astype(np.uint8),6).astype(f32)
W=f32([[1,0,0],[0,1,0]]); cc,W=cv2.findTransformECC(g(O),g(E0),W,cv2.MOTION_AFFINE,(3,200,1e-7),KEEP,5); print('ecc %.4f'%cc,'warp',np.round(W,4).tolist())
E=cv2.warpAffine(E0,W,(Z,Z),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
if __name__=='__main__':
    d=np.abs(E-O).max(2); print('unchanged zone, diff 50/95/99 %:',np.percentile(d[KEEP>0],[50,95,99]).round(1))
    from polyq import POLY,HOLD
    m=np.zeros((Z,Z),np.uint8); cv2.fillPoly(m,[np.int32(POLY)],255); [cv2.fillPoly(m,[np.int32(p)],0) for p in HOLD]; ring=cv2.dilate(m,np.ones((25,25)))-m; flat=(ring>0)&(d<25); t=np.median((O-E)[flat],0); print('tint',t.round(1)); E=E+t
    low=cv2.GaussianBlur(m.astype(f32)/255,(0,0),3)*(m>0); a=low[...,None]
    def put(im): o=im.copy(); c=o[CY:CY+Z,CX:CX+Z].astype(f32); o[CY:CY+Z,CX:CX+Z]=(c*(1-a)+E*a).round().clip(0,255).astype(np.uint8); return o
    r=put(cv2.imread(IN+'fixed/S6-1-02.png')); cv2.imwrite(OUT+'img/test.png',r[CY-60:CY+Z+40,40:1400]); v=r[CY:CY+Z,CX:CX+Z].copy(); cv2.polylines(v,[np.int32(POLY)],True,(0,0,255),2); cv2.imwrite(OUT+'img/test-mask.png',v)
    if 'write' in sys.argv:
        for sub in ('fixed','mid'):
            os.makedirs(OUT+sub,exist_ok=True)
            for f in sorted(glob.glob(IN+sub+'/*.png')):
                if f.endswith('S6-1-13.png'): continue
                cv2.imwrite(OUT+sub+'/'+os.path.basename(f),put(cv2.imread(f)))
        import breath2 as B; A=cv2.imread(OUT+'fixed/S6-1-02.png'); cv2.imwrite(OUT+'fixed/S6-1-13.png',B.lift(A,1,B.prep(A)))
        s3=cv2.imread(OUT+'fixed/S6-1-03.png'); import mids2; mids2.make(s3)
        print('written',len(glob.glob(OUT+'fixed/*.png')),len(glob.glob(OUT+'mid/*.png')))
