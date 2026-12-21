"""S6-3 round 5, the longer door. 1080x1920, 30 fps, silent. Run from the reel folder:
  build.py frames CACHE a b [half]   frames a..b-1 to CACHE/%04d.png
  build.py encode CACHE OUT          encodes N frames (never overwrites)
Every frame = one arm drawing + one mouth (his face from S6-3-07*) + one eye (open / half down / shut) + the ball layer when it flies + one even push. Times: timeline.py."""
import os, sys, subprocess
import numpy as np, cv2
from functools import lru_cache
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from timeline import N,HAND,MOUTH,EYE,TOSSES
cv2.setNumThreads(2); H,W=3344,1882; DIR=('video/s6door-r5/work/mid/','video/s6door/work/mid/','board/frames/S6-')
@lru_cache(24)
def S(n):
    im=next((cv2.imread(d+n+'.png') for d in DIR if os.path.exists(d+n+'.png')),None); assert im is not None and im.shape==(H,W,3),n; return im
def pick(T,f): return [v for k,v in T if k<=f][-1]
MB=(slice(835,990),slice(575,725)); EB=(slice(740,870),slice(630,750))                  # the mouth and the eye, nothing else, on the same pixels in every drawing
MOUTHS={'h':'3-07h','o':'3-07o','W':'3-07'}; EYES={'half':'eye-h','shut':'eye-c'}
PALM={'e-rest':(953.,1453.3),'e-mid':(949.,1370.),'e-lift':(944.,1289.)}
def ballpos(f,t):
    up,down,a,top=t['up'],t['down'],PALM[t['from']],t['top']
    if f<up or f>=down: return PALM[pick(HAND,f)]
    b=PALM['e-rest']; r,q=np.sqrt(a[1]-top),np.sqrt(b[1]-top); n=(down-up)/(r+q); u=(f-up)/n-r; return a[0]+(b[0]-a[0])*(f-up)/(down-up),top+u*u
@lru_cache(1)
def ball(): return np.load(DIR[1]+'ball.npz')
def still(f):
    h=pick(HAND,f); o=S(h).copy(); m,e=pick(MOUTH,f),pick(EYE,f)
    for v,B,D in ((m,MB,MOUTHS),(e,EB,EYES)):
        if v in D: p=S(D[v])[B]; d=np.abs(p.astype(int)-S('3-02')[B]).max(2)>0; o[B][d]=p[d]
    if h.startswith('e-'):
        x,y=ballpos(f,next(t for t in TOSSES if t['start']<=f<t['end'])); b=ball(); r=b['rgb'].shape[0]//2; ix,iy=int(np.floor(x)),int(np.floor(y)); mm=np.float32([[1,0,x-ix],[0,1,y-iy]])
        a=cv2.warpAffine(b['a'],mm,(2*r,2*r))[...,None]; c=cv2.warpAffine(b['rgb'],mm,(2*r,2*r),borderMode=cv2.BORDER_REPLICATE); s=(slice(iy-r,iy+r),slice(ix-r,ix+r)); o[s]=(o[s]*(1-a)+c*a).round().clip(0,255).astype(np.uint8)
    return o
def shoot(im,s,cx,cy,out):
    w=W/s; h=w*16/9; h,w=(H,H*9/16) if h>H else (h,w); k=2160/w; x0,y0=cx*(W-w),cy*(H-h)
    big=cv2.warpAffine(im,np.float32([[k,0,-x0*k],[0,k,-y0*k]]),(2160,3840),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); return cv2.resize(big,out,interpolation=cv2.INTER_AREA)
def frame(f,out=(1080,1920)): return shoot(still(f),1.0007+(1.0007*(1+.03*N/105)-1.0007)*f/(N-1),.46,.36,out)      # the same speed of push as round 1
if __name__=='__main__':
    mode,C=sys.argv[1:3]
    if mode=='frames':
        os.makedirs(C,exist_ok=True); out=(540,960) if 'half' in sys.argv else (1080,1920)
        for f in range(int(sys.argv[3]),min(N,int(sys.argv[4]))): cv2.imwrite(f'{C}/{f:04d}.png',frame(f,out),[cv2.IMWRITE_PNG_COMPRESSION,1])
    else:
        o=sys.argv[3]; assert not os.path.exists(o),'never overwrite: '+o
        subprocess.run(['ffmpeg','-v','error','-threads','4','-framerate','30','-i',f'{C}/%04d.png','-frames:v',str(N),'-vf','scale=out_color_matrix=bt709:in_range=pc:out_range=tv:flags=lanczos+accurate_rnd+full_chroma_int+full_chroma_inp','-c:v','libx264','-preset','slow','-crf','14','-threads','4','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',o],check=True)
