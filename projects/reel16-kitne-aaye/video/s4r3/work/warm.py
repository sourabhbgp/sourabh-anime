"""S4-5: the window takes the evening of S4-4 (code only: one fixed gain per height inside the window, Mummy's head left out; the same for every frame).
Sky of S4-4 against S4-5 measured at the same heights: red 1.10 to 1.15, green 1.07 to 1.10 higher near the horizon."""
import cv2, numpy as np
H,W=3344,1882
def gain():
    p=lambda x,y:((x-800)*1.6025+600,y*2.1228); m=np.zeros((H,W),np.float32); cv2.fillPoly(m,[np.int32([p(813,-9),p(1527,-9),p(1525,490),p(826,490)])],1.); m=cv2.GaussianBlur(m,(0,0),2)
    e=np.zeros((H,W),np.float32); cv2.ellipse(e,(1225,955),(205,240),0,0,360,1.,-1); m*=1-cv2.GaussianBlur(e,(0,0),14)
    y=np.arange(H)/H; r=np.interp(y,[0,.10,.20,.225,.31],[1.05,1.10,1.20,1.17,1.10]); g=np.interp(y,[0,.10,.20,.225,.31],[1.03,1.055,1.10,1.075,1.04]); b=np.interp(y,[0,.10,.20,.31],[1.,.995,.96,.94])
    return 1+m[...,None]*(np.stack([b,g,r],1)[:,None]-1).astype(np.float32)
_g=None
def warm(im):
    global _g
    if _g is None: _g=gain()
    n=1100; o=im.copy(); o[:n]=(im[:n]*_g[:n]).clip(0,255).round().astype(np.uint8); return o
if __name__=='__main__':
    import sys; r=lambda i:cv2.resize(i,(620,1102),interpolation=cv2.INTER_AREA)[:560]; q=[cv2.imread(f'board/frames/S4-{n}.png') for n in ('4h','5c','5e')]; cv2.imwrite(sys.argv[1],np.hstack([r(q[0]),r(q[1]),r(warm(q[1])),r(warm(q[2]))]))
