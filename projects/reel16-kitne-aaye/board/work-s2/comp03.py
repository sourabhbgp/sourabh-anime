"""S2-03 from layers. layers/03-room, 03-boy, 03-book (book + hand, in front of the table), 03-table, 03-cup"""
from key import *
import sys
DY,Z,TY=45,1.12,1285
r=cv2.imread(F+'S2-hall-left.png').astype(np.float32)
tb=np.array([[62,1029],[438,1029],[760,1672],[-400,1672]],np.int32); tm=np.zeros(r.shape[:2],np.uint8); cv2.fillPoly(tm,[tb],1); tm=cv2.dilate(tm,np.ones((7,7),np.uint8)); r[tm>0]=(96,150,232)   # the plate's own table: here it is in front of him, so rug behind
room=cv2.GaussianBlur(cv2.warpAffine(r,np.float32([[Z,0,166-155*Z],[0,Z,166-355*Z]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE),(0,0),2.2); wr('layers/03-room.png',room)
t=cv2.imread(F+'S2-hall-right.png').astype(np.float32); wood=cv2.resize(t[1206:1560,170:780],(W,H-TY),interpolation=cv2.INTER_CUBIC); tab=np.zeros((H,W,4),np.float32); tab[TY:,:,:3]=wood; tab[TY:,:,3]=255; tab[TY-3:TY+1,:,:3]=(22,28,40); tab[TY-3:TY+1,:,3]=255
k=key(rd(sys.argv[1] if len(sys.argv)>1 else 'S2-03-green.png')); k=cv2.warpAffine(k,np.float32([[1,0,0],[0,1,DY]]),(W,H))
# hand, forearm and book in front of the table: polygon round them (picture coordinates before the shift)
pg=np.array([[0,1178],[110,1180],[262,1166],[330,1185],[375,1188],[380,1212],[480,1310],[480,1400],[170,1400],[90,1275],[0,1292]],np.int32)+[0,DY]; m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[pg],1); bk=k.copy(); bk[:,:,3]*=m
wr('layers/03-boy.png',k); wr('layers/03-book.png',bk)
sh=np.zeros((H,W),np.float32); cv2.fillPoly(sh,[np.array([[95,1275],[200,1400],[478,1366],[500,1380],[215,1418],[80,1290]],np.int32)+[0,DY]],1.); cv2.fillPoly(sh,[np.array([[0,1284],[110,1272],[125,1290],[0,1302]],np.int32)+[0,DY]],1.); sh=cv2.GaussianBlur(sh,(0,0),4)*.45
# cup seen from Mummy's side: handle to picture LEFT, the chip is on the far side (painted out), soft
c,d,m_=flat('S2-cup',(560,300,1042,664)); n_,lb,st,_=cv2.connectedComponentsWithStats(((d==0)&(m_>0)).astype(np.uint8)); d=(m_>0).astype(np.uint8); d[lb==1+st[1:,4].argmax()]=0   # only the hole of the handle stays open

chip=np.zeros(d.shape,np.uint8); cv2.circle(chip,(268,112),19,1,-1); c[(chip>0)&(np.arange(c.shape[0])[:,None]>97)]=c[130,268]
hole=d; s=.88; a=cv2.GaussianBlur((hole*255).astype(np.float32),(0,0),.8); cu=cv2.resize(np.dstack([c*np.array([.80,.90,.98],np.float32),a])[:,::-1],None,fx=s,fy=s,interpolation=cv2.INTER_AREA); h,w=cu.shape[:2]; cx=int(.73*W-(w-188*s)); cy=1085
cup=np.zeros((H,W,4),np.float32); X=min(W,cx+w); cup[cy:cy+h,cx:X]=cu[:,:X-cx]; cup=blur(cup,1.8); wr('layers/03-cup.png',cup)
cs=np.zeros((H,W),np.float32); cv2.ellipse(cs,(int(.73*W)+16,cy+h-9),(int(120*s/.8),15),0,0,360,1.,-1); cs=cv2.GaussianBlur(cs,(0,0),7)*.5
tab[:,:,:3]*=(1-np.maximum(sh,cs))[:,:,None]; wr('layers/03-table.png',tab)
o=over(over(over(over(room,k),tab),bk),cup); wr('comp-03.png',o)
