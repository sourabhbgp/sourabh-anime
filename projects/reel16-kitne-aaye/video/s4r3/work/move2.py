"""Round 2 of unit.py for the two moves of his head: a tight cut-out (above the collar only hair, skin and what the face encloses) over ONE clean room plate per shot.
  move2.py 3 | move2.py 4      writes work/mid/<a>-<b>-<tt>.png"""
import cv2, numpy as np, sys
sys.path.insert(0,'video/s4r3/work'); import unit as u, headfield as hf, clean3 as c3
k=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1)); H,Wd=3344,1882
def tight(n,top):
    A=u.rd(n); m=(cv2.imread(u.W+f'matte/{n}.png',0)>128).astype(np.uint8); B=u.rd(u.PAIR[n]); hs=cv2.cvtColor(A,cv2.COLOR_BGR2HSV).astype(int); L=A.max(2); t=int(top*H/100)
    skin=(hs[...,0]>=4)&(hs[...,0]<=16)&(hs[...,1]>95)&(hs[...,2]>150)&(m>0); skin[t:]=False; skin=cv2.morphologyEx(skin.astype(np.uint8),cv2.MORPH_OPEN,k(2))
    c,l,st,_=cv2.connectedComponentsWithStats(skin); skin=np.isin(l,[i for i in range(1,c) if st[i,4]>1500])
    ys,xs=np.nonzero(l==1+np.argmax(st[1:,4])); hull=np.zeros((H,Wd),np.uint8); cv2.fillConvexPoly(hull,cv2.convexHull(np.c_[xs,ys].astype(np.int32)),1)
    near=cv2.dilate(hull,k(20))>0; skin|=near&(m>0)&(hs[...,0]>=3)&(hs[...,0]<=18)&(hs[...,1]>75)&(hs[...,2]>110)      # shaded skin at the hairline
    dark=(L<100)&(cv2.dilate(m,k(6))>0)&(np.abs(hs[...,2]-hs[...,1]*0)>=0)&((A.max(2).astype(int)-A.min(2))<48)
    room=(np.abs(A.astype(int)-B).max(2)<=14)&(cv2.morphologyEx(dark.astype(np.uint8),cv2.MORPH_OPEN,k(5))==0); dark&=~room       # thin dark lines alike in both stills are curtain, window, sofa
    p=(dark|skin).astype(np.uint8); inv=1-p; inv[t:]=0; c,l,st,_=cv2.connectedComponentsWithStats(inv,connectivity=4)
    for i in range(1,c):
        x,y,w,h,a=st[i]
        if a<90 or (a<9000 and hull[l==i].mean()>.6): p[l==i]=1
    if n[0]=='4': e=np.s_[int(.355*H):t,int(.33*Wd):int(.47*Wd)]; p[e]=m[e]       # the ear in front of the brown sill
    o=m.copy(); o[:t]=p[:t]; c,l,st,_=cv2.connectedComponentsWithStats(o); o=(l==1+np.argmax(st[1:,4])).astype(np.uint8); return A,o*255
def sheared(img,hole,s):      # horizontal fill along lines that fall by s px per px
    M=np.float32([[1,0,0],[-s,1,0]]); pad=int(abs(s)*Wd)+2; T=np.float32([[1,0,0],[-s,1,pad if s>0 else 0]]); sz=(Wd,H+pad)
    i=cv2.warpAffine(img,T,sz,flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); h=cv2.warpAffine(hole.astype(np.uint8),T,sz,flags=cv2.INTER_NEAREST,borderValue=1)>0
    return cv2.warpAffine(u.along(i,h,1),T,(Wd,H),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP)
def arm(I):                  # left edge of her bare arm per row (3g and 3h), as a smooth curve over the whole height
    hs=cv2.cvtColor(I,cv2.COLOR_BGR2HSV).astype(int); sk=((hs[...,0]>=6)&(hs[...,0]<=15)&(hs[...,1]>90)&(hs[...,2]>200)).astype(np.uint8); ys=np.arange(int(.455*H),int(.555*H),6); xs=[]
    for y in ys:
        r=sk[y,int(.385*Wd):int(.62*Wd)]; q=np.convolve(r,np.ones(40),'valid')>=39; xs.append(int(.385*Wd)+int(np.argmax(q)) if q.any() else np.nan)
    ys,xs=ys[~np.isnan(xs)],np.array(xs)[~np.isnan(xs)]; return ys,xs
def glide(bg,cA,cB,t):       # her sleeve and upper arm between 3g and 3h: the edge moves, bangle, hand and braid stay
    yy=np.arange(H,dtype=float); ya,xa=cA; yb,xb=cB; a,b=np.interp(yy,ya,xa),np.interp(yy,yb,xb); d=cv2.GaussianBlur((a-b).astype(np.float32)[:,None],(1,0),0,sigmaX=1,sigmaY=40)[:,0] if False else np.convolve(np.pad(a-b,60,'edge'),np.ones(121)/121,'valid')
    d=d*np.clip((yy-.14*H)/(.16*H),0,1)*np.clip((.60*H-yy)/(.045*H),0,1)*(1-t); b=np.interp(yy,yb,xb); b=np.where(yy<yb[0],xb[0]+(yb[0]-yy)*.42,b); x1=np.minimum(.745*Wd,np.full(H,.745*Wd)); b=np.minimum(b,x1-60)
    x=np.arange(Wd)[None].astype(np.float32); c=(b+d)[:,None]; b_=b[:,None]; mx=np.where(x<c,x-d[:,None],np.where(x<x1[:,None],b_+(x-c)*(x1[:,None]-b_)/(x1[:,None]-c),x)).astype(np.float32); left=np.clip(x/(.35*Wd),0,1); mx=x+(mx-x)*left
    return cv2.remap(bg,mx.astype(np.float32),np.repeat(np.arange(H,dtype=np.float32)[:,None],Wd,1),cv2.INTER_CUBIC,borderMode=1)
