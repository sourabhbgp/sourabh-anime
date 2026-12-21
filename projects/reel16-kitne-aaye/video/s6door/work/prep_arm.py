"""The four edited crops (work/img/*-1.png) -> whole drawings on the locked stills: registered, colour matched, only the arm's own zone pasted. work/mid/ and work/fix/S6-3-03.png."""
import cv2, numpy as np, sys
sys.path.insert(0,'video/s6door/work'); from prep_toss import noball, disc, rd, X0, Y0
O='video/s6door/work/mid/'; I='video/s6door/work/img/'; H,W=3344,1882; cv2.setNumThreads(3)
def crop(name,base,box,zone):                                       # edit crop laid on the base: ECC on what must not change, then local colour
    x0,y0,x1,y1=box; n=x1-x0; b=base[y0:y1,x0:x1]; e=cv2.resize(cv2.imread(I+name+'.png'),(n,n),interpolation=cv2.INTER_AREA).astype(np.float32)
    z=np.zeros((n,n),np.uint8); cv2.fillPoly(z,[np.int32(np.float32(zone)*n/900)],1); g=lambda i:cv2.GaussianBlur(cv2.cvtColor(i.clip(0,255).astype(np.uint8),6).astype(np.float32)/255,(0,0),1.2)
    M=np.eye(2,3,dtype=np.float32); c,M=cv2.findTransformECC(g(b),g(e),M,cv2.MOTION_AFFINE,(3,200,1e-6),1-cv2.dilate(z,np.ones((15,15))),3); e=cv2.warpAffine(e,M,(n,n),flags=cv2.INTER_CUBIC+cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
    w=(np.abs(cv2.GaussianBlur(b-e,(0,0),1)).max(2)<26).astype(np.float32); k=cv2.GaussianBlur(w,(0,0),25)[...,None]+.02; o=cv2.GaussianBlur((b-e)*w[...,None],(0,0),25)/k; e=e+np.clip(o,-22,22)
    r=np.abs(b-e).max(2)[cv2.dilate(z,np.ones((25,25)))==0]; print(name,'shift %.1f %.1f, off the zone med %.1f p95 %.1f'%(M[0,2],M[1,2],np.median(r),np.percentile(r,95))); return b,e,z
def paste(name,base,box,zone,thr=11,keep=None):
    b,e,z=crop(name,base,box,zone); d=np.abs(cv2.GaussianBlur(b-e,(0,0),1.2)).max(2)>thr; d=cv2.morphologyEx((d&(z>0)).astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3))); n,l,st,_=cv2.connectedComponentsWithStats(cv2.dilate(d,np.ones((7,7)))); m=np.isin(l,[i for i in range(1,n) if st[i,4]>900]).astype(np.uint8)
    m=cv2.morphologyEx(np.pad(m,40),cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(31,31)))[40:-40,40:-40]&z; m=cv2.GaussianBlur(m.astype(np.float32),(0,0),1.6)[...,None]; o=base.copy(); x0,y0,x1,y1=box; o[y0:y1,x0:x1]=b*(1-m)+e*m; return o
wr=lambda p,o:cv2.imwrite(p,o.round().clip(0,255).astype(np.uint8))
DAY=(250,1050,1190,1990); NIGHT=(480,880,1520,1920)
rest=cv2.imread(O+'e-rest.png').astype(np.float32)
mid=paste('mid-1',rest,DAY,[(60,330),(180,300),(260,350),(380,390),(480,355),(640,325),(760,335),(770,560),(420,560),(330,590),(40,590),(40,430)]); wr(O+'e-mid.png',mid)
low=paste('n34-1',rd('2-03'),NIGHT,[(40,190),(110,170),(280,250),(450,120),(560,60),(740,60),(745,350),(700,420),(640,520),(440,540),(420,590),(300,600),(240,650),(120,650),(128,560),(110,430),(80,330)]); wr(O+'n34.png',low)
n=paste('n56-1',rd('2-06'),NIGHT,[(105,340),(200,250),(480,240),(480,560),(300,590),(250,640),(140,640),(128,560),(118,480)]); wr(O+'n56.png',n)
# the lifted arm: its whole sleeve, and below it the kurta of the drawing before (same fold shadow and seam), so nothing but the arm changes
b,e,z=crop('lift-1',mid,DAY,[(30,225),(150,215),(262,235),(262,345),(380,370),(500,300),(560,268),(640,250),(740,262),(770,330),(770,560),(420,560),(330,640),(30,640)]); n=940; u=n/900
def below(i):                                                       # kurta seen below and behind the sleeve, up to the sleeve's ink
    free=((i.max(2)>105)).astype(np.uint8); free=cv2.erode(free,np.ones((3,3))); free[:int(225*u)]=0; free[int(700*u):]=0; free[:,int(440*u):]=0; q,l=cv2.connectedComponents(free,connectivity=4); k=np.isin(l,[l[int(y*u),int(x*u)] for x,y in ((150,650),(300,650),(330,600))if l[int(y*u),int(x*u)]]); return cv2.dilate(k.astype(np.uint8),np.ones((3,3)))
kl,km=below(e),below(b); src=cv2.inpaint(b.clip(0,255).astype(np.uint8),((cv2.erode(km,np.ones((5,5)))==0)&(kl>0)).astype(np.uint8),7,cv2.INPAINT_TELEA).astype(np.float32); m=cv2.GaussianBlur(kl.astype(np.float32),(0,0),.8)[...,None]; g=np.zeros((n,n),np.float32); g[int(470*u):int(526*u),int(352*u):]=1; g=cv2.GaussianBlur(g,(0,0),4)[...,None]; m=m*(1-g); e2=e*(1-m)+src*m      # under the wrist: the edit's own kurta
d=((np.abs(cv2.GaussianBlur(b-e2,(0,0),1.2)).max(2)>11)&(z>0)).astype(np.uint8); d=cv2.morphologyEx(d,cv2.MORPH_OPEN,np.ones((3,3))); q,l,st,_=cv2.connectedComponentsWithStats(cv2.dilate(d,np.ones((7,7)))); d=np.isin(l,[k for k in range(1,q) if st[k,4]>500]).astype(np.uint8)
d=cv2.morphologyEx(np.pad(d,40),cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(31,31)))[40:-40,40:-40]&z; d=cv2.GaussianBlur(d.astype(np.float32),(0,0),1.6)[...,None]; lift=mid.copy(); lift[1050:1990,250:1190]=b*(1-d)+e2*d; wr(O+'e-lift.png',lift)
cv2.imwrite('/private/tmp/claude-501/s/503228202722/scratchpad/k.png',np.hstack([kl*255,km*255]))
s=(slice(1300,1700),slice(500,560)); A=disc(X0,Y0,71.)[...,None]; q=cv2.warpAffine(rd('3-02')*1.,np.float32([[1,0,6],[0,1,-220]]),(W,H)); a=cv2.warpAffine(A[...,0],np.float32([[1,0,6],[0,1,-220]]),(W,H))[...,None]; wr('video/s6door/work/fix/S6-3-03.png',lift*(1-a)+q*a)     # the still: ball where it was
