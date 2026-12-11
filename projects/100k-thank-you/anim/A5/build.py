"""A5: 10.6 to 12.4 + 8 frame handles = 70 frames. t_abs = 10.6+(f-8)/30. "Jaldi chal" from f 23, "kachre" from f 59."""
import sys; sys.path.insert(0,'anim')
from figlib import *; import cv2
from air import Sway,Stream,noise
D='anim/A5/'; S2='anim/S2-02/'; N=70; k=KW/941; POSE='sway'
key=np.asarray(Image.open(S2+'key-hd.png').convert('RGB').resize((KW,KH),Image.LANCZOS)).astype(np.float32); yy,xx=np.mgrid[0:KH,0:KW].astype(np.float32); ky,kx=yy/k,xx/k
def gload(n): return fitkey(load(up(D+n+'.png')))
g=affine_to(key,gload('green'),(int(300*k),int(200*k),int(700*k),int(1300*k))); q=matte2(g); Al=q[...,3:]
base=premul(np.dstack([np.where(Al<250,q[...,:3],key),Al[...,0]]))
pl=affine_to(key,gload('plate'),(int(700*k),0,KW,int(700*k))); hide=nd.gaussian_filter((nd.maximum_filter(Al[...,0],31)>40).astype(np.float32),6)[...,None]
ring=(hide[...,0]>.02)&(hide[...,0]<.4); d=np.median(key[ring],0)-np.median(pl[ring],0); print('plate tone',d.round(1)); bgk=key*(1-hide)+np.clip(pl+d*.5,0,255)*hide
# the raised, beckoning arm: three drawings, hers; only the right-hand side of the figure comes from them
def arm(n):
    r=affine_to(g,gload(n),(int(200*k),int(250*k),int(620*k),int(1300*k))); m=matte2(r); return np.dstack([m[...,:3],m[...,3]])
R1=arm('arm1'); DA=(np.abs(R1-np.dstack([q[...,:3],q[...,3]])).max(2)>38)&(kx>655)&(ky>500)
DA=nd.binary_opening(DA,iterations=2); DA=nd.binary_closing(np.pad(DA,40),iterations=14)[40:-40,40:-40]; W1=np.clip(nd.gaussian_filter(nd.binary_dilation(DA,iterations=7).astype(np.float32),2.2),0,1)*np.clip((kx-655)/14,0,1)
base0=base; base=base0*(1-W1[...,None])+premul(R1)*W1[...,None]; HANDS=[base]
for n in('arm2','arm3'):
    r=premul(arm(n)); w=(np.clip((kx-742)/10,0,1)*np.clip((795-ky)/14,0,1))[...,None]; w=np.maximum(w,0); HANDS.append(base*(1-w)+r*w)
HS=[(0,0)]
for c in(18,31,44): HS+=[(c,1),(c+2,2),(c+6,1),(c+8,0)]
C=(215,130,685,600); F=Face(S2+'crop.png',C); B=[(550,790,960,1040),(370,560,1000,790)]
m1=[(757,926,228,134,-12)]
F.add('shutm',S2+'raw-A.png',B,m1,8); F.add('half',S2+'raw-B.png',B,m1,8); F.add('oh',S2+'raw-C.png',B,m1,8)
F.add('shut',S2+'raw-A.png',B,[(505,655,150,86,-10),(830,600,130,80,-10)],8)
A2=premul(matte2(affine_to(g,gload(POSE),(int(250*k),int(1000*k),int(800*k),int(1600*k))))); fl=flows(base0,A2,scale=.5,smooth=10)[0]
FADE=np.clip((720*k-xx)/(50*k),0,1)*.75+.25; FADE=nd.gaussian_filter(FADE.astype(np.float32),8)[...,None]
X,Y=np.meshgrid(np.arange(KW,dtype=np.float32),np.arange(KH,dtype=np.float32))
def posed(A,w,by):
    fld=fl*float(w)*FADE; gx,gy=X-fld[...,0],Y-fld[...,1]
    for _ in range(3):
        fx=cv2.remap(fld,gx,gy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); gx,gy=X-fx[...,0],Y-fx[...,1]
    return np.clip(cv2.remap(A,gx,gy,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE),0,255)
V=22
# base drawing = the open laugh; she laughs first, then the words
MS=[(0,None),(8,'half'),(11,None),(15,'half'),(18,'shutm')]+[(V+a,m) for a,m in((0,'half'),(5,None),(8,'half'),(14,'shutm'),(15,'half'),(17,None),(21,'half'),(26,'shutm'),(36,'half'),(37,None),(40,'half'),(45,None))]
BL=[17]
def weights(f): return .55+.45*np.cos(2*np.pi*(f-4)/44)
hue=((bgk[...,1]>bgk[...,0]*.80)&(bgk[...,1]>bgk[...,2]*1.25)&(bgk.max(2)>40)).astype(np.float32); fol=nd.gaussian_filter(hue,8*k)*np.clip((330-ky)/90,0,1)
sway=Sway(bgk,np.clip(fol,0,1).astype(np.float32),5,3.1); mot=Stream(22,8,1,24,(1.2,2.6),.45,avoid=(500,640,330,300))
ns=nd.gaussian_filter(noise(H//4+80,W//4*2+80,5,((5,1),(10,.6),(20,.3))),5)
def light(f):
    t=f/30; ox=40+30*np.sin(t*.42)+6*t; oy=40+12*np.sin(t*.6+1); a=nd.map_coordinates(ns,np.mgrid[0:H//4,0:W//4].astype(np.float32)+np.array([oy,ox])[:,None,None],order=1,mode='wrap'); a=cv2.resize(a.astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC); return (1+.15*(np.clip((a-.42)/.22,0,1)-.5))[...,None]
def frame(f):
    t=f/30; u=f/(N-1); bg=cam(sway.at(t,1),1.0+.013*u,.45,.32); bg=cv2.GaussianBlur(bg,(0,0),1.6); lt=light(f); bg=np.clip(bg*lt,0,255)
    ha,hb,ht=track(HS,f); A=HANDS[hb].copy(); a_,b_,tt=track(MS,f); ims=[F.morph(a_,b_,tt)]
    for b in BL:
        if 0<=f-b<5: ims.append(F.img('shut') if f-b in(1,2,3) else F.img('shut')*.5+F.img(None)*.5)
    F.apply(A,ims); L=posed(A,weights(f),0); z=1.0+.02*u; bb=W/KW*z
    dy=-3.0*np.sin(2*np.pi*t/3.0); L=warp(L,bb,bb,W*.45-KW*.45*bb,H*.32-KH*.32*bb+dy+3)
    L[...,:3]*=lt; o=over(bg,np.clip(L,0,255)); mot.draw(o,t); return o
if __name__=='__main__':
    if len(sys.argv)>1: strip([frame(int(x)) for x in sys.argv[1].split(',')],D+'test.png',cols=5,w=420)
    else: encode(N,frame,'out/clips2/A5.mp4')
