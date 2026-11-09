# fine registration at full res around a given guess, on a frame-coords box (static-ish) 
import sys, numpy as np
from PIL import Image
cell=Image.open(sys.argv[1]).convert('L'); fr=np.array(Image.open(sys.argv[2]).convert('L')).astype(float)
s0,X0,Y0=map(float,sys.argv[3].split(',')); bx=list(map(int,sys.argv[4].split(',')))
best=(-2,)
A=fr[bx[1]:bx[3],bx[0]:bx[2]]; A=A-A.mean()
for s in np.arange(s0-0.02,s0+0.0201,0.0025):
    c=np.array(cell.resize((round(cell.width*s),round(cell.height*s)),Image.LANCZOS)).astype(float)
    for dx in range(-10,11):
        for dy in range(-10,11):
            x=round(X0)+dx; y=round(Y0)+dy
            # frame px (u,v) -> cell px (u-x, v-y)
            B=c[bx[1]-y:bx[3]-y, bx[0]-x:bx[2]-x]
            if B.shape!=A.shape: continue
            B=B-B.mean(); v=(A*B).sum()/np.sqrt((A*A).sum()*(B*B).sum())
            if v>best[0]: best=(v,s,x,y)
print('%.4f %.4f %d %d'%best)
