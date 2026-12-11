"""N4 / N2 / N3 registered to the A8 and A6 face crops (1254 px). Run from projects/100k-thank-you."""
import cv2, numpy as np, sys
sys.path.insert(0,'anim')
from reg import register
def sift(raw,crop,msk=None):
    s=cv2.SIFT_create(6000); g=lambda i:cv2.cvtColor(i,cv2.COLOR_BGR2GRAY)
    ka,da=s.detectAndCompute(g(raw),None); kb,db=s.detectAndCompute(g(crop),msk)
    m=[a for a,b in cv2.BFMatcher().knnMatch(da,db,k=2) if a.distance<.75*b.distance]
    M,inl=cv2.estimateAffine2D(np.float32([ka[x.queryIdx].pt for x in m]),np.float32([kb[x.trainIdx].pt for x in m]),ransacReprojThreshold=4)
    print('sift',len(m),int(inl.sum()),M.round(3).tolist()); return cv2.warpAffine(raw,M,(1254,1254),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
def em(blobs,f):
    m=np.zeros((1254,1254),np.uint8)
    for b in blobs: cv2.ellipse(m,b[:2],b[2:4],b[4] if len(b)>4 else 0,0,360,255,-1)
    return cv2.GaussianBlur(m,(0,0),f).astype(np.float32)/255
def gain(r,crop,m):
    ring=(m>.02)&(m<.35); g=np.median(crop[ring].astype(float),0)/np.median(r[ring].astype(float),0); print('gain',g.round(3)); return np.clip(r*g,0,255)
if __name__=='__main__':
    W='board/faces5/work/'; S='/private/tmp/claude-501/s/131093220843/scratchpad/'
    c8=cv2.imread('anim/S2-03/crop-him.png'); c8=cv2.resize(c8,(1254,1254)); c6=cv2.resize(cv2.imread('anim/A6/crop-him.png'),(1254,1254))
    hm8=np.zeros((1254,1254),np.uint8); cv2.ellipse(hm8,(590,600),(460,600),0,0,360,255,-1)
    hm6=np.zeros((1254,1254),np.uint8); cv2.ellipse(hm6,(600,480),(480,480),0,0,360,255,-1)
    B8=[(250,620,930,900),(380,960,820,1200)]; B6=[(330,420,740,620),(390,620,640,780)]
    for n,c,h,B,o in (('N4a',c8,hm8,B8,'A8'),('N4b',c8,hm8,B8,'A8'),('N2a',c8,hm8,B8,'A8'),('N2b',c8,hm8,B8,'A8'),('N3a',c6,hm6,B6,'A6'),('N3b',c6,hm6,B6,'A6')):
        r=sift(cv2.imread(W+n+'.png'),c,h)
        if n[1]!='2': r,cc,w=register(r,c,B); print(n,cc,w.round(3).tolist())
        cv2.imwrite(f'anim/{o}/v4/reg-{n}.png',r)
    big=lambda p,x: cv2.resize(p,x,interpolation=cv2.INTER_AREA)
    s=[c8]+[cv2.imread(f'anim/A8/v4/reg-{n}.png') for n in('N4a','N4b','N2a','N2b')]+[c6]+[cv2.imread(f'anim/A6/v4/reg-{n}.png') for n in('N3a','N3b')]
    s=[big(i,(620,620)) for i in s]; cv2.imwrite(S+'reg.png',np.vstack([np.hstack(s[:4]),np.hstack(s[4:])]))
