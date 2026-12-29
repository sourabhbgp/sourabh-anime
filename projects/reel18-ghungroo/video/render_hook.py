"""Finished hook "Is umar mein". python render_hook.py <version> [frames a,b,c]   (.venv-parler python, 4 processes)
Frames are lossless PNG in FRAMES; sound = sound/hook-v5/hook-v5-r3.wav, unchanged. 30 fps, 570 frames."""
import sys,os,subprocess,numpy as np,cv2
from functools import lru_cache
from multiprocessing import Pool
from pathlib import Path
from parts import *
cv2.setNumThreads(1)
W,H,FPS,N=1080,1920,30,570
FRAMES=Path(os.environ.get('HOOK_FRAMES','/tmp/hook-frames'))
WAV=R/'sound/hook-v5/hook-v5-r3.wav'
C,B,D,E=80,110,298,387                       # first frame of each shot (A = 0)
DIP=(292,298,304)                             # B2 to D: through the wall's dark mauve, so two faces never overlap
DIS=(386,395)                                 # D to E: soft dissolve
def pick(tab,f):
    v=tab[0][1]
    for a,x in tab:
        if f>=a:v=x
    return v
# ---- shot tables: (from frame, drawing)
A_MUM=[(0,1),(8,2),(11,3),(14,4),(16,5),(18,6),(20,7),(31,8),(36,9),(39,10),(42,11),(46,12),(54,13),(56,14),(58,15)]
A_DOOR=[(0,'shut'),(27,'d1'),(30,'d2'),(33,'open')]
A_BOYS=[(0,None),(27,'1-d1'),(30,'1-d2'),(33,'1'),(38,'2'),(46,'3'),(57,'2'),(59,'small'),(62,'2'),(66,'wide'),(77,'small')]
C_M=[(80,''),(82,'small'),(87,''),(90,'wide'),(94,'small'),(96,'wide'),(103,'small'),(106,'round'),(109,'')]
B_F=[(110,'H1-B1'),(137,'H1-B1-2a'),(140,'H1-B1-2b'),(143,'H1-B2'),(187,'H1-B2-3'),(190,'H1-B3-blink-half'),(192,'H1-B3-blink-shut'),
 (195,'H1-B3-blink-half'),(197,'H1-B3'),(201,'H1-B3-m-round'),(220,'H1-B3'),(224,'H1-B3-m-small'),(233,'H1-B3'),(238,'H1-B3-m-wide'),
 (245,'H1-B3'),(247,'H1-B3-m-wide'),(258,'H1-B3'),(261,'H1-B3-m-wide'),(266,'H1-B3'),(268,'H1-B3-m-small'),(273,'H1-B3')]
D_HEM=[(298,'0'),(308,'half'),(319,'fall')]
D_DOOR=[(298,'open'),(367,'q1'),(371,'half'),(376,'q3'),(381,'shut')]
WALK=(319,364)
E_F=[(386,'H1-E1'),(412,'H1-E1-2a'),(416,'H1-E1-2b'),(420,'H1-E1-2c'),(424,'H1-E1-2d'),(428,'H1-E2'),
 (497,'H1-E2-blink-half'),(500,'H1-E2-blink-shut'),(504,'H1-E2-blink-half'),(507,'H1-E2')]
TEAR=(513,519,558)                            # drop shows, starts to run, stops
G=lru_cache(None)
full=G(lambda n:rd(n)[...,:3]); lay=G(lambda n:rd(n)); dl=G(lambda n:rd(n,L))
fall=G(hem_fall); bpass=G(boys_pass); mouthed=G(boys_mouth)
@lru_cache(4)
def a_still(m,d,b):
    im=full(f'H1-A-plate-{d}')
    if b: im=over(im,mouthed(b) if b in('small','wide') else lay(f'H1-A-boys-{b}'))
    return over(im,lay(f'H1-A-mummy-{m:02d}'))
@lru_cache(4)
def c_still(m,fr2):
    im=full('H1-C2'+('-'+m if m else ''))
    if fr2: im=im.copy();im[411:699,534:802]=full('H1-C2-friend2')[411:699,534:802]
    return im
