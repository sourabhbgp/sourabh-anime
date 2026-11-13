"""v2: 1x Amma drawings on the fixed plate N (the SIDE-N master itself; the post stays in the plate).
Every pose is an in-place edit of KEY-B. Base = KEY-B inside the matte; an arm drawing replaces it only in the fixed
upper region R_UP, a head drawing only in the fixed head region R_HEAD. Per-drawing cel matte (character + wall shadow)."""
import numpy as np, os, sys, json
from PIL import Image, ImageDraw
from scipy import ndimage as ndi
import cv2
sys.path.insert(0,'work'); from reg import shift as pshift
N=np.asarray(Image.open('work/N.png').convert('RGB'),np.float32); H,W=N.shape[:2]
def load(p): return np.asarray(Image.open(p).convert('RGB').resize((W,H),Image.LANCZOS),np.float32)
def lum(a): return a[...,0]*.3+a[...,1]*.59+a[...,2]*.11
def move(a,dx,dy): return np.stack([ndi.shift(a[...,c],(dy,dx),order=3,mode='nearest') for c in range(3)],-1)
def blur(a,s): return ndi.gaussian_filter(a,s)
G=json.load(open('work/geom.json'))
STATIC=G['STATIC']; CAL=G['CAL']
def reg(a):
    r=[pshift(lum(N)[y0:y1,x0:x1],lum(a)[y0:y1,x0:x1]) for x0,y0,x1,y1 in STATIC]
    dx,dy=float(np.median([v[0] for v in r])),float(np.median([v[1] for v in r])); return move(a,dx,dy),(round(dx,2),round(dy,2)),r
def cal(a):
    lpN,lpa=blur(N,(4,4,0)),blur(a,(4,4,0)); o=a.copy()
    for c in range(3):
        x=np.concatenate([lpa[y0:y1,x0:x1,c].ravel() for x0,y0,x1,y1 in CAL]); y=np.concatenate([lpN[y0:y1,x0:x1,c].ravel() for x0,y0,x1,y1 in CAL])
        p=np.polyfit(x,y,1); o[...,c]=np.clip(a[...,c]*p[0]+p[1],0,255)
    return o
names=['KEY-B','KEY-A','IB-1','IB-2','IB-3','IB-4','HEAD-1','HEAD-2','KEY-S']
D={}
for n in names:
    a,s,r=reg(load(n+'.png')); D[n]=cal(a); print(n,'shift',s,[v[:2] for v in r])
B=D['KEY-B']
yy,xx=np.mgrid[0:H,0:W]
bx0,by0,bx1,by1=G['INBOX']
inbox=(xx>=bx0)&(xx<bx1)&(yy>=by0)&(yy<by1)
(fx0,fy0),(fx1,fy1)=G['FOOT']                      # wall foot behind her: below it is floor and mat
matzone=yy>fy0+(xx-fx0)*(fy1-fy0)/(fx1-fx0)-6
def dm(a,b,s=2.5): return np.abs(blur(a,(s,s,0))-blur(b,(s,s,0))).max(2)
def rawmask(X):
    d=dm(X,N); c=(np.where(matzone,d>G['T_MAT'],d>G['T_WALL'])|(dm(X,N,1.0)>30)|((dm(X,N,1.2)>20)&(R_HEAD>0.5)))&inbox      # the sharp pass keeps thin ink outlines (skin is wall-coloured here)
    Xb,Nb=blur(X,(2.5,2.5,0)),blur(N,(2.5,2.5,0)); sat=(Xb.max(2)-Xb.min(2))/(Xb.max(2)+1)
    c&=~((lum(Xb)-lum(Nb)>5)&(sat>0.42)&~matzone&(yy<G['HALO_Y']))     # a brightened bare wall above the head is not character
    return c
def clean(c,grow):
    c=ndi.binary_closing(c,iterations=2); lab,k=ndi.label(c); sz=ndi.sum(c,lab,range(1,k+1)); c=np.isin(lab,1+np.where(sz>600)[0])
    c=ndi.binary_fill_holes(ndi.binary_closing(np.pad(c,20),iterations=16)[20:-20,20:-20]); c=ndi.binary_opening(c,iterations=2); return ndi.binary_dilation(c,iterations=grow)
def region(kind,pts,f):
    m=Image.new('L',(W,H),0); d=ImageDraw.Draw(m)
    d.ellipse(pts,fill=255) if kind=='e' else d.polygon([tuple(p) for p in pts],fill=255)
    return np.clip(blur(np.asarray(m,np.float32)/255,f),0,1)
R_UP=region('p',G['R_UP'],6); R_HEAD=region('e',G['R_HEAD'],7)
def mix(a,b,m): return a*(1-m[...,None])+b*m[...,None]
MATTES={}; F={}
def frame(key,body,head=None):
    X=mix(B,D[body],R_UP)
    if head: X=mix(X,D[head],R_HEAD)
    MATTES[key]=np.clip(blur(clean(rawmask(X),3).astype(np.float32),2.0),0,1); F[key]=mix(N,X,MATTES[key])
frame('a','KEY-A'); frame('i1','IB-1'); frame('i2','IB-2'); frame('i3','IB-3'); frame('i4h1','IB-4','HEAD-1')
frame('bh1','KEY-B','HEAD-1'); frame('bh2','KEY-B','HEAD-2'); frame('s','KEY-B','KEY-S')
# NO TEARS: the pale streak and dab under her near eye read as a tear track. Paint them out to skin on every head drawing
# (dark round freckles stay). One cheek box per head drawing, in plate px.
CHEEK={'a':(1014,344,1052,374),'i1':(1014,344,1052,374),'i2':(1014,344,1052,374),'i3':(1014,344,1052,374),
       'i4h1':(1020,320,1052,350),'bh1':(1020,320,1052,350),'bh2':(1044,320,1074,350),'s':(1054,308,1082,332)}
def cheek(fr,box):
    x0,y0,x1,y1=box; reg=fr[y0:y1,x0:x1]; l=lum(reg); sat=(reg.max(2)-reg.min(2))/(reg.max(2)+1)
    m=((l>np.median(l)+14)&(sat<np.median(sat)-0.05)).astype(np.uint8); m=cv2.dilate(m,np.ones((3,3),np.uint8))
    mk=np.zeros(fr.shape[:2],np.uint8); mk[y0:y1,x0:x1]=m
    return cv2.inpaint(np.clip(fr,0,255).astype(np.uint8),mk,3,cv2.INPAINT_TELEA).astype(np.float32),int(m.sum())
for k in F:
    F[k],npx=cheek(F[k],CHEEK[k]); print('cheek',k,npx,'px painted')
json.dump(CHEEK,open('work/cheek.json','w'))
os.makedirs('work/f1x',exist_ok=True)
for k,f in F.items(): Image.fromarray(np.clip(f,0,255).astype(np.uint8)).save('work/f1x/%s.png'%k)
np.savez_compressed('work/MATTES.npz',**MATTES)
x0,y0,x1,y1=G['VIEW']; w,h=x1-x0,y1-y0
ks=list(F); cs=Image.new('RGB',(4*w,2*h),(255,0,255))
for i,k in enumerate(ks):
    mg=np.zeros_like(N); mg[...,0]=255; mg[...,2]=255
    cs.paste(Image.fromarray(np.clip(mix(mg,F[k],MATTES[k]),0,255).astype(np.uint8)).crop((x0,y0,x1,y1)),((i%4)*w,(i//4)*h))
cs.save('work/mattes-all.jpg',quality=90)
