"""S6-2 round 2 ("Subah." only), frames 0-155; copy of ../../s6door/work/build.py, only NIGHT is new. Drawings are read from ../../s6door/work/mid. S6-3 is NOT rendered here. Run from the reel folder:
  build.py frames CACHE a b [half]    renders frames a..b-1 to CACHE/%04d.png
  build.py encode CACHE OUT a b       encodes (refuses to overwrite)
Every frame = one whole still (Studio) or a prepared drawing (work/mid, made by prep.py) + the ball layer in the toss + one even push."""
import os, sys, subprocess
import numpy as np, cv2
from functools import lru_cache
cv2.setNumThreads(2)
F='board/frames/S6-'; M='video/s6door/work/mid/'; H,W=3344,1882; CUT=[0,156,261]
@lru_cache(12)
def S(n):
    im=cv2.imread(next((p for p in (M+n+'.png',F+n+'.png') if os.path.exists(p)),'none')); assert im is not None and im.shape==(H,W,3),n; return im
def pick(T,f): return [t for t in T if t[0]<=f][-1][1]
def T(s): return [(int(k),v) for k,v in (p.split(':') for p in s.split())]
# ---- S6-2, frames of the picture. h half, o round, 07 open, 06 shut
NIGHT=T('0:2-02 61:sm35 64:sm65 66:2-03 67:n33 70:n34 72:2-04 74:2-05 76:n55 78:n555 81:n56 84:2-06  '
        '108:2-08 112:2-06  122:2-07h 125:2-07o 128:2-06 129:2-07 132:2-07h 135:2-06')
def P1(f): return S(pick(NIGHT,f))
# ---- S6-3. ball: centre in still pixels, None = the still's own ball
HAND=T('0:e-rest 8:e-mid 12:e-lift 16:e-mid 19:e-rest')
DAY=T('0:3-02 24:3-02 39:3-07h 44:3-02 45:3-07 52:3-07h 55:3-02  68:3-07h 71:3-07o 74:3-02 75:3-07 79:3-07o 84:3-07h 85:3-07 87:3-07h 92:3-02  94:3-04 97:3-05 100:3-06')
PALM={'e-rest':(953.,1453.3),'e-mid':(949.,1370.),'e-lift':(944.,1289.)}      # the ball lying on the palm of each hand drawing
UP,DOWN,TOP=13.5,24.,1084.                                                              # leaves the palm at 0.45, back in it at 0.80
def ballpos(f):
    if f<UP: return PALM[pick(HAND,f)]
    a,b=PALM['e-lift'],PALM['e-rest']; r,q=np.sqrt(a[1]-TOP),np.sqrt(b[1]-TOP); n=(DOWN-UP)/(r+q); u=(f-UP)/n-r; return a[0]+(b[0]-a[0])*(f-UP)/(DOWN-UP),TOP+u*u    # one free fall curve through both palms
@lru_cache(1)
def ball(): return np.load(M+'ball.npz')
def P2(f):
    if f>=24 or f<5: return S(pick(DAY,f))
    o=S(pick(HAND,f)).copy(); x,y=ballpos(f); b=ball(); r=b['rgb'].shape[0]//2; ix,iy=int(np.floor(x)),int(np.floor(y)); mm=np.float32([[1,0,x-ix],[0,1,y-iy]])
    a=cv2.warpAffine(b['a'],mm,(2*r,2*r))[...,None]; c=cv2.warpAffine(b['rgb'],mm,(2*r,2*r),borderMode=cv2.BORDER_REPLICATE); s=(slice(iy-r,iy+r),slice(ix-r,ix+r)); o[s]=(o[s]*(1-a)+c*a).round().clip(0,255).astype(np.uint8); return o
SH=[(P1,1.04,.46,.30),(P2,1.03,.46,.36)]                                              # picture, push to, the point that stays still
def shoot(im,s,cx,cy,out=(1080,1920)):
    w=W/s; h=w*16/9; h,w=(H,H*9/16) if h>H else (h,w); k=2160/w; x0,y0=cx*(W-w),cy*(H-h)
    big=cv2.warpAffine(im,np.float32([[k,0,-x0*k],[0,k,-y0*k]]),(2160,3840),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); return cv2.resize(big,out,interpolation=cv2.INTER_AREA)
def frame(f,out=(1080,1920)):
    i=int(f>=CUT[1]); fn,z,cx,cy=SH[i]; a,b=CUT[i],CUT[i+1]; return shoot(fn(f-a),1.0007+(z-1.0007)*(f-a)/(b-1-a),cx,cy,out)
if __name__=='__main__':
    mode,C=sys.argv[1:3]
    if mode=='frames':
        os.makedirs(C,exist_ok=True); out=(540,960) if 'half' in sys.argv else (1080,1920)
        for f in range(int(sys.argv[3]),int(sys.argv[4])): cv2.imwrite(f'{C}/{f:04d}.png',frame(f,out),[cv2.IMWRITE_PNG_COMPRESSION,1])
    else:
        o,a,b=sys.argv[3],int(sys.argv[4]),int(sys.argv[5]); assert not os.path.exists(o),'never overwrite: '+o
        subprocess.run(['ffmpeg','-v','error','-threads','3','-framerate','30','-start_number',str(a),'-i',f'{C}/%04d.png','-frames:v',str(b-a),'-vf','scale=out_color_matrix=bt709:in_range=pc:out_range=tv:flags=lanczos+accurate_rnd+full_chroma_int+full_chroma_inp',
            '-c:v','libx264','-preset','slow','-crf','14','-threads','3','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',o],check=True)
