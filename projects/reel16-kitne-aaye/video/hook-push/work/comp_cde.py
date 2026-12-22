"""Shots 2 to 4: landing (4), her face (5), his hand (6), and all mouths. Writes work/cel/."""
import sys; sys.path.insert(0,'video/hook-push/work'); from reg import *
C='video/hook-push/work/cel/'; W,H=941,1672
def L(n):
    im=cv2.imread(P+n+'.png'); return (cv2.resize(im,(W,H),interpolation=cv2.INTER_CUBIC) if im.shape[:2]!=(H,W) else im).astype(np.float32)
def poly(p,s=1.): m=np.zeros((H,W),np.float32); cv2.fillPoly(m,[np.int32(p)],1); return cv2.GaussianBlur(m,(0,0),s)[...,None] if s else m
box=lambda x0,y0,x1,y1,s=2.:poly([(x0,y0),(x1,y0),(x1,y1),(x0,y1)],s)
wr=lambda n,im:cv2.imwrite(C+n+'.png',im.clip(0,255).round().astype(np.uint8))
ALL=np.ones((H,W),bool)
def on(n,b,st=ALL): im,i=align(L(n),b,st); print(n,i); return tone(im,b)
# 4: the floor
b=L('f4-r5'); st=ALL.copy(); st[950:1400,120:900]=0
p0=on('anim/p0-a',b); under=b.copy(); k=box(5,1470,305,1580); under=under*(1-k)+p0*k; k=poly([(785,1490),(900,1490),(900,1610),(785,1610)],2); under=under*(1-k)+p0*k; wr('4-under',under)
flat=b
for n,s in(('anim/p1-a','pl1'),('anim/p2-a','pl2'),('anim/p3-a','pl3'),('f4-r5','pl0')):
    im=on(n,b) if n!='f4-r5' else b; d=np.abs(cv2.GaussianBlur(im-p0,(0,0),.7)).max(2); m=(d>14).astype(np.uint8); m[:1395]=0; m[1605:]=0; m[:,312:]=0
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,cv2.getStructuringElement(2,(3,3))); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(9,9))); c,l,t,_=cv2.connectedComponentsWithStats(m); keep=(l==1+int(np.argmax(t[1:,4]))).astype(np.uint8)
    inv=1-keep; c,l,t,_=cv2.connectedComponentsWithStats(inv); keep|=np.isin(l,[i for i in range(1,c) if t[i,4]<30000]).astype(np.uint8); keep=cv2.dilate(keep,cv2.getStructuringElement(2,(3,3)))
    a=cv2.GaussianBlur(keep.astype(np.float32),(0,0),.8); cv2.imwrite(C+s+'.png',np.dstack([im.clip(0,255),a*255]).round().astype(np.uint8))
GZ=box(100,770,935,1392,1.)
for n in('c1','c2'):
    im=on(f'anim/{n}-a',b,st); m=matte(im,b,thr=18,floor=1672)[...,None]*GZ; wr('4-'+n,under*(1-m)+im*m)
