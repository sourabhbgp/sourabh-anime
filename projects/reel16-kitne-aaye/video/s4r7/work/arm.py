"""Scene 4 r7: Mummy's slim forearm on the plate of S4-3a. The space behind it (shirt, sari, inside of the cuff) = art/arm-1.png registered on the plate;
the arm = drawn here; bangle, hand, needle, wool, sleeve, his face = the plate's own pixels. Writes work/arm-piece.png (BGRA, full plate size)."""
import cv2,numpy as np
from scipy.interpolate import splprep,splev
A='video/s4r7/work/art/'; X,Y,N=702,1180,1180; p=cv2.imread(A+'plate-crop.png'); g=cv2.resize(cv2.imread(A+'arm-1.png'),(N,N),interpolation=cv2.INTER_AREA); K=4
yy,xx=np.mgrid[0:N,0:N].astype(np.float32); px=p[...,::-1].astype(int)
def poly(P,s=1): m=np.zeros((N*s,N*s),np.uint8); cv2.fillPoly(m,[np.round(np.float32(P)*s).astype(np.int32)],255); return m
def spl(P,n=200): t,_=splprep(np.float32(P).T,s=0,k=min(3,len(P)-1)); return np.stack(splev(np.linspace(0,1,n),t),1)
def down(m): return cv2.resize(m,(N,N),interpolation=cv2.INTER_AREA).astype(np.float32)[...,None]/255
def line(P,w0,w1,w2):                                     # ink line with changing width
    m=np.zeros((N*K,N*K),np.uint8); c=spl(P,500)
    for i,(x,y) in enumerate(c): t=i/499; w=w0+(w1-w0)*t*2 if t<.5 else w1+(w2-w1)*(t*2-1); cv2.circle(m,(round(x*K),round(y*K)),max(1,round(w*K/2)),255,-1)
    return down(m)
