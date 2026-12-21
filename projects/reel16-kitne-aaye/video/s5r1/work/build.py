"""Scene 5 round 1: 507 frames, 1080x1920, 30 fps, silent. Spec ../TIMING.md. Run from the reel folder:
  build.py frames CACHE a b [half]    renders scene frames a..b-1 to CACHE/%04d.png
  build.py encode CACHE OUT a b       encodes (refuses to overwrite)
Every frame = approved stills (2x) or their in-betweens (work/mid) + mouth and lid patches + one even push."""
import os, sys, subprocess
import numpy as np, cv2
from functools import lru_cache
cv2.setNumThreads(2)
F='board/frames/S5-'; M='video/s5r1/work/mid/'; H,W=3344,1882
CUT=[0,96,201,288,507]
@lru_cache(20)
def S(n):
    p=M+n+'.png'; im=cv2.imread(p if os.path.exists(p) else F+n+'.png'); assert im is not None and im.shape==(H,W,3),n; return im
def pick(T,f): return [t for t in T if t[0]<=f][-1][1]
def T(spec): return [(int(k),v) for k,v in (p.split(':') for p in spec.split())]
@lru_cache(20)
def boxmask(b,f):
    m=np.zeros((H,W),np.float32); x0,y0,x1,y1=b; m[int(y0/100*H):int(y1/100*H),int(x0/100*W):int(x1/100*W)]=1; return cv2.GaussianBlur(m,(0,0),f)
def put(o,src,b,f=2):
    x0,y0,x1,y1=[max(0,v) for v in (int(b[0]/100*W)-12,int(b[1]/100*H)-12,int(b[2]/100*W)+12,int(b[3]/100*H)+12)]
    m=boxmask(b,f)[y0:y1,x0:x1,None]; o[y0:y1,x0:x1]=(o[y0:y1,x0:x1]*(1-m)+S(src)[y0:y1,x0:x1]*m).round().astype(np.uint8); return o
# ---- S5-1a: 1 shut smile, 2 wide, h half, 3 round
HER1=T('0:1 5:h 7:2 13:h 15:1  24:h 26:2 28:1 30:h 32:3 36:h 38:2 41:h 43:1')
POSE1=T('0:1a-1 44:v40 46:v75 47:1a-5 48:1a-4 51:1a-5 53:1a-4 60:1a-5 62:v75 65:v40 68:1a-1 88:1a-8 91:w20 93:w60 95:w85')
HIS1=T('0:- 68:1a-8h 70:1a-8o 73:1a-8h 75:1a-8o 83:1a-8h 85:1a-8o 91:-')
def P1(f):
    o=S(pick(POSE1,f)).copy(); m=pick(HER1,f); 
    if m!='1': put(o,{'h':'m1-half','2':'1a-2','3':'1a-3'}[m],(73.6,35.8,79.2,37.9))
    m=pick(HIS1,f); return o if m=='-' else put(o,m,(33.6,29.9,39.2,32.0))
# ---- S5-1b
POSE2=T('96:1b-1 105:1b-1-1b-2-50 107:1b-2 114:ga1 117:ga2 120:1b-3 135:gt1 137:1b-4 140:gt2 142:gt3 144:1b-5 146:gt5 148:gt6 150:1b-6 159:k10 162:k30 165:k50 168:k70 172:k85 176:k95 180:1b-7 183:li30 185:li60 187:li85 189:1b-9')
def P2(f): return S(pick(POSE2,f))
# ---- S5-2
def P3(f): return S(pick(T('201:2-1 232:s30 233:s68 234:2-2 240:s68 242:s30 244:2-1'),f))
# ---- S5-3
LEAN=T('288:3-01 343:3-01-3-03-35 345:3-01-3-03-70 347:3-03 388:l03 390:l12 392:l28 394:l45 396:l60 398:l75 400:l88 403:l97 406:-')
HERS=T('0:- 404:a1 406:a2 408:3-04bs 410:a3 411:b1 413:3-05s 427:r1 429:r2 431:r3 433:3-06')
REST=T('442:her-shut6 444:her-shut7 446:3-07 454:3-08 460:h1 463:3-09 466:h2 468:h3 470:h4 472:h5 474:3-09b 476:h6 478:h7 480:3-10 483:he-half 485:3-11 488:he-half 490:3-10')
HER3=T('0:- 296:h 297:2 300:h 302:2 308:h 309:w 317:h 321:2 324:w 329:h 331:-  344:h 345:2 349:h 350:2 352:h 354:w 362:2 366:h 368:-')
HIS3=T('0:- 388:h 390:o 394:h 395:- 401:h 402:o 404:h 408:o 410:h 411:- 413:h 414:o 417:w 422:o 427:h 429:-')
def P4(f):
    l=pick(LEAN,f); a=pick(HERS,f)
    if f>=442: return S(pick(REST,f))
    if a=='-': o=S(l).copy()
    else:
        o=S(a).copy()
        if l!='-': o[:,:1208]=S(l)[:,:1208]
    m=pick(HER3,f)
    if m!='-': put(o,('m3-' if f>=347 else 'm2-')+{'h':'half','w':'wide'}[m] if m!='2' else ('3-03m' if f>=347 else '3-02'),(71.2,33.75,74.6,35.35))
    m=pick(HIS3,f); return o if m=='-' else put(o,{'h':'m4-half','o':'3-04','w':'m4-wide'}[m],(28.4,40.2,33.6,42.1))
SH=[(P1,1.04,.55,.33),(P2,1.04,.55,.38),(P3,1.045,.42,.42),(P4,1.05,.38,.38)]
def shoot(im,s,cx,cy,out=(1080,1920)):
    w=W/s; h=w*16/9; h,w=(H,H*9/16) if h>H else (h,w); k=2160/w; x0,y0=cx*(W-w),cy*(H-h)
    big=cv2.warpAffine(im,np.float32([[k,0,-x0*k],[0,k,-y0*k]]),(2160,3840),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); return cv2.resize(big,out,interpolation=cv2.INTER_AREA)
def frame(f,out=(1080,1920)):
    i=max(k for k in range(4) if CUT[k]<=f); fn,z,cx,cy=SH[i]; a,b=CUT[i],CUT[i+1]; return shoot(fn(f),1.0007+(z-1.0007)*(f-a)/(b-1-a),cx,cy,out)
if __name__=='__main__':
    mode,C=sys.argv[1:3]
    if mode=='frames':
        os.makedirs(C,exist_ok=True); out=(540,960) if 'half' in sys.argv else (1080,1920)
        for f in range(int(sys.argv[3]),int(sys.argv[4])): cv2.imwrite(f'{C}/{f:04d}.png',frame(f,out),[cv2.IMWRITE_PNG_COMPRESSION,1])
    else:
        o,a,b=sys.argv[3],int(sys.argv[4]),int(sys.argv[5]); assert not os.path.exists(o),'never overwrite: '+o
        subprocess.run(['ffmpeg','-v','error','-threads','3','-framerate','30','-start_number',str(a),'-i',f'{C}/%04d.png','-frames:v',str(b-a),'-vf','scale=out_color_matrix=bt709:in_range=pc:out_range=tv:flags=lanczos+accurate_rnd+full_chroma_int+full_chroma_inp',
            '-c:v','libx264','-preset','slow','-crf','14','-threads','3','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',o],check=True)
