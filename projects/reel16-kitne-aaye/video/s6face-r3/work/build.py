"""S6-4a round 3 = round 2 (r2.py, a frozen copy) with two changes, nothing else. Run from the reel folder, same commands as r2.
B1 frames 70 to 77: the smile leaves over eight real in-between drawings: skin plate (no mouth, moustache, folds) > mouth drawn from its two outlines > moustache on its own way > nose. Folds of the smile move along and grow pale.
C4 frames 83 to 119: his two forehead lines stay."""
import sys,numpy as np,cv2; sys.path.insert(0,'video/s6face-r3/work'); import r2 as A
from functools import lru_cache
from scipy.interpolate import PchipInterpolator
pt,ss,BW,BH,BX,BY=A.pt,A.ss,A.BW,A.BH,A.BX,A.BY
arr=lambda P:np.float64(P)
def poly(P,fe=0.):                                                 # source px -> soft mask on the box
    m=np.zeros((BH,BW),np.float32); cv2.fillPoly(m,[np.int32(arr(pt(P))*16)],1,cv2.LINE_8,4); return cv2.GaussianBlur(m,(0,0),fe)[...,None] if fe else m[...,None]
NOSE_P={2:[(655,520),(645,533),(641,546),(644,556),(650,564),(659,569),(675,569.5),(690,572.5),(708,574.5),(724,572),(734,565),(741,557),(747,546),(744,533),(735,520)],
        3:[(655,520),(647,533),(643,548),(646,558),(652,566),(661,571),(676,571.5),(690,573.5),(706,574.5),(722,573),(732,566.5),(739,558),(745,547),(742,533),(735,520)]}
MOUST_P={2:[(566,604),(566,584),(569,575),(576,568.5),(584,565),(597,562),(612,561),(640,561),(655,564),(700,570),(735,560),(748,553),(757,552.5),(765,558),(771,570),(772,580),(766,592),(747,598.5),(736,604),(727,608),(712,608),(704,602),(697,606.5),(685,611),(665,612.5),(640,612),(620,609),(609,607.5),(597,602.5),(586,599.5),(580,604)],
         3:[(596,645),(585,636),(585,610),(597,592),(620,583),(640,571),(655,566),(700,570),(727,566),(742,571),(757,588),(764,612),(756,630),(746,628),(733,617),(722,614),(712,614.5),(690,616),(676,619),(655,625),(636,633),(615,640),(606,645)]}
MOUTH_P={2:[(580,597),(586,599.5),(597,602.5),(609,607.5),(620,609),(640,612),(665,612.5),(685,611),(697,606.5),(704,602),(712,608),(727,608),(736,604),(747,598),(752,594),(744,612),(730,630),(705,644),(680,645),(655,644),(630,634),(605,618),(586,604)],
         3:[(632,653),(634,644),(645,634),(660,625),(680,620.5),(715,617.5),(724,622),(733,646),(700,650),(660,653)]}
FOLD_P=[[(525,555),(556,555),(556,630),(525,630)],[(556,612),(556,585),(560,574),(572,562),(590,553),(616,545),(616,554),(592,565),(577,570.8),(567.5,579),(563.7,590),(566,606)],[(743,540),(752,541),(768,555),(774,572),(772,582),(769.3,574),(767,564),(758,554),(748,550.5)],[(774,555),(783,555),(778.5,588),(772,588)]]
@lru_cache(2)
def plate(i):
    """the lower face without mouth, moustache, folds: flat skin carried in from around"""
    k=A.box(A.K(i)).astype(np.float32); cut=poly(MOUST_P[i])+poly(MOUTH_P[i]); cut=cut+sum(poly(p) for p in FOLD_P) if i==2 else cut; cut=(cut>0)[...,0]; cut&=~(poly(NOSE_P[i])[...,0]>0)
    g=k.max(2); ok=(~cv2.dilate(cut.astype(np.uint8),np.ones((9,9),np.uint8)).astype(bool))&(g>235)&(k[...,0]>95)&(k[...,0]<135); w=ok.astype(np.float32); s=np.zeros_like(k); n=np.zeros_like(w)
    for r in (12,40,120): b=cv2.GaussianBlur(w,(0,0),r); c=cv2.GaussianBlur(k*w[...,None],(0,0),r); f=np.clip(b/.05,0,1)*(1-n); s+=c/np.maximum(b,1e-4)[...,None]*f[...,None]; n+=f
    s/=np.maximum(n,1e-3)[...,None]; a=cv2.GaussianBlur(cut.astype(np.float32),(0,0),1.)[...,None]*(1-(poly(NOSE_P[i])>0)); return k*(1-a)+s*a,s
