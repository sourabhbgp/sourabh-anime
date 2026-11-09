# register a cell onto a frame by multi-scale NCC (FFT) on a template sub-box of the cell.
# reg2.py cell frame SX0,SY0,SX1,SY1(search region in frame) S0,S1,STEP(scale cell->frame) [TX0,TY0,TX1,TY1 fractions of cell]
# prints best: ncc scale X0 Y0  (cell origin in frame coords)
import sys, numpy as np
from PIL import Image
from scipy.signal import fftconvolve
cell=Image.open(sys.argv[1]).convert('L'); fr=Image.open(sys.argv[2]).convert('L')
S=list(map(int,sys.argv[3].split(','))); s0,s1,st=map(float,sys.argv[4].split(','))
T=list(map(float,sys.argv[5].split(','))) if len(sys.argv)>5 else [0,0,1,1]
d=2.0  # work at half res of frame
reg=np.array(fr.crop(S).resize((int((S[2]-S[0])/d),int((S[3]-S[1])/d)),Image.LANCZOS)).astype(float)
def ncc(img,t):
    t=t-t.mean(); n=t.size
    num=fftconvolve(img,t[::-1,::-1],mode='valid')
    ones=np.ones_like(t)
    s1=fftconvolve(img,ones,mode='valid'); s2=fftconvolve(img*img,ones,mode='valid')
    var=s2-s1*s1/n; var[var<1e-6]=1e-6
    return num/np.sqrt(var*(t*t).sum())
best=(-2,)
for s in np.arange(s0,s1+1e-9,st):
    w,h=int(cell.width*s/d),int(cell.height*s/d)
    c=np.array(cell.resize((w,h),Image.LANCZOS)).astype(float)
    tx0,ty0,tx1,ty1=int(T[0]*w),int(T[1]*h),int(T[2]*w),int(T[3]*h)
    t=c[ty0:ty1,tx0:tx1]
    if t.shape[0]>reg.shape[0] or t.shape[1]>reg.shape[1]: continue
    r=ncc(reg,t); iy,ix=np.unravel_index(np.argmax(r),r.shape); v=r[iy,ix]
    if v>best[0]: best=(v,s,S[0]+(ix-tx0)*d,S[1]+(iy-ty0)*d)
print('%.4f %.4f %.1f %.1f'%best)
