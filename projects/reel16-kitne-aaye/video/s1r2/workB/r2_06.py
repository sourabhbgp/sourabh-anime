# S1-06, film frames 655..773 (663 to 765). Round 1 drawings + three more bat positions; his head sinks in the hold
from com2 import *; import common as C0
r_=C0.rd; rr=lambda p:r_(p.replace('video/s1/workB/out/06-A29.','video/s1r2/workB/out/06-A29v2.') if '06-A29.' in p else p.replace('video/s1/workB/out/06-A','video/s1r2/workB/out/06-A') if any(k in p for k in('06-A51','06-A29','06-A9.')) else p); C0.rd=rr
from feats import put; import s06 as o; o.rd=rr
L=o.L
for d in (51,29,9):
    if os.path.exists(R2+f'out/06-A{d}.png'):
        s,m=o.arm(f'06-A{d}',L['base']); x,y,X,Y=o.C; q=L['base'].copy(); q[y:Y,x:X]=q[y:Y,x:X]*(1-m)+s*m; L[d]=q
#                     s         au                   d         i                     t         o                    h         ai
MOUTH=[(0,'P0'),(689,'P1'),(694,'P4'),(696,'P2'),(699,'P1'),(701,None),(707,'P1'),(710,'P4'),(713,'P1'),(714,'P2'),(718,None),(721,'P1'),(723,'P0')]
EYES=[(0,0),(728,'PB'),(731,0)]
BAT=[(a,d) for a,d in [(0,62),(668,51),(671,40),(674,29),(677,18),(681,9),(686,0)] if d in L]       # slide heard 22.27 to 22.90
def onebat():
    """one clean grip and blade shoulder, cut once from 06-A9 and only moved sideways; room behind it and his hair in front always the same"""
    ya,yb,xa,xb=366,440,396,630; src=L[9]; base=L['base']; end=lambda i:392+np.where((i[393:405,392:630,0]>i[393:405,392:630,2]+14).sum(0)>5)[0].max(); e0=end(src)
    sp=src[ya:yb,:].copy(); ax=397.
    for y in range(404,419):                                     # lower shoulder = upper shoulder mirrored, a little darker
        sp[y-ya,390:441]=src[y,376:392].mean(0)
    K8=8; z=np.zeros(((yb-ya)*K8,941*K8),np.uint8); pg=np.array([(325,376.3),(420.5,376.3),(440.3,390),(441,390.2),(447,390),(547,390.4),(550.6,392),(552.2,395),(552.2,404.5),(550.6,407.4),(547,408.8),(447,409),(440.3,408.8),(421,418),(325,418)]); cv2.fillPoly(z,[((pg+[.5,.5-ya])*K8).astype(np.int32)],255); z=cv2.resize(z,(941,yb-ya),interpolation=cv2.INTER_AREA).astype(np.float32)/255
    ln=np.zeros(((yb-ya)*K8,941*K8),np.uint8); cv2.polylines(ln,[((np.array([(440.3,409),(421,417),(325,417)])+[.5,.5-ya])*K8).astype(np.int32)],False,255,int(1.9*K8),cv2.LINE_AA); ln=cv2.resize(ln,(941,yb-ya),interpolation=cv2.INTER_AREA).astype(np.float32)[:,:,None]/255; sp=sp*(1-ln)+np.array([22,30,42.])*ln
    up_=np.where(np.arange(941)[:,None]<492,base[368:373].mean(0),base[372:380].mean(0)); dn=base[414:420].mean(0).copy(); dn[:500]=up_[:500]+(base[414:420,500:512].mean((0,1))-up_[500:512].mean(0)); t=np.clip((np.arange(ya,yb)-374)/43.,0,1)[:,None,None]; room=up_[None]*(1-t)+dn[None]*t; k=np.clip((np.arange(ya,yb)-410.5)/5.,0,1)[:,None,None]*(np.arange(941)>=446)[None,:,None]; room=room*(1-k)+base[ya:yb]*k
    hair=np.clip((190-cv2.GaussianBlur(base,(0,0),.5)[ya:yb,:,2])/45.,0,1); hair[:403-ya]=0; hair[:,512:]=0; hair[:410-ya,438:]=0; hair[:414-ya,432:447]=0; hair=hair[:,:,None]; yy=np.arange(ya,yb)[:,None]; xx=np.arange(941)[None]
    for d in [k for k in L if isinstance(k,int)]:
        dx=end(L[d])-e0; print('bat',d,'at',dx); T=np.float32([[1,0,dx],[0,1,0]]); w=lambda q:cv2.warpAffine(q,T,(941,yb-ya),borderMode=cv2.BORDER_REPLICATE); a=w(z)[:,:,None]; r=room*(1-a)+w(sp)*a; r=r*(1-hair)+base[ya:yb]*hair
        low_=(yy>=419)&(xx>=412); r=np.where(low_[:,:,None],base[ya:yb],r)
        m=np.clip((xx-(345+dx))/10.,0,1)*np.clip((xb-xx)/6.,0,1)*np.clip((yy-ya)/4.,0,1)*np.ones((yb-ya,1)); m[(yy>=419)&(xx<412)]=0; m=m[:,:,None].astype(np.float32)
        if d==0: continue
        L[d][ya:yb]=L[d][ya:yb]*(1-m)+r*m
    L[0]=L[0].copy(); dx=end(L[0])-e0; L[0][ya:419,350:xb]=L[9][ya:419,350:xb]; L[0][419:yb,412:xb]=L[9][419:yb,412:xb]