# 5: her face
b=L('f5-final-r2'); wr('5',b); yy,xx=np.mgrid[0:H,0:W]
fs=ALL.copy(); fs[900:1010,280:480]=0
M5=poly([(290,925),(330,912),(400,912),(462,925),(470,985),(440,1012),(330,1012),(292,985)],3); E5=poly([(205,640),(260,622),(360,640),(362,800),(330,822),(215,800)],3)+poly([(462,690),(520,668),(640,715),(648,850),(560,862),(470,842)],3)
for n in('press','wave','open'): im=on(f'anim/5-m-{n}',b,fs); wr('5-'+n,b*(1-M5)+im*M5)
im=on('anim/5-lids',b,fs); wr('5-lids',im); cv2.imwrite(C+'5-E.png',(E5[...,0]*255).clip(0,255).astype(np.uint8)); cv2.imwrite(C+'5-M.png',(M5[...,0]*255).astype(np.uint8))
# 6: his hand
b=L('f6-r5'); wr('6',b)
E6=poly([(245,572),(300,560),(392,585),(408,640),(402,690),(330,694),(262,672)],2.5)+poly([(482,565),(540,548),(640,560),(630,655),(560,680),(498,665)],2.5); M6=poly([(395,770),(455,758),(525,770),(530,845),(470,858),(400,845)],2.5)
for n,m in(('hand',E6),('her',E6),('mouth',M6)): im=on(f'anim/6-{n}-a',b); wr('6-'+n,b*(1-m)+im*m)
cv2.imwrite(C+'6-M.png',(M6[...,0]*255).astype(np.uint8))
skin=((b[...,2]>195)&(b[...,2]-b[...,0]>45)&(b[...,1]>120)&(b[...,0]>85)).astype(np.uint8); c,l=cv2.connectedComponents(skin,connectivity=4); s=l==l[1330,400]; print('hand px',s.sum()); s=s.astype(np.uint8); s=cv2.morphologyEx(s,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(9,9)))
inv=1-s; c,l,t,_=cv2.connectedComponentsWithStats(inv); s|=np.isin(l,[i for i in range(1,c) if t[i,4]<2500]).astype(np.uint8); s=cv2.dilate(s,cv2.getStructuringElement(2,(9,9)))
u=cv2.inpaint(b.clip(0,255).astype(np.uint8),cv2.dilate(s,cv2.getStructuringElement(2,(5,5)))-cv2.erode(s,cv2.getStructuringElement(2,(25,25))),5,cv2.INPAINT_TELEA); wr('6-under',u.astype(np.float32)); cv2.imwrite(C+'6-hm.png',(cv2.GaussianBlur(s.astype(np.float32),(0,0),.9)*255).round().astype(np.uint8))
# mouths of shot 1
two=cv2.imread(C+'f2p.png').astype(np.float32); hs=np.zeros((H,W),bool); hs[380:660,20:330]=1; hs[620:670,170:240]=0; MH=poly([(172,632),(200,622),(238,630),(243,652),(232,672),(205,678),(178,664)],1.5)
for n in('half','round'): im=on(f'anim/2-{n}-a',two,hs); q=(im*MH+two*(1-MH)); wr('2-'+n,q)
cv2.imwrite(C+'2-M.png',(MH[...,0]*255).astype(np.uint8))
f1=cv2.imread(C+'f1-a.png').astype(np.float32); FACE=poly([(715,555),(800,545),(835,640),(810,700),(760,720),(715,690)],0)>0; PM=[(729,646),(752,641),(784,640),(786,664),(772,688),(752,690),(736,674)]
src={k:on(f'anim/1-{k}-a',f1,np.pad(np.ones((230,260),bool),((490,H-720),(670,W-930)))) for k in('shut','half','round')}; src['wide']=f1
def put(cel,k,name):
    t=cv2.imread(C+cel+'.png').astype(np.float32)
    if cel=='f1-a': A=np.float32([[1,0,0],[0,1,0]])
    else:
        g=[cv2.cvtColor(x.clip(0,255).astype(np.uint8),6) for x in(f1,t)]; s=cv2.SIFT_create(4000,contrastThreshold=.01); hd=poly([(700,500),(890,500),(890,720),(700,720)],0).astype(np.uint8); hd[640:695,725:790]=0; k1,d1=s.detectAndCompute(g[0],hd); wide=np.zeros((H,W),np.uint8); wide[480:800,560:]=1; k2,d2=s.detectAndCompute(g[1],wide)
        m=[p for p,q in cv2.BFMatcher().knnMatch(d1,d2,k=2) if p.distance<.8*q.distance]; A,i=cv2.estimateAffinePartial2D(np.float32([k1[x.queryIdx].pt for x in m]),np.float32([k2[x.trainIdx].pt for x in m]),ransacReprojThreshold=3); print(cel,k,int(i.sum()),A.round(3).tolist())
    m=cv2.warpAffine(poly(PM,1.3)[...,0],A,(W,H))[...,None]; q=cv2.warpAffine(src[k],A,(W,H),flags=cv2.INTER_CUBIC); r=cv2.dilate((m[...,0]>.5).astype(np.uint8),np.ones((5,5),np.uint8))-(m[...,0]>.5); w=r>0; sk=w&(t[...,2]>200)&(q[...,2]>200); q=q+(np.median(t[sk],0)-np.median(q[sk],0)); wr(name,t*(1-m)+q*m)
for cel,k in(('f1-a','half'),('f1-a','round'),('a15-a','round'),('a2-a','round'),('a25-a','half'),('a25-a','round'),('a3-b','half')): put(cel,k,f'{cel}+{k}')
