"""S1-02 (LOW-N, close crop LC, 3.5 s): FACE + KEY. Plate = LOW-N 2x, camera inside the LC crop (2x of the master).
Base drawing B02 (eyes on the plates); eyes lift = eye-only patch, hard swap; sink = 6 drawings (A, S1, S2, B, S3, S4),
each a whole Amma cel, the whole layer sliding down between drawings (never a part of a still)."""
import sys, json; sys.path.insert(0,'prod/cuts/g2'); import comp, lib
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi
D='prod/cuts/S1-02/'; A=comp.assets('S1-02')
N=lib.load('prod/cuts/g2/plates/gen-LC.png'); H,W=N.shape[:2]
P2=lib.load('prod/cuts/g2/plates/LOW-N-2x.png'); lib.save(P2,A+'/plate.jpg',95)
GX,GY,GS=1400,84,1792/1672                                  # gen px -> plate 2x px
ST=[(30,300,560,900),(250,0,480,230),(600,120,790,900)]; CAL=[(30,300,560,900),(80,40,250,280)]
# fix round 1 (check items 6, 7): the sink is ONE registered figure: N1 and N2 are in-place edits of B02 at the same scale
# (head width checked below); mattes are the figure only (rembg isnet-anime), so jambs, wall and room dark stay the plate's.
names=['B02','sinkn-N1','sinkn-N2']
Xs={}; M={}; SH={}
for n in names:
    X=lib.load(D+n+'.png',(W,H)); X,sh=lib.register(X,N,ST,n); SH[n]=sh; X=lib.calib(X,N,CAL); Xs[n]=X
    r=np.asarray(Image.open(D+'rb-%s.png'%n).convert('L'),np.float32)/255; r=ndi.shift(r,(sh[1],sh[0]),order=1)
    c=(r>0.4)&(lib.box((230,0,505,265),N.shape)<0.5); c=ndi.binary_fill_holes(ndi.binary_closing(c,iterations=3)); c=ndi.binary_opening(c,iterations=2)
    lab,k=ndi.label(c); c=lab==1+int(np.argmax(ndi.sum(c,lab,range(1,k+1)))); M[n]=np.clip(ndi.gaussian_filter(c.astype(np.float32),1.2),0,1)
# eyes: the look patch is a tight-crop edit of B02; fit it back by shift, paste only the two eyes
cx0,cy0,cn=890,150,260
ed=lib.load(D+'eye-look.png',(cn,cn)); src=lib.load(D+'B02.png',(W,H))[cy0:cy0+cn,cx0:cx0+cn]
dx,dy,_=lib.pshift(lib.lum(src),lib.lum(ed)); print('eye patch shift %.2f %.2f'%(dx,dy)); ed=lib.move(ed,dx,dy)
for c in range(3): ed[...,c]+=np.median(src[...,c]-ed[...,c])
full=lib.load(D+'B02.png',(W,H)); full[cy0:cy0+cn,cx0:cx0+cn]=ed; full=lib.calib(lib.move(full,*SH['B02']),N,CAL)
em=Image.new('L',(W,H),0); d=ImageDraw.Draw(em)
for ex,ey in ((958,284),(1050,274)): d.ellipse((ex-33,ey-15,ex+33,ey+17),fill=255)
EM=np.clip(ndi.gaussian_filter(np.asarray(em,np.float32)/255,1.8),0,1); EM=ndi.shift(EM,(SH['B02'][1],SH['B02'][0]),order=1)
LOOK=lib.mix(Xs['B02'],full,EM)
# cels at 2x of gen (ESRGAN on the composed frame), alpha from the matte
def cel(name,X,m,b=None):
    lib.save(lib.mix(N,X,m),D+'tmp-%s.png'%name); lib.esrgan(D+'tmp-%s.png'%name,D+'tmp-%s-2x.png'%name)
    U=lib.load(D+'tmp-%s-2x.png'%name); m2=np.asarray(Image.fromarray((m*255).astype(np.uint8)).resize((2*W,2*H),Image.BICUBIC),np.float32)/255
    b=b or lib.bbox(m2); lib.rgba(U,m2,b,A+'/%s.png'%name)
    return [name+'.png',GX+b[0]/2*GS,GY+b[1]/2*GS,(b[2]-b[0])/2*GS,(b[3]-b[1])/2*GS]
