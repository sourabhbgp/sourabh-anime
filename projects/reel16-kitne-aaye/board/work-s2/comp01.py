"""S2-01 from layers (bottom to top): 01-room, 01-body-a | 01-body-b, 01-table, 01-cup, 01-hands-a | 01-hands-b, 01-papa | 01-papa-curl."""
from key import *
TE=1216
HANDS_B=[[(0,1150),(205,1150),(218,1200),(250,1250),(263,1288),(318,1322),(324,1345),(324,1420),(0,1420)],[(941,1150),(760,1150),(746,1195),(716,1240),(700,1262),(688,1288),(640,1325),(634,1345),(640,1420),(941,1420)]]
pl=rd('plate-01.png')[:,:,:3]; tab=np.zeros((H,W,4),np.float32); tab[TE-3:,:,:3]=pl[TE-3:]; tab[TE-3:,:,3]=255
room=pl.copy(); room[TE-6:]=room[TE-7:TE-6]; wr('layers/01-room.png',room)
# the cup: the approved one, warmed to the lamp; same place for every state and for scene 8
c,d,m_=flat('S2-cup',(560,300,1042,664)); n_,lb,st,_=cv2.connectedComponentsWithStats(((d==0)&(m_>0)).astype(np.uint8)); d=(m_>0).astype(np.uint8); d[lb==1+st[1:,4].argmax()]=0
s=316/376; a=cv2.GaussianBlur((cv2.erode(d,np.ones((3,3),np.uint8))*255).astype(np.float32),(0,0),.8); cu=cv2.resize(np.dstack([c*np.array([.86,.94,1.0],np.float32),a]),None,fx=s,fy=s,interpolation=cv2.INTER_AREA); h,w=cu.shape[:2]; cx,cy=490-int(188*s),1020
cup=np.zeros((H,W,4),np.float32); cup[cy:cy+h,cx:cx+w]=cu; wr('layers/01-cup.png',cup)
cs=np.zeros((H,W),np.float32); cv2.ellipse(cs,(505,cy+h-12),(125,13),0,0,360,1.,-1); cs=cv2.GaussianBlur(cs,(0,0),7)*.5; tab[:,:,:3]*=(1-cs)[:,:,None]; wr('layers/01-table.png',tab)
A=key(rd('g-01a-body.png')); wr('layers/01-body-a.png',A)
ha=key(rd('g-01a-hands.png')); wr('layers/01-hands-a.png',ha)
# b sits back from the cup: 6 % smaller round the table line
k=.94; G=rd('g-01b.png'); G=cv2.copyMakeBorder(G,0,0,40,40,cv2.BORDER_REPLICATE); 
yy=np.arange(G.shape[0],dtype=np.float32)
for i in range(1,41):   # right sleeve: its outline goes on falling beyond the old frame edge
    sh=2.6*i*np.clip((1120-yy)/160,0,1); src=np.clip(yy-sh,0,G.shape[0]-1).astype(int); G[:,40+W-1+i]=G[src,40+W-1]
gk=key(G)
M=np.float32([[k,0,490*(1-k)-40*k],[0,k,1300*(1-k)]]); B0=cv2.warpAffine(gk,M,(W,H),flags=cv2.INTER_AREA)
p=key(cv2.imread('S2-01p.png').astype(np.float32)); q=key(cv2.imread('p-curl.png').astype(np.float32))
def papa(l,s=.45,tip=(1224,575),to=(303,985)):
    return cv2.warpAffine(l,np.float32([[s,0,to[0]-tip[0]*s],[0,s,to[1]-tip[1]*s]]),(W,H),flags=cv2.INTER_AREA)
PA,PC=papa(p),papa(q); wr('layers/01-papa.png',PA); wr('layers/01-papa-curl.png',PC); wr('layers/01-body-b.png',B0)
# in front of the table: forearms and hands only (inside the ink line from sleeve to fingertips), not the saree
hm=np.zeros((H,W),np.uint8)
for pg in HANDS_B: cv2.fillPoly(hm,[np.array(pg,np.int32)],1)
sk=((B0[:,:,2]>190)&(B0[:,:,1]>110)&(B0[:,:,3]>200)).astype(np.uint8); sk=cv2.dilate(cv2.morphologyEx(sk,cv2.MORPH_OPEN,np.ones((5,5),np.uint8)),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(11,11)))
band=np.zeros((H,W),bool); band[TE-4:1252,195:775]=1; hm=np.where(band,sk,hm).astype(np.uint8); hm[1252:,195:775]=1   # beside the saree only skin and its ink line
hb=B0.copy(); hb[:,:,3]*=hm; hb[:TE-4,:,3]=0; wr('layers/01-hands-b.png',hb)
def shade(tab,l,dy=9,g=.38):
    a=cv2.GaussianBlur(cv2.warpAffine(l[:,:,3]/255,np.float32([[1,0,3],[0,1,dy]]),(W,H)),(0,0),5); t=tab.copy(); t[:,:,:3]*=(1-a*g)[:,:,None]; return t
ta,tb=shade(tab,ha),shade(tab,hb); wr('layers/01-table-a.png',ta); wr('layers/01-table-b.png',tb)
base=rd('S2-01a-t2.png'); EYE=patch(A,cv2.imread('f-01-oneeye.png'),(290,340,740,790),[[(.09,.32),(.46,.32),(.46,.64),(.09,.64)],[(.17,.71),(.83,.71),(.84,.90),(.72,.975),(.28,.975),(.16,.90)]]) ; EYE[:,:,3]*=A[:,:,3]/255; wr('layers/01-face-oneeye.png',EYE)
st=lambda body,t,h,*x:[over(over(over(over(room,body),t),cup),h)]
def build(body,t,h,hand=None,face=None):
    o=over(room,body); o=over(o,face) if face is not None else o; o=over(over(over(o,t),cup),h); return over(o,hand) if hand is not None else o
wr('comp-01open.png',over(over(over(room,ta),cup),ha)); wr('comp-01a.png',build(A,ta,ha)); wr('comp-01p.png',build(A,ta,ha,PA)); wr('comp-01eye.png',build(A,ta,ha,PA,EYE)); wr('comp-01curl.png',build(A,ta,ha,PC,EYE)); wr('comp-01b.png',build(B0,tb,hb,PA))
