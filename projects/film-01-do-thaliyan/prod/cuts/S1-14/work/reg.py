import sys, numpy as np
from PIL import Image
def g(p): return np.asarray(Image.open(p).convert('L'),np.float32)
def shift(a,b):
    # returns (dx,dy) such that b shifted by it matches a ; subpixel via parabolic peak
    A=np.fft.fft2(a-a.mean()); B=np.fft.fft2(b-b.mean())
    R=A*np.conj(B); R/=np.abs(R)+1e-6
    r=np.fft.ifft2(R).real
    y,x=np.unravel_index(r.argmax(),r.shape)
    def sub(v,i,n):
        l,c,rr=v[(i-1)%n],v[i],v[(i+1)%n]; d=(l-rr)/(2*(l-2*c+rr)+1e-9); return d
    dy=y+sub(r[:,x],y,r.shape[0]); dx=x+sub(r[y,:],x,r.shape[1])
    if dy>r.shape[0]/2: dy-=r.shape[0]
    if dx>r.shape[1]/2: dx-=r.shape[1]
    return round(float(dx),2),round(float(dy),2),round(float(r.max()),2)
if __name__=='__main__':
    m=g('SIDE-N.png')
    blocks={'tree':(0,150,400,550),'matL':(130,620,650,900),'door':(1400,100,1670,900),'wallTop':(760,20,1060,300),'house':(150,330,420,520),'bulb':(1040,0,1200,160)}
    for n in sys.argv[1:]:
        a=g(n); print(n,a.shape)
        for k,(x0,y0,x1,y1) in blocks.items():
            print('  ',k,shift(m[y0:y1,x0:x1],a[y0:y1,x0:x1]))
