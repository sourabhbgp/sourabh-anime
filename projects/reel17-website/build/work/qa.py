"""qa.py video: frame-to-frame change, black / frozen / flash frames, brightness jumps."""
import cv2,numpy as np,sys
c=cv2.VideoCapture(sys.argv[1]); p=None; D=[];B=[]
while True:
    ok,a=c.read()
    if not ok: break
    g=cv2.cvtColor(cv2.resize(a,(270,480),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY).astype(np.float32)
    B.append(g.mean()); D.append(0 if p is None else float(np.abs(g-p).mean())); p=g
D=np.array(D);B=np.array(B); n=len(B)
print('frames',n,'darkest mean',B.min().round(1),'at',B.argmin())
print('identical to previous (<0.02):',[i for i in range(1,n) if D[i]<.02])
print('flash (up and back):',[i for i in range(1,n-1) if abs(B[i]-B[i-1])>4 and abs(B[i+1]-B[i-1])<abs(B[i]-B[i-1])*.4])
med=np.array([np.median(D[max(1,i-4):i+5]) for i in range(n)])
print('jumps:',[(i,round(float(D[i]),1)) for i in range(1,n) if D[i]>1.2 and D[i]>2.6*med[i]])