onebat()
# his head: one soft layer over the empty floor of s107-far, behind his own collar
X0,Y0,X1,Y1=680,1270,941,1672; far=rd('board/refs/s107-far.png')
def head():
    b,f=L['base'][Y0:Y1,X0:X1],far[Y0:Y1,X0:X1]; d=np.abs(b-f).max(2); z=(d>13).astype(np.uint8); yy,xx=np.mgrid[Y0:Y1,X0:X1]; z[(yy>1548)|((yy>1500)&((xx<756)|(xx>882)))|((xx>905)&((yy<1345)|(yy>1440)))]=0; z=cv2.morphologyEx(z,cv2.MORPH_OPEN,cv2.getStructuringElement(2,(7,7))); z=cv2.morphologyEx(z,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)); n,l,s,_=cv2.connectedComponentsWithStats(z); z=(l==1+s[1:,4].argmax()).astype(np.uint8)
    big=cv2.GaussianBlur(cv2.dilate(z,np.ones((9,9),np.uint8)).astype(np.float32),(0,0),1.6)[:,:,None]
    big[(yy>1505)&((xx<768)|(xx>864))]=0
    # the floor under him: the colour round the head carried inwards, then the tile lines drawn on
    lum=b.mean(2); k=((cv2.dilate((d>13).astype(np.uint8),np.ones((5,5),np.uint8))==0)&(lum-cv2.medianBlur(b.clip(0,255).astype(np.uint8),15).mean(2)>-8)&(xx<900)).astype(np.float32); e=np.zeros_like(b); wt=np.zeros(k.shape,np.float32)
    for s in (5,10,20,50):
        g=cv2.GaussianBlur(k,(0,0),s); q=cv2.GaussianBlur(b*k[:,:,None],(0,0),s)/np.maximum(g,1e-5)[:,:,None]; a=np.clip(g/.1,0,1)*(1-wt); e+=q*a[:,:,None]; wt+=a
    floor=cv2.GaussianBlur(e/np.maximum(wt,1e-3)[:,:,None],(0,0),3); ln=np.zeros((k.shape[0]*4,k.shape[1]*4),np.uint8); pt=lambda x,y:(int((x-X0+.5)*4),int((y-Y0+.5)*4))
    for q0,q1 in (((720,1289),(764,1390)),((680,1351.5),(912,1351.5)),((680,1458),(941,1458))): cv2.line(ln,pt(*q0),pt(*q1),255,4,cv2.LINE_AA)
    floor*=1-.34*cv2.resize(ln,k.shape[::-1],interpolation=cv2.INTER_AREA).astype(np.float32)[:,:,None]/255
    m=np.maximum(np.clip((np.abs(b-floor).max(2)-34)/55,0,1)*big[:,:,0],cv2.GaussianBlur(cv2.erode(z,cv2.getStructuringElement(2,(9,9))).astype(np.float32),(0,0),1.5))[:,:,None]
    fr=(((b[...,2]-b[...,0]>105)&(b[...,1]>125)&(yy>1525)&(b[...,0]<75))|((yy>1520)&(b[...,0]>b[...,2]))).astype(np.uint8); fr=cv2.morphologyEx(fr,cv2.MORPH_CLOSE,np.ones((7,7),np.uint8)); fr[yy>1552]=1; fr=cv2.GaussianBlur(fr.astype(np.float32),(0,0),1.5)[:,:,None]
    return m,fr,big,floor
