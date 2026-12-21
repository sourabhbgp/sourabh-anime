import cv2,numpy as np
from concurrent.futures import ThreadPoolExecutor
B={'S4-1':'S4-1a','S4-2':'S4-2f','S4-3':'S4-3a','S4-4':'S4-4f','S4-5':'S4-5c'}; import sys; sys.path.insert(0,'work-s4'); from notes import N
r=lambda d,k:cv2.imread(f'work-s4/out/{d}/{k}.png').astype(np.int16)
def f(k):
    b=B[k[:4]]; m=(np.abs(r('final',k)-r('final',b)).max(2)>0).astype(np.uint8); m=cv2.dilate(m,np.ones((41,41),np.uint8)); m=cv2.resize(m,(1882,3344),interpolation=cv2.INTER_NEAREST)
    d=np.abs(r('x2',k)-r('x2',b)).max(2)*(m==0); return k,int(d.max()),round(float((m==0).mean()*100))
with ThreadPoolExecutor(4) as p: R=list(p.map(f,[k for k in sorted(N) if k not in B.values()]))
print('worst change in locked area:',max(R,key=lambda t:t[1])); print([t for t in R if t[1]>2])
