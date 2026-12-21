# In-betweens of the approved plate slide: the art agent's own code (board/work-s2r3b/r1/p_r1b.py, run from that folder),
# with its one unit (forearm + hand + plate + shadow) at K times the mid step. K=1 is S2-P-slide-mid. Writes only to video/s2r3b/work.
OUTW='/Users/sourabh/Desktop/sourabh-anime/projects/reel16-kitne-aaye/video/s2r3b/work'
"""P r1b: bare wood (P-clean, tint matched to the contact) + shawl from the end drawing + ONE unit (forearm + hand +
plate + its shadow) from the end drawing. End = unit in place. Mid = the same unit at half way, forearm under the shawl."""
import sys; sys.path.insert(0,'..')
from lib import *
H,W=1672,941; TY=int(.4822*H)
rd=lambda n:cv2.resize(load(n),(W,H),interpolation=cv2.INTER_LANCZOS4)
A=load('out/P-contact.png'); bx=[.05,.28,.56,.80]
C=align(A,rd('P-clean.png'),[bx])[0]; D=align(A,rd('P-mid.png'),[bx])[0]
hsv=lambda i:cv2.cvtColor(np.clip(i,0,255).astype(np.uint8),cv2.COLOR_RGB2HSV)
def obj(X):   # what is not wood on the table: differs from the bare table
    d=(np.abs(cv2.GaussianBlur(X,(0,0),1.2)-cv2.GaussianBlur(C,(0,0),1.2)).max(2)>34).astype(np.uint8); d[:TY]=0; d[:, :int(.05*W)]=0; d[:,int(.53*W):]=0
    d=cv2.morphologyEx(d,cv2.MORPH_OPEN,np.ones((5,5),np.uint8)); m=cv2.morphologyEx(d,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(25,25)))
    n,l,s,_=cv2.connectedComponentsWithStats(m,8); m=(l==1+np.argmax(s[1:,4])).astype(np.uint8)
    f=m.copy(); f=np.pad(f,1); cv2.floodFill(f,None,(0,0),2); return (f[1:-1,1:-1]!=2).astype(np.uint8)
oA,oD=obj(A),obj(D)
def tint(X,ok):  # low frequency colour match to A from wood seen in both
    k=ok.astype(np.float32); g=lambda i:cv2.GaussianBlur(i,(0,0),45); return X+g((A-X)*k[...,None])/(g(k)[...,None]+1e-3)
tab=np.zeros((H,W),np.uint8); tab[TY+6:int(.86*H),:int(.53*W)]=1
ff=lambda m,f:feather(m,f)*(np.arange(H)[:,None]>=TY+4)
grow=lambda m,n:cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(n,n)))
Ct=tint(C,tab&(1-grow(oA,41))); Dt=tint(D,tab&(1-grow(oA,41))&(1-grow(oD,41)))
# base with no arm: contact, its plate/hand/arm/shawl region taken from the bare table + the end drawing's shawl
zone=grow(oA,45)&tab; B=paste(A,Ct,ff(zone,8))
up=np.zeros((H,W),np.uint8); d=diffmask(A,D,[.12,.285,.545,.4775],thr=22); d=cv2.morphologyEx(cv2.morphologyEx(d,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)),cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(91,91)))
n,l,s,_=cv2.connectedComponentsWithStats(d,8); up=np.isin(l,[i for i in range(1,n) if s[i,4]>2500]).astype(np.uint8); up=cv2.dilate(up,np.ones((15,15),np.uint8)); up[TY-16:TY+4,int(.12*W):int(.5*W)]=1; up[TY+4:]=0
B=paste(B,D,feather(up,3)); 
# forearm part above the table edge, by skin colour
h=hsv(D); skin=((h[...,0]>8)&(h[...,0]<20)&(h[...,1]>95)&(h[...,2]>185)).astype(np.uint8); z=np.zeros_like(skin); z[int(.40*H):TY+20,int(.2*W):int(.42*W)]=1; skin=cv2.morphologyEx(skin*z,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
n,l,s,_=cv2.connectedComponentsWithStats(skin,8); arm=(l==1+np.argmax(s[1:,4])).astype(np.uint8); arm=cv2.dilate(cv2.morphologyEx(arm,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)),np.ones((5,5),np.uint8)); ys,xs=np.nonzero(arm); print('arm box',xs.min(),ys.min(),xs.max(),ys.max())
end=paste(B,Dt,ff(grow(oD,31)&tab,7)); eb=grow(oD,5)&tab; end=paste(end,D,feather(eb,1.5)) if False else end
ju=cv2.morphologyEx(((oD&(np.arange(H)[:,None]<TY+60))|arm).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)); ju=feather(grow(ju,5),1); end=paste(end,D,ju)

