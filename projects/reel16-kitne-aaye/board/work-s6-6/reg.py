# register mid and stand on the close-up (src px) by SIFT similarity
import cv2,numpy as np,json
S='/private/tmp/claude-501/s/122544047081/scratchpad/'; p=np.load(S+'fig77.npy'); g=np.array([223,221,222],np.float32)
top=np.clip(p[...,:3]+g*(1-p[...,3:]),0,255).astype(np.uint8)
mid=cv2.imread('board/work-s6-6/mid-1.png'); st=cv2.imread('board/work-s6-6/stand-1.png')
def fit(a,sa,b,sb,boxb,mode):                    # points of b (scaled) -> a; returns 2x3 from b px to a px
    A=cv2.cvtColor(cv2.resize(a,None,fx=sa,fy=sa,interpolation=cv2.INTER_AREA),6); B=cv2.cvtColor(cv2.resize(b,None,fx=sb,fy=sb,interpolation=cv2.INTER_AREA if sb<1 else cv2.INTER_CUBIC),6)
    d=cv2.SIFT_create(6000,contrastThreshold=.02); ka,da=d.detectAndCompute(A,None); m=np.zeros_like(B); x0,y0,x1,y1=[int(v*sb) for v in boxb]; m[y0:y1,x0:x1]=255; kb,db=d.detectAndCompute(B,m)
    M=[x for x,y in cv2.BFMatcher().knnMatch(db,da,k=2) if x.distance<.75*y.distance]; P=np.float32([kb[x.queryIdx].pt for x in M])/sb; Q=np.float32([ka[x.trainIdx].pt for x in M])/sa
    T,i=(cv2.estimateAffinePartial2D if mode=='sim' else cv2.estimateAffine2D)(P,Q,ransacReprojThreshold=5/sa if sa<1 else 3); r=(P@T[:,:2].T+T[:,2]-Q)[i[:,0]>0]; print(mode,len(M),int(i.sum()),'rms a-px',np.sqrt((r**2).sum(1).mean()).round(2)); print(T.round(4)); return T
T1=fit(top,.28,mid,1.,(100,0,800,700),'sim'); T1b=fit(top,.28,mid,1.,(100,420,800,700),'sim')
T2=fit(mid,.68,st,1.,(200,0,700,1080),'sim'); T2b=fit(mid,.68,st,1.,(200,900,700,1150),'sim')
json.dump(dict(mid2plate=T1.tolist(),mid2plate_body=T1b.tolist(),stand2mid=T2.tolist(),stand2mid_low=T2b.tolist()),open('board/work-s6-6/reg.json','w'))
