"""Papa leaving (r3d): solid, behind the boy's matte, on the approved empty-arch plate. Half-turn, then one real step: the foot he stands on stays
at one place on the floor (PIN) while the body passes over it. Placed by scale + move only."""
import os,sys
P='/Users/sourabh/Desktop/sourabh-anime/projects/reel16-kitne-aaye/'; os.chdir(P+'board/work-s2r3b/r1'); sys.dont_write_bytecode=True; sys.path[:0]=['..','.']
from lib import *; from papa_reg import key
E=load('out/E3b-empty.png'); H,W=E.shape[:2]; boy=cv2.imread('masks/E3-boy.png',0)/255.
T=cv2.imread('layers/E3-papa-turn.png',-1); T=cv2.cvtColor(T,cv2.COLOR_BGRA2RGBA).astype(np.float32); Ta=T[...,3]/255; T=T[...,:3]
A=P+'video/s2r3d/work/art/'
def fig(n,x0=0,x1=None):
    im=load(A+n); im=im[:,x0:x1]; im=np.ascontiguousarray(im); o,a=key(im); ys,xs=np.nonzero(a>.5); return o,a,(xs.min(),xs.max(),ys.min(),ys.max())
def low(a,b,x0,x1):          # span of a foot: lowest 22 px (at figure height 860) between x0 and x1
    h=b[3]-b[2]; z=a[int(b[3]-.030*h):b[3]+1]>.5; xs=np.nonzero(z.any(0))[0]; xs=xs[(xs>=x0)&(xs<=x1)]; return (xs.min()+xs.max())/2
med=lambda im,m:np.median(im[m],0)
def mats(im,a):              # trousers and sweater by colour, as masks
    r,g,b=im[...,0],im[...,1],im[...,2]; mx=im.max(2); ys=np.nonzero((a>.5).any(1))[0]; y0,y1=ys[0],ys[-1]; yy=np.arange(im.shape[0])[:,None]
    tr=(mx<130)&(mx>28)&(a>.6)&(yy>y0+.47*(y1-y0))&(r-b<62)&(b<g+22); sw=(mx<125)&(mx>45)&(a>.6)&(yy>y0+.16*(y1-y0))&(yy<y0+.47*(y1-y0))&(b>r-4)
    k=lambda m:cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); sh=(mx>150)&(a>.6)&(yy>y0+.16*(y1-y0))&(yy<y0+.47*(y1-y0))&(b>r-14)&(r-g<34); return k(tr),k(sw),k(sh)
t0,s0,h0=mats(T,Ta); RT,RS,RH=med(T,t0>0),med(T,s0>0),med(T,h0>0); print('shirt',RH,'approved trousers',RT,'sweater',RS)
PIN=low(Ta,(0,218,205,976),0,110); print('planted foot x',PIN)
def place(o,a,b,s,cx,foot,x,ybot,name,sh):   # figure point (cx, bottom) -> (x, ybot)
    M=np.float32([[s,0,x-s*cx],[0,s,ybot-s*b[3]]]); w=lambda i:cv2.warpAffine(i.astype(np.float32),M,(W,H),flags=cv2.INTER_AREA if s>.8 else cv2.INTER_AREA)
    gain=[ref/np.maximum(med(o,m>0),1) for m,ref in zip(mats(o,a),(RT,RS,RH))]; print('  gain',[g.round(2).tolist() for g in gain])     # measured on the whole figure, not on the part still in the picture
    if s<.8: o,a=cv2.GaussianBlur(o,(0,0),.45),cv2.GaussianBlur(a,(0,0),.45)
    pi,pa=w(o*a[...,None]),np.clip(w(a),0,1); im=pi/np.maximum(pa,1e-3)[...,None]
    if name=='papa-step': pa[:300]=0                     # only a speck of hair was left at the picture edge
    for j,(m,g) in enumerate(zip(mats(im,np.maximum(pa,0)),gain)):
        if m.sum()<400: continue
        c=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))
        if j==2: c=(cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((15,15),np.uint8))&(im[...,2]>im[...,0]-32)).astype(np.uint8); c=cv2.morphologyEx(c,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))   # whole sleeve with its stripes, never patches
        f=feather(c,1)[...,None]; im=im*(1-f)+np.clip(im*g,0,255)*f
    S=np.zeros((H,W),np.float32)
    for (c,r) in sh: cv2.ellipse(S,(int(c[0]),int(c[1])),r,0,0,360,1,-1)
    S=cv2.GaussianBlur(S,(0,0),5)*.42*(1-boy); out=E*(1-S[...,None]); v=(pa*(1-boy))[...,None]; out=out*(1-v)+im*v
    save(out,P+f'video/s2r3d/work/src1x/E3b-{name}.png'); vis=np.nonzero((pa*(1-boy)>.5).any(0))[0]; print(name,'scale',round(s,3),'visible x',(vis[0],vis[-1]) if len(vis) else 'out')
h=lambda b:b[3]-b[2]
o,a,b=fig('papa-half-1.png'); s=798/h(b); head=np.nonzero((a[b[2]:b[2]+int(.15*h(b))]>.5).any(0))[0]; hc=(head[0]+head[-1])/2; fc=low(a,b,0,9999); x=136+s*(fc-hc)
place(o,a,b,s,fc,0,x,983,'papa-half',[((x-12,975),(46,8)),((x+34,972),(34,7))])
SW=771/861.; w1=fig('papa-walk-1.png',0,560); w3=fig('papa-walk-1.png',1090,1672); pp=fig('papa-pass-1.png')
f1=low(w1[1],w1[2],0,w1[2][0]+130); f3b=low(w3[1],w3[2],w3[2][0]+150,9999); y3=np.nonzero(w3[1][:,w3[2][0]:w3[2][0]+110].max(1)>.5)[0].max(); f3f=(w3[2][0]+w3[2][0]+105)/2
o,a,b=pp; s=771*1.012/h(b); fp=low(a,b,0,9999); place(o,a,b,s,fp,0,PIN,976,'papa-pass',[((PIN,970),(44,8))])
o,a,b=w3; place(o,a,b,SW,f3b,0,PIN,976,'papa-step',[((PIN,970),(44,8))])
o,a,b=w1; print('front foot of the step lands at x',PIN-SW*(f3b-f3f))
for n,x in (('off1',-100),): place(o,a,b,SW,f1,0,x,976,'papa-'+n,[])      # his standing foot is outside the picture
