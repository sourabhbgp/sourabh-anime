"""S3-1: his hand and forearm as a layer: cut from Codex's picture, laid on our own locked plates with a soft code shadow."""
import sys,os; import numpy as np, cv2; from PIL import Image
sys.path[:0]=['../work-s2r3b','../work-s2v5']; from lib import *
def skin(a): return (a[...,0]>150)&(a[...,0]-a[...,2]>55)&(a[...,0]-a[...,1]>28)
def cut(pic,plate,box,name):
    P=load(pic); B=load(plate); E=align(B,P,[box])[0]; x0,y0,x1,y1=px(B,box)
    z=np.zeros(B.shape[:2],np.uint8); z[y0:y1,x0:x1]=1
    s=(skin(E)&(z>0)).astype(np.uint8); s=cv2.morphologyEx(s,cv2.MORPH_OPEN,np.ones((5,5),np.uint8)); s=solid(s,close=9,grow=0)
    ink=((E.mean(2)<95)&(z>0)).astype(np.uint8)                       # the outline touching the skin belongs to the hand
    g=cv2.dilate(s,np.ones((7,7),np.uint8)); m=((s>0)|((g>0)&(ink>0))).astype(np.uint8); m=solid(m,close=3,grow=0)
    f=feather(m,1); rgba(E,f,f'layers/{name}.png'); print(name,int(m.sum()),'bbox',cv2.boundingRect(m)); return E,f
def lay(base,E,f,dx=0,dy=0,sh=(-9,8)):
    h,w=f.shape; T=lambda a,x,y:cv2.warpAffine(a,np.float32([[1,0,x],[0,1,y]]),(w,h),borderMode=cv2.BORDER_CONSTANT)
    s=cv2.GaussianBlur(T(f,dx+sh[0],dy+sh[1]),(0,0),5)*.42; b=base*(1-s[...,None])+np.array([24,34,56])*s[...,None]
    m=T(f,dx,dy)[...,None]; return b*(1-m)+T(E,dx,dy)*m
if __name__=='__main__':
    os.makedirs('layers',exist_ok=True); os.makedirs('out',exist_ok=True); D='plates/s31-x38-nored.png'
    A=cut('1-finger-a.png',D,[.62,.42,1,1],'1-finger'); Pm=cut('1-palm-a.png',D,[.58,.42,1,1],'1-palm')
    def like(a,ref):                       # same skin colour in every hand
        E,f=a; R,g=ref; k=np.median(R[(g>.9)&(R[...,0]>225)],0)/np.median(E[(f>.9)&(E[...,0]>225)],0); print('gain',k.round(3)); return np.clip(E*k,0,255),f
    Md=like(cut('1-palm-mid.png','plates/s31-x24-nored.png',[.42,.42,1,1],'1-palm-mid'),Pm); En=like(cut('1-palm-end.png','plates/s31-x10-nored.png',[.28,.42,.95,1],'1-palm-end'),Pm); A=like(A,Pm)
    pl=lambda x:load(f'plates/s31-x{x}.png')
    for n,dx in (('a',0),('b',40),('c',80)): save(lay(pl(38),*A,dx=dx),f'out/1-finger-{n}.png')
    save(lay(pl(38),*Pm),'out/1-palm.png'); save(lay(pl(34),*Md,dx=94),'out/1-slide1.png'); save(lay(pl(24),*Md),'out/1-slide2.png')
    save(lay(pl(14),*En,dx=38),'out/1-slide3.png'); save(lay(pl(10),*En),'out/1-rest.png')
