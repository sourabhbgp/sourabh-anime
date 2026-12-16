# S1-05 r4: 537 the grip is free, Papa's hand open beside it; 544 the fingers close; 548 the fist. Film frames 529..586 (537 to 586, straight cut on the move at 586). Papa's fist closes on the grip, he lifts; the boy's hands ride up with the bat and keep hold. Bat rigid, plate fixed
from com2 import *; import common as C0
r_=C0.rd; NEW=('05-A141','05-A121','05-A131','05-A93','05-A56','05-A19','05-Am14')
def rr(p):
    p=p.replace('05-A-14','05-Am14'); return r_(p.replace('video/s1/workB/out/','video/s1r2/workB/out/') if any(p.endswith(n+'.png') for n in NEW) else p)
C0.rd=rr; import bat05 as b5; b5.P[:]=[(x-1.5,y) if x>467 and 735<y<1170 else (x,y) for x,y in b5.P]         # the old cut took one column of background along the right edge: that was the broken line
import plate05 as p5; p5.DY[:]=[150,141,131,121,112,93,74,56,38,19,0,-14,-28]
from feats import put; import s05 as o
L=o.L; g=lambda q:cv2.GaussianBlur(p5.g(q),(0,0),.8); K=lambda n:cv2.getStructuringElement(2,(n,n)); HB=(280,660,940,1320)
def handle(i):
    """the cupboard door has one handle (S1-04, 06): the second one goes, row by row up to the ink of the arm"""
    for y in range(648,706):
        sk=np.where((i[y,276:310,2]>205)&(i[y,276:310,0]<125)&(i[y,276:310,2]-i[y,276:310,0]>100))[0]; x1=min(276+sk[0]-5+int(i[y,271+sk[0]:276+sk[0]].sum(1).argmin()) if len(sk) else 290,290)
        if x1>275: i[y,275:x1]=i[y,273:275].mean(0)
    return i
def warm(i):                                          # wall and light a little closer to 04 and 06
    return i*(1-WALL)+i*np.array([.985,.935,.925],np.float32)*WALL
t,_=b5.wall(p5.im); WALL=cv2.GaussianBlur(t.astype(np.float32)/255,(0,0),1.2)[:,:,None]
h0=rd('video/s1/workR2/out/05-hands.png'); low=rd('video/s1/workR2/in/05-low.png')
z=cv2.GaussianBlur(cv2.fillPoly(np.zeros(low.shape[:2],np.uint8),[np.array([(274,690),(292,688),(365,735),(372,752),(340,770),(274,725)],np.int32)],1).astype(np.float32),(0,0),1.5)[:,:,None]; L[150]=L[150]*(1-z)+h0*z
x,y,X,Y=p5.C
for d in (141,131,121,112):
    s=cv2.resize(rr(W+f'out/05-A{d}.png'),(X-x,Y-y),interpolation=cv2.INTER_AREA); b=L[d][y:Y,x:X]; cs,cb=[np.median(q[200:235,15:40].reshape(-1,3),0) for q in (s,b)]; k=np.exp(-(((s-cs)**2).sum(2))/(2*18**2))[:,:,None]; s=s+(cb-cs)*k
    zz=cv2.GaussianBlur(cv2.fillPoly(np.zeros(s.shape[:2],np.uint8),[np.array([(272,660),(300,660),(364,712),(372,745),(340,762),(274,735)],np.int32)-[x,y]],1).astype(np.float32),(0,0),1.5)[:,:,None]; L[d][y:Y,x:X]=b*(1-zz)+s*zz
def edge(i,d):
    """one clean ink line down the right side of the blade, room right beside it"""
    y0,y1=744+d,(1166 if d>10 else 1140)+d; i[y0:y1,466:470]=i[y0:y1,470:473].mean(1)[:,None]; n=np.zeros((i.shape[0]*8,40),np.uint8); cv2.line(n,(12,y0*8),(12,y1*8),255,18); k=cv2.resize(n,(5,i.shape[0]),interpolation=cv2.INTER_AREA).astype(np.float32)[:,:,None]/255; i[:,464:469]=i[:,464:469]*(1-k)+np.array([22,24,28.])*k; return i
