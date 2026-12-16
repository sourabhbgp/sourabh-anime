# S1-04 r3 (the end is new: his sister lets go, Papa's hand closes on the grip), film frames 457..545 (465 to 537). Round 1 layers (girl, ball), new face of the boy: small closed smile, eyes on her, then on the bat
from com2 import *; from feats import put; import s04 as o; import faces as F
L=o.L; L['down']=FL['04_F2']
if os.path.exists(R2+'out/04F3.png'):
    r_=F.rd; F.rd=lambda p:r_(p.replace('video/s1/workR2/out/04F3','video/s1r2/workB/out/04F3')); L['down']=F.reg('04F3','04',F.E04+F.BR04+F.M04)
if os.path.exists(R2+'out/04BL.png'):
    r2=F.rd; F.rd=lambda p:r2(p.replace('video/s1/workR2/out/04BL','video/s1r2/workB/out/04BL')); b0=L['base'].copy(); lay(b0,FL['04_F1']); L['blink']=F.reg('04BL','04',F.E04,srcs=b0)
# his hands get the bat: open palms under the blade, then closed round it (04H1b, 04H2d), and the rug of 05 on the floor
def hreg(s,b,m):
    g=lambda q:cv2.GaussianBlur(cv2.cvtColor(q.clip(0,255).astype(np.uint8),6),(0,0),.8)
    cc,M=cv2.findTransformECC(g(b),g(s),np.eye(2,3,dtype=np.float32),cv2.MOTION_AFFINE,(3,300,1e-7),m,5); print('ecc %.4f'%cc,M[:,2].round(2)); return cv2.warpAffine(s,M,(b.shape[1],b.shape[0]),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
def tone(s,b,m):                                        # the drawing to the colours of the plate, shade by shade
    d=np.abs(s-b).max(2); k=(m>0)&(d<26); return s+np.median((b-s)[k],0)
B0=L['base'].copy(); gb=lambda m,q:cv2.GaussianBlur(m.astype(np.float32),(0,0),q)[:,:,None]
x,y,X,Y=141,740,941,1540; b=B0[y:Y,x:X]; m=np.zeros(b.shape[:2],np.uint8); m[:,:]=1; m[150:560,255:700]=0
h1=cv2.resize(rd(R2+'out/04H1b.png'),(800,800),interpolation=cv2.INTER_AREA); h1=tone(hreg(h1,b,m),b,m)
w=np.zeros(b.shape[:2],np.float32); w[26:,40:]=1; w=gb(w,6); H1=B0.copy(); H1[y:Y,x:X]=b*(1-w)+h1*w
h2=cv2.resize(rd(R2+'out/04H2d.png'),(800,800),interpolation=cv2.INTER_AREA); hm=np.ones(b.shape[:2],np.uint8); hm[230:400,130:400]=0; h2=tone(hreg(h2,h1,hm),h1,hm)
lo=lambda q,c:np.array([np.where(q[240:310,i].min(1)<60)[0].min() for i in range(*c)]); print('blade edge',lo(h1,(138,150)),lo(h2,(138,150)))
dy=float(np.median(lo(h2,(140,148))-lo(h1,(140,148)))); yy_,xx_=np.mgrid[0:800,0:800].astype(np.float32); h2=cv2.remap(h2,xx_,yy_+dy*np.clip((180-xx_)/15.,0,1),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)   # the blade meets the old one beside her finger
d=cv2.GaussianBlur(np.abs(h2-h1).max(2),(0,0),.8); c=(d>15).astype(np.uint8); z=np.zeros_like(c); z[225:600,147:700]=1; c=cv2.morphologyEx(cv2.morphologyEx(c*z,cv2.MORPH_OPEN,np.ones((3,3))),cv2.MORPH_CLOSE,np.ones((11,11))); c=gb(cv2.dilate(c,np.ones((7,7))),1.2); H2=H1.copy(); H2[y:Y,x:X]=H1[y:Y,x:X]*(1-c)+h2*c
x,y,X,Y=0,731,941,1672; b=B0[y:Y,x:X]; m=np.zeros(b.shape[:2],np.uint8); m[60:690]=1; rg=cv2.resize(rd(R2+'out/04RUG.png'),(941,941),interpolation=cv2.INTER_AREA); rg=tone(hreg(rg,b,m),b,m)
d=cv2.GaussianBlur(np.abs(rg-b).max(2),(0,0),.8); c=(d>14).astype(np.uint8); c[:700]=0; c=cv2.morphologyEx(cv2.morphologyEx(c,cv2.MORPH_OPEN,np.ones((3,3))),cv2.MORPH_CLOSE,np.ones((15,15))); RG=(gb(cv2.dilate(c,np.ones((5,5))),1.),rg)
for q in (H1,H2): q[y:Y]=q[y:Y]*(1-RG[0])+rg*RG[0]
HAND=[(0,H1),(480,H2)]                                  # 16.0: his fingers close
#            (b)h      ai          y          aa         (a)       -          e         k          o          v         e/er       r          -
MOUTH=[(0,'S0'),(460,'S1'),(461,None),(464,'S3'),(466,None),(472,'S1'),(475,'S0'),(480,'S3'),(486,'S1'),(491,'S4'),(497,'S1'),(499,None),(503,'S3'),(506,'S1'),(509,'S0')]
HOP={483:7,484:14,485:18,486:18,487:14,488:7}       # lands in her hand at 489 = 16.31
# round 3: one drawing (04Rb), two pieces: her hand off the blade, and Papa's right arm, one rigid piece that comes down and stays
E0=rd(R2+'in/04end.png'); r3=rd(R2+'out/04Rb.png'); m=np.zeros(E0.shape[:2],np.uint8); m[900:1600]=1; m[900:1290,90:330]=0; m[900:1000,380:660]=0; r3=tone(hreg(r3,E0,m),E0,m)
d=cv2.GaussianBlur(np.abs(r3-E0).max(2),(0,0),.8)
def piece(x0,y0,x1,y1,t,cl):
    c=np.zeros(d.shape,np.uint8); c[y0:y1,x0:x1]=d[y0:y1,x0:x1]>t; c=cv2.morphologyEx(cv2.morphologyEx(c,cv2.MORPH_OPEN,np.ones((3,3))),cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(cl,cl)),borderType=cv2.BORDER_REPLICATE); n,l,t_,_=cv2.connectedComponentsWithStats(c); c=(l==1+t_[1:,4].argmax()).astype(np.uint8); q,_=cv2.findContours(c,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); return cv2.drawContours(np.zeros_like(c),q,-1,1,-1)
