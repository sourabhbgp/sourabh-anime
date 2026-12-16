"""Reel 16 S1-01..03: fixed stills (82 ink, saree colour, small fixes) and every face state registered on the locked heads. Writes layers_a.npz-like pickles.
Run from video/s1/workA: <.venv-parler python> layers_a.py"""
import cv2,numpy as np,sys,os,pickle
sys.path.insert(0,'../../../board/preview'); import build_s1 as P; from PIL import Image
from crops import C
FR='../../../board/frames/'; rd=lambda p:cv2.imread(p).astype(np.float32); K=lambda n:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(n,n))
raw={n:rd(FR+n+'.png') for n in('S1-01','S1-02','S1-03')}
# ---------- paper and hand masks
def paper_mask(im,box,hand_box):
    """returns paper (with its ink outline) and the hand over it, full-frame float masks"""
    h=cv2.cvtColor(im.astype(np.uint8),cv2.COLOR_BGR2HSV); H,W=h.shape[:2]; x,y,X,Y=box; z=np.zeros((H,W),np.uint8); z[y:Y,x:X]=1
    p=((h[...,1]<62)&(h[...,2]>165)).astype(np.uint8)*z; n,l,s,_=cv2.connectedComponentsWithStats(cv2.morphologyEx(p,cv2.MORPH_CLOSE,K(7))); p=(l==1+s[1:,4].argmax()).astype(np.uint8)
    f=p.copy(); c,_=cv2.findContours(f,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); f[:]=0; cv2.drawContours(f,c,-1,1,-1)
    hx,hy,hX,hY=hand_box; q=np.zeros_like(z); q[hy:hY,hx:hX]=1; s_=((h[...,0]>5)&(h[...,0]<17)&(h[...,1]>95)&(h[...,2]>170)).astype(np.uint8)*q
    n,l,s,_=cv2.connectedComponentsWithStats(cv2.morphologyEx(s_,cv2.MORPH_OPEN,K(3))); s_=(l==1+s[1:,4].argmax()).astype(np.uint8); c,_=cv2.findContours(s_,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); s_[:]=0; cv2.drawContours(s_,c,-1,1,-1)
    return f,cv2.dilate(s_,K(7))
