import sys
from PIL import Image
import numpy as np
x0,y0,size=map(int,sys.argv[2:5]); N=size*2
b=Image.open('FF-base-x2.png').convert('RGB').resize((3344,1882),Image.LANCZOS).crop((x0*2,y0*2,x0*2+N,y0*2+N))
B=np.asarray(b,np.float32);R=np.asarray(Image.open(sys.argv[1]),np.float32)
c=B.copy(); yy,xx=np.mgrid[0:N,0:N]; q=N//8; m=((xx//q+yy//q)%2==0); c[m]=R[m]
Image.fromarray(c.astype(np.uint8)).resize((960,960)).save(sys.argv[5])
