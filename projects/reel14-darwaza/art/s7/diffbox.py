import sys
from PIL import Image
import numpy as np
def diffbox(a,b,thr=40):
    A=np.asarray(Image.open(a).convert('L').resize((941,1672)),float); B=np.asarray(Image.open(b).convert('L').resize((941,1672)),float)
    d=np.abs(A-B)>thr
    r=np.where(d.sum(1)>8)[0]; c=np.where(d.sum(0)>8)[0]
    print(b.split('/')[-1], 'changed %.1f%%'%(100*d.mean()), 'rows',(r.min(),r.max()) if len(r) else None,'cols',(c.min(),c.max()) if len(c) else None)
for i in range(1,len(sys.argv),2): diffbox(sys.argv[i],sys.argv[i+1])
