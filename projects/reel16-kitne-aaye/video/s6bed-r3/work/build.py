"""S6-1 round 3, the bed (= ../../s6bed-r2/work/build.py, only his lips on "Entrance hi toh hai." are new, frames 204 to 237): 300 frames, 1080x1920, 30 fps, silent. Close on the bat, one pull back, then his face. Run from the reel folder:
  build.py frames CACHE a b [half]   |   build.py encode CACHE OUT a b (refuses to overwrite)
Words from sound/s6/cues-s6-r4.json and stems-r4, frame = seconds x 30."""
import os, sys, subprocess; sys.path.insert(0,'video/s6bed-r2/work')
import numpy as np, cv2, breath2 as breath, focus
from functools import lru_cache
cv2.setNumThreads(2); N='video/s6bed-r2/work/fixed/S6-1-'; M='video/s6bed-r2/work/mid/'; H,W=3344,1882; END=300
@lru_cache(24)
def S(n): im=cv2.imread(M+n+'.png' if os.path.exists(M+n+'.png') else N+n+'.png'); assert im is not None and im.shape==(H,W,3),n; return im
T=lambda s:[(int(k),v) for k,v in (p.split(':') for p in s.split())]
pick=lambda t,f:[x for x in t if x[0]<=f][-1][1]
HIM=T('0:02 33:09a 40:02 42:09a 44:09b 46:02 48:09a 51:02 54:09a 56:09b 61:09a 64:09b 71:09a 74:02 '            # "Yeh kisne utaara?" as r1, +18
      '130:e1 131:03 132:c1 134:c2 136:c3 138:c4 140:04 143:uh 144:05 147:06 157:k2 163:k3 166:12 '              # smile gone after her last word; to Mummy; "Khud?"
      '171:uh 172:07 175:dh 176:04 201:c4 202:c3 203:c2 204:c1 '                                          # back to the bat, still; then warm
      '205:sa 208:sb 211:sa 214:03 216:sb 219:sa 226:03 228:sa 231:sb 235:sa 238:03 '                            # "Entrance hi toh hai."
      '254:sa 257:03 258:sb 261:03 262:sb 266:03 269:sb 271:sa 273:03 275:sb 277:sa 280:03')                     # "Subah baat karta hoon."
HER=T('0:02 85:11a 91:02 94:11a 96:11b 99:11a 101:02 105:11a 109:02 111:11a 113:11b 117:02 119:11a 121:11b 125:11a 127:02  146:m1 148:m2 150:12  243:mh 244:ms 247:mh 248:12')
B=[(0,0),(3,0),(34,1),(38,1),(82,0),(95,0),(126,1),(130,1),(174,0),(188,0),(220,1),(224,1),(268,0),(281,0),(313,1)]     # her breath: up with the sound (0.10, 3.18), the later ones unheard
def br(f): (a,p),(b,q)=[(x,y) for x,y in zip(B,B[1:]) if x[0]<=f<=y[0]][0]; return p+(q-p)*(.5-.5*np.cos(np.pi*(f-a)/(b-a)))
@lru_cache(1)
def pre(): return breath.prep(S('02'))
@lru_cache(6)
def low(k): return breath.lift(S('02'),k/72,pre())[breath.Y0:breath.Y1,breath.X0:breath.X1]
@lru_cache(1)
def near(): return focus.make(S('02'))
@lru_cache(4)
def nearup(k): return breath.lift(cv2.merge([(near()*255)]*3),k/72,pre())[...,0]/255
def full(f):
    o=S(pick(HIM,f)).copy(); o[680:930,1300:1700]=S(pick(HER,f))[680:930,1300:1700]; o[breath.Y0:breath.Y1,breath.X0:breath.X1]=low(round(br(f)*72)); d=1-ss((f/30-.85)/1.25); return focus.soft(o,nearup(round(br(f)*72)),d) if d>.004 else o
# the camera, as (left, top, width) on the 1882 px still. One zoom out round one fixed point; log width runs on one smooth speed curve, never a step.
A0=(392.,1400.,858.); A1=(62.,104.,1748.)
def ss(x): x=np.clip(x,0,1); return x*x*x*(x*(6*x-15)+10)
_t=np.arange(END*4)/120.; _v=ss((_t-.45)/1.0)*(1-ss((_t-2.0)/1.75))+.035*(1-ss((_t-.3)/.9))                       # speed of the pull back: creeps from frame 0, full by 1.45, eased out by 3.75
_p=np.concatenate([[0],np.cumsum(_v)[:-1]]); _p/=_p[-1]
_q=np.concatenate([[0],np.cumsum(ss((_t-3.1)/1.6))[:-1]]); _q/=_q[-1]                                             # and out of its end the slow push toward his face, 5 %
PUSH,PX,PY=1.055,760.,760.
def cam(f):
    p,q=_p[f*4],_q[f*4]; w=A0[2]*(A1[2]/A0[2])**p; k=(w-A0[2])/(A1[2]-A0[2]); x=A0[0]+k*(A1[0]-A0[0]); y=A0[1]+k*(A1[1]-A0[1]); z=PUSH**-q; return PX+(x-PX)*z,PY+(y-PY)*z,w*z
def shoot(im,c,out=(1080,1920)):
    x0,y0,w=c; k=2160/w; big=cv2.warpAffine(im,np.float32([[k,0,-x0*k],[0,k,-y0*k]]),(2160,3840),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); return cv2.resize(big,out,interpolation=cv2.INTER_AREA)
def frame(f,out=(1080,1920)): return shoot(full(f),cam(f),out)
if __name__=='__main__':
    mode,C=sys.argv[1:3]
    if mode=='frames':
        os.makedirs(C,exist_ok=True); out=(540,960) if 'half' in sys.argv else (1080,1920)
        for f in range(int(sys.argv[3]),int(sys.argv[4])): cv2.imwrite(f'{C}/{f:04d}.png',frame(f,out),[cv2.IMWRITE_PNG_COMPRESSION,1])
    else:
        o,a,b=sys.argv[3],int(sys.argv[4]),int(sys.argv[5]); assert not os.path.exists(o),'never overwrite: '+o
        subprocess.run(['ffmpeg','-v','error','-threads','3','-framerate','30','-start_number',str(a),'-i',f'{C}/%04d.png','-frames:v',str(b-a),'-vf','scale=out_color_matrix=bt709:in_range=pc:out_range=tv:flags=lanczos+accurate_rnd+full_chroma_int+full_chroma_inp',
            '-c:v','libx264','-preset','slow','-crf','14','-threads','3','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',o],check=True)
