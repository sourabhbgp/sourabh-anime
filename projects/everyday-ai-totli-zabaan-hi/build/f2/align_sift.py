import numpy as np, cv2
UP='build/up-s78/'
sift=cv2.SIFT_create(4000)
def g(n): return cv2.cvtColor(cv2.resize(cv2.imread(UP+n+'.png'),(941,1672),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY)
K={}
for n in ['S8-07a2-wake','S8-07b2-rise','S8-08a2-freeze','S8-08b2-back']: K[n]=sift.detectAndCompute(g(n),None)
bf=cv2.BFMatcher()
def sim(r,n):
    (ka,da),(kb,db)=K[r],K[n]; m=[a for a,b in bf.knnMatch(db,da,k=2) if a.distance<.7*b.distance]
    src=np.float32([kb[x.queryIdx].pt for x in m]); dst=np.float32([ka[x.trainIdx].pt for x in m])
    M,inl=cv2.estimateAffinePartial2D(src,dst,method=cv2.RANSAC,ransacReprojThreshold=2,maxIters=5000,confidence=.999)
    res=np.linalg.norm((src@M[:,:2].T+M[:,2])-dst,axis=1)[inl.ravel()==1]
    return M, int(inl.sum()), len(m), float(np.median(res))
if __name__=='__main__':
  for r,n in [('S8-07a2-wake','S8-07b2-rise'),('S8-07a2-wake','S8-08a2-freeze'),('S8-07a2-wake','S8-08b2-back'),('S8-08a2-freeze','S8-08b2-back')]:
    M,i,t,md=sim(r,n); s=np.hypot(*M[0,:2]); print(r,n,i,t,'scale %.4f rot %.2f deg t'%(s,np.degrees(np.arctan2(M[1,0],M[0,0]))),np.round(M[:,2],1),'med %.2f'%md)
