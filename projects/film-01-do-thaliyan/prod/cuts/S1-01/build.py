"""S1-01 (DOOR-N, 3.0 s): KEY + CAM. Plate DOOR-N 2x (door closed). The doorway opening is a fixed clip rectangle; inside
it the drawn states are swapped on twos: L1, L2, L3, L4, L4b, L5 (leaf swinging in, in-place edits of K01), then K01
(Amma with both plates). Floor light, steam, glow, moths, dust = kit. Drawn on a 1.5x crop of the master (gen-D01)."""
import sys; sys.path.insert(0,'prod/cuts/g2'); import comp, lib
import numpy as np
D='prod/cuts/S1-01/'; A=comp.assets('S1-01')
N=lib.load('prod/cuts/g2/plates/gen-D01.png'); H,W=N.shape[:2]
lib.save(lib.load('prod/cuts/g2/plates/DOOR-N-2x.png'),A+'/plate.jpg',95)
GX,GY,GS=1114,280,2230/1672
ST=[(100,80,760,560),(820,0,1000,170),(380,800,1000,900),(1540,120,1660,700)]
CLIP=(1076,68,1487,808); BB=(1068,60,1496,816)
names=['leaf-L1','leafn-L2','leafn-L3','leafn-L4','leaf-L5','K01']   # fix round 1: L2 to L4 redrawn (leaf inward, behind her, foot above the sill);   # L4b (and L1b) dropped: room tint differs, would flash
imgs={}; chk=[]; imgs={}; chk=[]
for n in names:
    X=lib.load(D+n+'.png',(W,H)); X,_=lib.register(X,N,ST,n); X=lib.calib(X,N,ST); chk.append((n,lib.mix(N,X,lib.box(CLIP,N.shape))))
    lib.save(X[BB[1]:BB[3],BB[0]:BB[2]],D+'tmp-%s.png'%n); lib.esrgan(D+'tmp-%s.png'%n,A+'/%s.png'%n)
    imgs[n]=[n+'.png',GX+BB[0]*GS,GY+BB[1]*GS,(BB[2]-BB[0])*GS,(BB[3]-BB[1])*GS]
lib.sheet(chk,(960,0,1600,941),0.5,7,D+'chk-states.jpg')
P=lambda x,y:(GX+x*GS,GY+y*GS)
C={'dur':3.0,'iw':3344,'ih':1882,'plate':'plate.jpg','cam':[[0,1.0*1.012,0.5,0.5],[3.0,1.06*1.012,0.522,0.5,'lin']],
   'seqs':[{'id':'door','clip':[P(*CLIP[:2])[0],P(*CLIP[:2])[1],(CLIP[2]-CLIP[0])*GS,(CLIP[3]-CLIP[1])*GS],'imgs':imgs,'breath':True,
            'frames':[[0,None],[22,'leaf-L1'],[24,'leafn-L2'],[26,'leafn-L3'],[28,'leafn-L4'],[31,'leaf-L5'],[36,'K01']]}],
   'breath':{'from':1.6,'period':4.2,'amp':1.6},
   'lights':[{'x':P(1000,0)[0],'y':P(0,790)[1],'w':560*GS,'h':130*GS,'frames':[[22,0],[36,0.20]]}],
   'steam':[[P(1168,0)[0],P(0,432)[1],0.0,0.5,120,250,33],[P(1378,0)[0],P(0,432)[1],1.9,0.5,120,250,33]],
   'glow':[2316,410,540,0.085],'moths':[[2250,520,90,60,0.0,28],[2400,470,70,80,2.4,22]],'dust':[1500,300,3000,1300,7]}
comp.build('S1-01',C)
if '--render' in sys.argv: comp.render('S1-01')
