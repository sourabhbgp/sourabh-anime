# the mustard sleeve band that version B lacks, drawn in code on his picture-left sleeve: band, bare arm below it. Reads boy.npz, writes boy2.npz
import cv2,numpy as np
W='video/s1/workB/'; d=np.load(W+'boy.npz'); C=d['c'].astype(np.float32); A=d['a'].astype(np.float32)/255
H,Wd=A.shape; S=4; X0,Y0,X1,Y1=340,1540,600,1672
edge=lambda y:np.interp(y,[1520,1595,1640,1670],[395,379,370,364.])      # his own outer sleeve edge
def q(p0,p1,p2,n=60): t=np.linspace(0,1,n)[:,None]; return (1-t)**2*p0+2*t*(1-t)*p1+t*t*p2
P=lambda *a:np.array(a,float)
TH=33; IN=573.5
top=q(P(edge(1561)-1.5,1561),P(470,1590),P(IN,1574)); bot=q(P(edge(1561+TH)-3.5,1561+TH),P(470,1590+TH+2),P(IN,1574+TH))
sc=lambda p:((p-[X0,Y0])*S*16).round().astype(np.int32)
h,w=(Y1-Y0)*S,(X1-X0)*S
def m(poly): z=np.zeros((h,w),np.uint8); cv2.fillPoly(z,[sc(poly)],255,cv2.LINE_AA,4); return z.astype(np.float32)/255
def ln(p,t): z=np.zeros((h,w),np.uint8); cv2.polylines(z,[sc(p)],False,255,int(round(t*S)),cv2.LINE_AA,4); return z.astype(np.float32)/255
big=cv2.resize(C[Y0:Y1,X0:X1],(w,h),interpolation=cv2.INTER_CUBIC); al=cv2.resize(A[Y0:Y1,X0:X1],(w,h),interpolation=cv2.INTER_LINEAR)
def paint(mk,c):
    global big; big=big*(1-mk[:,:,None])+np.array(c,np.float32)*mk[:,:,None]
yl=np.linspace(bot[0,1]-2,1690,40)
aL=np.stack([edge(1595)+9-(yl-1595)*.12,yl],1); aR=np.stack([np.full(40,549.)-(yl-1595)*.03,yl],1)
below=np.vstack([bot,[[IN,1690],[340,1690],[340,bot[0,1]]]])
mb=m(below); outside=mb*m(np.vstack([[[330,1500]],[[330,1690]],aL[::-1],bot[:1]]))
paint(mb*1.,(42,23,21))                                    # shirt side in shadow behind the arm
arm=m(np.vstack([aL,aR[::-1]]))*mb; paint(arm,(90,153,238))
sh=bot+[0,0]; paint(arm*m(np.vstack([sh,(sh+[0,11])[::-1]])),(62,110,184)); paint(arm*m(np.vstack([aR,(aR-[17,0])[::-1]])),(62,110,184))
paint(ln(aL,3.)*mb,(8,8,10)); paint(ln(aR,2.6)*mb,(8,8,10))
band=m(np.vstack([top,bot[::-1]])); paint(band,(3,177,253))
paint(band*m(np.vstack([top[-14:],bot[-14:][::-1]])),(4,134,212)); paint(band*m(np.vstack([top[:5],bot[:5][::-1]])),(20,196,255))
for p,t in ((top,2.4),(bot,2.8),(np.vstack([top[:1],bot[:1]]),3.)): paint(ln(p,t),(8,8,10))
paint(ln(P([IN,1575],[IN,1690]),2.8),(8,8,10))
al=al*(1-outside); al=np.maximum(al,np.maximum(np.maximum(ln(aL,3.)*mb,band),ln(np.vstack([top[:1],bot[:1]]),3.)))
C[Y0:Y1,X0:X1]=cv2.resize(big,(X1-X0,Y1-Y0),interpolation=cv2.INTER_AREA); A[Y0:Y1,X0:X1]=cv2.resize(al,(X1-X0,Y1-Y0),interpolation=cv2.INTER_AREA)
np.savez_compressed(W+'boy2.npz',c=C.clip(0,255).astype(np.uint8),a=(A*255).clip(0,255).round().astype(np.uint8))
far=cv2.imread('board/refs/s107-far-soft.png').astype(np.float32); a=A[:,:,None]; o=(C*a+far*(1-a)).clip(0,255).round().astype(np.uint8); cv2.imwrite(W+'S1-07-still.png',o)
