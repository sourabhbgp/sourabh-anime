"""Scene 5 round 3 (with the push): 612 frames, 1080x1920, 30 fps, silent. Spec ../../../director/PLAN-S5-PUSH.md. Run from the reel folder:
  build.py frames CACHE a b [half]    renders scene frames a..b-1 to CACHE/%04d.png
  build.py encode CACHE OUT a b       encodes (refuses to overwrite)
A 0-68 and C 102-134 = the hook's own frames (hook.py). B, D, E = new pictures (work/mid, made by prep.py). F, G 306-611 = the old scene's frames 201-506, by its own code."""
import os, sys, subprocess
sys.path[:0]=['video/s5r2/work']
import numpy as np, cv2, importlib.util
from functools import lru_cache
cv2.setNumThreads(2)
q=importlib.util.spec_from_file_location('old','video/s5r2/work/build.py'); old=importlib.util.module_from_spec(q); q.loader.exec_module(old)
M=os.environ.get('S5MID','video/s5r3/work/mid')+'/'; H,W=old.H,old.W; T,pick,shoot=old.T,old.pick,old.shoot
CUT=[0,69,102,135,231,306,612]; BACK=105
@lru_cache(24)
def S(n):
    im=cv2.imread(M+n+'.png'); im=im if im is not None or n!='d-n3b' else cv2.imread(M+'d-n3.png'); assert im is not None and im.shape==(H,W,3),M+n; return im
# B: he hears it. Thud 70, clang 73.5
POSEB=T('69:n1-half 72:n1-shut 76:n1-wide')
# D: her on the floor, up, away; he does not turn. Rustle 156, breath out 190-220
POSED=T('135:d-n2 147:d-n2e 149:d-n2u 156:d-n3 162:d-n3b 165:d-4 174:d-4s 177:d-w2 181:d-w3 185:d-w4 189:d-6 190:d-k10 193:d-k30 197:d-k50 201:d-k70 205:d-k85 209:d-k95 212:d-7 213:d-li30 215:d-li60 217:d-li85 219:d-9')
# E: the fingers close on the last grain, then only his eyes lift
POSEE=T('231:e-open 246:e-shut 285:e-half 287:e-up')
SH={1:(POSEB,1.02,.42,.30),3:(POSED,1.04,.60,.42),4:(POSEE,1.03,.50,.55)}
def frame(f,out=(1080,1920)):
    if f>=306: return old.frame(f-BACK,out)
    i=max(k for k in range(6) if CUT[k]<=f)
    if i in (0,2):
        import hook; im=hook.frame(f); return im if out==(1080,1920) else cv2.resize(im,out,interpolation=cv2.INTER_AREA)
    P,z,cx,cy=SH[i]; a,b=CUT[i],CUT[i+1]; return shoot(S(pick(P,f)),1.0007+(z-1.0007)*(f-a)/(b-1-a),cx,cy,out)
if __name__=='__main__':
    mode,C=sys.argv[1:3]
    if mode=='frames':
        os.makedirs(C,exist_ok=True); out=(540,960) if 'half' in sys.argv else (1080,1920)
        for f in range(int(sys.argv[3]),int(sys.argv[4])): cv2.imwrite(f'{C}/{f:04d}.png',frame(f,out),[cv2.IMWRITE_PNG_COMPRESSION,1])
    else:
        o,a,b=sys.argv[3],int(sys.argv[4]),int(sys.argv[5]); assert not os.path.exists(o),'never overwrite: '+o
        subprocess.run(['ffmpeg','-v','error','-threads','3','-framerate','30','-start_number',str(a),'-i',f'{C}/%04d.png','-frames:v',str(b-a),'-vf','scale=out_color_matrix=bt709:in_range=pc:out_range=tv:flags=lanczos+accurate_rnd+full_chroma_int+full_chroma_inp',
            '-c:v','libx264','-preset','slow','-crf','14','-threads','3','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',o],check=True)