# 1 old arm: flood of its skin, stopped by its outline, the cuff and the bangle; then its own outline
r,gg,b=px[...,0],px[...,1],px[...,2]; skin=((r>150)&(gg-b>20)&(b>62)&(r-gg<90)&(r-gg>40)).astype(np.uint8)
lim=poly([(60,140),(560,140),(560,420),(700,497),(640,560),(604,640),(604,800),(60,800)]); old=cv2.morphologyEx(skin*(lim>0),cv2.MORPH_OPEN,np.ones((5,5),np.uint8)); n,l=cv2.connectedComponents(old); old=(l==l[600,300]).astype(np.uint8)
wedge=poly([(700,520),(660,560),(640,600),(700,600),(760,565),(800,552),(846,549),(800,528)])>0
el=lambda k:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(k,k)); ex=(cv2.dilate(old,el(27))>0)|((cv2.dilate(old,el(45))>0)&(yy>740)&(xx>330))
keep=poly([(0,0),(0,300),(75,263),(130,239),(190,203),(230,192),(270,180),(350,176),(420,180),(480,195),(520,212),(548,231),(561,248),(566,272),(558,290),(700,300),(700,0)])>0
E=lambda k:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(k,k)); gold=((r>130)&(gg-b>75)&(xx>590)&(xx<800)&(yy>485)&(yy<850)).astype(np.uint8); gold=cv2.morphologyEx(cv2.morphologyEx(gold,cv2.MORPH_OPEN,E(3)),cv2.MORPH_CLOSE,E(31)); n,l,st,_=cv2.connectedComponentsWithStats(gold); core=(l==1+st[1:,4].argmax()).astype(np.uint8); core=(cv2.GaussianBlur(core.astype(np.float32),(0,0),2.5)>.5).astype(np.uint8); gold=core>0; ring=np.clip(8-cv2.distanceTransform(1-core,cv2.DIST_L2,5),0,1)[...,None]     # its outline is drawn again where the arm changed
side=poly([(74,268),(128,246),(150,300),(120,600),(60,560),(52,420),(62,330)])>0; low=poly([(110,640),(330,770),(330,806),(222,800),(205,745),(150,700)])>0
sari=(poly([(500,300),(558,302),(588,292),(606,232),(700,185),(752,290),(756,380),(800,455),(775,486),(752,508),(700,508),(600,470),(440,430)])>0)
R=((old>0)|((ex|side|low|sari)&~keep))&~gold&~((xx>560)&(yy>822)); inn=(xx>636)&(xx<860)&(yy>500)&(yy<650)
# inside the bangle, over the new wrist line: only the old skin and its top line
hole=(poly([(752,519),(800,519),(832,522),(852,527),(860,533),(850,552),(800,590),(640,650),(632,580),(690,528)])>0)&~gold; R2=hole; R=R&~(inn&(xx>700)&(yy>512))
# 2 background, registered on what is not arm, hand or bangle
m=((~cv2.dilate((R|hole).astype(np.uint8),np.ones((25,25),np.uint8)).astype(bool))&(xx<800)&(yy>280)&(yy<1000)).astype(np.uint8)*255; m[poly([(560,440),(1180,440),(1180,1180),(900,900),(560,850)])>0]=0
ok=m>0; M=np.eye(2,3,dtype=np.float32); cc,M=cv2.findTransformECC(cv2.cvtColor(p,6),cv2.cvtColor(g,6),M,cv2.MOTION_AFFINE,(3,200,1e-6),m,5); g=cv2.warpAffine(g,M,(N,N),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=1)
d=np.median((p.astype(int)-g)[m>0],0); print('ecc',cc,M.round(3).tolist(),'colour',d); g=np.clip(g+d,0,255).astype(np.uint8)
D=cv2.DISOpticalFlow_create(2); fl=D.calc(cv2.cvtColor(p,6),cv2.cvtColor(g,6),None); w=(ok&(np.hypot(fl[...,0],fl[...,1])<14)).astype(np.float32); F=np.zeros_like(fl); done=np.zeros((N,N),np.float32)
for sg in (90,40,18,8): wb=cv2.GaussianBlur(w,(0,0),sg); f=cv2.GaussianBlur(fl*w[...,None],(0,0),sg)/np.maximum(wb,1e-6)[...,None]; c=np.clip(wb/.25,0,1)[...,None] if sg<90 else 1; F=F*(1-c)+f*c      # its lines meet the plate's lines at the edge
g=cv2.remap(g,xx+F[...,0],yy+F[...,1],cv2.INTER_CUBIC,borderMode=1).astype(np.float32)
q=(g[...,2]>140)&(g[...,0]<75)&(xx>520)&(xx<660)&(yy>770)&(yy<830); g[cv2.dilate(q.astype(np.uint8),E(19))>0]=np.median(p[815:830,440:500].reshape(-1,3),0)      # a rest of the new picture's bangle
# 3 the arm
Lft=[(204,150),(172,280),(142,380),(116,490),(104,560),(108,606)]; Bot=[(108,606),(128,640),(200,686),(300,728),(420,768),(530,791),(625,799)]
Rgt=[(566,160),(470,290),(400,392),(345,470),(322,505)]; Top=[(322,505),(400,532),(500,556),(600,572),(690,570),(770,556),(812,551),(854,539)]
lf,bo,rg,to=map(spl,(Lft,Bot,Rgt,Top)); arm=down(poly(np.vstack([lf,bo,[(700,799),(850,700)],to[::-1],rg[::-1]]),K))
sk=np.median(p[560:640,250:450].reshape(-1,3),0); sh=np.median(p[765:785,350:500].reshape(-1,3),0); ink=np.float32([8,8,10]); print('skin',sk,'shade',sh)
bi=np.vstack([spl([(108,606),(150,625),(240,664),(340,699),(450,730),(560,750),(660,753)])]); s=poly(np.vstack([bo,bi[::-1]]),K)
s|=poly(np.vstack([spl([(574,160),(506,232),(462,300),(430,352)]),spl([(430,352),(452,290),(458,250),(430,216),(370,203),(290,207),(225,228),(185,262)]),[(185,130),(574,130)]]),K)          # the cuff's shadow
s=np.maximum(down(s),down(cv2.resize((cv2.dilate(gold.astype(np.uint8),E(41))>0).astype(np.uint8)*255*(inn&(yy<650)),None,fx=K,fy=K)))*arm; o=g*(1-arm)+(sk*(1-s)+sh*s)*arm
for P,w in ((Lft,(8,8,9)),(Bot,(9,9,8)),(Rgt,(8,8,8)),(Top,(8,7,6)),([(240,522),(272,508),(300,503),(330,508)],(1,4,8))): a=line(P,*w); o=o*(1-a)+ink*a
ring=ring*np.clip((764-xx)/6,0,1)[...,None]; o=o*(1-ring)+ink*ring
# the far side of the bangle goes on down behind the slimmer wrist
out_,in_=spl([(735,496.5),(757,499),(782,506),(805,520),(824,541),(836,566)]),spl([(735,524.5),(757,526),(779,535),(797,550),(809,572)]); band=down(poly(np.vstack([out_,in_[::-1]]),K)); mid=spl([(735,515),(757,517),(781,524),(801,538),(815,556),(822,570)]); sd=down(poly(np.vstack([mid,in_[::-1]]),K))
far=np.clip((xx-755)/3,0,1)[...,None]*(1-np.maximum(arm,line(Top,8,7,6))); B0=p.astype(np.float32); base=o; G=np.float32([20,180,254]); GS=np.float32([4,134,208]); e=np.maximum(line(out_[::20],7,7,7),line(in_[::20],7,7,7)); lay=G*(1-sd)+GS*sd
al=np.maximum(band,e)*far; o=np.where(((R2|R|(xx>752))&~((core>0)&(xx<766)))[...,None],o,B0); o=o*(1-band*far)+lay*band*far; o=o*(1-e*far)+ink*e*far; tip=cv2.dilate((al[...,0]>0).astype(np.uint8),E(3))>0; R2=R2|tip|((core>0)&(xx>758))|((cv2.dilate(core,E(23))>0)&(xx>758)&(yy>490)&(yy<560))
T=cv2.GaussianBlur((R|R2).astype(np.float32),(0,0),.9)
out=np.zeros((3344,1882,4),np.uint8); out[Y:Y+N,X:X+N,:3]=o.round().clip(0,255); out[Y:Y+N,X:X+N,3]=(T*255).round(); cv2.imwrite('video/s4r7/work/arm-piece.png',out)
