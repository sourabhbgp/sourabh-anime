"""faces.py OUT a b : his face on frames a..b-1 of the build, 1x crop, with frame numbers (mouth check)."""
import sys; sys.path.insert(0,'video/s6door/work'); import build as B, cv2, numpy as np
o,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); L=[]
for f in range(a,b):
    im=B.frame(f); c=im[330:570,250:450] if f<156 else im[380:600,250:450]; c=cv2.resize(c,(130,150),interpolation=cv2.INTER_AREA); cv2.putText(c,str(f if f<156 else f-156),(2,12),0,.4,(255,255,255) if f<156 else (0,0,200),1,cv2.LINE_AA); L.append(c)
n=14; L+=[np.zeros_like(L[0])]*(-len(L)%n); cv2.imwrite(o,np.vstack([np.hstack(L[i:i+n]) for i in range(0,len(L),n)]))