M01=paper_mask(raw['S1-01'],(200,1150,925,1470),(300,1060,620,1250)); M03=paper_mask(raw['S1-03'],(200,1205,941,1560),(320,1120,660,1320)); M02=paper_mask(raw['S1-02'],(205,950,505,1125),(375,930,510,1040))
def poly(pts,sh=(1672,941)): z=np.zeros(sh,np.uint8); cv2.fillPoly(z,[np.array(pts,np.int32)],1); return z
M02=(poly([(217,967),(367,960),(497,1097),(437,1103),(375,1106),(350,1105),(296,1115)]),M02[1])
M01=(poly([(350,1166),(380,1164),(822,1165),(857,1276),(860,1292),(909,1454),(880,1457),(700,1458),(520,1456),(400,1458),(210,1457),(279,1290),(281,1278),(322,1192)]),M01[1])
# ---------- the red 82: same drawing, same place on the sheet. S1-03 corners come from S1-01 through the writing on the paper
Q01,B01=P.SHEETS['S1-01']; Q02,B02=P.SHEETS['S1-02']
a=np.float32([(722,86),(435,156),(235,154),(582,209),(215,208),(646,330),(110,376),(543,346),(181,308),(614,249),(758,208)]); b=np.float32([(795,72),(474,149),(251,147),(638,209),(227,208),(711,345),(110,397),(595,363),(190,320),(676,255),(836,208)])
Hm,_=cv2.findHomography(a+[100,1080],b+[100,1150]); e=cv2.perspectiveTransform((a+[100,1080])[None],Hm)[0]-(b+[100,1150]); print('paper 01>03 fit px',np.abs(e).max(0).round(1))
tr=lambda q,H_:[tuple(map(float,p)) for p in cv2.perspectiveTransform(np.float32(q)[None],H_)[0]]
def ink(im,Q,box,M):
    H,W=im.shape[:2]; S=3; u0,v0,u1,v1=box; q=[P.lerp(Q,u0,v0),P.lerp(Q,u1,v0),P.lerp(Q,u1,v1),P.lerp(Q,u0,v1)]; l=P.warp(P.mark(),[(x*S,y*S) for x,y in q],(W*S,H*S))
    l=cv2.resize(np.asarray(l),(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)/255*cv2.GaussianBlur((M[0]*(1-M[1])).astype(np.float32),(0,0),.7); return im*(1-l[:,:,None]*(1-np.array([38,30,214],np.float32)/255))
fix={}
# ---------- saree of 03 and 01 to the sage teal of 02 (tone curve per channel, green cloth only)
src=np.array([[0,0,0],[57,74,44],[80,102,60],[87,110,64],[93,118,72],[130,160,110]],float); dst=np.array([[0,0,0],[56,73,55],[90,113,92],[105,130,107],[113,139,117],[150,176,152]],float)
def sage(im,box,lin=None,wide=False):
    x,y,X,Y=box; r=im[y:Y,x:X]; h=cv2.cvtColor(r.astype(np.uint8),cv2.COLOR_BGR2HSV); g=((h[...,0]>58)&(h[...,0]<95)&(h[...,1]>55)).astype(np.uint8); g=g if not wide else (((h[...,0]>36)&(h[...,0]<100)&(h[...,1]>18)&(h[...,2]>30)&(h[...,2]<150))).astype(np.uint8); n,l,s,_=cv2.connectedComponentsWithStats(g); g=np.isin(l,[i for i in range(1,n) if s[i,4]>60]).astype(np.uint8)
    m=cv2.GaussianBlur(cv2.morphologyEx(g,cv2.MORPH_CLOSE,K(3)).astype(np.float32),(0,0),.8)[:,:,None]; t=np.stack([np.interp(r[...,i],src[:,i],dst[:,i]) for i in range(3)],2) if lin is None else r*np.array(lin); o=im.copy(); o[y:Y,x:X]=r*(1-m)+t*m; return o
SR={'S1-03':(380,450,720,1110),'S1-01':(470,600,620,1010)}
# ---------- registration of a drawn state on the locked still
def ells(ell,n,k):
    yy,xx=np.mgrid[0:n,0:n].astype(np.float32); al=np.zeros((n,n),np.float32)
    for cx,cy,rx,ry,an in ell: t=np.deg2rad(an); u=(xx-cx*k)*np.cos(t)+(yy-cy*k)*np.sin(t); v=-(xx-cx*k)*np.sin(t)+(yy-cy*k)*np.cos(t); al=np.maximum(al,((np.abs(u/(rx*k))**2.6+np.abs(v/(ry*k))**2.6)<1).astype(np.float32))
    return al
def reg(name,crop,ell,still_ell=None,auto=True,thr=16,feather=1.2,src_im=None,grow=7,regall=False,use=None):
    """ell: [(cx,cy,rx,ry,angle)] in crop units 0..1254, where change is allowed. auto: only pixels that really changed are used"""
    f,(x,y,X,Y)=C[crop]; n=Y-y; bs=(src_im if src_im is not None else raw[f])[y:Y,x:X]; st=cv2.resize(rd(name+'.png'),(n,n),interpolation=cv2.INTER_AREA); k=n/1254
    al=ells(ell,n,k)
    g=lambda i:cv2.GaussianBlur(cv2.cvtColor(np.clip(i,0,255).astype(np.uint8),cv2.COLOR_BGR2GRAY),(0,0),.8); keep=(cv2.dilate(al,K(5))==0).astype(np.uint8); M=np.eye(2,3,dtype=np.float32); keep=np.ones_like(keep) if regall else keep
    cc,M=cv2.findTransformECC(g(bs),g(st),M,cv2.MOTION_AFFINE,(3,300,1e-7),keep,5); st=cv2.warpAffine(st,M,(n,n),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
    skin=lambda i:(i[...,2]>185)&(i[...,2]-i[...,0]>70)&(i[...,1]>95)
    ring=(cv2.dilate(al,K(9))>0)&(al==0)&skin(bs)&skin(st); off=np.median(bs[ring]-st[ring],0) if ring.sum()>30 else np.zeros(3); w=cv2.GaussianBlur((skin(st)).astype(np.float32),(0,0),.8)[:,:,None]; st=st+off*w
    d=np.abs(st-bs).max(2); rest=(keep>0); m=al
    if auto: c=((cv2.GaussianBlur(d,(0,0),.8)>thr)&(al>0)).astype(np.uint8); c=cv2.morphologyEx(c,cv2.MORPH_OPEN,K(2)); m=cv2.dilate(cv2.morphologyEx(c,cv2.MORPH_CLOSE,K(9)),K(grow)).astype(np.float32)*al
    if auto:                                                # never repaint cloth behind him, nor black hair that only re-drew its shine
        hb=cv2.cvtColor(bs.astype(np.uint8),cv2.COLOR_BGR2HSV); gr=((hb[...,0]>45)&(hb[...,0]<100)&(hb[...,1]>45)).astype(np.uint8); gr=cv2.morphologyEx(gr,cv2.MORPH_OPEN,K(5)); m=m*(1-cv2.dilate(gr,K(3)))
        dk=((bs.max(2)<75)&(st.max(2)<75)).astype(np.uint8); m=m*(1-cv2.erode(dk,K(3)))
    if use is not None: m=m*ells(use,n,k)
    m=cv2.GaussianBlur(m,(0,0),feather)
    print(f'{name:7s} ecc {cc:.4f} shift {M[:,2].round(2)} scale {M[0,0]:.4f} skin {off.round(1)} rest p95 {np.percentile(d[rest],95):.1f} area {m.mean():.3f}'); return dict(box=(x,y,X,Y),img=st,m=m)
def put(im,d,k=1.):
    x,y,X,Y=d['box']; m=d['m'][:,:,None]*k; o=im; o[y:Y,x:X]=o[y:Y,x:X]*(1-m)+d['img']*m; return o
