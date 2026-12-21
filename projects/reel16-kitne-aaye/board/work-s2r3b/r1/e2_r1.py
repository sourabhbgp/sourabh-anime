"""E2 r1: B8 Papa's eyes (one eye drawing pasted in all), A5 new thumb, B7 armC cleaned, blink = thumb-smile + eyes only."""
import sys; sys.path.insert(0,'..')
from lib import *
B=load('../E2-master-b.png');H,W=B.shape[:2]
ld=lambda n:load(f'../out/{n}.png')
def ell(cs,r):
    e=np.zeros((H,W),np.uint8)
    for c in cs: cv2.ellipse(e,c,r,0,0,360,1,-1)
    return e
EB=[.13,.22,.27,.275]
Y=align(B,load('E2-eyes.png'),[EB])[0]
em=solid(diffmask(B,Y,EB,thr=22),close=13,grow=3); ef=feather(em,2); ys,xs=np.nonzero(em); print('papa eye box',xs.min(),ys.min(),xs.max(),ys.max())
S={}
for n in ['base','papa-talk','armA','armB']: S[n]=paste(ld('E2b-'+n),Y,ef)
# armC: a fresh in-between (B7: the old one had the grey block)
AC=[.40,.36,.66,.61]; T=align(B,load('E2-armC.png'),[AC])[0]; m=diffmask(B,T,[.44,.42,.66,.61],thr=28); face=np.zeros((H,W),np.uint8); cv2.fillPoly(face,[np.array([(540,560),(900,560),(900,775),(625,775),(575,745),(545,700)],np.int32)],1)
m=solid(m*(1-face),close=21,grow=4)*(1-face); wm=m; S['armC']=paste(paste(B,T,feather(m,2)),Y,ef)
# thumb: everything the new arm drawing changes at his right side (arm, sleeve, shoulder), never his head
AB=[.40,.36,.66,.61]; T=align(B,load('E2-thumb-a.png'),[AB])[0]; AB=[.44,.398,.66,.61]
m=diffmask(B,T,AB,thr=28); face=np.zeros((H,W),np.uint8); cv2.fillPoly(face,[np.array([(540,560),(900,560),(900,775),(625,775),(575,745),(545,700)],np.int32)],1)
m=solid(m*(1-face),close=21,grow=4)*(1-face); tf=feather(m,2)
S['thumb']=paste(paste(B,T,tf),Y,ef)
SM=align(B,load('../E2-papa-smile.png'),[[.12,.17,.30,.31]])[0]
MB=[.155,.262,.285,.31]; sm=solid(diffmask(B,SM,MB,thr=22),close=11,grow=3); S['thumb-smile']=paste(S['thumb'],SM,feather(sm,2))
BL=align(B,load('../E2-blink.png'),[[.585,.405,.745,.465]])[0]
bm=solid(diffmask(B,BL,[.60,.425,.735,.455],thr=24),close=17,grow=2); S['blink']=paste(S['thumb-smile'],BL,feather(bm,1))
for k,v in S.items(): save(v,f'out/E2b-{k}.png')
np.savez_compressed('masks/e2.npz',eye=ef,arm=tf,smile=feather(sm,2),blink=feather(bm,1),armC=feather(wm,2))
