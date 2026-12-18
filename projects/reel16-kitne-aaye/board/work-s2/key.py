"""Green-screen key for our drawings, RGBA (BGRA float 0..255) layers, over()."""
import cv2,numpy as np
H,W=1672,941; F='../frames/'
def rd(p):
    i=cv2.imread(p,cv2.IMREAD_UNCHANGED).astype(np.float32)
    return i if i.shape[:2]==(H,W) else cv2.resize(i,(W,H),interpolation=cv2.INTER_CUBIC)
def key(im,spill=17):
    """alpha from the green excess; ink edges are un-mixed so no green rim stays"""
    im=im[:,:,:3]; b,g,r=cv2.split(im); ge=g-np.maximum(r,b); a=1-np.clip((ge-34)/(225-34),0,1); a[a>.97]=1; a[a<.04]=0
    A=np.maximum(a,.05)[:,:,None]; f=np.clip((im-(1-a[:,:,None])*np.array([0,255,0],np.float32))/A,0,255)
    e=(a<1)&(a>0); near=cv2.dilate((a==0).astype(np.uint8),np.ones((spill,spill)))>0; lim=np.maximum(f[:,:,0],f[:,:,2]); f[:,:,1]=np.where(near|e,np.minimum(f[:,:,1],lim),f[:,:,1])
    return np.dstack([f,a*255])
def flat(sheet,box,tol=14):
    """a drawing on a flat sheet ground -> layer"""
    x,y,X,Y=box; c=cv2.imread(F+sheet+'.png').astype(np.float32)[y:Y,x:X]; d=(np.abs(c-np.median(c[:4].reshape(-1,3),0)).max(2)>tol).astype(np.uint8); k,_=cv2.findContours(d,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); m=np.zeros_like(d); cv2.drawContours(m,[max(k,key=cv2.contourArea)],-1,1,-1); return c,d,m
def over(bg,l,dx=0,dy=0):
    if dx or dy: l=cv2.warpAffine(l,np.float32([[1,0,dx],[0,1,dy]]),(W,H),flags=cv2.INTER_LINEAR)
    a=l[:,:,3:]/255; return bg[:,:,:3]*(1-a)+l[:,:,:3]*a
def blur(l,s):
    p=l.copy(); p[:,:,:3]*=l[:,:,3:]/255; p=cv2.GaussianBlur(p,(0,0),s); p[:,:,:3]/=np.maximum(p[:,:,3:]/255,1e-3); return p
def wr(p,i): cv2.imwrite(p,np.clip(i,0,255).round().astype(np.uint8))

def patch(base,new,box,masks,feather=7,size=None):
    """features only: new = redrawn square crop of base at box; registered on the parts that did not change, pasted through soft masks (crop coordinates 0..1)"""
    x,y,X,Y=box; n=X-x; b=base[y:Y,x:X,:3]; f=cv2.resize(new,(n,n),interpolation=cv2.INTER_AREA).astype(np.float32); m=np.zeros((n,n),np.uint8)
    for q in masks: cv2.fillPoly(m,[(np.array(q,np.float32)*n).astype(np.int32)],255)
    g=lambda i:cv2.cvtColor(np.clip(i,0,255).astype(np.uint8),cv2.COLOR_BGR2GRAY)
    M=np.eye(2,3,dtype=np.float32); keep=255-cv2.dilate(m,np.ones((9,9),np.uint8))
    cc,M=cv2.findTransformECC(g(b),g(f),M,cv2.MOTION_AFFINE,(3,200,1e-6),keep,5); f=cv2.warpAffine(f,M,(n,n),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
    ring=(cv2.dilate(m,np.ones((15,15),np.uint8))>0)&(m==0)&(np.abs(f-b).max(2)<25)&(b.max(2)>170); off=np.median((b-f)[ring],0) if ring.sum()>50 else 0; f=f+off
    a=cv2.GaussianBlur(cv2.erode(m,np.ones((feather,feather),np.uint8)).astype(np.float32),(0,0),feather/2.5); out=np.zeros((H,W,4),np.float32); out[y:Y,x:X,:3]=f; out[y:Y,x:X,3]=a; print('registered cc %.4f shift %.1f %.1f colour'%(cc,M[0,2],M[1,2]),np.round(off,1)); return out