imgs={}
for n in names: imgs[n]=cel(n,Xs[n],M[n])
eb=lib.bbox(np.asarray(Image.fromarray((EM*255).astype(np.uint8)).resize((2*W,2*H),Image.BICUBIC),np.float32)/255)
eyeimg=cel('eye-look',LOOK,np.minimum(EM,M['B02']),eb)
pos={}
for n in names:
    ys,xs=np.where(M[n]>0.5); top=int(ys.min()); rows=(ys>top+60)&(ys<top+230); wd=np.percentile(xs[rows],98)-np.percentile(xs[rows],2)
    pos[n]=(float(np.median(xs[rows])),float(top),float(wd)); print(n,'head centre %.0f top %d width %.0f (%.2f of base)'%(pos[n][0],top,wd,wd/pos['B02'][2]))
lib.sheet([(n,lib.mix(np.full_like(N,[255,0,255]),lib.mix(N,Xs[n],M[n]),M[n])) for n in names],(0,0,W,H),0.5,3,D+'chk-mattes.jpg')
lib.sheet([('base',lib.mix(N,Xs['B02'],M['B02'])),('look',lib.mix(N,LOOK,M['B02']))],(820,150,1220,420),2.4,2,D+'chk-eyes.jpg')
# timeline (84 f): eyes on the plates 0-30, eyes lift at 31, hold to 54, sink 55-83.
# One head path (ease in, down and a little toward the mats at picture left); each drawing is shown from the frame the path
# reaches its own head height, and the WHOLE layer rides the path from there (only ever downward: the cut bottom edge stays out).
DROP,LEFT=560.0,-70.0
def path(f): u=max(0.0,(f-55)/28.0)**1.4; return LEFT*u, DROP*u
start={}
for n in names[1:]:
    f=55
    while path(f)[1]<pos[n][1]-pos['B02'][1] and f<83: f+=1
    start[n]=f
print('sink swaps',start)
seq=[('B02',0)]+[(n,start[n]) for n in names[1:]]
frames=[[f,n] for n,f in seq]
def cur(f): return [n for n,f0 in seq if f>=f0][-1]
slide=[[0,0,0],[55,0,0]]
for f in range(56,84):
    n=cur(f); px,py=path(f); slide.append([f,(px-(pos[n][0]-pos['B02'][0]))*GS,(py-(pos[n][1]-pos['B02'][1]))*GS])
print([[round(v) for v in r] for r in slide[2:]])
ZC=3344/1792
C={'dur':3.5,'iw':3344,'ih':1882,'plate':'plate.jpg',
   'cam':[[0,ZC*1.03,(GX+896)/3344,(GY+504)/1882],[3.5,ZC*1.11,(GX+880)/3344,(GY+512)/1882,'lin']],
   'seqs':[{'id':'amma','imgs':imgs,'frames':frames,'slide':slide,'breath':True},
           {'id':'eyes','imgs':{'look':eyeimg},'frames':[[0,None],[31,'look'],[seq[1][1],None]],'slide':slide,'breath':True}],
   'breath':{'from':0.0,'period':4.4,'amp':1.4},
   'steam':[[2166,950,0.0,0.5,170,360,0,[[0,0,0],[55,0,0],[62,0,90],[70,0,700]]],[2702,966,1.9,0.5,170,360,0,[[0,0,0],[55,0,0],[62,0,90],[70,0,700]]]],
   'glow':[1790,240,430,0.085],'moths':[[1760,330,80,60,0.7,26]]}
comp.build('S1-02',C)
if '--render' in sys.argv: comp.render('S1-02')
