"""S1-04 r7: r2c with the folds of the near sleeve and the shirt taken whole from its own drawing (no cut through a fold). Run from anywhere."""
import sys,os; HERE=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,HERE.replace('s1r7','s1r6')); from base import *
TK=F('take2'); OUT=lambda n:N+f'out/{n}.png'; mv=[[(440,880),(800,880),(941,1010),(941,1370),(480,1370),(440,1000)]]
r=match(reg(OUT('r2c'),TK,Dd,1-poly(*mv),'r2c'),TK,(141,740,941,1540)); old=rd(N+'out/F-r2c.png')
# the new part: shirt and sleeve right of and below the handle; its border runs where the two drawings agree
Z=poly([(560,800),(941,770),(941,1400),(560,1400)]); d=cv2.GaussianBlur(np.abs(r-TK).max(2),(0,0),1.2)
m=((d>7)&(Z>0)).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((2,2),np.uint8)); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,EL(25)); n,l,s,_=cv2.connectedComponentsWithStats(m); m=np.isin(l,[i for i in range(1,n) if s[i,4]>60]).astype(np.uint8); m=cv2.dilate(m,EL(9))
c,bm,_=bat.at(*POSE['take']); m=m*(cv2.dilate((bm>.02).astype(np.uint8),EL(5))==0); w=cv2.GaussianBlur(m.astype(np.float32),(0,0),1.2)[:,:,None]; q=old*(1-w)+r*w
cv2.imwrite(HERE+'out/F-r2c.png',q.clip(0,255).round().astype(np.uint8)); cv2.imwrite(HERE+'in/r2c-mask.png',m*255)
b=(540,740,941,1340); cv2.imwrite('/private/tmp/claude-501/s/165746986297/scratchpad/r7/r.png',np.hstack([cv2.resize(i[b[1]:b[3],b[0]:b[2]].clip(0,255).astype(np.uint8),None,fx=1.6,fy=1.6,interpolation=3) for i in (old,q,TK)]))
