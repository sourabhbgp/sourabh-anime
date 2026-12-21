"""Plate slide, 4 in-betweens (r3d). The art agent's base (bare wood + the end drawing's shawl) from s2r3b/work/p_between.py, but the moving
unit is cut tight: forearm + hand + plate end at their own ink line (a pixel is wood or shadow when it is only a darker copy of the bare table).
Its shadow is one soft multiply layer moved with it. Run from anywhere; writes only to video/s2r3d/work/src1x."""
import os,sys
P='/Users/sourabh/Desktop/sourabh-anime/projects/reel16-kitne-aaye/'; os.chdir(P+'board/work-s2r3b/r1'); sys.dont_write_bytecode=True; sys.path[:0]=['..','.']
exec(open(P+'video/s2r3b/work/p_between.py').read().split('# unit for mid')[0])
E=lambda n:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(n,n)); row=np.arange(H)[:,None]
c=tint(C,tab&(1-grow(oA,41))&(1-grow(oD,41))); k=(D*c).sum(2)/(c*c).sum(2); res=np.abs(D-k[...,None]*c).max(2)
core=((res>14)|(k>1.22))&(row>TY+3)&(cv2.dilate(oD,np.ones((9,9),np.uint8))>0); core=cv2.morphologyEx(core.astype(np.uint8),cv2.MORPH_OPEN,E(3))
o=((core>0)|((k<.43)&(cv2.dilate(core,E(11))>0)&(row>TY+3))).astype(np.uint8)          # + its ink line (the shadow is k .5 to .7)
n,l,s,_=cv2.connectedComponentsWithStats(o,8); o=(l==1+np.argmax(s[1:,4])).astype(np.uint8)
f_=np.pad(o,1); cv2.floodFill(f_,None,(0,0),2); o=(f_[1:-1,1:-1]!=2).astype(np.uint8); o=cv2.morphologyEx(o,cv2.MORPH_OPEN,E(3))
# above the table edge: the forearm by skin, plus its ink
lum=D.mean(2); up_=(arm>0)&(row<=TY+3); ink=(lum<80)&(cv2.dilate(up_.astype(np.uint8),np.ones((7,7),np.uint8))>0)&(row<=TY+3)&(row>int(.415*H)); near=cv2.dilate(up_.astype(np.uint8),np.ones((3,3),np.uint8))>0; ink&=(row<TY-4)|near      # not the table's edge line beside the arm
u=((o>0)|up_|ink).astype(np.uint8); u=cv2.morphologyEx(u,cv2.MORPH_CLOSE,E(5))
um=feather(u,1); uy,ux=np.nonzero(oD); top=ys.min()
h2=hsv(D); pink=(((h2[...,0]<9)|(h2[...,0]>172))&(D[...,0]>135)&(D[...,0]-D[...,2]>50)&(h2[...,1]<150)).astype(np.uint8); pink=cv2.morphologyEx(pink,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
lip=((lum<85)&(cv2.dilate(pink,E(17))>0)).astype(np.uint8)
hole=(cv2.dilate(arm,np.ones((7,7),np.uint8))&(1-lip)&(1-pink)&(row<TY+2)).astype(np.uint8)
inside=np.array([92,48,42.])
wood=(row>=TY-1); shawl=((pink>0)|(lip>0)); sc=cv2.morphologyEx(shawl.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((3,3),np.uint8))
xc=(xs.min()+xs.max())//2; op=np.zeros((H,W),np.uint8); poly=np.array([(66,190),(84,150),(112,105),(150,62),(195,34),(235,28),(278,36),(322,74),(352,108),(402,150),(452,190)],np.float32); poly=((poly+[380,1420])/2).round().astype(np.int32)   # the shawl's opening, read off the approved slide-mid
z=np.zeros((H,W),np.uint8); cv2.fillPoly(z,[poly],1); z[TY-1:]=0
Q=load('out/P-slide-mid.png'); hq=hsv(Q); lq=Q.mean(2)      # above the table edge: the approved slide-mid itself, so shawl and room are one drawing in all slide frames
pq=(((hq[...,0]<9)|(hq[...,0]>172))&(Q[...,0]>120)&(Q[...,0]-Q[...,2]>45)&(hq[...,1]<165)).astype(np.uint8); pq=cv2.morphologyEx(pq,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
sk=((hq[...,0]>8)&(hq[...,0]<20)&(hq[...,1]>95)&(hq[...,2]>170)).astype(np.uint8)*z; sk=cv2.morphologyEx(sk,cv2.MORPH_OPEN,np.ones((5,5),np.uint8)); n,l,st_,_=cv2.connectedComponentsWithStats(sk,8); sk=(l==1+np.argmax(st_[1:,4])).astype(np.uint8)
lipq=((lq<70)&(cv2.dilate(pq,E(13))>0)).astype(np.uint8); op=(z&(pq==0)&(lipq==0)).astype(np.uint8); inside=np.median(Q[(op>0)&(np.arange(W)[None]>xs.max()+22)&(row<TY-4)],0); print('inside colour',inside)
old=(cv2.dilate(sk,E(11))&op).astype(np.uint8); B0=B.copy(); B0[:TY-1]=Q[:TY-1]; B0=paste(B0,np.ones_like(B)*inside,feather(old,1)*(row<TY-1)); xa,xb=xs.min()-14,xs.max()+7; B0[TY-1:TY+8,xa:xb]=B[TY-1:TY+8,150:151]
small=cv2.resize(o,None,fx=.25,fy=.25,interpolation=cv2.INTER_NEAREST); plate=(cv2.GaussianBlur(cv2.resize(cv2.morphologyEx(small,cv2.MORPH_OPEN,E(35)).astype(np.float32),(W,H),interpolation=cv2.INTER_LINEAR),(0,0),4)>.5)
mv=lambda m,dx,dy:cv2.warpAffine(m.astype(np.float32),np.float32([[1,0,dx],[0,1,dy]]),(W,H)); hand=((cv2.morphologyEx(o,cv2.MORPH_OPEN,E(21))>0)|(arm>0)).astype(np.float32)
sh0=np.maximum(mv(hand,8,6),mv(plate,8,14)); sh0=1-.40*cv2.GaussianBlur(sh0,(0,0),2.5)      # hand and arm: close; plate: deeper below, as in the approved mid
dark=((np.abs(D-np.median(D[int(.468*H):TY-3,int(.405*W):int(.42*W)].reshape(-1,3),0)).max(2)<30)&(row<TY+2)&(row>int(.41*H))).astype(np.uint8)
allow=((row>=TY-1)|(op>0)).astype(np.uint8); allow=cv2.morphologyEx(allow,cv2.MORPH_CLOSE,np.ones((7,7),np.uint8)); allow[(op==0)&(row<TY-1)]=0; allow=cv2.morphologyEx(allow,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
wp=lambda i,m:cv2.warpAffine(i.astype(np.float32),m,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
cv2.imwrite(P+'video/s2r3d/work/unit-matte.png',np.hstack([u*255,np.clip(k*200,0,255).astype(np.uint8)])[TY-120:1300])
for K in (1.66,1.33,1.0,.66,.33):
    s_=1-(1-.957)*K; cx,cy=(ux.min()+ux.max())/2,uy.max(); tx,ty=cx+19*K,cy-73*K; M=np.float32([[s_,0,tx-s_*cx],[0,s_,ty-s_*cy]])
    shw=cv2.warpAffine(sh0,M,(W,H),borderValue=1.); shw[:TY+1]=1; Bs=B0*shw[...,None]
    mw=np.clip(wp(um,M),0,1)*feather(allow,1); save(Bs*(1-mw[...,None])+wp(D,M)*mw[...,None],P+f'video/s2r3d/work/src1x/P-k{K:.2f}.png')
