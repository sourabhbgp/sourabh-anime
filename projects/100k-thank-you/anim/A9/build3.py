"""A9 v3: body completely still (no chin warp, no bob), figure and wall share ONE push. A9: 23.4 to 25.4 + 8 frame handles = 76 frames. t_abs = 23.4+(f-8)/30. Line starts at f 23 (23.90)."""
import sys; sys.path.insert(0,'anim')
from figlib import *; import cv2
from air import Sway,Stream,noise
D='anim/A9/'; S2='anim/S2-04/'; N=76; k=KW/941
key=np.asarray(Image.open(S2+'key-hd.png').convert('RGB').resize((KW,KH),Image.LANCZOS)).astype(np.float32); yy,xx=np.mgrid[0:KH,0:KW].astype(np.float32); ky,kx=yy/k,xx/k
def gload(n): return fitkey(load(up(D+n+'.png')))
g=affine_to(key,gload('green'),(int(300*k),int(250*k),int(700*k),int(1200*k))); q=matte2(g); Al=q[...,3:]
base=premul(np.dstack([np.where(Al<250,q[...,:3],key),Al[...,0]]))
pl=affine_to(key,gload('plate'),(int(700*k),0,KW,int(700*k))); hide=nd.gaussian_filter((nd.maximum_filter(Al[...,0],31)>40).astype(np.float32),6)[...,None]
ring=(hide[...,0]>.02)&(hide[...,0]<.4); d=np.median(key[ring],0)-np.median(pl[ring],0); print('plate tone',d.round(1)); bgk=key*(1-hide)+np.clip(pl+d*.5,0,255)*hide
C=(85,250,685,850); F=Face(S2+'crop.png',C); B=[(600,730,1000,960),(380,400,1060,680)]
m1=[(800,852,208,124,-10)]
F.add('half',S2+'raw-A.png',B,m1,8); F.add('ah',S2+'raw-B.png',B,m1,8); F.add('shut',S2+'raw-A.png',B,[(535,528,158,122,-10),(926,482,130,106,-10)],8)
V=22
MS=[(0,None)]+[(V+a,m) for a,m in((1,'half'),(2,'ah'),(4,None),(5,'half'),(7,'ah'),(9,'half'),(13,'ah'),(15,'half'),(16,None),(18,'half'),(19,'ah'),(21,'half'),(23,None))]
BL=[52]      # after her line; none in the first 20 frames, she appears with eyes open
hue=((bgk[...,1]>bgk[...,0]*.80)&(bgk[...,1]>bgk[...,2]*1.25)&(bgk.max(2)>40)).astype(np.float32); fol=nd.gaussian_filter(hue,8*k)*np.clip((330-ky)/90,0,1)
sway=Sway(bgk,np.clip(fol,0,1).astype(np.float32),5,3.1); mot=Stream(22,8,1,24,(1.2,2.6),.45,avoid=(500,640,330,300))
ns=nd.gaussian_filter(noise(H//4+80,W//4*2+80,5,((5,1),(10,.6),(20,.3))),5)
def light(f):
    t=f/30; ox=40+30*np.sin(t*.42)+6*t; oy=40+12*np.sin(t*.6+1); a=nd.map_coordinates(ns,np.mgrid[0:H//4,0:W//4].astype(np.float32)+np.array([oy,ox])[:,None,None],order=1,mode='wrap'); a=cv2.resize(a.astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC); return (1+.15*(np.clip((a-.42)/.22,0,1)-.5))[...,None]
def frame(f):
    t=f/30; u=f/(N-1); z=1.004+.016*u; bg=cam(sway.at(t,1),z,.47,.34); bg=cv2.GaussianBlur(bg,(0,0),2.2); lt=light(f); bg=np.clip(bg*lt,0,255)
    A=base.copy(); a_,b_,tt=track(MS,f); ims=[F.morph(a_,b_,tt)]
    for b in BL:
        if 0<=f-b<5: ims.append(F.img('shut') if f-b in(1,2,3) else F.img('shut')*.5+F.img(None)*.5)
    F.apply(A,ims); bb=W/KW*z; L=warp(A,bb,bb,W*.47-KW*.47*bb,H*.34-KH*.34*bb)   # same push, same centre as the wall
    L[...,:3]*=lt; o=over(bg,np.clip(L,0,255)); mot.draw(o,t); return o
if __name__=='__main__':
    if len(sys.argv)>1: strip([frame(int(x)) for x in sys.argv[1].split(',')],D+'test3.png',cols=5,w=420)
    else: encode(N,frame,'out/clips2/A9v3.mp4')
