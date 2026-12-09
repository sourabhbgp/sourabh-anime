import sys, numpy as np, cv2
from PIL import Image
F='board/frames/'; W='video/r13/art/work/'
def L(p): return np.asarray(Image.open(p).convert('RGB'))
def ecc(src, dst, box, mode=cv2.MOTION_AFFINE):
    """warp mapping src->dst estimated on box (x0,y0,x1,y1) of dst"""
    x0,y0,x1,y1=box
    g=lambda a: cv2.GaussianBlur(cv2.cvtColor(a,cv2.COLOR_RGB2GRAY).astype(np.float32),(0,0),1.5)
    S=g(src); D=g(dst)
    m=np.zeros(D.shape,np.uint8); m[y0:y1,x0:x1]=255
    w=np.eye(2,3,dtype=np.float32)
    try:
        cc,w=cv2.findTransformECC(D,S,w,mode,(cv2.TERM_CRITERIA_EPS|cv2.TERM_CRITERIA_COUNT,300,1e-6),m,5)
    except cv2.error as e:
        return None,0
    return w,cc
def warp(src,w,shape): return cv2.warpAffine(src,w,(shape[1],shape[0]),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
def resid(a,b,box):
    x0,y0,x1,y1=box; return float(np.abs(a[y0:y1,x0:x1].astype(float)-b[y0:y1,x0:x1].astype(float)).mean())
if __name__=='__main__':
    pairs=[(W+'S5-03a-x2.png',F+'S5-03a.png',(450,750,940,1400)),   # background/shirt area, not the face
           (W+'S5-02b-x2.png',F+'S5-02b.png',(0,700,940,1500)),
           (F+'S5-03a.png',F+'S5-03i.png',(150,250,700,800)),
           (F+'S5-03a.png',F+'S5-03c.png',(150,250,600,800)),
           (F+'S5-02b.png',F+'S5-02c-w1.png',(250,250,650,650)),
           (F+'S5-02b.png',F+'S5-02a.png',(250,250,650,650))]
    for n in ['m1','m2','f','b','bm']:
        pairs.append((W+f'S9-01s-{n}.png',W+'S9-01s-base.png',(0,800,941,1672)))
    for s,d,box in pairs:
        A=L(s); B=L(d)
        if A.shape!=B.shape: A=cv2.resize(A,(B.shape[1],B.shape[0]),interpolation=cv2.INTER_CUBIC) if abs(A.shape[1]-B.shape[1])>1 else np.ascontiguousarray(np.pad(A,((0,0),(0,max(0,B.shape[1]-A.shape[1])),(0,0)),mode='edge')[:, :B.shape[1]])
        w,cc=ecc(A,B,box)
        r0=resid(A,B,box); r1=resid(warp(A,w,B.shape),B,box) if w is not None else -1
        print(s.split('/')[-1],'->',d.split('/')[-1],'cc',round(cc,4),'shift',None if w is None else np.round(w,4).tolist(),'resid',round(r0,2),'->',round(r1,2))