OUTL=[(76,-30),(76,0),(70,110),(52,230),(28,320),(34,332),(66,355),(62,570),(46,630),(50,780),(100,980),(150,1120),(190,1270),(192,1300),(207,1330),(207,1370),(235,1440),(262,1465),(275,1520),(290,1565),(303,1572),(316,1562),(333,1580),(349,1569),(367,1580),(383,1567),(402,1570),(418,1553),(440,1480),(438,1460),(405,1380),(355,1325),(303,1292),(296,1260),(260,1080),(232,930),(228,800),(215,680),(200,590),(205,560),(240,440),(256,358),(272,352),(290,335),(290,180),(300,90),(325,0),(325,-30)]
def snapped(P,r=7):
    """outline set by hand on the drawing, every 3 px pulled onto the middle of the ink line"""
    P=np.array([(x/1.6+360,y/1.6) for x,y in P],np.float32); lum=cv2.copyMakeBorder(cv2.GaussianBlur(r3.max(2),(0,0),.6),40,0,0,0,cv2.BORDER_REPLICATE); Q=[]
    for p,q in zip(P[:-1],P[1:]):
        n=max(1,int(np.hypot(*(q-p))/3)); t=(q-p)/max(np.hypot(*(q-p)),1e-3); no=np.array([t[1],-t[0]])       # outward for this order of points is checked by area below
        for i in range(n):
            c=p+(q-p)*i/n; ks=np.arange(-r,r+.1,.5); v=[lum[int(np.clip(round(float(c[1]+k*no[1]))+40,0,lum.shape[0]-1)),int(np.clip(round(float(c[0]+k*no[0])),0,940))]+abs(k)*2.5 for k in ks]; Q.append((c,no,ks[int(np.argmin(v))]))
    k=np.array([q[2] for q in Q]); k=np.array([np.median(k[max(0,i-2):i+3]) for i in range(len(k))]); return np.array([c+n*(o) for (c,n,_),o in zip(Q,k)]),np.array([n for _,n,_ in Q])
