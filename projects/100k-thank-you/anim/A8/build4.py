"""A8: 15.9 to 23.4 + 8 frame handles = 241 frames. t_abs = 15.9+(f-8)/30. v4: his approved N4 smile is the base face, N2 grin from 22.6; head and body locked; 6 % push-in; drawn breeze in hair tips and collar."""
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
V='anim/A8/v4/'; F=Face(V+'N4-base.png',(350,180,890,720)); BH=[(400,1010,800,1190),(250,620,930,920)]; hm=[(600,1104,190,96)]
F.add('n4',V+'N4-base.png',[(0,0,1,1)],[(410,755,190,175),(770,750,215,180),(600,1090,225,112)],10,tone=False)
for n,p in(('closed','closed'),('half','half'),('ah','ah2'),('ee','ee')): F.add(n,V+p+'.png',BH,hm,10)
F.add('oo',V+'oo3.png',BH,hm,10); F.p['Ah']=F.p['ah']
EB=[(398,802,130,88),(785,802,138,90)]
F.add('left',V+'left.png',BH,EB,8); LB=[(398,795,135,100),(785,795,142,100)]
UP=[(410,755,190,175),(770,750,215,180)]; [F.add(n,V+n+'.png',BH,UP,10) for n in('lid','shut')]; F.add('n2e',V+'n2.png',BH,UP,10); F.add('n2s',V+'n2shut.png',BH,UP,10); F.add('n2m',V+'n2.png',BH,[(600,1090,225,112)],10)
# Mummy, behind
Mu=Face(S2+'crop-mum.png',(90,450,310,670)); BMu=[(520,770,820,960),(340,530,890,730)]
for n,p in(('half','mumA'),('ah','mumB')): Mu.add(n,S2+f'raw-{p}.png',BMu,[(660,862,166,104,-10)],9)
Mu.add('shut',S2+'raw-mumA.png',BMu,[(470,640,112,84,-10),(775,598,106,84,-10)],8)
# poses
PS={}
from fxb import matte as _m
for n in('v4/bz1','v4/bz2'):
    if os.path.exists(D+n+'.png'):
        a=affine_to(g,gload(n),(int(150*k),int(1050*k),KW-1,KH-1)); PS[n[3:]]=premul(matte(a))
fm=emask(1254,[(600,900,330,360)],40); keep=np.zeros((KH,KW),np.float32); x0,y0,x1,y1=F.b; keep[y0:y1,x0:x1]=cv2.resize(fm,(x1-x0,y1-y0))
FLW={n:flows(base,p,scale=.5,smooth=10) for n,p in PS.items()}
fw=1-np.clip(1.25-np.hypot((kx-612)/172,(ky-475)/215),0,.2)/.2; fw=fw*np.clip((960-ky)/120,0,1); fw=cv2.GaussianBlur(fw.astype(np.float32),(0,0),14)[...,None]   # hair outside the face, and the collar
FLW={n:(v[0]*fw,)+tuple(v[1:]) for n,v in FLW.items()}
for n,v in FLW.items(): print('breeze',n,float(np.abs(v[0]).max()),[round(float(np.percentile(np.hypot(v[0][...,0],v[0][...,1]),q)),1) for q in(90,97,99.5)])
X,Y=np.meshgrid(np.arange(KW,dtype=np.float32),np.arange(KH,dtype=np.float32))
def posed(A,w):
    w={n:float(v) for n,v in w.items() if n in FLW and abs(v)>.002}
    if not w: return A
    fld=sum(FLW[n][0]*v for n,v in w.items()); gx,gy=X-fld[...,0],Y-fld[...,1]
    for _ in range(3):
        fx=cv2.remap(fld,gx,gy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); gx,gy=X-fx[...,0],Y-fx[...,1]
    return np.clip(cv2.remap(A,gx,gy,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE),0,255)
V1=26; V2=110-78
MS=[(0,None)]+[(V1+a,m) for a,m in((2,'half'),(4,'ah'),(7,'ee'),(10,'half'),(13,'oo'),(18,'half'),(20,'closed'),(25,'oo'),(29,'half'),(31,'closed'),(33,'ah'),(36,'closed'),(38,'ah'),(42,'oo'),(44,'half'),(46,'ah'),(49,'half'),(51,'ah'),(53,'half'),(55,'ee'),(58,'half'),(60,'ee'),(64,'half'),(67,None))]\
 +[(V2+a,m) for a,m in((80,'half'),(82,'Ah'),(86,'half'),(89,'ee'),(93,'half'),(95,'ee'),(98,'half'),(101,'ah'),(104,'ee'),(107,'half'),(108,'ee'),(111,'half'),(113,'Ah'),(116,'half'),(118,'ah'),(120,'ee'),(123,'half'),(124,'ah'),(126,'half'),(128,'Ah'),(131,'half'),(133,'Ah'),(137,'half'),(139,'oo'),(142,'half'),(145,'ah'),(147,'half'),(149,None))]+[(206,'n2m')]
BL=[13,96,158]; GA=15; GB=197   # blinks; eyes come to us inside the first, go to her inside the last
def eyes(f):
    if f>=208: return F.img('n2e')               # 22.57: the sheepish grin, held
    if f>=206: return F.img('n2s')
    if f==205: return F.img('shut')
    st='left' if (f<GA+1 or f>=GB) else None; im=F.img(st)
    for b in BL:
        u=f-b
        if 0<=u<5: return F.img('shut') if u in(0,1,2,3) and (st or u) else F.img('lid')
    return im
MM=[(0,None)]+[(190+a,m) for a,m in((1,'half'),(5,'ah'),(8,'half'),(15,'ah'),(19,'half'),(26,'ah'),(29,'half'),(31,'ah'),(33,'half'),(35,None))]
def pulse(f,a,b,c,d): return float(ease((f-a)/(b-a))*(1-ease((f-c)/(d-c))))
def weights(f):
    t=f/30; a=.5-.5*np.cos(2*np.pi*t/2.7); g_=np.clip(np.sin(2*np.pi*(t-.5)/4.3),0,1)**1.5
    return dict(bz1=.15+.75*a*(1-.6*g_),bz2=.8*g_)
def push(f): q=np.clip((f-11)/165,0,1); return float(q*q*q*(q*(6*q-15)+10))   # 16.0 to 21.5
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
    bg=cam(B,1.0+.040*push(f),.57,.35); fo=foc(f); lt=light(f)
    s=5.0*(1-fo)+.01
    if s>.3: bg=cv2.GaussianBlur(bg,(0,0),s)
    bg=np.clip(bg*(1+(lt-1)*.6),0,255)
    A=base.copy(); a_,b_,tt=track(MS,f); F.apply(A,[F.img(b_),eyes(f)])   # clean drawn changes, no half-blended double mouths
    L=posed(A,weights(f)); z=1.0+.06*push(f); bb=W/KW*z
    L=warp(L,bb,bb,W*.57-KW*.57*bb,H*.35-KH*.35*bb)
    if fo>.05: L=cv2.GaussianBlur(L,(0,0),.2+1.3*fo)
    L[...,:3]*=lt; L=np.clip(L,0,255)
    o=over(bg,L); mot.draw(o,t); return o
if __name__=='__main__':
    if len(sys.argv)>1: strip([frame(int(x)) for x in sys.argv[1].split(',')],V+'test.png',cols=5,w=420)
    else: encode(N,frame,'out/clips2/A8v4.mp4')
