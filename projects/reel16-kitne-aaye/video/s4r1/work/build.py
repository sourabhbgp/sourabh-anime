"""Scene 4 round 1: 525 frames, 1080x1920, 30 fps, silent. Spec ../TIMING.md. Run from the reel folder:
  build.py frames CACHE a b [half]    renders scene frames a..b-1 to CACHE/%04d.png
  build.py encode CACHE OUT a b       encodes (refuses to overwrite)
Every frame = approved stills (2x) or their in-betweens (work/mid) + mouth, eye and hand patches from the stills + one even push (camera from s2r3d)."""
import os, sys, subprocess
import numpy as np, cv2
from functools import lru_cache
cv2.setNumThreads(2)
F='board/frames/S4-'; M='video/s4r1/work/mid/'; H,W=3344,1882
CUT=[0,147,218,342,454,525]
@lru_cache(28)
def S(n):
    im=cv2.imread((M if '-' in n else F)+n+'.png'); assert im is not None and im.shape==(H,W,3),n; return im
def pick(T,f): return [t for t in T if t[0]<=f][-1][1]
@lru_cache(40)
def boxmask(b,f):                       # soft edged box, percent
    m=np.zeros((H,W),np.float32); x0,y0,x1,y1=b; m[int(y0/100*H):int(y1/100*H),int(x0/100*W):int(x1/100*W)]=1; return cv2.GaussianBlur(m,(0,0),f)
def put(o,src,b,f=3):
    x0,y0,x1,y1=[max(0,v) for v in (int(b[0]/100*W)-14,int(b[1]/100*H)-14,int(b[2]/100*W)+14,int(b[3]/100*H)+14)]
    m=boxmask(b,f)[y0:y1,x0:x1,None]; o[y0:y1,x0:x1]=(o[y0:y1,x0:x1]*(1-m)+S(src)[y0:y1,x0:x1]*m).round().astype(np.uint8); return o
@lru_cache(8)
def difmask(a,b,box):                   # where still b differs from its base a, inside a box
    d=(np.abs(S(a).astype(int)-S(b)).max(2)>6).astype(np.uint8); d=cv2.dilate(cv2.morphologyEx(d,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)),np.ones((9,9),np.uint8)); d=cv2.morphologyEx(d,cv2.MORPH_CLOSE,np.ones((25,25),np.uint8))
    return cv2.GaussianBlur(d.astype(np.float32),(0,0),1.5)*boxmask(box,2)
def hands(o,a,b,box): m=difmask(a,b,box)[...,None]; return (o*(1-m)+S(b)*m).round().astype(np.uint8)
def mouths(spec): return [(int(k),v) for k,v in (p.split(':') for p in spec.split())]
def on(f,T): return any(a<=f<b for a,b in T)

# ---- S4-1. mouths: 1a shut, 1c open, 1e round, 1f wide
M1=mouths('0:1a 12:1c 14:1a 18:1f 28:1a  58:1e 61:1f 64:1a 65:1f 69:1c 73:1a  82:1c 86:1a 88:1f 91:1a 93:1c 95:1f 97:1a 99:1c 103:1f 105:1c 109:1e 114:1a')
def P1(f):
    o=S(pick([(0,'1a'),(69,'1e'),(83,'1f'),(92,'1g')],f)).copy()
    if on(f,[(0,3),(10,16),(19,24)]): o=hands(o,'1a','1d',(56,78,90,96))
    put(o,'1a',(44.4,22.5,51.8,25.3)); e=pick([(0,'1b'),(28,'1b-1a-50'),(30,'1a'),(129,'1g-1h-50'),(131,'1h')],f)
    if e!='1a': put(o,e,(37.6,16.6,54.2,22.2))
    m=pick(M1,f); return put(o,m,(44.4,22.5,51.8,25.3)) if m!='1a' else o
# ---- S4-2. he sinks: a little on the cloth sound, the rest on his breath out; the blink runs across the cut
def P2(f):
    o=S(pick([(147,'2d'),(156,'2d-2e-12'),(160,'2d-2e-25'),(165,'2d-2e-38'),(185,'2d-2e-50'),(188,'2d-2e-65'),(191,'2d-2e-82'),(194,'2e'),(198,'2e-2f-35'),(202,'2e-2f-65'),(206,'2f'),(215,'2g')],f)).copy()
    return hands(o,'2f','2h',(50,59.5,88,72)) if on(f,[(154,159),(164,169),(184,189)]) else o