def draw(S,m,f,s,bg,edge=1.1):      # s = how far along the field
    a,b=u.back(f,s); w=cv2.remap(S,a,b,cv2.INTER_CUBIC,borderMode=1).astype(np.float32); q=cv2.remap(cv2.GaussianBlur(m,(0,0),edge),a,b,cv2.INTER_LINEAR,borderMode=1).astype(np.float32)/255
    q=np.clip((q-.35)/.5,0,1)[...,None]; return (bg*(1-q)+w*q).clip(0,255).round().astype(np.uint8)
def run(a,b,tops,ts,plate,alt={}):
    (A,mA),(B,mB)=tight(a,tops[0]),tight(b,tops[1])
    if a=='3g': e=c3.edge(B); mA=c3.trimA(A,mA); mB=c3.trimB(B,mB,e)
    [cv2.imwrite(u.W+f'matte/{n}t.png',m) for n,m in ((a,mA),(b,mB))]
    fA,fB=hf.head(A,mA,B,mB,1240,hf.P3,hf.S3) if a=='3g' else (u.field(A,B,mA,mB),u.field(B,A,mB,mA))
    if a=='3g':
        cA,cB=arm(A),arm(B); print('  her arm edge moves',np.round(np.interp(np.linspace(.45,.55,5)*H,*cB)-np.interp(np.linspace(.45,.55,5)*H,*cA))); r=np.arange(int(.43*H),int(.56*H)); lim=np.interp(r,*cA)+3
        for y,x in zip(r,lim): mA[y,int(x):]=0
    bg=plate(A,B,mA,mB)
    if a=='3g': bg=c3.room(bg,B,mB,e)
    cv2.imwrite(u.W+f'mid/room{a[0]}.png',bg)
    for t in ts:
        n=alt.get(t,b); S=(A,mA,fA,t) if t<=.42 else (u.rd(n),mB,fB,1-t); cv2.imwrite(u.W+f'mid/{a}-{n}-{round(t*100):02d}.png',draw(*S,(glide(bg,cA,cB,t) if a=='3g' else bg).astype(np.float32)))
def room3(A,B,mA,mB):        # the room of 3h with the sleeve free; only wall and sofa beside him are ever uncovered: carried in from the nearest clean side
    yy,xx=np.mgrid[0:H,0:Wd]; L=B.max(2); h=cv2.dilate(mB,k(4))>0; stray=((yy<.1195*H)&(xx<.7*Wd)&(L<112))|((yy>.15*H)&(yy<.36*H)&(xx<.45*Wd)&(L<150)); h|=cv2.dilate(stray.astype(np.uint8),k(4))>0
    x=np.arange(Wd)[None].repeat(H,0); y=np.arange(H)[:,None]; lf=np.maximum.accumulate(np.where(~h,x,-1),1); rt=np.minimum.accumulate(np.where(~h,x,Wd)[:,::-1],1)[:,::-1]
    fr=B[y,np.where(rt<Wd,rt,0)]; fl=B[y,np.where(lf>=0,lf,0)]; o=B.copy(); left=h&(xx<.45*Wd)&(lf>=0)&(lf<.25*Wd); o[h]=fr[h]; o[left]=fl[left]
    col=np.median(B[int(.2*H):int(.3*H),:int(.02*Wd)].reshape(-1,3),0); bad=h&(yy>.15*H)&(xx<.45*Wd)&(np.abs(o.astype(int)-col).max(2)>40); o[bad]=col; g=cv2.GaussianBlur(o,(0,0),sigmaX=2,sigmaY=2); w=cv2.erode(h.astype(np.uint8),k(3))>0; w&=~((yy>.12*H)&(yy<.15*H)); o[w]=g[w]; z=h&(yy>.37*H)&(xx>.45*Wd); v=cv2.GaussianBlur(o,(0,0),sigmaX=3,sigmaY=60); o[z]=v[z]; return o
def room4(A,B,mA,mB):        # the room is alike in both stills: what either shows is taken, the rest runs on along its own lines
    dA,dB=cv2.dilate(mA,k(4))>0,cv2.dilate(mB,k(4))>0; near=cv2.dilate(mA|mB,k(45))>0; near[int(.44*H):]=False; d=(np.abs(A.astype(int)-B).max(2)>30)&(np.minimum(A.max(2),B.max(2))<100); low=A.max(2)<B.max(2); f=lambda q:cv2.dilate(q.astype(np.uint8),k(4))>0; dA|=f(near&d&low); dB|=f(near&d&~low)      # the room is alike, so what differs is him, in the darker one
    P=np.where((dA&~dB)[...,None],B,A); h=cv2.dilate((dA&dB).astype(np.uint8),k(2))>0
    hor=sheared(P,h,.168); flat=u.along(P,h,1); ver=u.along(P,h,0); o=P.copy(); yy,xx=np.mgrid[0:H,0:Wd]; cur=(xx<.185*Wd)&(yy<.458*H); win=(xx>=.185*Wd)&(yy<.425*H); o[h]=flat[h]; o[h&win]=hor[h&win]; o[h&cur]=ver[h&cur]; return o
if __name__=='__main__':
    if sys.argv[1]=='3': run('3g','3h',(33,35),[.16,.38,.62,.83,.95],room3)
    else: run('4a','4b',(45,45.5),[.12,.34,.6,.82,.95],room4,{.82:'4c',.95:'4c'})
