# invisible-scale fix: the wood of the table and the cabinet to the brown of scene 1
import numpy as np, cv2
a=cv2.imread('hall-right-try1.png').astype(np.float32)
m=np.zeros(a.shape[:2],np.float32); t=m.copy()
cv2.fillPoly(t,[np.array([(0,1328),(137,1201),(828,1201),(941,1300),(941,1671),(0,1671)])],1)
c=m.copy(); cv2.fillPoly(c,[np.array([(279,885),(938,885),(938,912),(922,912),(922,1250),(890,1250),(828,1201),(287,1201),(287,912),(279,912)])],1)
c[943:1040,340:747]=0; c[932:1040,340:512]=0   # books and basket stay
for k,g in ((t,(1.30,1.0,.915)),(c,(1.10,.91,.87))):
    k=cv2.GaussianBlur(k,(0,0),1.0)[...,None]; a=a*(1-k)+np.clip(a*np.array(g),0,255)*k
cv2.imwrite('S2-hall-right.png',a)
