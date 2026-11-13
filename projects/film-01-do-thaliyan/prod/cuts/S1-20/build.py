"""S1-20 (LATCH-N, 1.5 s): KEY. Plate fixed. The crack of light goes dark in 2 f at the bolt (0.7 s); the chain is its own
whole drawn layer (cut from CH20 by difference from the master) and swings about its ring as ONE layer, settling."""
import sys; sys.path.insert(0,'prod/cuts/g2'); import comp, lib
import numpy as np, cv2
from PIL import Image
from scipy import ndimage as ndi
D='prod/cuts/S1-20/'; A=comp.assets('S1-20')
N=lib.load('prod/cuts/g2/plates/LATCH-N-2x.png'); H,W=N.shape[:2]
lib.save(N,A+'/plate.jpg',95)
lib.esrgan(D+'CH20.png',D+'CH20-2x.png'); X=lib.load(D+'CH20-2x.png',(W,H))
ST=[(1300,200,2200,1000),(2600,1100,3300,1800),(200,300,1200,1500)]
X,_=lib.register(X,N,ST,'CH20'); X=lib.calib(X,N,ST)
reg=lib.box((2288,800,2452,1680),N.shape)   # from the first link down: the ring stays the plate's
m=lib.celmatte(X,N,reg,t_soft=16,t_sharp=34,minsize=800,close=6,grow=2)
b=lib.bbox(m); lib.rgba(X,m,b,A+'/chain.png'); print('chain box',b)
ys,xs=np.where(m>0.5); top=ys.min(); px=float(xs[ys<top+30].mean()); py=float(top+44); print('pivot',px,py)
# the crack: the bright warm line between frame and leaf, painted out to the dark of the wood beside it
x0,x1=2500,2600; strip=N[:,x0:x1]; warm=ndi.gaussian_filter(strip[...,0]-strip[...,2],(6,1.5))
col=warm.argmax(1); ok=warm.max(1)>60; yy=np.arange(H); pf=np.polyfit(yy[ok],col[ok],1); line=np.polyval(pf,yy)       # the crack is one straight line
mk=(np.abs(np.arange(x1-x0)[None,:]-line[:,None])<11).astype(np.uint8); print('crack line',pf,int(ok.sum()))
full=np.zeros((H,W),np.uint8); full[:,x0:x1]=mk
dark=cv2.inpaint(np.clip(N,0,255).astype(np.uint8),full,7,cv2.INPAINT_TELEA).astype(np.float32)
a=np.clip(ndi.gaussian_filter(full.astype(np.float32),1.5)*1.6,0,1)
dark=dark*0.80                                        # the gap itself is a shade darker than the boards
cb=[x0-8,0,x1+8,H]; lib.rgba(dark,a,cb,A+'/crack-dark.png'); lib.rgba(dark,a*0.55,cb,A+'/crack-half.png')
lib.save(lib.mix(N,dark,a)[400:1500,2200:2900],D+'chk-crack.jpg',92); lib.save(lib.mix(N,X,m)[500:1750,2100:2700],D+'chk-chain.jpg',92)
C={'dur':1.5,'iw':W,'ih':H,'plate':'plate.jpg','cam':[[0,1.0*1.012,0.5,0.5],[1.5,1.02*1.012,0.5,0.5,'lin']],
   'seqs':[{'id':'crack','imgs':{'half':['crack-half.png',cb[0],0,cb[2]-cb[0],H],'dark':['crack-dark.png',cb[0],0,cb[2]-cb[0],H]},'frames':[[0,None],[17,'half'],[19,'dark']]}],
   'swing':{'file':'chain.png','x':b[0],'y':b[1],'w':b[2]-b[0],'h':b[3]-b[1],'px':px,'py':py,'t0':17/24,'amp':6.0,'period':0.46,'decay':0.30},
   'glow':[1950,230,560,0.08],'moths':[[1880,330,70,50,1.2,26]]}
comp.build('S1-20',C)
if '--render' in sys.argv: comp.render('S1-20')
