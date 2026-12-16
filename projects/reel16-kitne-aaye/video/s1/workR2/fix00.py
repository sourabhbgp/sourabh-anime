# S1-00: Papa's forearm and wrist moved onto the outline of H2-01 (smooth field, nothing cut out). Run from projects/reel16-kitne-aaye
import cv2,numpy as np
from scipy.ndimage import gaussian_filter1d as gf
W='video/s1/workR2/'; S='/private/tmp/claude-501/s/891374620254/scratchpad/'
a=cv2.resize(cv2.imread(W+'out/00-c1.png'),(941,1672),interpolation=cv2.INTER_CUBIC); h=cv2.imread('board/frames/H2-01.png'); HM=cv2.imread(W+'in/00-hand-mask.png',0)//255
from scipy.signal import medfilt
def edges(i,mid):                       # first real ink line on both sides of the arm, row by row
    d=cv2.GaussianBlur(i,(0,0),.8).astype(int).sum(2); L=np.zeros(1672);R=np.zeros(1672)
    for y in range(125,480):
        c=int(np.interp(y,*mid)); l=c
        while l>400 and d[y,l]>170: l-=1
        r=c
        while r<740 and d[y,r]>170: r+=1
        L[y],R[y]=l+2,r-2
    L[:125],R[:125]=L[125],R[125]; L[480:],R[480:]=L[479],R[479]; return medfilt(L,21),medfilt(R,21)
EL,ER=edges(a,([125,250,340,400,480],[500,510,530,560,585])); ed2=lambda y:(EL[int(y)],ER[int(y)]); ed=lambda m,y:(np.where(m[y])[0].min(),np.where(m[y])[0].max())
for y in (130,180,250,300,343,380,400,440,470): print(y,ed2(y))
H,Wd=a.shape[:2]; ys=np.arange(H); 
dy=5*np.exp(-np.maximum(0,np.abs(ys-480)-190)**2/(2*45.**2))           # hand sits 5 px low: lift it
top,wr,lo=135,338,470                                                     # sleeve, wrist of H2, knuckles
L0,R0=ed2(top+8); Lw,Rw=ed(HM,wr); Lw+=3;Rw-=3; print('00 sleeve',L0,R0,'H2 wrist',Lw,Rw,'00 wrist now',ed2(wr+5))
sl,sr,tl,tr=[np.zeros(H) for _ in range(4)]
for y in ys:
    yy=int(np.clip(y+dy[y],top+8,lo)); sl[y],sr[y]=ed2(yy); y2=np.clip(y,top,lo)
    if y2<=wr: t=(y2-top)/(wr-top); s=t*t*(3-2*t)*.55+t*.45; b=8*np.sin(np.pi*t); tl[y]=L0+(Lw-L0)*s-b*.4; tr[y]=R0+(Rw-R0)*s+b
    else: q=ed(HM,int(y2)); tl[y],tr[y]=q[0]+3,q[1]-3
for v in (sl,sr,tl,tr): v[:]=gf(v,5)
k=np.where(ys<top,np.exp(-((top-ys)/22.)**2),np.where(ys>lo-50,np.clip((lo-ys)/50.,0,1),1.)); k=gf(k,4)
X=np.tile(np.arange(Wd,dtype=np.float32),(H,1)); Y=np.tile(ys.astype(np.float32)[:,None],(1,Wd)); xx=np.arange(Wd)
for y in ys:
    if k[y]>.002:
        P=[0,405,tl[y],tr[y],800,Wd-1]; Q=[0,405,sl[y],sr[y],800,Wd-1]
        if P[2]<=410: P[1]=Q[1]=395
        d=np.interp(xx,P,np.array(Q)-np.array(P)); X[y]+=gf(d,2.5)*k[y]
wx=np.clip(1-np.maximum(0,np.abs(xx-580)-190)/90.,0,1); wx=wx*wx*(3-2*wx); Y+=dy[:,None]*wx[None]*(ys[:,None]<850)
o=cv2.remap(a,X.astype(np.float32),Y.astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); o[835:]=a[835:]
cv2.imwrite(W+'out/00-fix.png',o); OL,OR=edges(o,([125,250,340,400,480],[500,530,570,575,585]))
for y in (330,338,360,400,440): p,q=(OL[y],OR[y]),ed(HM,y); print(y,'00',p,'H2',(q[0]+3,q[1]-3),'wrist centre diff %% of width %.2f'%((sum(p)-sum(q))/2/9.41))
cv2.imwrite(S+'h.png',np.hstack([o[:900],cv2.addWeighted(o,.5,h,.5,0)[:900]]))
# left outline of the forearm: one clean line again
ys2=np.arange(165,345); e=gf(gf(medfilt(OL,15),6)[ys2],3)
f=o.astype(np.float32)
for y,x in zip(ys2,e):
    x0=int(x)-14; src=o[y,x0-4:x0].mean(0); w=min(1,(y-165)/12.,(344-y)/12.)
    f[y,x0:int(x)-1]=f[y,x0:int(x)-1]*(1-w)+src*w; sk=o[y,int(x)+3:int(x)+6].mean(0); f[y,int(x)-1:int(x)+2]=f[y,int(x)-1:int(x)+2]*(1-w)+sk*w
Sx=4; z=np.zeros((1672*Sx,941*Sx),np.uint8); cv2.polylines(z,[np.array([((x-2.8)*Sx,(y+.5)*Sx) for x,y in zip(e,ys2)],np.int32)],False,255,int(3.2*Sx),cv2.LINE_AA); z=cv2.resize(z,(941,1672),interpolation=cv2.INTER_AREA).astype(np.float32)[:,:,None]/255
o=(f*(1-z)+np.array([8,10,14])*z).clip(0,255).astype(np.uint8); cv2.imwrite(W+'out/00-fix.png',o); cv2.imwrite(S+'i.png',cv2.resize(o[100:480,400:760],None,fx=2.4,fy=2.4,interpolation=2))
