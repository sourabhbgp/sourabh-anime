"""Breath: only the t-shirt slides up or down as one rigid layer (no warp); head, jaw, neck, arms, table stay locked. T = shirt, F = what lies in front of it."""
import cv2,numpy as np
K=lambda n:cv2.getStructuringElement(2,(n,n))
def P(*p,sh=(1672,941)): z=np.zeros(sh,np.uint8); cv2.fillPoly(z,[np.array(q,np.int32) for q in p],1); return z
ZONE={ # loose outline of the shirt; then the areas where something lies in front of it
 '03':(P([(0,728),(96,728),(120,724),(150,735),(210,868),(262,911),(292,893),(303,862),(298,826),(312,800),(345,800),(372,800),(420,818),(455,865),(480,925),(545,975),(540,1040),(470,1125),(420,1150),(345,1115),(318,1135),(240,1290),(160,1500),(112,1600),(114,1672),(30,1672),(62,1500),(80,1380),(0,1345)]),
       P([(139,737),(127,750),(150,760),(170,690),(139,690)],[(296,829),(313,803),(300,780),(240,745),(240,690),(440,690),(402,757),(359,804),(340,810),(322,806)],[(333,1098),(300,1130),(180,1390),(84,1590),(100,1672),(400,1672),(400,1160),(343,1110)],[(0,1378),(50,1378),(56,1339),(81,1339),(80,1400),(94,1400),(94,1672),(0,1672)])),
 '01':(P([(0,735),(160,738),(206,733),(222,760),(215,770),(268,895),(318,932),(350,908),(366,872),(414,826),(480,826),(500,880),(550,935),(550,1000),(440,1095),(395,1078),(345,1070),(300,1180),(200,1380),(135,1500),(170,1672),(40,1672),(70,1500),(95,1300),(0,1265)]),
       P([(214,730),(214,745),(202,769),(225,775),(260,780),(260,690),(200,690),(195,735)],[(366,874),(384,853),(410,827),(424,827),(462,835),(478,829),(520,760),(520,690),(340,690),(340,800),(340,874)],[(350,1066),(300,1110),(170,1350),(90,1490),(100,1540),(157,1566),(160,1672),(420,1672),(420,1100),(390,1082)],[(0,1312),(70,1312),(75,1268),(90,1268),(88,1330),(104,1330),(104,1672),(0,1672)]))}
def near(v,m):
    """colours of v grown out of m (nearest pixel)"""
    _,l=cv2.distanceTransformWithLabels((m==0).astype(np.uint8),cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL); ys,xs=np.where(m>0); idx=np.zeros(l.max()+1,int); idx[l[ys,xs]]=np.arange(len(ys)); k=idx[l]; return v[ys[k],xs[k]]
def build(base,sh,dbg=None):
    z,fz=ZONE[sh]; h=cv2.cvtColor(base.clip(0,255).astype(np.uint8),cv2.COLOR_BGR2HSV); H,S,V=[h[...,i].astype(int) for i in range(3)]
    navy=(H>105)&(H<135)&(S>85)&(V>14)&(V<150); yel=(H>14)&(H<30)&(S>200)&(V>120); t=((navy|yel)&(z>0)).astype(np.uint8); t=cv2.morphologyEx(t,cv2.MORPH_CLOSE,K(11))
    n,l,s,_=cv2.connectedComponentsWithStats(t); t=(l==1+s[1:,4].argmax()).astype(np.uint8); c,_=cv2.findContours(t,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); t[:]=0; cv2.drawContours(t,c,-1,1,-1)
    t2=cv2.dilate(t,K(9)); T=np.where(fz>0,0,t2).astype(np.uint8)            # in the front areas the ink line belongs to what is in front
    inz=((fz>0)&(t>0)&(cv2.erode(t,K(3))>0)&(navy|yel)).astype(np.uint8); T=T|inz; T=cv2.morphologyEx(T,cv2.MORPH_CLOSE,K(5))
    F=((fz>0)&(T==0)).astype(np.uint8); core=cv2.erode(T,K(3)); Tw=cv2.dilate(T,K(9))*(1-F); far=(cv2.dilate(T,K(9))==0).astype(np.uint8); hole=((far==0)&(cv2.erode(T,K(19))==0)&(F==0)).astype(np.uint8); ns=near(base,far).clip(0,255).astype(np.uint8); u0=np.where(hole[...,None]>0,base.clip(0,255),ns).astype(np.uint8); under=cv2.inpaint(u0,hole,5,cv2.INPAINT_NS); col=np.where(T[...,None]>0,base,near(base,core)).astype(np.float32)
    under=cv2.medianBlur(under.clip(0,255).astype(np.uint8),5)
    under=np.where(Tw[...,None]>0,under,base).astype(np.float32); big=T|(cv2.dilate(T,K(25))&F)
    if dbg: o=base.copy(); o[T>0]=o[T>0]*.5+np.array([0,255,0])*.5; o[F>0]=o[F>0]*.6+np.array([0,0,255])*.4; cv2.imwrite(dbg,np.hstack([o,under,col]).clip(0,255)[700:])
    return dict(T=cv2.GaussianBlur(big.astype(np.float32),(0,0),.6),F=cv2.GaussianBlur(F.astype(np.float32),(0,0),.5),col=col,under=under,reg=cv2.GaussianBlur((cv2.dilate(big,K(27))>0).astype(np.float32),(0,0),1.))
def breathe(base,B,d):
    """base picture with the shirt raised by d pixels (down when negative)"""
    if abs(d)<.02: return base.copy()
    M=np.float32([[1,0,0],[0,1,-d]]); w=lambda a:cv2.warpAffine(a,M,(a.shape[1],a.shape[0]),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    a=np.clip(w(B['T']),0,1)[:,:,None]; o=B['under']*(1-a)+w(B['col'])*a; f=B['F'][:,:,None]; return o*(1-f)+base*f