# unit for mid
d2=(np.abs(cv2.GaussianBlur(D,(0,0),.7)-cv2.GaussianBlur(C,(0,0),1.2)).max(2)>40).astype(np.uint8)*cv2.dilate(oD,np.ones((5,5),np.uint8)); d2[:TY]=0
d2=cv2.morphologyEx(cv2.morphologyEx(d2,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8)),cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7)))
f_=np.pad(d2,1); cv2.floodFill(f_,None,(0,0),2); d2=(f_[1:-1,1:-1]!=2).astype(np.uint8)   # small closing only: the wood wedge between thumb and plate stays out
inkarm=((D.mean(2)<95)&(cv2.dilate(arm,np.ones((9,9),np.uint8))>0)&(np.arange(H)[:,None]<TY+40)).astype(np.uint8)
u=((cv2.erode(cv2.morphologyEx(oD,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15))),np.ones((3,3),np.uint8))&(np.arange(H)[:,None]>=TY-2))|arm).astype(np.uint8); u=(cv2.dilate(d2,np.ones((3,3),np.uint8))|cv2.dilate(arm,np.ones((3,3),np.uint8))|inkarm).astype(np.uint8); uy,ux=np.nonzero(oD); 

for K in [1.66,1.33,1.0,.66,.33]:
    s_=1-(1-.957)*K; cx,cy=(ux.min()+ux.max())/2,uy.max(); tx,ty=cx+19*K,cy-73*K
    M=np.float32([[s_,0,tx-s_*cx],[0,s_,ty-s_*cy]])
    ext=D.copy(); um=feather(u,1)
    # arm must reach under the shawl: repeat it upward along its own direction
    top=ys.min(); 
    wp=lambda i,m=M:cv2.warpAffine(i.astype(np.float32),m,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    # --- mid: shawl's lip ink stays on top, the old arm's own side lines go, the shadow moves as a multiply layer
    row=np.arange(H)[:,None]
    h2=hsv(D); pink=(((h2[...,0]<9)|(h2[...,0]>172))&(D[...,0]>135)&(D[...,0]-D[...,2]>50)&(h2[...,1]<150)).astype(np.uint8); pink=cv2.morphologyEx(pink,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
    lip=((D.mean(2)<85)&(cv2.dilate(pink,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(17,17)))>0)).astype(np.uint8)
    hole=(cv2.dilate(arm,np.ones((7,7),np.uint8))&(1-lip)&(1-pink)&(row<TY+2)).astype(np.uint8)
    inside=np.array([92,48,42.]); B0=paste(B,np.ones_like(B)*inside,feather(hole,1)); B0[TY+2:]=B[TY+2:]
    xa,xb=xs.min()-6,xs.max()+7; B0[TY-3:TY+8,xa:xb]=B[TY-3:TY+8,150:151]   # the table's edge line runs on where the old arm crossed it
    oS=cv2.morphologyEx(d2,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(21,21)))
    sh=((oS>0)|(arm>0)).astype(np.float32); sh=1-.40*cv2.GaussianBlur(cv2.warpAffine(sh,np.float32([[1,0,8],[0,1,6]]),(W,H)),(0,0),2.5)   # one clean shadow, right and below, as drawn in the end
    shw=cv2.warpAffine(sh,M,(W,H),borderValue=1.); shw[:TY+3]=1; Bs=B0*shw[...,None]
    dark=((np.abs(D-np.median(D[int(.468*H):TY-3,int(.405*W):int(.42*W)].reshape(-1,3),0)).max(2)<30)&(row<TY+2)&(row>int(.41*H))).astype(np.uint8)
    allow=((row>=TY+2)|(hole>0)|(dark>0)).astype(np.uint8); allow=cv2.morphologyEx(allow,cv2.MORPH_CLOSE,np.ones((7,7),np.uint8)); allow[(lip|pink)*(row<TY-2)>0]=0
    allow=cv2.morphologyEx(allow,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
    mw=np.clip(wp(um),0,1)*feather(allow,1)
    mid=Bs*(1-mw[...,None])+wp(D)*mw[...,None]; save(mid,OUTW+f'/src1x/P-k{K:.2f}.png')
