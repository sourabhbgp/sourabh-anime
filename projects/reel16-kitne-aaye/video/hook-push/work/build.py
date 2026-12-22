"""The push hook, 159 frames, 1080x1920, 30 fps. build.py CACHE a b : frames a..b-1. Whole drawings from work/cel; only the ball, its shadow, the falling plate and the hand's tremble move in code. Times: sound/hook-push/cues-r7.json."""
import sys,os; sys.path[:0]=['video/s6floor/work']
import numpy as np,cv2,importlib.util
from functools import lru_cache
cv2.setNumThreads(2); C='video/hook-push/work/cel/'; W,H=941,1672
sp=importlib.util.spec_from_file_location('s6b','video/s6floor/work/build.py'); FL=importlib.util.module_from_spec(sp); sp.loader.exec_module(FL); FL.W,FL.H=W,H
FL.LIT[:]=(88,216,222); FL.SHD[:]=(70,170,178)
CC,CD,CE,CB,N=69,91,117,153,159
@lru_cache(60)
def cel(n): im=cv2.imread(C+n+'.png',-1); assert im is not None,n; return im.astype(np.float32)
pick=lambda T,f:[v for t,v in T if t<=f][-1]
# ---- shot 1: drawing | her or his mouth. "Bhaiya, chalo na, ek over!" then "Jao yahan se!"
A=[(0,'a1-a'),(2,'a15-a'),(4,'a2-a'),(6,'f1-a'),(9,'f1-a+half'),(13,'a2-a'),(16,'a15-a'),(18,'a15-a+round'),(20,'a2-a+round'),(22,'f1-a+round'),(24,'a25-a'),(26,'a3-b'),(30,'a3-b+half'),(34,'a25-a+half'),(36,'f1-a+half'),(37,'f1-a+round'),(41,'f1-a+half'),(45,'b1-a'),(48,'b2-a'),(51,'b3-a'),(53,'f2p'),(58,'b4-a'),(61,'b5-a'),(64,'f2c-r5'),(67,'b6-a')]
HIS=[(48,None),(50,'2-round'),(52,None),(60,'2-half'),(62,'2-half'),(67,'2-half')]
REL,HIT1=52.6,62.; G1=2*(1358-985)/(HIT1-REL)**2
def ball1(f):
    if f<=HIT1: t=f-REL; return 897-4.4*t,985+.5*G1*t*t
    t=f-HIT1; v=.40*G1*(HIT1-REL); return 855.6-4.5*t,1358+27*t-max(0,v*t-.5*G1*t*t)                    # comes on toward us, clear of her arm
def shade(o,x,y,r,h,k=.5):                                                                          # contact shadow: small and dark when near, wide and pale when high
    q=h/(r*6); a=k*np.exp(-2.2*q); s=1+.35*min(q,2); yy,xx=np.mgrid[0:H,0:W][0][int(y-r):int(y+r)],np.mgrid[0:H,0:W][1][int(y-r):int(y+r)]
    e=np.hypot((xx-x)/(r*1.02*s),(yy-y)/(r*.30*s)); m=1/(1+np.exp((e-.92)/.07)); o[int(y-r):int(y+r)]*=1-(a*m)[...,None]*np.float32([.72,.86,.86]); return o
def put(o,x,y,r,R,q=0.): L=np.zeros((H,W,4),np.float32); FL.put(L,FL.ball(R,r),x,y+r,1+.4*q,1-q); return o*(1-L[...,3:])+L[...,:3]
def s1(f):
    o=cel(pick(A,f)).copy()
    if f>=48:
        m=pick(HIS,f)
        if m: q=cel('2-M')[...,None]/255; o=o*(1-q)+cel(m)*q
    if f>=53: x,y=ball1(f); g=1358+27*max(0,f-HIT1); r=27+.6*max(0,f-HIT1); o=shade(o,x,g+27,27,g-y); o=put(o,x,y,r,FL.rot((.4,.2,-.9),.22*(f-REL))@FL.BASE,.10 if abs(f-HIT1)<.6 else 0)
    return o