@lru_cache(2)
def tash(i): k=A.box(A.K(i)).astype(np.float32); m=poly(MOUST_P[i],.8)*(1-(poly(NOSE_P[i])>0)); r=1+(k/np.maximum(plate(i)[1],1)-1)*m; return np.dstack([r,k])
@lru_cache(1)
def folds(): k=A.box(A.K(2)).astype(np.float32); m=np.clip(sum(poly(p,.8) for p in FOLD_P),0,1)*(1-(poly(MOUST_P[2])>0)); return 1+np.minimum(k/np.maximum(plate(2)[1],1)-1,0)*m
@lru_cache(1)
def lines():                                                       # the two lines of the forehead, as a share of the skin around them
    k=A.box(A.K(2)).astype(np.float32); m=poly([(535,355),(545,340),(580,298),(690,297),(742,325),(742,340),(690,342),(600,345),(560,356)],2); s=cv2.morphologyEx(k,cv2.MORPH_CLOSE,np.ones((31,31),np.uint8)); s=cv2.GaussianBlur(s,(0,0),6); r=k/s; return 1+np.minimum(r-1+.012,0)*m
# moustache outline, picture 2 > picture 3
T=[((574,600),(602,639)),((568.5,587),(590.5,625)),((571,577),(593,611)),((580,569),(602,600)),((598,565),(621,588)),((620,565),(641,578)),((645,565),(660,571)),((690,575),(692,575)),((707,592),(705,590)),((704,601),(703.5,604)),((755,557),(740,574)),((764,563),(750,586)),((768,576),(758,605)),((761,590),(748,625)),((745,597),(735,616)),((725,605),(721,612)),((590,600),(620,631)),((615,607),(640,621)),((640,610),(660,615)),((665,610),(677,612)),((690,606),(692,609))]
TS=[(500,520),(840,520),(500,720),(840,720),(690,500)]
# the plate: nose, jaw, the fold under his lip
B=[((643,547),(645.5,549)),((648,562),(650,563.5)),((659,567.5),(661,569.5)),((690,571),(690,572)),((709,573),(707,573)),((725,570),(722,571.5)),((738,559),(735.5,561)),((745,545),(743,546.5)),((657.5,659),(656.5,676)),((685,663),(687,671.5)),((716.5,655),(716,671)),((688,673),(687,682)),((665,668),(660,681)),((710,666),(713,680))]+[p for p in A.M23 if p[0] in ((781,605),(759,655),(746,705),(733,730),(672,748),(600,735),(550,706),(791,530),(789.5,505),(784,480),(781,455),(790,560),(786,590))]
# the mouth: upper and lower edge (12 points each), the inside, the tongue
U2=[(585,598.5),(600,603),(609,607),(618,613.5),(632,618),(650,620.5),(680,621.5),(705,620),(720,615),(731,607.5),(736,602),(747,595)]; L2=[(585,598.5),(597,607),(610,616),(625,626.5),(640,634),(660,639),(682,640),(702,637),(718,630),(728,618),(737,605),(747,595)]
U3=[(638.3,647.5),(643,642),(648,638),(656,633),(664,629.5),(672,627),(682,625.5),(696,624.5),(708,624),(716,624.8),(722,630),(727,642)]; L3=[(638.3,647.5),(641,648.7),(650,648.5),(660,648),(670,647.4),(680,646.8),(690,646.1),(700,645.3),(708,644.7),(715,644.2),(722,643.5),(727,642)]
I2=[(622,619),(632,621),(650,623),(680,624.5),(700,623),(708,621),(713,625),(717,630),(708,634),(690,636.5),(672,637),(655,635),(640,630),(628,624)]; I3=[(643,646),(649,641),(656,636.5),(666,633.5),(678,632),(690,632.5),(700,635),(708,638.5),(714,642),(704,643),(690,644),(675,645),(660,645.7),(650,646)]
G2=[(640,629),(655,627.5),(680,626),(700,627),(712,630),(702,634.5),(690,636.5),(672,637),(655,635),(645,632)]; G3=[(655,645.5),(662,642),(673,639.5),(685,638.3),(698,639.6),(712,642),(704,643),(690,644),(675,645),(662,645.7)]
C2=np.float32([(64,76,166),(95,107,212)]); C3=np.float32([(38,42,98),(60,76,160)]); INK=np.float32([8,8,10])
def ink(P):                                                        # clean edge: drawn four times larger
    x0,y0=np.floor(P.min(0)).astype(int)-3; x1,y1=np.ceil(P.max(0)).astype(int)+4; q=8; m=np.zeros(((y1-y0)*2*4,(x1-x0)*2*4),np.uint8); cv2.fillPoly(m,[np.int32((P-(x0,y0))*q)],255); m=cv2.resize(m,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA).astype(np.float32)/255; m=cv2.GaussianBlur(m,(0,0),.6)
    o=np.zeros((BH,BW,1),np.float32); X,Y=x0*2-BX,y0*2-BY; o[Y:Y+m.shape[0],X:X+m.shape[1],0]=m; return o
