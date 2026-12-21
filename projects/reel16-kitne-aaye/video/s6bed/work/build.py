"""S6-1, the bed: 276 frames, 1080x1920, 30 fps, silent. Spec ../TIMING.md. Run from the reel folder:
  build.py frames CACHE a b [half]    renders frames a..b-1 to CACHE/%04d.png
  build.py encode CACHE OUT a b       encodes (refuses to overwrite)
Every frame = the fixed stills (his half from one, her half from another) + the little one's breath as one cloth layer + one even push."""
import os, sys, subprocess; sys.path.insert(0,'video/s6bed/work')
import numpy as np, cv2, breath
from functools import lru_cache
cv2.setNumThreads(2); N='video/s6bed/work/fixed/S6-1-'; M='video/s6bed/work/mid/'; H,W=3344,1882; END=276
@lru_cache(24)
def S(n): im=cv2.imread(M+n+'.png' if os.path.exists(M+n+'.png') else N+n+'.png'); assert im is not None and im.shape==(H,W,3),n; return im
T=lambda s:[(int(k),v) for k,v in (p.split(':') for p in s.split())]
pick=lambda t,f:[x for x in t if x[0]<=f][-1][1]
HIM=T('0:02 15:09a 22:02 24:09a 26:09b 28:02 30:09a 33:02 36:09a 38:09b 43:09a 46:09b 53:09a 56:02  88:e1 90:03 97:c1 100:c2 103:c3 106:c4 109:04  114:uh 116:05 118:06 131:k2 139:k3 142:12  147:uh 148:07 151:dh 152:04 '
      '183:g1 185:g2 187:08 188:10a 190:10b 192:10a 193:08 194:10a 195:10b 199:08 202:10a 205:08 207:10a 212:08  227:10a 232:08 234:10a 236:10b 240:08 242:10a 245:08 247:10a 250:10b 256:10a 258:08')
HER=T('0:02 66:11a 72:02 75:11a 77:11b 80:11a 82:02 86:11a 90:02 92:11a 94:11b 98:02 100:11a 102:11b 106:11a 108:02  118:m1 120:m2 122:12  219:mh 220:ms 223:mh 224:12')
B=[(0,.5),(26,0),(53,0),(85,1),(88,1),(132,0),(143,0),(175,1),(178,1),(212,0),(216,0),(243,1),(246,1),(288,0)]                      # her breath: up with the sound (1.81, 4.82, 7.29), down in the quiet
def br(f): (a,p),(b,q)=[(x,y) for x,y in zip(B,B[1:]) if x[0]<=f<=y[0]][0]; return p+(q-p)*(.5-.5*np.cos(np.pi*(f-a)/(b-a)))
@lru_cache(1)
def pre(): return breath.prep(S('02'))
@lru_cache(6)
def low(k): return breath.lift(S('02'),k/72,pre())[breath.Y0:breath.Y1,breath.X0:breath.X1]
def full(f):
    o=S(pick(HIM,f)).copy(); o[680:930,1300:1700]=S(pick(HER,f))[680:930,1300:1700]; o[breath.Y0:breath.Y1,breath.X0:breath.X1]=low(round(br(f)*72)); return o
def shoot(im,s,cx,cy,out=(1080,1920)):
    w=W/s; h=w*16/9; h,w=(H,H*9/16) if h>H else (h,w); k=2160/w; x0,y0=cx*(W-w),cy*(H-h)
    big=cv2.warpAffine(im,np.float32([[k,0,-x0*k],[0,k,-y0*k]]),(2160,3840),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); return cv2.resize(big,out,interpolation=cv2.INTER_AREA)
def frame(f,out=(1080,1920)): return shoot(full(f),1.0007+(1.08-1.0007)*f/(END-1),.46,.40,out)
if __name__=='__main__':
    mode,C=sys.argv[1:3]
    if mode=='frames':
        os.makedirs(C,exist_ok=True); out=(540,960) if 'half' in sys.argv else (1080,1920)
        for f in range(int(sys.argv[3]),int(sys.argv[4])): cv2.imwrite(f'{C}/{f:04d}.png',frame(f,out),[cv2.IMWRITE_PNG_COMPRESSION,1])
    else:
        o,a,b=sys.argv[3],int(sys.argv[4]),int(sys.argv[5]); assert not os.path.exists(o),'never overwrite: '+o
        subprocess.run(['ffmpeg','-v','error','-threads','3','-framerate','30','-start_number',str(a),'-i',f'{C}/%04d.png','-frames:v',str(b-a),'-vf','scale=out_color_matrix=bt709:in_range=pc:out_range=tv:flags=lanczos+accurate_rnd+full_chroma_int+full_chroma_inp',
            '-c:v','libx264','-preset','slow','-crf','14','-threads','3','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',o],check=True)
