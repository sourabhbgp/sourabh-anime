"""frame to frame change (small grey), listed where it jumps; and brightness"""
import cv2,sys,numpy as np
from concurrent.futures import ThreadPoolExecutor as T
C,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
I=list(T(6).map(lambda f:cv2.resize(cv2.imread(f'{C}/{f:04d}.png'),(270,480),interpolation=cv2.INTER_AREA).astype(float),range(a,b)))
d=[np.abs(I[k]-I[k-1]).mean() for k in range(1,len(I))];m=[i.mean() for i in I]
for k,x in enumerate(d):
    q=np.median(d[max(0,k-4):k+5])
    if x>1.5*q+.15: print(a+k+1,f'change {x:.2f} (around {q:.2f}) bright {m[k+1]-m[k]:+.2f}')
print('mean brightness every 15:',[round(x) for x in m[::15]])