SX=(1-np.cos(np.linspace(0,np.pi,161)))/2
def edge(P):                                                       # an edge as height over the line between its two corners
    P=arr(P); a,b=P[0],P[-1]; s=(P[:,0]-a[0])/(b[0]-a[0]); return a,b,PchipInterpolator(s,P[:,1]-a[1]-(b[1]-a[1])*s)(SX)
def lens(u2,l2,u3,l3,t,tc):
    E=[]
    for p2,p3 in ((u2,u3),(l2,l3)): a2,b2,d2=edge(p2); a3,b3,d3=edge(p3); a=a2*(1-tc)+a3*tc; b=b2*(1-tc)+b3*tc; E.append(np.c_[a[0]+(b[0]-a[0])*SX,a[1]+(b[1]-a[1])*SX+d2*(1-t)+d3*t])
    return np.vstack([E[0],E[1][::-1]])
IU2=[(620,619),(632,621),(650,623),(680,624.5),(700,623),(708,621.5),(713,625),(717,630)]; IL2=[(620,619),(628,625),(640,630.5),(655,635),(672,637),(690,636.5),(708,634),(717,630)]
IU3=[(642,646.2),(649,641),(656,636.5),(666,633.5),(678,632),(690,632.5),(700,635),(708,638.5),(715,642)]; IL3=[(642,646.2),(650,646),(660,645.7),(675,645),(690,644),(704,643),(715,642)]
GU2=[(638,630),(655,627.5),(680,626),(700,627),(713,631)]; GL2=[(638,630),(655,635),(672,637),(690,636.5),(702,634.8),(713,631)]
GU3=[(653,645.9),(662,642),(673,639.5),(685,638.3),(698,639.6),(713,642.2)]; GL3=[(653,645.9),(662,645.6),(675,645),(690,644),(704,643),(713,642.2)]
def mouth(o,t):
    tc=t**.8; m=ink(lens(U2,L2,U3,L3,t,tc)); o=o*(1-m)+INK*m; r=ink(lens(IU2,IL2,IU3,IL3,t,t))*m; o=o*(1-r)+(C2[0]*(1-t)+C3[0]*t)*r; g=ink(lens(GU2,GL2,GU3,GL3,t,t))*r; return o*(1-g)+(C2[1]*(1-t)+C3[1]*t)*g
