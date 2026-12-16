"""S1-03 round 2 layers: round 1 states + small smile, eyes up, two in-between faces, three hand drawings. Run in workA -> L03r.pkl"""
import cv2,numpy as np,pickle,os,sys
from breath import *
R='/Users/sourabh/Desktop/sourabh-anime/projects/reel16-kitne-aaye/'; S='/private/tmp/claude-501/s/438157822115/scratchpad/'
L=pickle.load(open(R+'video/s1/workA/L03.pkl','rb')); Q=pickle.load(open(R+'video/s1/workR2/layers.pkl','rb')); L['sm']=Q['03_mouth']; L['up']=Q['03_eyes_up']; B=L['base'].astype(np.float32)
rd=lambda p:cv2.imread(p).astype(np.float32)
def put(im,*ds):
    o=im.copy()
    for d in ds: x,y,X,Y=d['box']; m=d['m'][:,:,None]; o[y:Y,x:X]=o[y:Y,x:X]*(1-m)+d['img']*m
    return o
def ells(ell,n):
    k=n/1254; yy,xx=np.mgrid[0:n,0:n].astype(np.float32); al=np.zeros((n,n),np.float32)
    for cx,cy,rx,ry,an in ell: t=np.deg2rad(an); u=(xx-cx*k)*np.cos(t)+(yy-cy*k)*np.sin(t); v=-(xx-cx*k)*np.sin(t)+(yy-cy*k)*np.cos(t); al=np.maximum(al,((np.abs(u/(rx*k))**2.6+np.abs(v/(ry*k))**2.6)<1).astype(np.float32))
    return al
g=lambda i:cv2.GaussianBlur(cv2.cvtColor(i.clip(0,255).astype(np.uint8),6),(0,0),.8)
def reg(p,box,al,ref,thr=15,grow=7,skin=True):
    """drawing p registered on ref outside the allowed area al; the colours are matched at the rim; only changed pixels are used (measured against B)"""
    x,y,X,Y=box; n=X-x; r=ref[y:Y,x:X]; b=B[y:Y,x:X]; st=cv2.resize(rd(p),(n,n),interpolation=cv2.INTER_AREA); keep=(cv2.dilate(al,K(5))==0).astype(np.uint8)
    cc,M=cv2.findTransformECC(g(r),g(st),np.eye(2,3,dtype=np.float32),cv2.MOTION_AFFINE,(3,300,1e-7),keep,5); st=cv2.warpAffine(st,M,(n,n),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
    sk=lambda i:(i[...,2]>185)&(i[...,2]-i[...,0]>70)&(i[...,1]>95); off=np.zeros(3)
    if skin: ring=(cv2.dilate(al,K(9))>0)&(al==0)&sk(b)&sk(st); off=np.median(b[ring]-st[ring],0); st=st+off*cv2.GaussianBlur(sk(st).astype(np.float32),(0,0),.8)[:,:,None]
    d=np.abs(st-b).max(2); c=((cv2.GaussianBlur(d,(0,0),.8)>thr)&(al>0)).astype(np.uint8); c=cv2.morphologyEx(c,cv2.MORPH_OPEN,K(2)); m=cv2.dilate(cv2.morphologyEx(c,cv2.MORPH_CLOSE,K(9)),K(grow)).astype(np.float32)*al
    dk=((b.max(2)<75)&(st.max(2)<75)).astype(np.uint8); m*=1-cv2.erode(dk,K(3)); m=cv2.GaussianBlur(m,(0,0),1.1); print(os.path.basename(p),'ecc %.4f'%cc,'shift',M[:,2].round(2),'skin',off.round(1),'rest p95 %.1f'%np.percentile(np.abs(st-r).max(2)[keep>0],95)); return dict(box=box,img=st,m=m)
FB=(170,430,570,830); eye=ells([(395,470,290,235,-4),(840,470,200,235,6)],400)
L['IB']=reg('out/03-IB.png',FB,eye,put(B,L['b3_A'])); L['EM']=reg('out/03-EM.png',FB,eye,put(B,L['sm'])); L['EM0']=dict(L['EM'],m=L['EM']['m']*eye); L['D2mo']=dict(L['b3_D2']); L['D2mo']['m']=L['b3_D2']['m']*ells([(600,960,270,215,-4)],400)
# hand: one area for the three drawings, below the sleeve and the arm, above the second written line; the red ring stays ours
HB=(270,1040,690,1460); a=np.zeros((420,420),np.uint8); cv2.fillPoly(a,[np.array([(40,172),(95,118),(130,106),(143,105),(184,86),(226,49),(246,22),(262,24),(300,50),(328,46),(380,12),(392,60),(376,84),(345,120),(325,150),(377,182),(383,232),(310,256),(262,262),(240,272),(200,272),(120,262),(96,276),(48,262),(40,215)],np.int32)],1); a=a.astype(np.float32)
raw=rd(R+'board/frames/S1-03.png')
ring=((B-raw).__abs__().max(2)>25).astype(np.uint8)[HB[1]:HB[3],HB[0]:HB[2]]; ring=1-cv2.GaussianBlur(cv2.dilate(ring,K(3)).astype(np.float32),(0,0),.6)
for k,f in(('H1','03-H1'),('H2','03-H2'),('H3','03-H3b')):
    d=reg(f'out/{f}.png',HB,a,raw,thr=10,grow=9,skin=False); d['m']=d['m']*ring; L[k]=d
L['breath']=build(B,'03'); pickle.dump(L,open('L03r.pkl','wb'))
if __name__=='__main__':
    c=lambda i:cv2.resize(i[1030:1480,200:941],None,fx=1.2,fy=1.2); cv2.imwrite(S+'h3.png',np.vstack([np.hstack([c(B),c(put(B,L['H1']))]),np.hstack([c(put(B,L['H2'])),c(put(B,L['H3']))])]))
    c=lambda i:cv2.resize(i[480:870,170:560],(500,500),interpolation=2); cv2.imwrite(S+'f3r.png',np.hstack([c(put(B,*[L[q] for q in k])) for k in(['IB','A_mo'],['sm','EM'],['sm','up'],['D2mo','up'],['b3_H2','D2mo'])]))
