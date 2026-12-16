import cv2,numpy as np
c=cv2.VideoCapture('s1-r1.mp4'); pr=None; R=[]
for f in range(480):
    ok,i=c.read(); g=cv2.cvtColor(cv2.resize(i,(270,480),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY).astype(float)
    R.append((g.mean(),0 if pr is None else np.abs(g-pr).mean(),0 if pr is None else np.abs(cv2.GaussianBlur(g,(0,0),3)-cv2.GaussianBlur(pr,(0,0),3)).max())); pr=g
R=np.array(R); print('luma min/max',R[:,0].min().round(1),R[:,0].max().round(1)); d=R[1:,1]; print('repeated (<.02):',[i+1 for i in np.where(d<.02)[0]]); print('smallest change',d.min().round(3),'at',d.argmin()+1)
print('big local changes:',[(i,round(R[i,1],2),round(R[i,2])) for i in range(1,480) if R[i,2]>22])