for d in p5.DY: L[d]=edge(L[d],d)
for d in (-14,-28):                                    # beside the rounded toe: floor, not what was left of the straight edge
    i=L[d]; tm=b5.batmask(i.shape); tm=cv2.warpAffine(cv2.dilate(tm,K(3)),np.float32([[1,0,0],[0,1,d]]),(i.shape[1],i.shape[0]))
    for y_ in range(1136+d,1206): a_=(1-tm[y_,458:471])[:,None]*np.clip((np.arange(458,471)-457.)/2,0,1)[:,None]; i[y_,458:471]=i[y_,458:471]*(1-a_)+i[y_,472:475].mean(0)*a_
for d in p5.DY: L[d]=warm(handle(L[d].copy()))
def hands(st_,ref,zone,x0=0):
    """what differs between a hands drawing and its reference, inside zone -> layer on the frame"""
    d=np.abs(st_-ref).max(2); c=((cv2.GaussianBlur(d,(0,0),.8)>15)&(zone>0)).astype(np.uint8); c=cv2.morphologyEx(c,cv2.MORPH_OPEN,K(3)); n,l,s,_=cv2.connectedComponentsWithStats(c); c=np.isin(l,[k for k in range(1,n) if s[k,4]>60]).astype(np.uint8)
    c=cv2.morphologyEx(c,cv2.MORPH_CLOSE,K(11)); n,l,s,_=cv2.connectedComponentsWithStats(1-c,connectivity=4); c[np.isin(l,[k for k in range(1,n) if s[k,4]<2500])]=1      # no holes: the old arm must not look through
    m=cv2.dilate(c,K(5))*zone; m=cv2.GaussianBlur(m.astype(np.float32),(0,0),.9); m[:,:x0]=0; return dict(box=(0,0,st_.shape[1],st_.shape[0]),img=st_,m=m)
def full(n,ref):
    x,y,X,Y=HB; s=cv2.resize(r_(R2+f'out/{n}.png'),(X-x,Y-y),interpolation=cv2.INTER_AREA); b=ref[y:Y,x:X]; still=np.ones(b.shape[:2],np.uint8); still[:,:]=0; still[:230]=1; still[:,:70]=0
    cc,M=cv2.findTransformECC(g(b),g(s),np.eye(2,3,dtype=np.float32),cv2.MOTION_AFFINE,(3,300,1e-7),still,5); s=cv2.warpAffine(s,M,(X-x,Y-y),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE); print(n,'ecc %.4f'%cc,M[:,2].round(2)); q=ref.copy(); q[y:Y,x:X]=s; return q
Z=cv2.fillPoly(np.zeros(low.shape[:2],np.uint8),[np.array([(352,985),(474,985),(474,905),(560,905),(600,958),(700,975),(735,985),(798,985),(806,962),(815,941),(862,941),(862,1300),(500,1300),(500,1200),(352,1130)],np.int32)],1)
U=2.629; PH=[(190,45),(205,110),(211,200),(209,300),(200,400),(190,480),(203,555),(195,620),(183,710),(208,770),(213,815),(240,875),(220,935),(227,1000)]
PL=[(190,45),(197,55),(230,110),(239,185),(244,300),(246,370),(239,470),(236,540),(204,560),(195,640),(184,705),(212,760),(212,810),(244,875),(220,935),(227,1000)]
P2=[(189,45),(218,90),(232,150),(243,280),(248,400),(250,520),(206,552),(195,630),(186,705),(209,760),(213,810),(246,875),(220,935),(227,1000)]
def edgeof(i,p):
    """his back, right outline: set by hand on the drawing, then snapped to the ink line row by row"""
    ys=np.arange(940,1320); e=np.interp(ys,[930+q[1]/U for q in p],[740+q[0]/U for q in p]); lum=cv2.GaussianBlur(i.max(2),(0,0),.6); o=[]
    for y,x in zip(ys,e): x=int(round(x)); o.append(x-4+int(lum[y,x-4:x+5].argmin()))
    o=np.array(o,np.float32); return np.array([np.median(o[max(0,k-2):k+3]) for k in range(len(o))])