def go(im,P,t,i,S=()): s=[p[0] if i==2 else p[1] for p in P]; d=[tuple(np.multiply(p[0],1-t)+np.multiply(p[1],t)) for p in P]; return A.solve(pt(list(S)+s),pt(list(S)+d))
def lower(t):
    i=2 if t<.5 else 3; X=[p for p in A.STILL if p not in ((712,573),(700,800))]+[(700,820)]; b=go(None,B,t,i,X); base=A.rm(plate(i)[0],*b); o=base
    far=poly([(773,540),(800,540),(800,600),(773,600)])>0; f=np.where(far,np.clip(1-t/.2,0,1),np.clip(1-t/.8,0,1)); o=o*(1+(A.rm(folds(),*go(None,T,t*.6,2,TS+[(535,560),(543,590),(545,618),(781,560),(781,585)]))-1)*f)
    o=mouth(o,t); m=go(None,T,t,i,TS); q=tash(i); u=A.rm(q[...,3:],m[0],m[1]+5.); ur=A.rm(q[...,:3],m[0],m[1]+5.); a=np.clip((1-ur.mean(2,keepdims=True))/.45,0,1)*poly([(664,555),(733,555),(728,579),(668,577)],1.); o=o*(1-a)+u*a      # hair behind the tip of the nose: no gap between them
    r=A.rm(q[...,:3],*m); k=A.rm(q[...,3:],*m); a=np.clip((1-r.mean(2,keepdims=True))/.45,0,1); o=o*r*(1-a)+k*a
    n=A.rm(poly(NOSE_P[i],.6),*b); n=n[...,None] if n.ndim==2 else n; return o*(1-n)+base*n
_face=A.face; _key=A.key
def key(f): return ('B1',f) if 70<=f<=77 else (*_key(f),'L',f if f<88 else 88) if f>=83 else _key(f)
@lru_cache(2)
def face(k):
    if k[0]=='B1':
        old=_face(_key(k[1])); t=ss((k[1]-69)/9); w=A.REG[...,None]; return old*w+lower(t)*(1-w)
    if 'L' in k:
        n=k.index('L'); o=_face(k[:n]); ee=ss((k[n+1]-78)/9); E=A.E23; S=A.STILL; r=A.rm(lines(),*A.solve(pt(S+[a for a,_ in E]),pt(S+[tuple(np.multiply(a,1-ee)+np.multiply(b,ee)) for a,b in E]))); return o*r
    return _face(k)
A.key=key; A.face=face; N=A.N; frame=A.frame
if __name__=='__main__':
    import runpy,os,subprocess; m,C=sys.argv[1:3]
    if m=='frames':
        os.makedirs(C,exist_ok=True)
        for f in range(int(sys.argv[3]),int(sys.argv[4])): cv2.imwrite(f'{C}/{f:04d}.png',frame(f),[cv2.IMWRITE_PNG_COMPRESSION,1])
    elif m=='mouths':                                              # quick look: the lower face at every step, at 2x source
        L=[]
        for f in [69]+list(range(70,79)): q=np.clip(face(key(f)),0,255).astype(np.uint8)[480:1260,350:1050]; q=q.copy(); cv2.putText(q,str(f),(8,40),0,1.2,(0,0,220),3); L.append(q)
        cv2.imwrite(C,np.vstack([np.hstack(L[:5]),np.hstack(L[5:])]))
    else: subprocess.run([sys.executable,'video/s6face-r3/work/r2.py','encode',C,sys.argv[3]],check=True)
