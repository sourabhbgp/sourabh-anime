"""lip.py CACHE stem a b x0 y0 x1 y1 out : mouth strip, frame no + level under each"""
import sys,cv2,numpy as np; sys.path.insert(0,'video/s6bed-r2/work'); sys.dont_write_bytecode=True
from env import env
C,st,a,b,x0,y0,x1,y1,o=sys.argv[1:]; a,b,x0,y0,x1,y1=map(int,(a,b,x0,y0,x1,y1)); L={f:e for f,e,_,_ in env(st,a/30,b/30)}; T=[]
for f in range(a,b):
    i=cv2.resize(cv2.imread(f'{C}/{f:04d}.png')[y0:y1,x0:x1],(170,170)); i=cv2.copyMakeBorder(i,2,24,2,2,cv2.BORDER_CONSTANT,value=(255,)*3); cv2.putText(i,f'{f} {L[f]}dB',(6,190),0,.5,(0,0,0),1,cv2.LINE_AA); T.append(i)
while len(T)%10: T.append(np.full_like(T[0],255))
cv2.imwrite(o,np.vstack([np.hstack(T[k:k+10]) for k in range(0,len(T),10)]),[1,92])
