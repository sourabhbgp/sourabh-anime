"""A5 v3: body completely still (no sway warp, no bob), figure and wall share ONE push, one soft beckon. v2 notes: A5: 10.6 to 12.4 + 8 frame handles = 70 frames. t_abs = 10.6+(f-8)/30. "Jaldi chal" from f 23, "kachre" from f 59."""
import sys; sys.path.insert(0,'anim')
from figlib import *; import cv2
from air import Sway,Stream,noise
D='anim/A5/'; S2='anim/S2-02/'; N=70; k=KW/941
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
# in-betweens of the beckon: the palm's own fingers foreshortened towards us (squeezed along the finger line from the knuckles; thumb, palm, wrist untouched)
def squeeze(c,ox=760,oy=400):
    Yf,Xf=np.mgrid[0:750,0:428].astype(np.float32); nx,ny=.46,-.888; q=(Xf-305)*nx+(Yf-425)*ny; dq=np.where(q>0,q/c-q,0)*np.clip((Xf-243)/8,0,1)*np.clip((560-Yf)/40,0,1)
    o=base.copy(); o[oy:oy+750,ox:ox+428]=np.clip(cv2.remap(base[oy:oy+750,ox:ox+428],(Xf+dq*nx).astype(np.float32),(Yf+dq*ny).astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT),0,255); return o
CURL,HALF=HANDS[1],HANDS[2]; HANDS=[base,squeeze(.86),squeeze(.64),HALF,CURL]
# ONE soft "come on" on "Jaldi chal": palm, half curl, curl, half curl, palm, then it rests open
HS=[(0,0),(23,1),(25,2),(27,3),(30,4),(35,3),(38,2),(40,1),(42,0)]
def hand(f): return [h for a,h in HS if f>=a][-1]
C=(215,130,685,600); F=Face(S2+'crop.png',C); B=[(550,790,960,1040),(370,560,1000,790)]
m1=[(757,926,228,134,-12)]
F.add('shutm',S2+'raw-A.png',B,m1,8); F.add('half',S2+'raw-B.png',B,m1,8); F.add('oh',S2+'raw-C.png',B,m1,8)
F.add('shut',S2+'raw-A.png',B,[(505,655,150,86,-10),(830,600,130,80,-10)],8)
V=22
# base drawing = the open laugh; she laughs first, then the words
MS=[(0,None),(8,'half'),(11,None),(15,'half'),(18,'shutm')]+[(V+a,m) for a,m in((0,'half'),(5,None),(8,'half'),(14,'shutm'),(15,'half'),(17,None),(21,'half'),(26,'shutm'),(36,'half'),(37,None),(40,'half'),(45,None))]
BL=[17]
hue=((bgk[...,1]>bgk[...,0]*.80)&(bgk[...,1]>bgk[...,2]*1.25)&(bgk.max(2)>40)).astype(np.float32); fol=nd.gaussian_filter(hue,8*k)*np.clip((330-ky)/90,0,1)
sway=Sway(bgk,np.clip(fol,0,1).astype(np.float32),5,3.1); mot=Stream(22,8,1,24,(1.2,2.6),.45,avoid=(500,640,330,300))
ns=nd.gaussian_filter(noise(H//4+80,W//4*2+80,5,((5,1),(10,.6),(20,.3))),5)
def light(f):
    t=f/30; ox=40+30*np.sin(t*.42)+6*t; oy=40+12*np.sin(t*.6+1); a=nd.map_coordinates(ns,np.mgrid[0:H//4,0:W//4].astype(np.float32)+np.array([oy,ox])[:,None,None],order=1,mode='wrap'); a=cv2.resize(a.astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC); return (1+.15*(np.clip((a-.42)/.22,0,1)-.5))[...,None]
def frame(f):
    t=f/30; u=f/(N-1); z=1.004+.016*u; bg=cam(sway.at(t,1),z,.45,.32); bg=cv2.GaussianBlur(bg,(0,0),1.6); lt=light(f); bg=np.clip(bg*lt,0,255)
    A=HANDS[hand(f)].copy(); a_,b_,tt=track(MS,f); ims=[F.morph(a_,b_,tt)]
    for b in BL:
        if 0<=f-b<5: ims.append(F.img('shut') if f-b in(1,2,3) else F.img('shut')*.5+F.img(None)*.5)
    F.apply(A,ims); bb=W/KW*z; L=warp(A,bb,bb,W*.45-KW*.45*bb,H*.32-KH*.32*bb)   # same push, same centre as the wall
    L[...,:3]*=lt; o=over(bg,np.clip(L,0,255)); mot.draw(o,t); return o
if __name__=='__main__':
    if len(sys.argv)>1: strip([frame(int(x)) for x in sys.argv[1].split(',')],D+'test3.png',cols=5,w=420)
    else: encode(N,frame,'out/clips2/A5v3.mp4')
