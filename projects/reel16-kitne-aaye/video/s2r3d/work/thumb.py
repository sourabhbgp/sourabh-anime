"""The two new thumb-down drawings (r3d) on the approved empty-arch plate: only the arm and the shawl it carries come from the edit.
Room uncovered by the arm = the approved down2 plate wherever the drawing shows the same room, so the floor does not change from drawing to drawing."""
import os,sys
P='/Users/sourabh/Desktop/sourabh-anime/projects/reel16-kitne-aaye/'; os.chdir(P+'board/work-s2r3b/r1'); sys.dont_write_bytecode=True; sys.path[:0]=['..','.']
from lib import *
El=lambda n:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(n,n))
E=load('out/E3b-empty.png'); D2=load('out/E3b-down2.png'); H,W=E.shape[:2]; bx=[.05,.30,.62,.70]
for n in ('a','b'):
    D=align(E,load(P+f'video/s2r3d/work/art/down-{n}-1.png'),[bx])[0]
    d=diffmask(E,D,bx,thr=22); d[1037:]=0; d=cv2.morphologyEx(d,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); mm=cv2.morphologyEx(d,cv2.MORPH_CLOSE,El(91))
    k,lab,st,_=cv2.connectedComponentsWithStats(mm,8); mm=np.isin(lab,[i for i in range(1,k) if st[i,4]>1500]).astype(np.uint8); mm=cv2.dilate(mm,np.ones((13,13),np.uint8))
    mm[1037:]=0; mm[:int(.42*H),int(.435*W):]=0; f=feather(mm,3); f[1037:]=0
    # the drawing's own room -> the shared plate: hue of floor, wall, door and almirah is never skin or shawl
    dif=cv2.GaussianBlur(np.abs(D-D2).max(2),(0,0),2.5); room=((dif<16)&(mm>0)).astype(np.uint8); room=cv2.morphologyEx(room,cv2.MORPH_OPEN,El(9)); room=cv2.erode(room,El(5))
    S=cv2.imread('masks/E3-boy.png',0); X=paste(D,D2,feather(room,3)); out=paste(E,X,f); save(out,P+f'video/s2r3d/work/src1x/E3b-down-{n}.png')
    cv2.imwrite(P+f'video/s2r3d/work/mask-down-{n}.png',(f*255).round().astype(np.uint8)); print(n,'mask %',round(100*(f>0).mean(),1),'outside',outside_diff(out,E,f))
for n in ('E3-papa-neutral','E3-papa-turn'):
    a=cv2.imread(f'layers/{n}.png',-1)[...,3]; ys,xs=np.nonzero(a>127); print(n,xs.min(),xs.max(),ys.min(),ys.max()); fy=slice(ys.max()-25,ys.max()+1); print('  low feet x',np.nonzero((a[fy]>127).any(0))[0][[0,-1]])
