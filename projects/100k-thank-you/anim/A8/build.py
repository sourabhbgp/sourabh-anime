"""A8: 15.9 to 23.4 + 8 frame handles = 241 frames. t_abs = 15.9+(f-8)/30."""
import sys; sys.path.insert(0,'anim')
from figlib import *; import cv2
D='anim/A8/'; S2='anim/S2-03/'; N=241; k=KW/941
full=load(S2+'key-hd.png'); key=np.asarray(Image.fromarray(full.astype(np.uint8)).resize((KW,KH),Image.LANCZOS)).astype(np.float32); yy,xx=np.mgrid[0:KH,0:KW].astype(np.float32); ky,kx=yy/k,xx/k
def gload(n): return fitkey(load(up(D+n+'.png')))
body=((kx>430)&(ky>250)).astype(np.float32)
g=affine_to(key,gload('green'),(int(480*k),int(330*k),int(800*k),int(1500*k))); q=matte(g); Al=q[...,3:]
base=premul(np.dstack([np.where(Al<250,q[...,:3],key),Al[...,0]]))
pl=affine_to(key,gload('plate'),(0,int(100*k),int(250*k),KH-100)); hide=nd.gaussian_filter((nd.maximum_filter(Al[...,0],31)>40).astype(np.float32),6)[...,None]
ring=(hide[...,0]>.02)&(hide[...,0]<.4); d=np.median(key[ring],0)-np.median(pl[ring],0); print('plate tone',d.round(1)); bgk=key*(1-hide)+np.clip(pl+d*.5,0,255)*hide
# his face
F=Face(S2+'crop-him.png',(350,180,890,720)); BH=[(400,1010,800,1190),(280,620,920,920)]; BM=[(420,1010,780,1200)]; hm=[(600,1100,200,86)]
F.add('soft',D+'soft.png',[(280,600,920,920),(420,1010,800,1190)],[(400,745,170,150),(795,740,185,150),(600,1088,205,66)],12)
base_face=F.img('soft'); F.base=base_face                                   # his honest face: soft level brows, small even smile
F.crop=cv2.resize(base_face[...,::-1],(1254,1254),interpolation=cv2.INTER_CUBIC).clip(0,255).astype(np.uint8)
def mth(n,p,fix=None,bl=hm,fe=10): F.add(n,p,BH,bl,fe,fix)
mth('half',S2+'raw-himA.png'); mth('ah',D+'ah.png',(600,1075,.86,.85,0),[(600,1102,158,62)],8); mth('Ah',D+'ah.png',(600,1075,.90,.92,0),[(600,1104,160,66)],8); mth('smile',S2+'raw-himD.png',(600,1090,.72,.9,0),[(600,1092,160,50)],8)
for n in('oo','ee'):
    if os.path.exists(D+n+'.png'): mth(n,D+n+'.png')
    else: F.p[n]=F.p['half']
if 'oo' not in F.p: pass
EB=[(398,812,128,92),(790,812,140,92)]
F.add('left',S2+'raw-himB.png',BH,EB,9); F.add('warm',S2+'raw-himD.png',BH,EB,9); F.add('lid',D+'half.png',BH,EB,9); F.add('shut',S2+'raw-himA.png',BH,[(395,822,135,76),(788,818,150,80)],6)
# Mummy, behind
Mu=Face(S2+'crop-mum.png',(90,450,310,670)); BMu=[(520,770,820,960),(340,530,890,730)]
for n,p in(('half','mumA'),('ah','mumB')): Mu.add(n,S2+f'raw-{p}.png',BMu,[(660,862,166,104,-10)],9)
Mu.add('shut',S2+'raw-mumA.png',BMu,[(470,640,112,84,-10),(775,598,106,84,-10)],8)
# poses
PS={}
from fxb import matte as _m
for n in('nod','tilt','breath'):
    if os.path.exists(D+n+'.png'):
        a=affine_to(g,gload(n),(int(400*k),int(180*k),int(850*k),int(700*k)) if n=='breath' else (int(150*k),int(1050*k),KW-1,KH-1)); p=premul(matte(a)); PS[n]=p
fm=emask(1254,[(600,900,330,360)],40); keep=np.zeros((KH,KW),np.float32); x0,y0,x1,y1=F.b; keep[y0:y1,x0:x1]=cv2.resize(fm,(x1-x0,y1-y0))
FLW={n:flows(base,p,scale=.5,smooth=10) for n,p in PS.items()}
X,Y=np.meshgrid(np.arange(KW,dtype=np.float32),np.arange(KH,dtype=np.float32))
def posed(A,w):
    w={n:float(v) for n,v in w.items() if n in FLW and abs(v)>.002}
    if not w: return A
    fld=sum(FLW[n][0]*v for n,v in w.items()); gx,gy=X-fld[...,0],Y-fld[...,1]
    for _ in range(3):
        fx=cv2.remap(fld,gx,gy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); gx,gy=X-fx[...,0],Y-fx[...,1]
    return np.clip(cv2.remap(A,gx,gy,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE),0,255)
