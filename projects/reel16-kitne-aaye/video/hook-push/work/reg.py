"""Puts a drawing on the locked room: registers it on the still parts, sets its colours, keeps only what differs from the plate."""
import cv2,numpy as np
from functools import lru_cache
P='board/work-hook-push/'; A=P+'anim/'
rd=lambda f:cv2.imread(f).astype(np.float32)
def align(im,ref,still):
    """similarity move of im onto ref, from matches inside the still mask"""
    g=[cv2.cvtColor(x.clip(0,255).astype(np.uint8),cv2.COLOR_BGR2GRAY) for x in(im,ref)]; s=cv2.SIFT_create(6000,contrastThreshold=.01)
    k1,d1=s.detectAndCompute(g[0],None); k2,d2=s.detectAndCompute(g[1],still.astype(np.uint8))
    m=[p for p,q in cv2.BFMatcher().knnMatch(d1,d2,k=2) if p.distance<.75*q.distance]
    a=np.float32([k1[x.queryIdx].pt for x in m]); b=np.float32([k2[x.trainIdx].pt for x in m]); ok=np.hypot(*(a-b).T)<25; a,b=a[ok],b[ok]
    M,i=cv2.estimateAffinePartial2D(a,b,ransacReprojThreshold=1.2); r=np.hypot(*((a@M[:,:2].T+M[:,2])-b).T)[i[:,0]>0]
    h,w=ref.shape[:2]; return cv2.warpAffine(im,M,(w,h),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE),dict(n=int(i.sum()),s=round(float(np.hypot(M[0,0],M[1,0])),4),t=M[:,2].round(2).tolist(),err=round(float(r.mean()),2))
def tone(im,ref,lim=20):
    """broad colour difference taken off, measured where the two agree"""
    d=ref-im; w=(np.abs(cv2.GaussianBlur(d,(0,0),1.5)).max(2)<lim).astype(np.float32); k=cv2.GaussianBlur(w,(0,0),40)[...,None]+.02
    return im+np.clip(cv2.GaussianBlur(d*w[...,None],(0,0),40)/k,-14,14)
def matte(im,plate,thr=16,small=260,zone=None,floor=1062):
    E=lambda k:cv2.getStructuringElement(2,(2*k+1,2*k+1))
    d=np.abs(cv2.GaussianBlur(im-plate,(0,0),.7)).max(2); m=(d>thr).astype(np.uint8)
    warm=((im[...,2]>im[...,0]+22)&(im[...,2]>105)|(im.min(2)>112)).astype(np.uint8); warm=cv2.morphologyEx(warm,cv2.MORPH_OPEN,E(1)); shade=cv2.dilate(cv2.morphologyEx(m,cv2.MORPH_OPEN,E(5)),E(2))   # on the floor: skin, cloth, food and whole shadows, never a tile line
    m[floor:]=(m&(cv2.dilate(warm,E(4))|shade))[floor:]
    if zone is not None: m&=zone.astype(np.uint8)
    m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(7,7))); n,l,s,_=cv2.connectedComponentsWithStats(m); keep=np.isin(l,[i for i in range(1,n) if s[i,4]>small]).astype(np.uint8)
    inv=1-keep; n,l,s,_=cv2.connectedComponentsWithStats(inv); keep|=np.isin(l,[i for i in range(1,n) if s[i,4]<26000 and (s[i,4]<150 or s[i,1]+s[i,3]<floor+40)]).astype(np.uint8)
    return cv2.GaussianBlur(cv2.dilate(keep,cv2.getStructuringElement(2,(7,7))).astype(np.float32),(0,0),1.1)
