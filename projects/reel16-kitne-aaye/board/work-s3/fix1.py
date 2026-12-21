"""After the check (A2, B7). in: out/  ->  out-fix/. One new wall for all S3-2 stills; S3-3 134 px lower with S3-room's shelf above."""
import sys,os,glob; sys.path[:0]=['../work-s2r3b','../work-s2v5']; from lib import *
from concurrent.futures import ThreadPoolExecutor
os.makedirs('out-fix',exist_ok=True); CH,CW,DY=2039,1148,110+1262
yy,xx=np.mgrid[0:CH,0:CW].astype(np.float32)
glow=np.exp(-((xx+70)/470)**2-((yy-1290)/470)**2)[...,None]
NW=np.float32([43,49,86])*(.93+.09*np.clip(yy/1100,0,1))[...,None]+glow*np.float32([104,58,14])
NW+=np.random.default_rng(5).normal(0,.55,(CH,CW,1)).astype(np.float32)
OW=np.median(load('out/2-read.png')[200:400,700:1100].reshape(-1,3),0)
TEE=np.zeros((CH,CW),np.uint8); cv2.fillPoly(TEE,[np.array([(262,1376),(285,1180),(330,1050),(420,930),(520,870),(640,870),(760,1000),(800,1376)])],1)
TEE2=TEE.copy(); TEE2[:,:420]=0        # shawl on: the tee only shows between its borders
def masks(v,n_=''):
    T=TEE2 if any(k in n_ for k in('shawl','half','shut','tum','lips')) else TEE
    w=(np.abs(v-OW).max(2)<20).astype(np.uint8); w[DY-1:]=0; n,lab,st,cen=cv2.connectedComponentsWithStats(w,connectivity=4); keep=np.zeros(n,bool)
    main=lab[60,600]; keep[main]=True
    for i in range(1,n):
        if st[i,4]<12 or i==main: continue
        inside=T[lab==i].mean() if st[i,4]<4e5 else 0
        keep[i]=inside<.35
    w2=((v[...,0]<48)&(v[...,2]>42)&(v[...,2]-v[...,0]>17)).astype(np.uint8); w2[DY-1:]=0; w2[:,560:]=0; w2[:800]=0; w2=cv2.morphologyEx(w2,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); n2,l2,s2,_=cv2.connectedComponentsWithStats(w2,connectivity=4); k2=np.zeros(n2,bool)
    for i in range(1,n2):                                                                   # gaps behind Papa's arm and the chair, in shade
        if s2[i,4]>60 and T[l2==i].mean()<.35: k2[i]=True
    hole=cv2.morphologyEx((k2[l2]&~keep[lab]).astype(np.uint8),cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(5,5))); core=cv2.morphologyEx(keep[lab].astype(np.uint8),cv2.MORPH_CLOSE,np.ones((2,2),np.uint8)); j=cv2.morphologyEx(core|hole,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8)); core=core|hole|(j&cv2.dilate(hole,np.ones((7,7),np.uint8))&(v[...,2]>40)&(v[...,0]<48)).astype(np.uint8); core=cv2.morphologyEx(core,cv2.MORPH_CLOSE,np.ones((2,2),np.uint8)); return core,hole
LINE=np.float32([(350,1009),(356,995),(366,982),(378,969.4),(390,962),(404,955),(420,948.8)])
def shoulder(v):                                    # the old wall colour lay as a sliver over Papa's fingers: skin again, up to the shoulder line
    Z=8; x0,y0,x1,y1=340,930,425,1015; r=lambda P:np.int32((np.float32(P)-(x0,y0))*Z); m=np.zeros(((y1-y0)*Z,(x1-x0)*Z),np.uint8); l=m.copy()
    P=[p for p in LINE if 356<=p[0]<=398]+[(397.5,958.5)]; P=sorted(map(tuple,P)); cv2.fillPoly(m,[r(P+[(398,951.8),(383,958.2),(369,967),(358.3,980),(351.8,995)])],255)
    cv2.polylines(l,[r([tuple(p) for p in LINE[1:5]]+[(398,957.6)])],False,255,int(1.7*Z),cv2.LINE_AA); f=lambda a:cv2.resize(a,(x1-x0,y1-y0),interpolation=cv2.INTER_AREA)[...,None]/255.
    v=v.copy(); c=v[y0:y1,x0:x1]; c=c*(1-f(m))+np.float32([252,165,110])*f(m); c=c*(1-f(l))+np.float32([3,3,10])*f(l); v[y0:y1,x0:x1]=c; return v
def relight(v,n_='',alpha=False):
    if any(k in n_ for k in('papa.','yawn','turn')): v=shoulder(v)
    c,hole=masks(v,n_); inner=cv2.erode(c,np.ones((5,5),np.uint8)); B=v[...,2]; acc=c.copy(); K3=np.ones((3,3),np.uint8)
    for _ in range(2):                                # two pixels out, never across a thin outline into something brighter
        hi=cv2.dilate(np.where(acc>0,B,-99).astype(np.float32),K3); acc=acc|((cv2.dilate(acc,K3)>0)&(B<=hi+4)).astype(np.uint8)
    band=acc-c; band[DY-1:]=0
    al=np.clip((v[...,2]-26)/46.,0,1)*(v[...,0]<OW[0]+16)*(v[...,2]<OW[2]+14); a=np.where(inner>0,1.,np.where((band>0)|(c>0),al,0))[...,None].astype(np.float32)
    near=hole.copy(); ok=((v[...,0]<48)&(v[...,2]>32)&(v[...,2]-v[...,0]>14)).astype(np.uint8)
    for _ in range(45): near=(cv2.dilate(near,cv2.getStructuringElement(cv2.MORPH_CROSS,(3,3)))&ok)|hole      # stops at every dark line
    near=near>0; near[DY-1:]=False; near&=(TEE==0)|(cv2.dilate(hole,K3)>0); a2=(np.clip((v[...,2]-20)/28,0,1)*near)[...,None]
    if alpha: return np.where(near[...,None],a2,a)
    o=np.clip(np.where(near[...,None],v*(1-a2)+NW*a2,np.where(inner[...,None]>0,NW,v+a*(NW-OW))),0,255); return o
def low(v,S=134):
    R=load('../frames/S3-room.png')[:, :941]; s=760/602.; x0=285.7; M=np.float32([[s,0,132-s*x0],[0,s,S+22-s*359.5]]); T=cv2.warpAffine(R,M,(941,1672),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    T=cv2.GaussianBlur(T,(0,0),2.0); wl=np.median(T[20:120,10:60].reshape(-1,3),0); T=T*(np.float32([39,45,83])/wl)
    H=v.shape[0]; o=np.zeros_like(v); o[S:]=v[:H-S]; a=np.clip((np.arange(H)-(S+5))/8,0,1)[:,None,None]; o[:S]=v[:1]
    return np.clip(T*(1-a)+o*a,0,255)
if __name__=='__main__':
    L=[f for f in sorted(glob.glob('out/2-*.png')) if 'away' not in f and 'lift-smile' not in f]
    one=lambda f:save(relight(load(f),f),f.replace('out/','out-fix/'))
    sel=sys.argv[1:]; L=[f for f in L if not sel or any(s in f for s in sel)]
    with ThreadPoolExecutor(4) as ex: list(ex.map(one,L))
    for f in ('3-open','3-door-open','3-door-lips-meet','3-door-part-small'): save(low(load(f'out/{f}.png')),f'out-fix/{f}.png')
    print(len(L),'relit')