# ---- shot 2: she lands on the cut, the plate rings at 2.44, the ball bounces at 2.73 and rolls out
GIRL=[(69,'4-c1'),(72,'4-c2'),(74,'4-under')]; PLATE=[(69,('pl1',-118)),(70,('pl1',-78)),(71,('pl1',-43)),(72,('pl1',-14)),(73,('pl1',0)),(75,('pl2',0)),(78,('pl3',0)),(81,('pl0',0))]
R0=43.; FY=1542.
def ball2(f):
    H1,H2,H3=69.,82.,87.; X=[(69,893),(82,868),(87,858)]
    if f<=H2: return np.interp(f,[69,82],[893,868]),.5*13.5*(f-H1)*(H2-f)*.95
    if f<=H3: return np.interp(f,[82,87],[868,858]),.5*13.5*(f-H2)*(H3-f)
    p=min(1,(f-H3)/6.); return 858-13*(1-(1-p)**2),0.
def s2(f):
    o=cel(pick(GIRL,f)).copy(); n,dy=pick(PLATE,f); p=cel(n); a=p[...,3:]/255; c=p[...,:3]*a
    if dy: M=np.float32([[1,0,0],[0,1,dy]]); a=cv2.warpAffine(a,M,(W,H))[...,None]; c=cv2.warpAffine(c,M,(W,H))
    o=o*(1-a)+c; x,h=ball2(f); o=shade(o,x+2,FY+R0*.86,R0,h,.55); y=FY-h; ang=.05*(845-x)/R0*20
    return put(o,x,y,R0,FL.rot((0,0,1),-(x-845)/R0)@FL.rot((0,0,1),.12)@FL.BASE,.07 if f in(82,) else 0)
# ---- shot 3: her face. The breath 3.07 to 3.47, then the lip trembles
M3=[(91,None),(92,'5-open'),(100,'5-wave'),(103,None),(105,'5-wave'),(107,None),(110,'5-wave'),(112,None),(113,'5-press')]
def s3(f):
    o=cel('5').copy(); m=pick(M3,f)
    if m: o=cel(m).copy()
    if 100<=f<103: q=cel('5-E')[...,None]/255; o=o*(1-q)+cel('5-lids')*q
    return o
# ---- shot 4: his hand trembles, the eyes go from the hand to her
rg=np.random.default_rng(16); S=rg.uniform(.55,1,60)*np.where(np.arange(60)%2,1,-1); S[rg.integers(0,60,14)]*=-.5; S2=rg.uniform(-.6,.6,60)
def s4(f):
    i=f-CE; o=cel('6-hand' if f<134 else '6' if f<136 else '6-her').copy()
    if f<122 or f>=146: q=cel('6-M')[...,None]/255; o=o*(1-q)+cel('6-mouth')*q
    u=o.copy(); hm=cel('6-hm')[...,None]/255; ring=cv2.dilate(hm[...,0],np.ones((3,3)))[...,None]; u=u*(1-ring)+cel('6-under')*ring
    M=np.float32([[1,0,1.35*S[i]],[0,1,.9*S2[i]]]); a=cv2.warpAffine(hm,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)[...,None]; h=cv2.warpAffine(cel('6'),M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); return u*(1-a)+h*a
def cam(im,z,cx,cy,out=(1080,1920)):                                                                # push of z about (cx,cy) in 0..1
    w=W/z; k=2160/w; x0=(W-w)*cx; h=w*16/9; y0=(H-h)*cy; big=cv2.warpAffine(im.clip(0,255),np.float32([[k,0,-x0*k+(k-1)/2],[0,k,-y0*k+(k-1)/2]]),(2160,3840),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); return cv2.resize(big,out,interpolation=cv2.INTER_AREA)
e=lambda p:p*p*(3-2*p)
def frame(f):
    if f>=CB: return np.full((1920,1080,3),(8,5,5),np.uint8)
    if f<CC: im=cam(s1(f),1.001,.5,.5)
    elif f<CD: im=cam(s2(f),1.001,.5,.5)
    elif f<CE: im=cam(s3(f),1.003+.052*e((f-CD+3)/(CE-CD+5)),.5,.52)
    else: im=cam(s4(f),1.003+.016*(f-CE)/36,.5,.45)
    return im.clip(0,255).round().astype(np.uint8)
if __name__=='__main__':
    D=sys.argv[1]; os.makedirs(D,exist_ok=True)
    for f in range(int(sys.argv[2]),int(sys.argv[3])): cv2.imwrite(f'{D}/{f:04d}.png',frame(f),[cv2.IMWRITE_PNG_COMPRESSION,1])
