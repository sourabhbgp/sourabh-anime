# S1-04, film frames 457..545 (465 to 537). Round 1 layers (girl, ball), new face of the boy: small closed smile, eyes on her, then on the bat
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
def fn(f):
    im=st(HAND,f).copy(); m=st(MOUTH,f); h=HOP.get(f,0)
    if m: put(im,L[m])
    lay(im,FL['04_F1'])
    if f>=501: lay(im,L['down'])
    elif f>=498: lay(im,L['blink'])                     # his one blink, under it the eyes go to the bat
    if h:
        x,y,X,Y,p,b,d,fg,q=L['ball']; T=np.float32([[1,0,0],[0,1,-h]]); w=lambda v:cv2.warpAffine(v,T,(X-x,Y-y),borderMode=cv2.BORDER_REPLICATE); a=w(d)[:,:,None]; c=im[y:Y,x:X]; r=c*(1-d)+p*d; r=r*(1-a)+w(b)*a; im[y:Y,x:X]=r*(1-fg)+q*fg
    return sharp(cam(im,1+.032*(f-457)/88.,470,640))
if __name__=='__main__': run('S1-04',457,545,fn)
