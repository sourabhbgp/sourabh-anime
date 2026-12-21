"""B5 (S6-2-05: door strip from 06) and B4 (S6-3-05: clean door plate, thin shadow measured on 06). Stills 2x -> work/fix/. Run from the reel folder."""
import cv2, numpy as np
F='board/frames/'; O='video/s6door/work/fix/'; L='board/work-s6b/layers/'; H,W=3344,1882
rd=lambda p:cv2.imread(p).astype(np.float32)
def box(b,f):
    m=np.zeros((H,W),np.float32); x0,y0,x1,y1=b; m[y0:y1,x0:x1]=1; return cv2.GaussianBlur(m,(0,0),f)[...,None]
# B5
a,b=rd(F+'S6-2-05.png'),rd(F+'S6-2-06.png'); m=box((812,850,906,1166),3); r=a*(1-m)+b*m; cv2.imwrite(O+'S6-2-05.png',r.round().astype(np.uint8))
d=np.abs(r-b).max(2); print('B5: strip against 06 max',d[850:1160,815:900].max(),'| door above the hand, 05 against 06, px over 6:',int((np.abs(r-b).max(2)[700:1170,735:1320]>6).sum()))
# B4
near,palm,room=rd(F+'S6-3-05.png'),rd(F+'S6-3-06.png'),rd(F+'S6-3-01.png')
door=np.zeros((H,W),np.uint8); door[860:1500,752:1560]=1
def arm(im):                                                        # what the arm's closed ink line holds, and the line itself
    ink=im.max(2)<92; z=np.zeros((H,W),bool); z[860:1500,700:1400]=1; free=(~ink&z).astype(np.uint8); n,l,st,_=cv2.connectedComponentsWithStats(free,connectivity=4)
    keep=np.zeros((H,W),np.uint8)
    for i in range(1,n):
        if st[i,4]<12: continue
        c=np.median(im[l==i],0); skin=c[2]>228 and c[1]>140 and c[0]>95; cloth=c[0]>c[2]-6
        x,y,w,h=st[i,:4]
        if (skin or cloth) and not (skin and st[i,4]>900 and patch[l==i].mean()<9): keep[l==i]=1
    e=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(11,11)); a=((cv2.dilate(keep,e)>0)&(ink|(keep>0))).astype(np.uint8); a=cv2.morphologyEx(a,cv2.MORPH_CLOSE,np.ones((5,5))); a=cv2.morphologyEx(a,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7)))
    n,l,st,_=cv2.connectedComponentsWithStats(a); return (l==1+np.argmax(st[1:,4])).astype(np.uint8)
rat=lambda im:(lambda A,R:(A*R).sum(2)/((R*R).sum(2)+1))(cv2.GaussianBlur(im,(0,0),1),cv2.GaussianBlur(room,(0,0),1))
masks={}
for n,im in (('near',near),('palm',palm)):
    patch=np.abs(cv2.GaussianBlur(im-room,(0,0),1.5)).max(2); masks[n]=arm(im); g=im.copy(); g[masks[n]==0]=(255,0,255); cv2.imwrite(O+f'chk-{n}.png',g[860:1500,700:1340].astype(np.uint8))
ap,an=masks['palm'],masks['near']; K=np.ones((7,7))
line=room.max(2)<110
def shadow(im,a): return (rat(im)<.9)&(cv2.dilate(a,K)==0)&(door>0)&~(cv2.dilate(line.astype(np.uint8),np.ones((5,5)))>0)
sp,sn=shadow(palm,ap),shadow(near,an); kp=float(np.median(rat(palm)[sp])); print('shadow px outside the line: 06',int(sp.sum()),'dark',round(kp,2),'| 05 before',int(sn.sum()),'dark',round(float(np.median(rat(near)[sn])),2))
free=(cv2.dilate(ap,K)==0)&(door>0)&~(cv2.dilate(line.astype(np.uint8),np.ones((5,5)))>0); best=min(((int((((cv2.warpAffine(ap,np.float32([[1,0,x],[0,1,y]]),(W,H))>0)&free)^sp).sum()),x,y) for x in range(0,22,2) for y in range(0,22,2))); print('06 shadow = the hand moved by',best[1:],'px, misfit',best[0])
dx,dy=best[1]+2,best[2]+2; s=cv2.GaussianBlur(cv2.warpAffine(an.astype(np.float32),np.float32([[1,0,dx],[0,1,dy]]),(W,H)),(0,0),2.2)*door; s*=np.clip((np.arange(W)-905)/70,0,1)[None]
plate=room*(1-(1-kp)*s[...,None])
am=cv2.GaussianBlur(an.astype(np.float32),(0,0),.9)[...,None]
z=np.zeros((H,W),np.float32); z[880:1366,760:1400]=1; z=cv2.GaussianBlur(z,(0,0),2)[...,None]           # only the door round the forearm and hand is touched
r=near*(1-z)+(plate*(1-am)+near*am)*z
r=np.where((np.abs(r-near).max(2)<4)[...,None],near,r); cv2.imwrite(O+'S6-3-05.png',r.round().clip(0,255).astype(np.uint8)); sn2=shadow(r.astype(np.float32),an); print('05 after: shadow px',int(sn2.sum()),'offset',dx,dy,'= %.2f %% of the width'%(100*np.hypot(dx,dy)/W))
d=np.abs(r-near).max(2)>3; ys,xs=np.nonzero(d); print('05 changed inside',xs.min(),ys.min(),xs.max(),ys.max())
