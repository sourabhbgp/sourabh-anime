"""A7: 14.5 to 15.9 + 8 frame handles = 58 frames. The bag turns slowly to rest, the peel slips a little."""
import sys; sys.path.insert(0,'anim')
from figlib import *
from air import Sway,Stream,noise
D='anim/A7/'; N=58; k=KW/941; yy,xx=np.mgrid[0:KH,0:KW].astype(np.float32); ky,kx=yy/k,xx/k
g=lambda n: fitkey(load(up(D+n+'.png')))
key=g('key'); pl0=g('raw/plate'); tn=g('raw/turn')
pl=affine_to(key,pl0,((kx>715)|(ky>1345)).astype(np.float32))
tn=affine_to(key,tn,((kx<430)&(ky<380)&(kx>280)).astype(np.float32)) if False else tn
qt=matte2(tn)
gr=g('raw/green'); z0=matte2(gr)[...,3]>250; gr=affine_to(key,gr,nd.binary_erosion(z0,iterations=4).astype(np.float32)); qg=matte2(gr); al=qg[...,3]; m=al>40
bag=premul(np.dstack([np.where(nd.minimum_filter(al,7)[...,None]<250,qg[...,:3],key),al])); turn=premul(qt)
hide=nd.gaussian_filter(nd.binary_dilation(m,iterations=14).astype(np.float32),4)[...,None]*(1-np.clip((kx-716)/4,0,1))[...,None]*1.0
bg0=key*(1-hide)+pl*hide
P=Pose(bag,turn,None,10)
ns=nd.gaussian_filter(noise(H//4+80,W//4*2+80,5,((5,1),(10,.6),(20,.3))),5); mot=Stream(16,9,1,18,(1.4,3.0),.45)
def light(f):
    t=f/30; ox=40+30*np.sin(t*.42)+6*t; oy=40+12*np.sin(t*.6+1); a=nd.map_coordinates(ns,np.mgrid[0:H//4,0:W//4].astype(np.float32)+np.array([oy,ox])[:,None,None],order=1,mode='wrap'); a=cv2.resize(a.astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC); return (1+.12*(np.clip((a-.42)/.22,0,1)-.5))[...,None]
def A(m): return np.vstack([np.float32(m),[0,0,1]])
def rot(deg,px,py): c,s=np.cos(np.radians(deg)),np.sin(np.radians(deg)); return A([[c,-s,px-c*px+s*py],[s,c,py-s*px-c*py]])
def aff(L,M,bv=cv2.BORDER_CONSTANT): return np.clip(cv2.warpAffine(L,M[:2].astype(np.float32),(W,H),flags=cv2.INTER_CUBIC,borderMode=bv),0,255)
def frame(f):
    t=f/30; z=1.012+.02*f/(N-1); s=W/KW*z; fx,fy=.45*KW,.5*KH; C=A([[s,0,W*.45-fx*s],[0,s,H*.5-fy*s]])
    bg=aff(bg0.astype(np.float32),C,cv2.BORDER_REPLICATE)
    e=np.exp(-t/.75); tw=1-ease(min(1,(f+2)/44)) ; w=tw                     # 1 = turned, 0 = the approved picture
    L=P.at(bag,w*.999) if w>0 else bag
    ang=.8*e*(1+np.cos(2*np.pi*t/1.35+.4))
    bg=over(bg,aff(L,C@rot(ang,352*k,-260*k))); bg=np.clip(bg*light(f),0,255); mot.draw(bg,t); return bg
if __name__=='__main__':
    if len(sys.argv)>1: strip([frame(int(x)) for x in sys.argv[1].split(',')],D+'test.png',cols=5,w=420)
    else: encode(N,frame,'out/clips2/A7.mp4')
