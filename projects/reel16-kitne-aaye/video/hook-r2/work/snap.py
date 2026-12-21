"""snap.py CACHE a b [half] : SNAP, frames a..b-1 of the hook (130 frames, 30 fps). Run from the reel folder.
0 to 41 = scene 5's own first shot (its frame + 3), cropped in; 42 to 129 = her face (her.py)."""
import sys,os; sys.path[:0]=['video/s5r2/work','video/hook-r2/work']
import numpy as np,cv2,build as S5,her
N,CUT=130,42; H2=her.H*2; W2=her.Wd*2
pick=lambda T,f:[v for t,v in T if t<=f][-1]
FEAT=[(42,1)]+[(66+i,1+(i+1)/9) for i in range(8)]+[(74,2),(95,2.2),(97,2.4),(99,2.65),(101,2.85),(103,3)]      # the smile goes on "Padh raha hoon!", then the eyes go down
ARM=[(42,'n1-a'),(102,'q1-b'),(105,'m-b'),(108,'q3-b'),(112,'n3-a')]                                  # the ball sinks
def shoot(im,s,x0,y0,out):                                                                          # x0,y0 = share of the free room
    h,w=im.shape[:2]; cw=w/s; ch=cw*16/9; k=2160/cw; a,b=x0*(w-cw),y0*(h-ch)
    big=cv2.warpAffine(im,np.float32([[k,0,-a*k],[0,k,-b*k]]),(2160,3840),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); return cv2.resize(big,out,interpolation=cv2.INTER_AREA)
def frame(f,out=(1080,1920)):
    if f<CUT: return shoot(S5.P1(f+3),1.30+.03*f/CUT,.68,.41,out)
    t=(f-CUT)/(N-1-CUT); return shoot(her.still(pick(FEAT,f),pick(ARM,f)).round().astype(np.uint8),1.002+.05*t,.42,.42,out)
if __name__=='__main__':
    C=sys.argv[1]; os.makedirs(C,exist_ok=True); out=(540,960) if 'half' in sys.argv else (1080,1920)
    for f in range(int(sys.argv[2]),int(sys.argv[3])): cv2.imwrite(f'{C}/{f:04d}.png',frame(f,out),[cv2.IMWRITE_PNG_COMPRESSION,1])