def d_still(f):
    h=pick(D_HEM,f);im=fall() if h=='fall' else dl('hem-'+h)[...,:3];d=pick(D_DOOR,f)
    im=over(im,dl('door-'+d))
    if d=='open' and f<WALK[1]:
        k=f-WALK[0]
        if k<0: b,dx=dl('boys-1'),0.
        else:
            u=(k+1)/(WALK[1]-WALK[0]);x=-218*(u*u*1.6 if u<.3 else .144+(u-.3)*.856/.7)
            step=(k//6)%2
            b,dx=(dl('boys-2'),x-11) if step==0 else (bpass(),x)
        im=over(im,b,dx,0,dl('opening-mask').astype(np.float32).reshape(1672,941,-1)[...,0]/255)
    return im
@lru_cache(None)
def tear_parts():
    e=full('H1-E2').astype(np.float32);t=full('H1-E2-tear3').astype(np.float32)-e
    drop=np.zeros_like(t);drop[626:652,536:562]=t[626:652,536:562]
    trail=np.zeros_like(t);trail[560:627,530:560]=t[560:627,530:560];return drop,trail
def e_still(f):
    im=full(pick(E_F,f))
    if f<TEAR[0]:return im
    drop,trail=tear_parts();u=np.clip((f-TEAR[1])/(TEAR[2]-TEAR[1]),0,1);u=u*u*(3-2*u)
    y=567+(638-567)*u;op=np.clip((f-TEAR[0]+1)/6,0,1)
    d=cv2.warpAffine(drop,np.float32([[1,0,-8*(1-u)],[0,1,y-638]]),(941,1672))
    r=np.clip((y-4-np.arange(1672,dtype=np.float32))/6,0,1)[:,None,None]
    return np.clip(im+(d+trail*r)*op+.5,0,255).astype(np.uint8)
def shoot(im,z,cx,cy):
    "window of the still: z = zoom over the full frame, focus point stays where it is"
    s=max(W/941,H/1672)*z;w,h=W/s,H/s;x0=(cx*(1-1/z)) if z>1 else 0;y0=(cy*(1-1/z)) if z>1 else 0
    x0=min(max(x0,0),941-w);y0=min(max(y0,0),1672-h)
    M=np.float32([[s,0,-x0*s+(s-1)/2],[0,s,-y0*s+(s-1)/2]])
    o=cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REPLICATE)
    if z>1.15:
        k=min(.55,(z-1.15)*1.2);o=cv2.addWeighted(o,1+k,cv2.GaussianBlur(o,(0,0),1.6),-k,0)
    return o
lin=lambda f,a,b,z:1+(z-1)*np.clip((f-a)/(b-a),0,1)
def e_zoom(f):
    from scipy.interpolate import PchipInterpolator as Pc
    return float(941/np.exp(Pc([386,424,536,569],np.log([520.,532.,918.,941.]))(f)))
@lru_cache(None)
def wm():
    w=cv2.imread(str(R.parent.parent/'brand/watermark/watermark.png'),-1);w=cv2.resize(w,None,fx=.48,fy=.48,interpolation=cv2.INTER_AREA)
    w=w.copy();w[...,3]=(w[...,3]*.62).astype(np.uint8);return w
def mark(o,cx,cy):
    w=wm();h,k=w.shape[:2];y,x=cy-h//2,cx-k//2;o[y:y+h,x:x+k]=over(o[y:y+h,x:x+k],w);return o
def sh_D(f): return mark(shoot(d_still(f),lin(f,D,DIS[1],1.045),380,900),690,300)
def sh_E(f): return shoot(e_still(f),e_zoom(f),470,1672)
def frame(f):
    if f<C: return mark(shoot(a_still(pick(A_MUM,f),pick(A_DOOR,f),pick(A_BOYS,f)),lin(f,0,C,1.04),470,760),345,275)
    if f<B: return shoot(c_still(pick(C_M,f),f>=95),lin(f,C,B,1.04),330,640)
    if f<D:
        o=shoot(full(pick(B_F,f)),lin(f,B,D,1.06),450,680)
        return dip(o,(f-DIP[0]+1)/(DIP[1]-DIP[0])) if f>=DIP[0] else o
    if f<DIS[0]:
        o=sh_D(f);return dip(o,1-(f-DIP[1]+1)/(DIP[2]-DIP[1])) if f<DIP[2] else o
    if f<DIS[1]:
        a=(f-DIS[0]+1)/(DIS[1]-DIS[0]+1);a=a*a*(3-2*a);return cv2.addWeighted(sh_D(f),1-a,sh_E(f),a,0)
    return sh_E(f)
MAUVE=np.array([74,52,70],np.float32)
def dip(o,a): a=min(max(a,0),1);return np.clip(o*(1-a)+MAUVE*a+.5,0,255).astype(np.uint8)
def job(f): cv2.imwrite(str(FRAMES/f'{f:04d}.png'),frame(f),[cv2.IMWRITE_PNG_COMPRESSION,1])
if __name__=='__main__':
    FRAMES.mkdir(parents=True,exist_ok=True);v=sys.argv[1]
    if len(sys.argv)>2: [job(int(x)) for x in sys.argv[2].split(',')];sys.exit()
    out=R/f'video/Ghungroo hook {v}.mp4';assert not out.exists(),'never overwrite: use a new version name'
    with Pool(4) as p: p.map(job,range(int(os.environ.get('HOOK_FROM',0)),N),chunksize=12)  # HOOK_FROM: keep earlier frames already in FRAMES
    subprocess.run(['ffmpeg','-v','error','-n','-framerate','30','-i',str(FRAMES/'%04d.png'),'-i',str(WAV),'-map','0:v','-map','1:a',
     '-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','slow','-crf','14','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv',
     '-c:a','aac','-b:a','320k','-movflags','+faststart',str(out)],check=True);print(out)