# ---- S4-3. mouths: 3h shut (3k has ticks at the mouth ends, not used), 3i open, 3j wide
M3=mouths('301:3h 302:3i 305:3h 307:3j 318:3h 322:3i 324:3j 329:3i 333:3j 335:3i 338:3j 340:3h')
def P3(f):
    o=S(pick([(218,'3b'),(220,'3a'),(226,'3a-3c-25'),(228,'3a-3c-50'),(231,'3a-3c-75'),(234,'3c'),(276,'3c-3d-35'),(279,'3c-3d-65'),(282,'3d'),(285,'3e'),(290,'3f'),(293,'3f-3g-50'),(295,'3g'),(297,'3g-3h-35'),(299,'3g-3h-65'),(301,'3h')],f)).copy()
    if f>=301:
        m=pick(M3,f)
        if m!='3h': put(o,m,(39.5,33.6,52.5,39.3))
    return hands(o,'3a','3l',(72.5,42,100,63)) if on(f,[(218,220),(278,283),(289,294)]) else o
# ---- S4-4. mouths: 4f shut (the cover), 4c open, 4d round, 4e wide
M4=mouths('342:- 347:4c 352:4e 361:4b 362:4c 365:4e 368:4b  378:4c 381:4e 384:4b 387:4e 392:4b 393:4d 395:4e 397:4b 399:4e 402:4b 404:4d 408:4b 411:-')
def P4(f):
    him=pick([(342,'4a'),(344,'4a-4b-35'),(346,'4a-4b-65'),(347,'4b'),(413,'4g'),(416,'4g-4h-50'),(418,'4h')],f); her=pick([(342,'4b'),(373,'4b-4e-35'),(375,'4b-4e-65'),(377,'4f'),(411,'4b-4e-65'),(413,'4b-4e-35'),(415,'4g')],f)
    o=S(him).copy()
    if her!='4b' or him in('4g','4h'): put(o,her,(51.2,15,101,52),2)
    m=pick(M4,f)
    if m not in('-','4b'): put(o,m,(23.6,39.4,34.6,44.4))
    return hands(o,'4h','4j',(52,70,101,87)) if on(f,[(415,418),(423,428),(436,441)]) else o
# ---- S4-5
def P5(f):
    o=S(pick([(454,'5c'),(492,'5c-5e-35'),(494,'5c-5e-65'),(496,'5e')],f))
    return hands(o,'5c','5d',(43,49,85,62)) if on(f,[(455,459),(468,473)]) else o
SH=[(P1,1.08,.47,.27),(P2,1.06,.42,.46),(P3,1.10,.45,.32),(P4,1.07,.40,.40),(P5,1.03,.52,.42)]     # picture, push to, the point that stays still
def shoot(im,s,cx,cy,out=(1080,1920)):
    w=W/s; h=w*16/9; k=2160/w; x0,y0=cx*(W-w),cy*(H-h)
    big=cv2.warpAffine(im,np.float32([[k,0,-x0*k],[0,k,-y0*k]]),(2160,3840),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); return cv2.resize(big,out,interpolation=cv2.INTER_AREA)
def frame(f,out=(1080,1920)):
    i=max(k for k in range(5) if CUT[k]<=f); fn,z,cx,cy=SH[i]; a,b=CUT[i],CUT[i+1]; return shoot(fn(f),1+(z-1)*(f-a)/(b-1-a),cx,cy,out)
if __name__=='__main__':
    mode,C=sys.argv[1:3]
    if mode=='frames':
        os.makedirs(C,exist_ok=True); out=(540,960) if 'half' in sys.argv else (1080,1920)
        for f in range(int(sys.argv[3]),int(sys.argv[4])): cv2.imwrite(f'{C}/{f:04d}.png',frame(f,out),[cv2.IMWRITE_PNG_COMPRESSION,1])
    else:
        o,a,b=sys.argv[3],int(sys.argv[4]),int(sys.argv[5]); assert not os.path.exists(o),'never overwrite: '+o
        subprocess.run(['ffmpeg','-v','error','-threads','3','-framerate','30','-start_number',str(a),'-i',f'{C}/%04d.png','-frames:v',str(b-a),'-vf','scale=out_color_matrix=bt709:in_range=pc:out_range=tv:flags=lanczos+accurate_rnd+full_chroma_int+full_chroma_inp',
            '-c:v','libx264','-preset','slow','-crf','14','-threads','3','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',o],check=True)