EL=edgeof(low,PL)
def oneroom(q,p):
    """only his body comes from the drawing; behind his back always the room of the low plate, carried in to his edge"""
    q=q.copy(); eq=edgeof(q,p); xs=np.arange(q.shape[1],dtype=np.float32)
    for k,yy in enumerate(range(940,1320)):
        row=low[yy].copy(); x1=int(EL[k])+5; x0=int(min(eq[k],EL[k]))-6
        if 1000<=yy<=1142: x1=int(EL[k])+3; src=low[yy,862:871]          # table leg right beside the sleeve: the same row from the other side of the leg
        else: src=low[yy,x1:x1+3]
        row[x0:x1]=src.mean(0); a=np.clip(xs-(eq[k]+1.3),0,1)[:,None]; q[yy]=q[yy]*(1-a)+row*a
    return q
Z=cv2.fillPoly(Z,[np.array([(352,940),(474,940),(474,1135),(352,1135)],np.int32)],1); Z=cv2.fillPoly(Z,[np.array([(545,884),(652,884),(652,975),(590,985)],np.int32)],1); BX=(340,880,760,1300); BF=(300,610,560,870)
def grip(q):
    """his body and hands from the drawing q; on the blade only the fingers themselves, never wood: the blade slides under them"""
    l=hands(oneroom(q,PH),low,Z); k=((q[...,2]-q[...,0]>112)&(q[...,2]>150)).astype(np.uint8); k[:,:360]=0; k=cv2.morphologyEx(k,cv2.MORPH_OPEN,K(3)); n,lb,s_,_=cv2.connectedComponentsWithStats(k); k=np.isin(lb,[j for j in range(1,n) if s_[j,4]>70]).astype(np.uint8)
    k=cv2.GaussianBlur(cv2.dilate(k,K(5)).astype(np.float32),(0,0),.7); w=np.zeros_like(k); w[940:1140,376:470]=1; k[1140:1320,300:498]=0; w[1140:1320,300:498]=1; w=cv2.GaussianBlur(w,(0,0),.8); l['m']=l['m']*(1-w)+k*w; return l
def ride(n):
    x,y,X,Y=BX; s=cv2.resize(r_(R2+f'out/{n}.png'),(X-x,Y-y),interpolation=cv2.INTER_AREA); b=h0[y:Y,x:X]; still=np.zeros(b.shape[:2],np.uint8); still[:70]=1; still[270:]=1; still[:,:8]=0
    cc,M=cv2.findTransformECC(g(b),g(s),np.eye(2,3,dtype=np.float32),cv2.MOTION_AFFINE,(3,300,1e-7),still,5); s=cv2.warpAffine(s,M,(X-x,Y-y),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE); print(n,'ecc %.4f'%cc,M[:,2].round(2))
    e=np.zeros(b.shape[:2],np.float32); e[12:-12,6:-12]=1; e=cv2.GaussianBlur(e,(0,0),4)[:,:,None]; q=h0.copy(); q[y:Y,x:X]=b*(1-e)+s*e; return q
