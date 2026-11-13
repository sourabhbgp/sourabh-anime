"""S1-14: the bowed Amma = the pilot's KEY-B itself (hands in lap, head bowed), same matte method as prod/pilots/s1-06/work/frames.py.
Run from prod/cuts/S1-14: uv run -q --with numpy --with pillow --with scipy --with opencv-python-headless python frames14.py"""
import numpy as np, os, sys, json, subprocess
from PIL import Image, ImageDraw
from scipy import ndimage as ndi
import cv2
sys.path.insert(0,'work'); from reg import shift as pshift
PIL_DIR='../../pilots/s1-06/'
N=np.asarray(Image.open('work/N.png').convert('RGB'),np.float32); H,W=N.shape[:2]
def load(p): return np.asarray(Image.open(p).convert('RGB').resize((W,H),Image.LANCZOS),np.float32)
def lum(a): return a[...,0]*.3+a[...,1]*.59+a[...,2]*.11
def move(a,dx,dy): return np.stack([ndi.shift(a[...,c],(dy,dx),order=3,mode='nearest') for c in range(3)],-1)
def blur(a,s): return ndi.gaussian_filter(a,s)
G=json.load(open('work/geom.json')); STATIC=G['STATIC']; CAL=G['CAL']
def reg(a):
    r=[pshift(lum(N)[y0:y1,x0:x1],lum(a)[y0:y1,x0:x1]) for x0,y0,x1,y1 in STATIC]
    dx,dy=float(np.median([v[0] for v in r])),float(np.median([v[1] for v in r])); return move(a,dx,dy),(round(dx,2),round(dy,2))
def cal(a):
    lpN,lpa=blur(N,(4,4,0)),blur(a,(4,4,0)); o=a.copy()
    for c in range(3):
        x=np.concatenate([lpa[y0:y1,x0:x1,c].ravel() for x0,y0,x1,y1 in CAL]); y=np.concatenate([lpN[y0:y1,x0:x1,c].ravel() for x0,y0,x1,y1 in CAL])
        p=np.polyfit(x,y,1); o[...,c]=np.clip(a[...,c]*p[0]+p[1],0,255)
    return o
a,s=reg(load(PIL_DIR+'KEY-B.png')); B=cal(a); print('KEY-B shift',s)
yy,xx=np.mgrid[0:H,0:W]
bx0,by0,bx1,by1=G['INBOX']; inbox=(xx>=bx0)&(xx<bx1)&(yy>=by0)&(yy<by1)
(fx0,fy0),(fx1,fy1)=G['FOOT']; matzone=yy>fy0+(xx-fx0)*(fy1-fy0)/(fx1-fx0)-6
def dm(a,b,s=2.5): return np.abs(blur(a,(s,s,0))-blur(b,(s,s,0))).max(2)
def region(kind,pts,f):
    m=Image.new('L',(W,H),0); d=ImageDraw.Draw(m)
    d.ellipse(pts,fill=255) if kind=='e' else d.polygon([tuple(p) for p in pts],fill=255)
    return np.clip(blur(np.asarray(m,np.float32)/255,f),0,1)
R_HEAD=region('e',G['R_HEAD'],7)
def rawmask(X):
    d=dm(X,N); c=(np.where(matzone,d>G['T_MAT'],d>G['T_WALL'])|(dm(X,N,1.0)>30)|((dm(X,N,1.2)>20)&(R_HEAD>0.5)))&inbox
    Xb,Nb=blur(X,(2.5,2.5,0)),blur(N,(2.5,2.5,0)); sat=(Xb.max(2)-Xb.min(2))/(Xb.max(2)+1)
    c&=~((lum(Xb)-lum(Nb)>5)&(sat>0.42)&~matzone&(yy<G['HALO_Y'])); return c
def clean(c,grow):
    c=ndi.binary_closing(c,iterations=2); lab,k=ndi.label(c); sz=ndi.sum(c,lab,range(1,k+1)); c=np.isin(lab,1+np.where(sz>600)[0])
    c=ndi.binary_fill_holes(ndi.binary_closing(np.pad(c,20),iterations=16)[20:-20,20:-20]); c=ndi.binary_opening(c,iterations=2); return ndi.binary_dilation(c,iterations=grow)
def mix(a,b,m): return a*(1-m[...,None])+b*m[...,None]
MT=np.clip(blur(clean(rawmask(B),3).astype(np.float32),2.0),0,1); F=mix(N,B,MT)
x0,y0,x1,y1=(1014,344,1052,374)      # the pale streak under her near eye reads as a tear: painted out, as in the pilot (same box as its KEY-B head)
r=F[y0:y1,x0:x1]; l=lum(r); sat=(r.max(2)-r.min(2))/(r.max(2)+1)
m=((l>np.median(l)+14)&(sat<np.median(sat)-0.05)).astype(np.uint8); m=cv2.dilate(m,np.ones((3,3),np.uint8))
mk=np.zeros(F.shape[:2],np.uint8); mk[y0:y1,x0:x1]=m
F=cv2.inpaint(np.clip(F,0,255).astype(np.uint8),mk,3,cv2.INPAINT_TELEA); print('cheek px painted',int(m.sum()))
Image.fromarray(F).save('work/b-1x.png'); np.save('work/MATTE-b.npy',MT)
BIN=os.path.expanduser('~/tools/realesrgan/realesrgan-ncnn-vulkan'); MOD=os.path.expanduser('~/tools/realesrgan/models')
subprocess.run([BIN,'-i','work/b-1x.png','-o','work/b-2x.png','-m',MOD,'-n','realesr-animevideov3','-s','2'],check=True,capture_output=True)
AB=(860,160,1352,800); K=2
up=np.asarray(Image.fromarray((MT*255).astype(np.uint8)).resize((W*K,H*K),Image.BICUBIC))
im=np.asarray(Image.open('work/b-2x.png').convert('RGB')); xa,ya,xb,yb=[v*K for v in AB]
OUT='../../../video/s1-prod/s1-14/assets'; os.makedirs(OUT,exist_ok=True)
Image.fromarray(np.dstack([im[ya:yb,xa:xb],up[ya:yb,xa:xb]]),'RGBA').save(OUT+'/amma-b.png')
json.dump({'AB':[v*K for v in AB],'W':W*K,'H':H*K},open('work/boxes.json','w')); print('ok')
