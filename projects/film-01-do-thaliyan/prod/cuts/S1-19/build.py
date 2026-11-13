"""S1-19 (WIDE-N, 3.2 s): KEY + CAM. Plate WIDE-N 2x (door open). The doorway opening is a fixed clip rectangle; inside it
8 drawn states: K19 (hand on the door edge), C1 to C6 (door closing, she behind it), SHUT19. The light wedge on the floor in
front of the door dies with the gap: the plate's own floor, relit (low-frequency ratio from SHUT19), faded in. Drawn on gen-W."""
import sys; sys.path.insert(0,'prod/cuts/g2'); import comp, lib
import numpy as np
D='prod/cuts/S1-19/'; A=comp.assets('S1-19')
N=lib.load('prod/cuts/g2/plates/gen-W.png'); H,W=N.shape[:2]
lib.save(lib.load('prod/cuts/g2/plates/WIDE-N-2x.png'),A+'/plate.jpg',95)
GX,GY,GS=1200,360,2090/1672
ST=[(100,100,800,560),(820,60,960,200),(380,780,1000,860),(1500,150,1660,700)]
CLIP=(1061,93,1421,780); BB=(1053,85,1430,788)
names=['K19','close-C1','close-C2','close-C3','close-C4','close-C5','close-C6','SHUT19']; imgs={}; chk=[]; Xs={}
for n in names:
    X=lib.load(D+n+'.png',(W,H)); X,_=lib.register(X,N,ST,n); X=lib.calib(X,N,ST); Xs[n]=X
# fix round 1 (check item 9): the shut door stepped darker and greener and its rail dropped at the C6 -> SHUT19 swap.
# SHUT19 is registered on C6's rail and ring and tone-matched to C6 on the door planks (per-channel linear, low-pass).
RING=(1085,380,1415,520); DOOR=[(1110,130,1400,360),(1110,520,1400,740)]
dx,dy,_=lib.pshift(lib.lum(Xs['close-C6'])[RING[1]:RING[3],RING[0]:RING[2]],lib.lum(Xs['SHUT19'])[RING[1]:RING[3],RING[0]:RING[2]]); print('SHUT19 on C6 ring: shift %.2f %.2f'%(dx,dy))
Xs['SHUT19']=lib.calib(lib.move(Xs['SHUT19'],dx,dy),Xs['close-C6'],DOOR)
for n in names:
    X=Xs[n]; chk.append((n,lib.mix(N,X,lib.box(CLIP,N.shape))))
    lib.save(X[BB[1]:BB[3],BB[0]:BB[2]],D+'tmp-%s.png'%n); lib.esrgan(D+'tmp-%s.png'%n,A+'/%s.png'%n)
    imgs[n]=[n+'.png',GX+BB[0]*GS,GY+BB[1]*GS,(BB[2]-BB[0])*GS,(BB[3]-BB[1])*GS]
# floor in front of the door without the light wedge: the plate's own floor times the light ratio shut/open (low-pass)
FB=(960,772,1600,930); m=lib.box((1000,782,1560,905),N.shape,14)
ratio=np.clip(lib.blur(Xs['SHUT19'],14)/np.maximum(lib.blur(Xs['K19'],14),1),0.35,1.0)
dark=N*ratio; chk.append(('floor',lib.mix(N,dark,m)))
P2=lib.load('prod/cuts/g2/plates/WIDE-N-2x.png'); sc=2090/1672
import PIL.Image as I
r2=np.asarray(I.fromarray((ratio*255).astype(np.uint8)).resize((2090,1176),I.BICUBIC),np.float32)/255; m2=np.asarray(I.fromarray((m*255).astype(np.uint8)).resize((2090,1176),I.BICUBIC),np.float32)/255
sub=P2[360:1536,1200:3290]*r2; fb=[int(v*sc) for v in FB]; lib.rgba(sub,m2,fb,A+'/floor-dark.png')
lib.sheet(chk,(940,40,1620,941),0.45,5,D+'chk-states.jpg')
P=lambda x,y:(GX+x*GS,GY+y*GS)
C={'dur':3.2,'iw':3344,'ih':1882,'plate':'plate.jpg','cam':[[0,1.0*1.012,0.5,0.5],[3.2,1.02*1.012,0.5,0.5,'lin']],
   'seqs':[{'id':'door','clip':[P(*CLIP[:2])[0],P(*CLIP[:2])[1],(CLIP[2]-CLIP[0])*GS,(CLIP[3]-CLIP[1])*GS],'imgs':imgs,
            'frames':[[0,'K19'],[10,'close-C1'],[16,'close-C2'],[21,'close-C3'],[26,'close-C4'],[31,'close-C5'],[38,'close-C6'],[48,'SHUT19']]}],
   'fades':[{'file':'floor-dark.png','x':1200+fb[0],'y':360+fb[1],'w':fb[2]-fb[0],'h':fb[3]-fb[1],'frames':[[10,0],[26,0.45],[38,0.85],[48,1.0]]}],
   'glow':[2320,524,540,0.085],'moths':[[2260,620,90,60,0.0,26],[2400,580,70,80,2.4,20]],'dust':[1700,500,3000,1400,6]}
comp.build('S1-19',C)
if '--render' in sys.argv: comp.render('S1-19')
