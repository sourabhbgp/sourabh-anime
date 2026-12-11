"""A2 (1.8 to 3.7, from behind) and A3 (3.7 to 5.6, collar), drawn versions. 57 + 16 = 73 frames each. python anim/build23.py A2 [frames]"""
import sys; sys.path.insert(0,'anim')
SH=sys.argv[1]
from figlib import *; from air import *
import cv2
D=f'anim/{SH}/'; R=D+'raw/'; N=73; k=KW/941; A2=SH=='A2'
yy,xx=np.mgrid[0:KH,0:KW].astype(np.float32); ky,kx=yy/k,xx/k
key=fitkey(load(up('board/frames/'+SH+'.png')))
# locked zone, in 941 px: what must not move between wind drawings
BOX=(int(330*k),int(1000*k),int(900*k),int(1650*k)) if A2 else (int(300*k),int(60*k),int(720*k),int(560*k))
def clean(m):
    """drop loose bits of matte away from the figure; in A2 paint out white slivers in the hair"""
    al=m[...,3]; lab,n=nd.label(al>40); 
    if n>1:
        sz=nd.sum(al>40,lab,range(1,n+1)); keep=nd.binary_dilation(lab==1+int(np.argmax(sz)),iterations=3); m=m.copy(); m[...,3]=np.where(keep,al,0)
    if A2:
        c=np.clip(m[...,:3],0,255).astype(np.uint8); mn=c.min(2); sl=(mn>92)&((c.max(2)-mn)<70)&(ky<1000)&(m[...,3]>20); sl=nd.binary_dilation(sl,iterations=6); print('sliver px',int(sl.sum()))
        if sl.any(): m=m.copy(); m[...,:3]=cv2.inpaint(c,sl.astype(np.uint8),4,cv2.INPAINT_TELEA); m[...,3]=np.where(sl&(nd.minimum_filter(m[...,3],3)>0),255,m[...,3])
    return m
def g(n): return affine_to(gr0,fitkey(load(up(R+n+'.png'))),BOX)
gr0=key; gr=affine_to(key,fitkey(load(up(R+'green.png'))),BOX); gr0=gr
q=clean(matte(gr)); Al=q[...,3:]; base=premul(np.dstack([np.where(Al<250,q[...,:3],key),Al[...,0]]))
pl=fitkey(load(up(R+'plate.png'))) if os.path.exists(R+'plate.png') else key
hide=nd.gaussian_filter((nd.maximum_filter(Al[...,0],141 if A2 else 51)>50).astype(np.float32),14 if A2 else 7)[...,None]; ring=(hide[...,0]>.02)&(hide[...,0]<.4); d=np.median(key[ring]-pl[ring],0); print('plate tone',d.round(1)); bgk=key*(1-hide)+np.clip(pl+d,0,255)*hide
# zone where the wind drawings show: everything else keeps the approved picture
if A2:
    rr=np.hypot(kx-490,(ky-690)/1.05); z=np.clip((rr-185)/60,0,1)*np.clip((1000-ky)/40,0,1); z=np.maximum(z,np.clip((330-kx)/50,0,1)*np.clip(1-np.abs(ky-1085)/95,0,1)*1.0); z=np.clip(z*1.6,0,1)
else:
    ed=np.interp(ky[:,0],[0,120,330,420,520,700,900,1050,1300,1672],[215,235,330,330,300,360,640,700,690,660]); z=np.clip((ed[:,None]-kx)/40,0,1)
