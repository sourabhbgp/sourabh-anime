"""Round 2: build.py with a window 1.2 times tighter (1.5 to 84.8 across, 4 to 87.3 down) and a calmer hem (each step two frames, 0.6 to 1.6 px on screen). frames CACHE a b"""
import sys,os; sys.path.insert(0,'video/s6floor/work'); import build,cv2,numpy as np
from build import W,H,N
Z,X0,Y0=1.2,1.5,4.
class Set2(build.Set):
    def __init__(s):
        super().__init__(); r=np.random.default_rng(11); n=N//2; z=r.uniform(.5,1,n)*np.where(np.arange(n)%2,1,-1); z[[25,30,34]]*=-.4; z=np.repeat(z,2)
        f=np.repeat(np.arange(n)*2,2); s.sh=z*(.6+1.0*np.clip((f-42)/34,0,1))/Z/(.8+1.2*(np.arange(N)-42)/35+1e-9)
def frame(s,f):
    p=1.0007+.0293*f/(N-1); w=W/Z/p; k=2160/w; x0=(46-(46-X0)/p)/100*W; y0=(64-(64-Y0)/p)/100*H
    return cv2.resize(cv2.warpAffine(s.full(f),np.float32([[k,0,-x0*k],[0,k,-y0*k]]),(2160,3840),flags=cv2.INTER_CUBIC),(1080,1920),interpolation=cv2.INTER_AREA)
if __name__=='__main__':
    C=sys.argv[2]; os.makedirs(C,exist_ok=True); s=Set2()
    for f in range(int(sys.argv[3]),int(sys.argv[4])): cv2.imwrite(f'{C}/{f:04d}.png',frame(s,f),[cv2.IMWRITE_PNG_COMPRESSION,1])