R={'R0':grip(h0),'U1':grip(ride('05U1')),'U2':grip(ride('05U2b'))}
x,y,X,Y=BF; s=cv2.resize(r_(R2+'out/05F.png'),(X-x,Y-y),interpolation=cv2.INTER_AREA); b=L[150][y:Y,x:X]; d=cv2.GaussianBlur(np.abs(s-b).max(2),(0,0),.8); c=np.zeros(d.shape,np.uint8); c[60:170,70:175]=(d[60:170,70:175]>22); c=cv2.morphologyEx(cv2.morphologyEx(c,cv2.MORPH_OPEN,K(3)),cv2.MORPH_CLOSE,K(9)); FIST=dict(box=BF,img=s,m=cv2.GaussianBlur(cv2.dilate(c,K(5)).astype(np.float32),(0,0),.9))
if os.path.exists(R2+'out/05S1.png'): L['S0']=__import__('feats').patch('05S1','05s',[(257,813,21,27,0)],1.,src=R2+'out/05S1.png')
#             B         a          t         a          b          (rest)     e n        t          r a        n s        k e        b         aa         d         -
MOUTH=[(0,'P0'),(542,'P2'),(544,'P1'),(546,'P2'),(550,'P0'),(556,'P1'),(557,None),(562,'P1'),(564,'P2'),(567,None),(574,'P0'),(576,'P2'),(581,'P1'),(584,'P0'),(609,'P1')]
BAT=[(0,150),(558,141),(563,131),(566,121),(568,112),(571,93),(573,74),(575,56),(577,38),(579,19),(581,0),(583,-14),(584,-28)]     # starts on the soft wood sound (18.55), gathers speed into the cut
HANDS=[(0,'R0'),(560,'U1'),(565,'U2')]
# round 4: his hand open beside the free grip (hand from 05Ob, grip from 05Oa), only that forearm, sleeve hem and hand on the locked plate
BO=(200,420,640,860)
def openhand():
    x,y,X,Y=BO; b=L[150][y:Y,x:X]; o=[]
    for n in ('05Ob','05Oa'):
        s=cv2.resize(r_(R2+f'out/{n}.png'),(X-x,Y-y),interpolation=cv2.INTER_AREA); still=np.ones(b.shape[:2],np.uint8); still[40:375,60:260]=0; cc,M=cv2.findTransformECC(g(b),g(s),np.eye(2,3,dtype=np.float32),cv2.MOTION_AFFINE,(3,300,1e-7),still,5); s=cv2.warpAffine(s,M,(X-x,Y-y),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE); d=np.abs(s-b).max(2); k=(still>0)&(d<24); off=np.median((b-s)[k],0); print(n,'ecc %.4f'%cc,M[:,2].round(2),off.round(1)); o.append(s+off)
    s,ga=o; w=np.zeros(b.shape[:2],np.float32); w[245:440,201:245]=1; w=cv2.GaussianBlur(w,(0,0),1.)[:,:,None]; s=s*(1-w)+ga*w
    d=cv2.GaussianBlur(np.abs(s-b).max(2),(0,0),.8); z=np.zeros(d.shape,np.uint8); cv2.fillPoly(z,[np.array([(70,120),(84,60),(175,60),(175,225),(272,235),(272,375),(60,375),(60,180)],np.int32)],1); c=((d>15)&(z>0)).astype(np.uint8); c=cv2.morphologyEx(c,cv2.MORPH_OPEN,K(3)); n,l,t,_=cv2.connectedComponentsWithStats(cv2.morphologyEx(c,cv2.MORPH_CLOSE,K(13))); c=(l==1+t[1:,4].argmax()).astype(np.uint8); q,_=cv2.findContours(c,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); c=cv2.drawContours(np.zeros_like(c),q,-1,1,-1)
    return dict(box=BO,img=s,m=cv2.GaussianBlur((cv2.dilate(c,K(5))*z).astype(np.float32),(0,0),1.))
OPEN=openhand()
def fn(f):
    im=L[st(BAT,f)].copy(); m=st(MOUTH,f)
    if m: put(im,L[m])
    if f<544: lay(im,OPEN)                             # the grip is free, his hand open beside it
    elif f<548: lay(im,FIST)                           # his fingers close
    lay(im,FL['05_F1'] if 564<=f<580 else FL['05_E0']) # his eyes go up with the bat, then back to the wood in his hands
    put(im,L['S0'])                                    # his sister's line is over: mouth closed from the first frame
    lay(im,R[st(HANDS,f)])
    return sharp(cam(im,1+.022*(f-529)/57.,440,620))
if __name__=='__main__': run('S1-05-r4',529,586,fn)
