"""S1-18b (LOW close, 1.6 s): FACE. Background = the LC crop of LOW-N 2x, blurred. One base drawing (B18b), locked;
one blink at 0.9 s = eye-only patches (half, shut, shut, half), registered tight-crop edits of the base."""
import sys; sys.path.insert(0,'prod/cuts/g2'); import comp, lib
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage as ndi
D='prod/cuts/S1-18b/'; A=comp.assets('S1-18b')
N=lib.load('prod/cuts/g2/plates/gen-LC-blur.png'); H,W=N.shape[:2]
pl=Image.open('prod/cuts/g2/plates/LOW-N-2x.png').convert('RGB').crop((1400,84,3192,1092)).filter(ImageFilter.GaussianBlur(7.5)); pl.save(A+'/plate.jpg',quality=95)
IW,IH=1792,1008; GS=IW/W
ST=[(30,300,560,900),(250,0,480,230),(1570,100,1672,800)]
Xr=lib.load(D+'B18b.png',(W,H)); X,sh=lib.register(Xr,N,ST,'B18b'); CALB=[(30,300,560,900),(60,30,240,280),(1400,15,1560,110)]   # wall, glow, and the dark doorway (darks must stay dark); X=lib.calib(X,N,CALB)
region=1-lib.box((230,0,505,265),N.shape)
m=lib.celmatte(X,N,region,t_soft=20,t_sharp=40,minsize=3000,close=18,grow=2,largest=True)
cx0,cy0,cn=710,110,300
em=Image.new('L',(W,H),0); d=ImageDraw.Draw(em)
d.ellipse((794-42,277-19,794+40,277+22),fill=255); d.ellipse((899-52,250-20,899+50,250+24),fill=255)
EM=np.clip(ndi.gaussian_filter(np.asarray(em,np.float32)/255,1.8),0,1); EM=ndi.shift(EM,(sh[1],sh[0]),order=1)
St={'base':X}
for k in ('half','shut'):
    ed=lib.load(D+'eye-%s.png'%k,(cn,cn)); src=Xr[cy0:cy0+cn,cx0:cx0+cn]
    # fit on everything but the eyes (shift only)
    w=np.ones((cn,cn)); 
    dx,dy,_=lib.pshift(lib.lum(src)[:, :],lib.lum(ed)); print(k,'patch shift %.2f %.2f'%(dx,dy)); ed=lib.move(ed,dx,dy)
    for c in range(3): ed[...,c]+=np.median(src[...,c]-ed[...,c])
    full=Xr.copy(); full[cy0:cy0+cn,cx0:cx0+cn]=ed; full=lib.calib(lib.move(full,*sh),N,CALB); St[k]=lib.mix(X,full,EM)
def up(a): return np.asarray(Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8)).resize((2*W,2*H),Image.BICUBIC),np.float32)/255
imgs={}
def cel(name,Xc,mm,b=None):
    lib.save(lib.mix(N,Xc,m),D+'tmp-%s.png'%name); lib.esrgan(D+'tmp-%s.png'%name,D+'tmp-%s-2x.png'%name); U=lib.load(D+'tmp-%s-2x.png'%name)
    m2=up(mm); b=b or lib.bbox(m2); lib.rgba(U,m2,b,A+'/%s.png'%name); return [name+'.png',b[0]/2*GS,b[1]/2*GS,(b[2]-b[0])/2*GS,(b[3]-b[1])/2*GS]
base=cel('base',X,m); eb=lib.bbox(up(EM)); eyes={k:cel('eye-'+k,St[k],np.minimum(EM,m),eb) for k in ('half','shut')}
lib.sheet([(k,lib.mix(N,St[k],m)) for k in ('base','half','shut')],(640,120,1080,420),2.0,3,D+'chk-eyes.jpg')
lib.sheet([('matte',lib.mix(np.full_like(N,[255,0,255]),lib.mix(N,X,m),m))],(0,0,W,H),0.6,1,D+'chk-matte.jpg')
# fix round 1 (check item 4): the plate stays at picture right from S1-17 on, so this close-up is framed above the plate
# in her hand at the bottom left (no plate in frame); 38 frames (was 39).
C={'dur':38/24,'iw':IW,'ih':IH,'plate':'plate.jpg','cam':[[0,1.14,0.5,0.445],[38/24,1.19,0.505,0.44,'lin']],
   'seqs':[{'id':'amma','imgs':{'base':base},'breath':True,'frames':[[0,'base']]},
           {'id':'eyes','imgs':eyes,'breath':True,'frames':[[0,None],[22,'half'],[23,'shut'],[25,'half'],[26,None]]}],
   'breath':{'from':0.0,'period':4.0,'amp':1.4},'glow':[391,139,330,0.07]}
comp.build('S1-18b',C)
if '--render' in sys.argv: comp.render('S1-18b')