V1=26; V2=110-78
MS=[(0,None)]+[(V1+a,m) for a,m in((2,'half'),(4,'ah'),(7,'ee'),(10,'half'),(13,'oo'),(18,'half'),(20,None),(25,'oo'),(29,'half'),(31,None),(33,'ah'),(36,None),(38,'ah'),(42,'oo'),(44,'half'),(46,'ah'),(49,'half'),(51,'ah'),(53,'half'),(55,'ee'),(58,'half'),(60,'ee'),(64,'half'),(67,None))]\
 +[(V2+a,m) for a,m in((80,'half'),(82,'Ah'),(86,'half'),(89,'ee'),(93,'half'),(95,'ee'),(98,'half'),(101,'ah'),(104,'ee'),(107,'half'),(108,'ee'),(111,'half'),(113,'Ah'),(116,'half'),(118,'ah'),(120,'ee'),(123,'half'),(124,'ah'),(126,'half'),(128,'Ah'),(131,'half'),(133,'Ah'),(137,'half'),(139,'oo'),(142,'half'),(145,'ah'),(147,'half'),(149,'smile'))]+[(206,None)]
BL=[13,96,158,209]; GA=15; GB=211   # blinks; eyes come to us inside the first, go to her inside the last
def eyes(f):
    st='left' if (f<GA+1 or f>=GB) else None
    im=F.img(st)
    if st is None and f>=138: w=ease((f-138)/10); im=im*(1-w)+F.img('warm')*w
    for b in BL:
        u=f-b
        if 0<=u<5: return F.img('shut') if u in(1,2,3) else (im if (u==4 and st) else F.img('lid'))
    return im
MM=[(0,None)]+[(190+a,m) for a,m in((1,'half'),(5,'ah'),(8,'half'),(15,'ah'),(19,'half'),(26,'ah'),(29,'half'),(31,'ah'),(33,'half'),(35,None))]
def pulse(f,a,b,c,d): return float(ease((f-a)/(b-a))*(1-ease((f-c)/(d-c))))
def weights(f):
    br=.5-.5*np.cos(2*np.pi*(f+6)/104); tl=1-ease((f-10)/16)+ease((f-205)/17)-.32*pulse(f,112,132,168,188); nd_=pulse(f,27,34,36,47)+.30*pulse(f,82,90,92,104)
    return dict(breath=br*.6,tilt=tl,nod=nd_)
def foc(f): return float(ease((f-177)/16))
hue=((bgk[...,1]>bgk[...,0]*.80)&(bgk[...,1]>bgk[...,2]*1.25)&(bgk.max(2)>40)).astype(np.float32); fol=nd.gaussian_filter(hue,8*k)*np.clip((250-ky)/70,0,1); from air import Sway,Stream,noise
sway=Sway(bgk,np.clip(fol,0,1).astype(np.float32),5,3.1)
mot=Stream(26,8,1,26,(1.2,2.6),.5,avoid=(620,680,330,300))
ns=noise(H//4+80,W//4*2+80,5,((5,1),(10,.6),(20,.3))); ns=nd.gaussian_filter(ns,5)
def light(f):
    t=f/30; ox=40+30*np.sin(t*.42)+6*t; oy=40+12*np.sin(t*.6+1); a=nd.map_coordinates(ns,np.mgrid[0:H//4,0:W//4].astype(np.float32)+np.array([oy,ox])[:,None,None],order=1,mode='wrap'); a=cv2.resize(a.astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC); return (1+.17*(np.clip((a-.42)/.22,0,1)-.5))[...,None]
def frame(f):
    t=f/30; u=f/(N-1); B=sway.at(t,1).copy()
    b=max([pulse(f,s,s+2,s+3,s+5) for s in(60,128,186)]); a_,b_,tt=track(MM,f); Mu.apply(B,[Mu.morph(a_,b_,tt)]+([Mu.img(None)*(1-b)+Mu.img('shut')*b] if b>0 else []))
    bg=cam(B,1.0+.028*u,.57,.35); fo=foc(f); lt=light(f)
    s=5.0*(1-fo)+.01
    if s>.3: bg=cv2.GaussianBlur(bg,(0,0),s)
    bg=np.clip(bg*(1+(lt-1)*.6),0,255)
    A=base.copy(); a_,b_,tt=track(MS,f); F.apply(A,[F.morph(a_,b_,tt),eyes(f)])
    L=posed(A,weights(f)); z=1.0+.04*u; bb=W/KW*z
    L=warp(L,bb,bb,W*.57-KW*.57*bb,H*.35-KH*.35*bb)
    if fo>.05: L=cv2.GaussianBlur(L,(0,0),.2+1.3*fo)
    L[...,:3]*=lt; L=np.clip(L,0,255)
    o=over(bg,L); mot.draw(o,t); return o
if __name__=='__main__':
    if len(sys.argv)>1: strip([frame(int(x)) for x in sys.argv[1].split(',')],D+'test.png',cols=5,w=420)
    else: encode(N,frame,'out/clips2/A8.mp4')
