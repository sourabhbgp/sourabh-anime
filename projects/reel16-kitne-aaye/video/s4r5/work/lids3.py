"""Slow blink of S4-3p in code (as s4r3/work/lids.py): half and shut lids on the locked head, his own brows stay. Writes mid/3p-half.png, 3p-shut.png"""
import cv2,numpy as np
A=cv2.imread('board/frames/S4-3p.png').astype(np.float32); H,W=A.shape[:2]; Q=8
def area(p,s=.6):
    m=np.zeros((H,W),np.float32); p=np.float32(p); x0,y0=np.floor(p.min(0)).astype(int)-6; x1,y1=np.ceil(p.max(0)).astype(int)+6
    t=np.zeros(((y1-y0)*Q,(x1-x0)*Q),np.uint8); cv2.fillPoly(t,[np.int32(np.round((p-[x0,y0])*Q))],255); m[y0:y1,x0:x1]=cv2.GaussianBlur(cv2.resize(t,(x1-x0,y1-y0),interpolation=cv2.INTER_AREA),(0,0),s).astype(np.float32)/255; return m[...,None]
def lash(p0,c,p1,w0,wm,w1):
    t=np.linspace(0,1,60)[:,None]; p0,c,p1=map(np.float32,(p0,c,p1)); q=(1-t)**2*p0+2*t*(1-t)*c+t*t*p1; d=np.gradient(q,axis=0); n=np.c_[-d[:,1],d[:,0]]/np.hypot(*d.T)[:,None]
    u=t[:,0]; w=np.where(u<.5,w0+(wm-w0)*np.sin(u*np.pi),w1+(wm-w1)*np.sin(u*np.pi)); return q,np.vstack([q+n*w[:,None]/2,(q-n*w[:,None]/2)[::-1]])
if __name__=="__main__":
  E=[([(618,856),(650,861),(720,881),(790,903),(856,914),(860,942),(838,960),(818,975),(740,974),(690,955),(655,932),(638,902)],((634,886),(705,990),(846,942),6,17,7),((628,876),(735,945),(850,932),8,18,8),4),
     ([(996,984),(1006,956),(1060,970),(1120,980),(1180,990),(1190,1008),(1162,1038),(1120,1054),(1090,1057),(1050,1050),(1015,1028),(1003,1000)],((1006,1000),(1085,1087),(1180,1018),7,17,6),((1002,984),(1090,1030),(1182,1008),9,18,8),5)]
  col=np.median(A[1000:1012,895:907].reshape(-1,3),0); ink=np.float32([10,10,11]); C,h=A.copy(),A.copy()
  for eye,shut,half,k in E:
      m=area(eye); C=C*(1-m)+col*m; a=area(lash(*shut)[1],.5); C=C*(1-a)+ink*a
      q,l=lash(*half); m=area(np.vstack([np.float32(eye[:k]),q[::-1]])); h=h*(1-m)+col*m; a=area(l,.5); h=h*(1-a)+ink*a
  for n,i in (("half",h),('shut',C)): cv2.imwrite(f'video/s4r5/work/mid/3p-{n}.png',i.clip(0,255).round().astype(np.uint8))
