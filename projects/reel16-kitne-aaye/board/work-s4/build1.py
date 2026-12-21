# shot S4-1: room plate, him, hands corner as layers; faces = eyes/brows/mouth only
from lib4 import *
B=L('B1'); V=load(D+'v1.png'); H,W=B.shape[:2]
PAL=np.array([(252,178,118),(232,170,127),(205,130,85),(43,39,78),(28,38,85),(18,24,58),(30,28,55),(24,24,28),(45,45,55),(36,36,46),(246,190,40),(215,160,30),(120,118,120),(150,148,150),(66,64,68)],np.float32)
def boy(a,tol=34): return np.sqrt(((a[:,:,None]-PAL[None,None])**2).sum(-1)).min(-1)<tol
def him(src,plate,box,excl=(),close=9):
    d=(np.abs(src-plate).max(2)>30)&boy(src)&(box_mask(src.shape,boxpx(src.shape,[box]),0)>0)
    for x0,y0,x1,y1 in excl: d[y0:y1,x0:x1]=False
    m=cv2.morphologyEx(d.astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((close,close),np.uint8))
    n,l,s,_=cv2.connectedComponentsWithStats(m,8); m=(l==1+np.argmax(s[1:,4])).astype(np.uint8)
    # fill only small holes (seams), never the gaps between arm and body or the legs
    n,l,s,_=cv2.connectedComponentsWithStats(1-m,4)
    for i in range(1,n):
        if s[i,4]<260: m[l==i]=1
    return cv2.GaussianBlur(cv2.dilate(m,np.ones((3,3),np.uint8)).astype(np.float32),(3,3),.7)
def corner_mask(a,plate): return a
CORNER=(545,1330,941,1672)
v=cv2.GaussianBlur(V,(0,0),2.2); v=reg(B,v,[(170,120,620,1580),(470,1200,941,1672)]); v=lowmatch(B,v,[(170,120,620,1580),(470,1200,941,1672)])
m=box_mask(B.shape,boxpx(B.shape,[(175,120,640,1600)]),14)
c=np.zeros((H,W),np.float32); cv2.fillPoly(c,[np.array([[545,1430],[600,1440],[941,1100],[941,1672],[500,1672],[530,1560],[552,1520]],np.int32)],1); m*=1-c
plate=paste(B,v,m)
if os.path.exists(D+'e1-sit2.png'):
    w=reg(B,'e1-sit2',[(170,120,900,1672)]); w=lowmatch(B,w,[(170,120,900,1672)]); k=np.zeros((H,W),np.float32); k[40:470,120:690]=1; plate=paste(plate,w,cv2.GaussianBlur(k,(0,0),12))
def rgba(img,m,p): cv2.imwrite(D+'layers/'+p,np.dstack([np.clip(img,0,255)[...,::-1],m*255]).astype(np.uint8))
if __name__=='__main__':
    save(plate,D+'layers/S41-room-knit.png'); O={'S4-1-ask':B}
    box=[(500,1190,941,1672)]
    for k,n in (('S4-1-park','e1-park'),('S4-1-ballmid','e1-ballmid'),('S4-1-balldown','e1-balldown')):
        if not os.path.exists(D+n+'.png'): print('missing',n); continue
        e=lowmatch(B,reg(B,n,box),[(170,120,560,1600)],s=40); m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[np.array([[640,1195],[941,1195],[941,1672],[440,1672],[505,1575],[515,1400],[640,1330]],np.int32)],1)
        m=cv2.GaussianBlur(m.astype(np.float32),(0,0),4); m[:,:-1]*=1; O[k]=paste(B,e,m)
        if k.endswith('balldown'): P2=paste(plate,e,m); save(P2,D+'layers/S41-room-balldown.png')
    if 'S4-1-balldown' in O:
        hole=[(200,480,880,1600),(470,1200,941,1672)]; s=lowmatch(B,reg(B,'e1-sit2',hole),hole)
        # him alone, cut along his own ink line (grabCut), over the locked room; her hands and wool stay on top
        F=1.6714; pq=lambda P:np.array([[x*F,y*F] for x,y in P],np.int32); g=np.full((H,W),cv2.GC_BGD,np.uint8)
        cv2.fillPoly(g,[pq([(222,370),(250,325),(300,312),(360,325),(392,370),(385,440),(420,480),(445,570),(470,680),(520,745),(505,768),(450,735),(425,640),(420,690),(375,745),(355,790),(368,870),(345,950),(290,945),(280,900),(200,928),(196,890),(240,870),(205,790),(196,730),(225,690),(222,650),(190,735),(150,730),(150,660),(190,570),(195,540),(215,470),(255,450)])],cv2.GC_PR_FGD)
        fg=[[(262,360),(340,345),(370,400),(355,450),(300,470),(270,440)],[(240,490),(290,480),(350,470),(390,520),(405,600),(400,645),(310,640),(280,560),(225,545)],[(290,665),(405,665),(330,730),(300,735),(320,860),(300,880),(258,870),(222,770),(220,730)],[(335,735),(350,860),(325,880),(300,750)],[(210,580),(225,580),(185,680),(178,680)],[(415,610),(428,610),(455,690),(480,720),(450,710)],[(225,905),(280,898),(275,905),(230,912)],[(310,915),(325,905),(325,930),(312,930)]]
        for P in fg: cv2.fillPoly(g,[pq(P)],cv2.GC_FGD)
        u=np.clip(s,0,255).astype(np.uint8)[...,::-1].copy(); cv2.grabCut(u,g,None,np.zeros((1,65)),np.zeros((1,65)),6,cv2.GC_INIT_WITH_MASK)
        h=((g==1)|(g==3)).astype(np.uint8); n,l,st,_=cv2.connectedComponentsWithStats(h,8); h=np.isin(l,[i for i in range(1,n) if st[i,4]>900]).astype(np.uint8)
        her=np.zeros((H,W),np.uint8); cv2.fillPoly(her,[np.array([[600,1500],[941,1450],[941,1672],[480,1672],[560,1590],[575,1540]],np.int32)],1); h[her>0]=0
        # beside her hand and needles, and round his pressing hand, the sitting drawing is taken whole (it holds the same hands and seat)
        z=np.zeros((H,W),np.uint8); cv2.fillPoly(z,[np.array([[505,1360],[612,1360],[612,1450],[612,1500],[585,1545],[548,1575],[505,1590]],np.int32)],1); cv2.fillPoly(z,[np.array([[318,1500],[505,1470],[505,1590],[318,1590]],np.int32)],1); z1=cv2.GaussianBlur(z.astype(np.float32),(0,0),2)
        z=np.zeros((H,W),np.uint8); cv2.fillPoly(z,[np.array([[742,1150],[800,1110],[850,1170],[890,1240],[890,1290],[790,1300],[735,1235]],np.int32)],1); z2=cv2.GaussianBlur(z.astype(np.float32),(0,0),6)
        m=cv2.GaussianBlur(h.astype(np.float32),(3,3),.7); sh=np.zeros((H,W),np.float32); sh=cv2.GaussianBlur(sh,(0,0),7)*(1-(her>0))
        O['S4-1-sit']=paste(P2*(1-sh[...,None]),s,np.maximum(np.maximum(m,z1),z2)); rgba(s,m,'S41-him-sit.png')
    for k in O: save(O[k],D+'out/'+k+'.png')
    sheet([plate]+[O[k] for k in O],'a.png',900)
    sheet([P2,s,O['S4-1-sit']],'b.png',1000)
