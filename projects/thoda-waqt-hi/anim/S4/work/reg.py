import numpy as np
from PIL import Image
def load(p): return np.asarray(Image.open(p).convert('RGB')).astype(np.float32)
def gray(a): return a@np.array([.299,.587,.114],np.float32)
def phase(a,b):
    # shift of b relative to a (subpixel via parabola)
    A=np.fft.fft2(a-a.mean()); B=np.fft.fft2(b-b.mean())
    R=A*np.conj(B); R/=np.abs(R)+1e-9; r=np.real(np.fft.ifft2(R))
    y,x=np.unravel_index(np.argmax(r),r.shape)
    def sub(c,m,n):
        p=r[(c[0]-1)%n[0],c[1]] if m==0 else r[c[0],(c[1]-1)%n[1]]
        q=r[(c[0]+1)%n[0],c[1]] if m==0 else r[c[0],(c[1]+1)%n[1]]
        o=r[c]; den=p-2*o+q
        return 0 if den==0 else 0.5*(p-q)/den
    dy=y+sub((y,x),0,r.shape); dx=x+sub((y,x),1,r.shape)
    if dy>r.shape[0]/2: dy-=r.shape[0]
    if dx>r.shape[1]/2: dx-=r.shape[1]
    return -dx,-dy   # b is shifted by (dx,dy) relative to a
def patch_shifts(a,b,boxes):
    ga,gb=gray(a),gray(b); out={}
    for n,(x0,y0,x1,y1) in boxes.items():
        out[n]=tuple(round(v,2) for v in phase(ga[y0:y1,x0:x1],gb[y0:y1,x0:x1]))+(round(float(np.abs(a[y0:y1,x0:x1]-b[y0:y1,x0:x1]).mean()),1),)
    return out
BOXES={'fan':(300,0,941,220),'curtain':(180,140,360,900),'print':(730,470,890,720),'desk':(0,1300,700,1672),'shelf':(0,190,200,690),'lamp':(20,880,240,1280),'bottle':(240,1110,330,1330),'chair':(420,1190,730,1500),'headboard':(660,840,941,1000),'winframe':(280,280,650,950),'rug':(730,1350,941,1560),'cork':(0,710,170,960)}