z=z.astype(np.float32)[...,None]; Lk=cv2.cvtColor(np.clip(key,0,255).astype(np.uint8),cv2.COLOR_RGB2LAB).astype(np.float32)
den=lambda a:(a[...,2]>a[...,0]+10)&(a[...,2]>60)&(a[...,2]<150)&(a[...,0]>45)&(a[...,1]>55)
nav=lambda a:(a[...,2]>a[...,0]+18)&(a[...,0]<48)&(a[...,2]>45)&(a[...,2]<110)
WV=[base]
for i in range(1,5):
    if not os.path.exists(R+f'w{i}.png'): continue
    a=g(f'w{i}'); m=clean(matte(a)); c=m[...,:3]
    for f_ in (den,nav):
        s=f_(c)&(m[...,3]>250)&(kx<700); t=f_(key)&(Al[...,0]>250)&(kx<700)
        if A2: continue
        if s.sum()>2000: w=nd.gaussian_filter(nd.binary_opening(s,iterations=2).astype(np.float32),2)[...,None]; dt=np.median(key[t],0)-np.median(c[s],0); print(i,'tone',dt.round(1)); c=np.clip(c+dt*w,0,255)
    p=premul(np.dstack([c,m[...,3]])); WV.append(p*z+base*(1-z))
M=len(WV); FL=[]
if A2: FL=[flows(WV[i],WV[(i+1)%M]) for i in range(M)]
else:
    from wave3 import *
    DF,X9,Y9=fields(5); sz=(KW//2,KH//2)
    for i in range(M): j=(i+1)%M; FL.append(flows_init(WV[i],WV[j],init(DF[i],DF[j],X9,Y9,sz),init(DF[j],DF[i],X9,Y9,sz)))
PER=7.5 if A2 else 8.0     # frames per drawing
def wind(f):
    p=(f/PER+.35)%M; i=int(p); return mid(WV[i],WV[(i+1)%M],FL[i],p-i)
WN=-1 if A2 else -1        # wind to picture left in A2; in A3 straight back, his jacket goes left
if A2:
    hue=((bgk[...,1]>bgk[...,2]*1.2)&(bgk[...,0]<235)).astype(np.float32); fol=nd.gaussian_filter(hue,7*k)*np.clip(np.maximum((380-ky)/80*(kx>370),np.minimum((ky-760)/90,(1250-ky)/80)),0,1); sw=Sway(bgk,np.clip(fol,0,1).astype(np.float32),6,2.3)
    rays=Rays('left',.22); back=Stream(80,3,WN,110,(1.2,2.8),.75,rise=-.45); fr=Stream(36,4,WN,220,(1.6,3.8),.7,rise=-.4); cur=Curls(11,WN,900,1500,140,.22); A=(.50,.40)
else:
    rays=Rays('right',.18); back=Stream(34,3,WN,90,(1.2,2.6),.7,rise=-.4,y0=0,y1=800); fr=Stream(30,4,WN,200,(1.4,3.4),.6,rise=-.35); A=(.50,.34)
STEP=34.   # frames per step, the same walk as A4
def frame(f):
    t=f/30; u=f/(N-1); bob=-np.cos(2*np.pi*f/STEP); roll=np.sin(2*np.pi*f/(2*STEP)+.4)
    if A2: bg=cam(sw.at(t,WN),1.02+.012*u,*A,dx=-2*roll,dy=1.5*bob); bg=cv2.GaussianBlur(bg,(0,0),1.1)
    else: bg=cam(bgk,1.03+.012*u,*A,dx=-2*roll,dy=2*bob); bg=cv2.GaussianBlur(bg,(0,0),2)
    rays.draw(bg,t); back.draw(bg,t)
    if A2: cur.draw(bg,t)
    L=wind(f); amp=9 if A2 else 7; zz=(1.018 if A2 else 1.045)+.022*u; b=W/KW*zz
    bg=over(bg,warp(L,b,b,W*A[0]-KW*A[0]*b+(5 if A2 else 3.5)*roll,H*A[1]-KH*A[1]*b+amp*bob*.8))
    fr.draw(bg,t); return bg
if __name__=='__main__':
    if len(sys.argv)>2: strip([frame(int(x)) for x in sys.argv[2].split(',')],D+'test.png',cols=5,w=420)
    else: encode(N,frame,f'out/clips2/{SH}.mp4')
