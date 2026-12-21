"""prep.py : the three edited crops (img/dA-1, dB-1, q-1) on the locked stills: registered on what must not move, colour matched, only the arm's zone pasted. Writes mid/dA.png, dB.png, q.png. (crop/paste as video/s6door/work/prep_arm.py)"""
import cv2, numpy as np, sys, os
cv2.setNumThreads(3); W0='video/s6door-r5/work/'; F='board/frames/S6-3-'; rd=lambda p:cv2.imread(p).astype(np.float32)
def crop(e,base,box,zone):
    x0,y0,x1,y1=box; n=x1-x0; b=base[y0:y1,x0:x1]; e=cv2.resize(cv2.imread(e),(n,n),interpolation=cv2.INTER_AREA).astype(np.float32)
    z=np.zeros((n,n),np.uint8); cv2.fillPoly(z,[np.int32(np.float32(zone)*n/100)],1); g=lambda i:cv2.GaussianBlur(cv2.cvtColor(i.clip(0,255).astype(np.uint8),6).astype(np.float32)/255,(0,0),1.2)
    M=np.eye(2,3,dtype=np.float32); c,M=cv2.findTransformECC(g(b),g(e),M,cv2.MOTION_AFFINE,(3,200,1e-6),1-cv2.dilate(z,np.ones((15,15))),3); e=cv2.warpAffine(e,M,(n,n),flags=cv2.INTER_CUBIC+cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
    w=(np.abs(cv2.GaussianBlur(b-e,(0,0),1)).max(2)<26).astype(np.float32); k=cv2.GaussianBlur(w,(0,0),25)[...,None]+.02; o=cv2.GaussianBlur((b-e)*w[...,None],(0,0),25)/k; e=e+np.clip(o,-22,22)
    r=np.abs(b-e).max(2)[cv2.dilate(z,np.ones((25,25)))==0]; print('shift %.1f %.1f, off the zone med %.1f p95 %.1f'%(M[0,2],M[1,2],np.median(r),np.percentile(r,95))); return b,e,z
def paste(e,base,box,zone,thr=11):
    b,e,z=crop(e,base,box,zone); d=np.abs(cv2.GaussianBlur(b-e,(0,0),1.2)).max(2)>thr; d=cv2.morphologyEx((d&(z>0)).astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3))); n,l,st,_=cv2.connectedComponentsWithStats(cv2.dilate(d,np.ones((7,7)))); m=np.isin(l,[i for i in range(1,n) if st[i,4]>900]).astype(np.uint8)
    m=cv2.morphologyEx(np.pad(m,40),cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(31,31)))[40:-40,40:-40]&z; m=cv2.GaussianBlur(m.astype(np.float32),(0,0),1.6)[...,None]; o=base.copy(); x0,y0,x1,y1=box; o[y0:y1,x0:x1]=b*(1-m)+e*m; return o
wr=lambda n,o:cv2.imwrite(W0+'mid/'+n+'.png',o.round().clip(0,255).astype(np.uint8))
LEFTBOX=(420,780,1320,1680); ZL=[(17,26),(24,29),(40,28),(80,22),(84,45),(76,52),(66,64),(52,65),(49,71),(40,76),(26,76),(22,62)]
if __name__=='__main__':
    b2,b4=rd(F+'02.png'),rd(F+'04.png')
    if os.path.exists(W0+'img/dA-1.png'): wr('dA',paste(W0+'img/dA-1.png',b2,LEFTBOX,ZL))
    if os.path.exists(W0+'img/dB-1.png'): wr('dB',paste(W0+'img/dB-1.png',b4,LEFTBOX,ZL,7))
    if os.path.exists(W0+'img/q-1.png'): wr('q',paste(W0+'img/q-1.png',b2,(250,1050,1190,1990),[(6,38),(28,33),(44,43),(62,41),(65,34),(84,34),(86,62),(46,63),(36,66),(6,66)]))