pts,nor=snapped(OUTL)
def fillp(P,S=8):
    z=np.zeros(((E0.shape[0])*4,941*4),np.uint8); cv2.fillPoly(z,[((P+.5)*4*16).round().astype(np.int32)],255,cv2.LINE_AA,4); return cv2.resize(z,(941,E0.shape[0]),interpolation=cv2.INTER_AREA).astype(np.float32)/255
o1,o2=fillp(pts+nor*1.2),fillp(pts-nor*1.2); ARM=o1 if o1.sum()>o2.sum() else o2
HER=piece(40,1000,330,1240,14,15).astype(np.float32); zn=np.zeros(d.shape,np.uint8); cv2.fillPoly(zn,[np.array([(30,1066),(120,1056),(165,1050),(166,1030),(300,1016),(300,1085),(326,1100),(326,1240),(30,1240)],np.int32)],1); HER[1040:1135,30:200]=1; HER=cv2.GaussianBlur(HER*zn,(0,0),1.1)
LAND=530; DROP={524:-430,525:-300,526:-195,527:-115,528:-58,529:-20}; SIDE={524:-150,525:-118,526:-80,527:-40,528:-14,529:-3}     # down through the gap between the two heads, never over a face
#                                        # plate px above the grip; he lands softly and holds 7 frames
pad=700; AS=np.concatenate([r3*ARM[:,:,None],ARM[:,:,None]],2); up_=np.repeat(AS[:1],pad,0); AS=np.vstack([up_,AS])      # the sleeve goes on above the picture
def arm(im,f):
    if f<min(DROP): return im
    dy=DROP.get(f,0); p=AS[pad-dy:pad-dy+E0.shape[0]].copy() if dy<=0 else AS
    p=np.zeros((E0.shape[0],941,4),np.float32)+AS[pad-dy:pad-dy+E0.shape[0]] if pad-dy+E0.shape[0]<=AS.shape[0] else np.vstack([AS[pad-dy:],np.zeros((E0.shape[0]-(AS.shape[0]-(pad-dy)),941,4),np.float32)])
    if dy: p=np.roll(p,SIDE[f],1); v=max(1,int(.3*abs(dy-DROP.get(f+1,0)))); p=cv2.blur(p,(1,v)) if v>1 else p
    return im*(1-p[:,:,3:])+p[:,:,:3]
def fn(f):
    im=st(HAND,f).copy(); m=st(MOUTH,f); h=HOP.get(f,0)
    if m: put(im,L[m])
    lay(im,FL['04_F1'])
    if f>=501: lay(im,L['down'])
    elif f>=498: lay(im,L['blink'])                     # his one blink, under it the eyes go to the bat
    if f>=522: im=im*(1-HER[:,:,None])+r3*HER[:,:,None]     # she lets go
    im=arm(im,f)
    if h:
        x,y,X,Y,p,b,d,fg,q=L['ball']; T=np.float32([[1,0,0],[0,1,-h]]); w=lambda v:cv2.warpAffine(v,T,(X-x,Y-y),borderMode=cv2.BORDER_REPLICATE); a=w(d)[:,:,None]; c=im[y:Y,x:X]; r=c*(1-d)+p*d; r=r*(1-a)+w(b)*a; im[y:Y,x:X]=r*(1-fg)+q*fg
    return sharp(cam(im,1+.032*(f-457)/88.,470,640))
if __name__=='__main__': run('S1-04-r3',457,545,fn)
