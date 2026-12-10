"""8 wind drawings -> registered to the key, locked to the key outside the moving zone, plus one flow in-between each = 16 drawings."""
import sys; sys.path.insert(0,__file__.rsplit('/',2)[0])
import os; os.chdir(__file__.rsplit('/',3)[0])
from fxb import *
import cv2
D='anim/S1-02/'; k=KW/941
key=fitkey(load(D+'key-hd.png')); gr=fitkey(load(up(D+'raw/green.png')))
def gray(a): return cv2.cvtColor(np.clip(a,0,255).astype(np.uint8),cv2.COLOR_RGB2GRAY)
def box(v): return [int(x*k) for x in v]
yy,xx=np.mgrid[0:KH,0:KW].astype(np.float32)
def reg(a,ref,b):
    x0,y0,x1,y1=box(b); t=gray(ref)[y0:y1,x0:x1]; p=14; best=None
    for s in (0.994,0.996,0.998,1.0,1.002,1.004,1.006):
        M=np.float32([[s,0,KW*.5*(1-s)],[0,s,KH*.36*(1-s)]]); w=cv2.warpAffine(gray(a),M,(KW,KH))
        r=cv2.matchTemplate(w[y0-p:y1+p,x0-p:x1+p],t,cv2.TM_CCOEFF_NORMED); _,v,_,l=cv2.minMaxLoc(r)
        if best is None or v>best[0]: best=(v,s,l[0]-p,l[1]-p)
    v,s,dx,dy=best; M=np.float32([[s,0,KW*.5*(1-s)-dx],[0,s,KH*.36*(1-s)-dy]])
    return cv2.warpAffine(a,M,(KW,KH),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE),best
FACE=(330,470,650,740)
g2,b=reg(gr,key,FACE); print('green',b)
base=matte(g2); Al=base[...,3]
# the approved key's own pixels for him, with the matte
base=np.dstack([key,Al]); edge=(Al<250)[...,None]; base[...,:3]=np.where(edge,matte(g2)[...,:3],key)
# locked zone: face + inner hair mass + neck + outer sleeves
def ell(cx,cy,rx,ry,f): d=np.hypot((xx/k-cx)/rx,(yy/k-cy)/ry); return np.clip((1-d)/f+.5,0,1)
lock=np.maximum.reduce([ell(487,560,185,205,.14), ell(470,400,165,150,.35), ((np.abs(xx/k-485)<150)&(yy/k>560)&(yy/k<735)).astype(np.float32)*0])
neck=np.clip((75-np.abs(xx/k-485))/15,0,1)*np.clip((yy/k-640)/20,0,1)*np.clip((880-yy/k)/20,0,1); lock=np.maximum(lock,neck)
sl=np.clip((120-xx/k)/40,0,1)+np.clip((xx/k-850)/40,0,1); lock=np.maximum(lock,np.clip(sl,0,1)*np.clip((yy/k-900)/60,0,1)); lock=np.clip(lock,0,1)[...,None]
pb=premul(base); out=[]
den=lambda a:(a[...,2]>a[...,0]+18)&(a[...,2]>75)&(a[...,2]<190)&(a[...,1]>55)
Lk=cv2.cvtColor(np.clip(key,0,255).astype(np.uint8),cv2.COLOR_RGB2LAB).astype(np.float32); z=(yy/k>900)&den(key)&(Al>250); mk,sk=Lk[z].mean(0),Lk[z].std(0)
for n in ('2','23','3','34','4','5','6','67','7','78','8'):
    a,b=reg(fitkey(load(up(D+f'raw/w{n}.png'))),key,FACE)
    q=matte(a); rgb=np.clip(q[...,:3],0,255).astype(np.uint8); d=den(q[...,:3].astype(np.float32))&(yy/k>740)&(q[...,3]>200)
    L=cv2.cvtColor(rgb,cv2.COLOR_RGB2LAB).astype(np.float32); m=L[d].mean(0); w=nd.gaussian_filter(nd.binary_opening(d,iterations=1).astype(np.float32),1.5)[...,None]
    L2=L+(mk-m)*np.array([1,1,1]); q[...,:3]=q[...,:3]*(1-w)+cv2.cvtColor(np.clip(L2,0,255).astype(np.uint8),cv2.COLOR_LAB2RGB).astype(np.float32)*w
    print(n,b,(mk-m).round(1)); out.append(premul(q)*(1-lock)+pb*lock)
for n,p in enumerate(out):
    u=p.copy(); al=np.maximum(u[...,3:],1); u[...,:3]=np.clip(u[...,:3]*255/al,0,255); Image.fromarray(np.clip(u+.5,0,255).astype(np.uint8),'RGBA').save(D+f'wave/{n:02d}.png',compress_level=1)
ims=[Image.fromarray(np.clip(p[...,:3]+np.array([200,170,150])*(1-p[...,3:]/255),0,255).astype(np.uint8)).crop((0,60,1188,2000)).resize((430,702)) for p in out]
s=Image.new('RGB',(430*6,702*2))
for n,m in enumerate(ims): s.paste(m,((n%6)*430,(n//6)*702))
s.save(D+'wave/sheet.png')
