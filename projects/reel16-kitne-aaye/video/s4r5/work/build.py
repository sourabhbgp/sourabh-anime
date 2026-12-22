"""Scene 4 round 5 (he stops himself): 696 frames, 1080x1920, 30 fps, silent. Table ../TIMING.md. Run from the reel folder:
  build.py frames CACHE a b [half] | build.py encode CACHE OUT a b (never overwrites)
Old pictures come from s4r3/s4r4 code, untouched. New ones: board/frames/S4-*.png and in-betweens in s4r5/work/mid."""
import os, sys, cv2, numpy as np
from functools import lru_cache
sys.path[:0]=['video/s4r5/work','video/s4r3/work']
import importlib.util as iu
def load(n,p): s=iu.spec_from_file_location(n,p); m=iu.module_from_spec(s); s.loader.exec_module(m); return m
b=load('b3','video/s4r3/work/build.py'); H,W=b.H,b.W; N='video/s4r5/work/mid/'
@lru_cache(20)
def S(n):
    p=next(q for q in (N+n+'.png',b.F+n+'.png',b.M+n+'.png') if os.path.exists(q)); im=cv2.imread(p); assert im.shape==(H,W,3),(n,im.shape); return im
b.S=S; put,pick,hands,on,mouths,shoot=b.put,b.pick,b.hands,b.on,b.mouths,b.shoot
CUT=[0,127,195,434,476,516,625,696]; MO=(37.5,36.3,48.5,40.2)
# ---- 1, 2: r4 as it is; the blink of shot 2 three frames earlier, closed over the cut
def Q1(n): f=n+20; t=f/146; c,x0,y0=.62+(.574-.62)*t,.185+.010*t,.012*t; return b.P1(n+(6 if n<33 else 20)),1/c,x0/(1-c),y0/(1-c)
def Q2(n): f=n+20; return b.P2(f if f<212 else f+3),1+.06*(f-147)/70,.42,.46
# ---- 3: the heart. One plate; eyes, brows, lips change, nothing else (the shoulder rises with the breath in)
# filled below
M3=mouths('195:- 199:3c-aa 202:- 204:3c-e 211:3c 213:-  380:3c 383:3c-aa 392:3c 395:- 411:3c-e 417:3c 421:3c-aa 424:3c-e 427:-')
M6=mouths('434:- 438:6b 443:6d-flat 449:- 452:6b 458:6d-aa 462:6d 466:6d-flat 469:6d 473:-')
M4=mouths('516:- 524:4b 526:4d 531:4e 534:4c 536:4e 539:4k 549:4c 556:4k 562:4e 567:4d 569:4e 571:4b 573:4c 575:4e 578:4d 583:4k 595:4b 598:-')
def face(o,T,f,box=None):                                     # one entry = a still or a drawn in-between; pasted only inside the face box
    n=pick(T,f); return o if n==T[0][1] and n=='3a' else put(o,n,box)
FB=(24,20,72,42)                                              # his face on the plate of 3a (eyes, brows, lips)
E3=[(195,'3b'),(197,'3a'),(228,'3a-3m-20'),(230,'3q-dry'),(232,'3m'),(241,'3m-3n-50'),(243,'3n'),(263,'3n-3o-25'),(265,'3n-3o-75'),(267,'3o'),(291,'3o-3p-35'),(293,'3o-3p-65'),(295,'3p'),(350,'3p-half'),(353,'3p-shut'),(358,'3p-3f-face-65'),(361,'3f-face')]   # eyes up 230 to 264 = 1.13 s
C3=[(195,None),(241,'3a-3c-25'),(245,'3a-3c-50'),(285,'3a-3c-25'),(291,None)]   # his shoulder: up with the breath in, down as he lets it go (3a's own lines; whole 3c has a broken collar line)
NEEDLE=[(218,221),(236,239),(254,257),(272,275),(290,293),(310,314),(330,334),(349,352),(363,366)]          # her hand (3l), apart before each click; twice without a click while she talks
def feat(o,n):                                               # eyes and brows, then lips, of a drawing made on the plate of 3a
    put(o,n,(31,20,68.5,36.3),2); return put(o,n,(37.5,36.3,50,41),2)
def Q3(f):
    o=S('3a').copy(); c=pick(C3,f)
    if c: o=hands(o,'3a',c,(0,24,50,72))
    n=pick(E3,f)
    if n!='3a': o=hands(o,'3a',n,FB) if n=='3b' else feat(o,n)
    m=pick(M3,f)
    if m!='-': put(o,m,MO)
    if on(f,NEEDLE): o=hands(o,'3a','3l',(72.5,42,100,63))
    return o,1+.10*(f-195)/238,.45,.32
def Q6(f):
    o=S('6a').copy(); m=pick(M6,f)
    if m!='-': o=hands(o,'6a',m,(48,46,68,57))
    return o,1+.04*(f-434)/41,.45,.35
E5=[(476,'3q'),(502,'3q-3p-65'),(504,'3p'),(506,'3p-3f-face-35'),(508,'3p-3f-face-65'),(510,'3f-face')]
def Q5(f): return feat(S('3a').copy(),pick(E5,f)),1.25+.04*(f-476)/39,.45,.32
HB=(51.2,15,101,52)                                           # her head
def Q4(f):
    him=pick([(516,'4a'),(521,'4a-4b-12'),(522,'4a-4b-34'),(523,'4a-4b-60'),(524,'4a-4c-82'),(525,'4a-4c-95'),(526,'4b'),(598,'4g'),(601,'4g-4h-50'),(603,'4h'),(610,'4h-half'),(612,'4h-shut'),(616,'4h-half'),(618,'4h')],f)
    her=pick([(516,'4k'),(580,'4k-4f-50'),(582,'4f'),(592,'4b-4e-65'),(594,'4b-4e-35'),(596,'4g')],f)
    o=S(him).copy(); put(o,her,HB,2); m=pick(M4,f)
    if m!='-': put(o,m,(23.6,39.4,34.6,44.4))
    if on(f,[(586,589),(594,599),(607,612)]): o=hands(o,'4h','4j',(52,70,101,87))
    return o,1+.07*(f-513)/111,.40,.40
def Q7(f): return b.P5(f-171),1+.03*(f-625)/70,.52,.42
QS=[Q1,Q2,Q3,Q6,Q5,Q4,Q7]
def frame(f,out=(1080,1920)): p,z,x,y=QS[max(k for k in range(7) if CUT[k]<=f)](f); return shoot(p,z,x,y,out)
if __name__=='__main__':
    mode,C=sys.argv[1:3]
    if mode=='frames':
        os.makedirs(C,exist_ok=True); out=(540,960) if 'half' in sys.argv else (1080,1920)
        for f in range(int(sys.argv[3]),int(sys.argv[4])): cv2.imwrite(f'{C}/{f:04d}.png',frame(f,out),[cv2.IMWRITE_PNG_COMPRESSION,1])
    else:
        o,a,z=sys.argv[3],int(sys.argv[4]),int(sys.argv[5]); assert not os.path.exists(o),o
        b.subprocess.run(['ffmpeg','-v','error','-n','-threads','3','-framerate','30','-start_number',str(a),'-i',f'{C}/%04d.png','-frames:v',str(z-a),'-vf','scale=out_color_matrix=bt709:in_range=pc:out_range=tv:flags=lanczos+accurate_rnd+full_chroma_int+full_chroma_inp','-c:v','libx264','-preset','slow','-crf','14','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',o],check=True)