HM,HF,BIG,FLOOR=head()
# he begins to turn away: two new drawings of the back of his head (06T1, 06T2), only the head and neck, over the same empty floor
def turned(n):
    x,y,X,Y=541,1272,941,1672; q=cv2.resize(rd(R2+f'out/{n}.png'),(400,400),interpolation=cv2.INTER_AREA); b=L['base'][y:Y,x:X]; g=lambda i:cv2.GaussianBlur(cv2.cvtColor(i.clip(0,255).astype(np.uint8),6),(0,0),1.2)
    m=np.ones((400,400),np.uint8); m[20:290,130:365]=0; cc,M=cv2.findTransformECC(g(b),g(q),np.eye(2,3,dtype=np.float32),cv2.MOTION_AFFINE,(3,300,1e-7),m,5); q=cv2.warpAffine(q,M,(400,400),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE); k=(m>0)&(np.abs(q-b).max(2)<22); off=np.median((b-q)[k],0); q=q+off; print(n,'ecc %.4f'%cc,M[:,2].round(2),off)
    fl=far[y:Y,x:X].copy(); fl[:,X0-x:][:Y1-Y0]=b[:,X0-x:]*(1-BIG[2:,:400-(X0-x)])+FLOOR[2:,:400-(X0-x)]*BIG[2:,:400-(X0-x)]; e=q-fl; k=(cv2.GaussianBlur(np.abs(e).max(2),(0,0),2.5)<17).astype(np.float32); k[300:]=0; k=cv2.erode(k,np.ones((5,5)))
    num=0; den=1e-4
    for sg,wg in ((6,1.),(16,.05)): num=num+wg*cv2.GaussianBlur(e*k[:,:,None],(0,0),sg); den=den+wg*cv2.GaussianBlur(k,(0,0),sg)[:,:,None]
    near=np.clip(cv2.GaussianBlur(k,(0,0),9)*6,0,1)[:,:,None]; q=q-num/den*near                        # the floor of the drawing to the real floor
    d=cv2.GaussianBlur(np.abs(q-b).max(2),(0,0),1.); z=(d>19).astype(np.uint8); z[:8]=0; z[300:]=0; z[:,:120]=0; z[:,375:]=0; z=cv2.morphologyEx(cv2.morphologyEx(z,cv2.MORPH_OPEN,np.ones((3,3))),cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(9,9))); n_,l,t,_=cv2.connectedComponentsWithStats(z); z=(l==1+t[1:,4].argmax()).astype(np.uint8); c,_=cv2.findContours(z,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); z=cv2.drawContours(np.zeros_like(z),c,-1,1,-1); w=cv2.GaussianBlur(cv2.dilate(z,np.ones((9,9))).astype(np.float32),(0,0),2)[:,:,None]
    return (x,y,X,Y,q,w)
T1,T2=turned('06T1'),turned('06T2'); T2=T2[:5]+(np.maximum(T1[5],T2[5]),)
def fn(f):
    im=L[st(BAT,f)].copy(); m=st(MOUTH,f); e=st(EYES,f); s=0
    if m: put(im,L[m])
    if e: put(im,L[e])
    if s>.01:
        b=L['base'][Y0:Y1,X0:X1]; T=np.float32([[1,0,0],[0,1,s]]); w=lambda q:cv2.warpAffine(q,T,(X1-X0,Y1-Y0),borderMode=cv2.BORDER_REPLICATE); a=w(HM[:,:,0])[:,:,None]; r=b*(1-BIG)+FLOOR*BIG; r=r*(1-a)+w(b)*a; im[Y0:Y1,X0:X1]=r*(1-HF)+b*HF
    for t,a,n in ((T1,740,3),(T2,746,3)):                        # 24.7 and 24.9: two drawings, three frames soft each, then he stays turned
        k=min(1,max(0,(f-a+1)/n))
        if k>0: x,y,X,Y,q,w=t; im[y:Y,x:X]=im[y:Y,x:X]*(1-w*k)+q*w*k
    return sharp(cam(im,*ROOM(f)))
if __name__=='__main__': run('S1-06',655,773,fn)
