"""S1-04 r6 stills: r5's plates and bat; his arm, her arm and the bat from the new drawings"""
from poses import *; import final as ff
m=np.zeros((H,Wd),bool); m[1090:1250,560:800]=1; m&=np.abs(P-np.array([98,158,250.])).max(2)<30; ff.SKIN=np.median(P[m],0)
OUT=lambda n:N+f'out/{n}.png'; W6=lambda n,i:S(N+f'out/F-{n}.png',i); TK=F('take2'); ST_=F('stand'); X={}
def skinmask(r,z,keep=300,d=9):
    """hands and arms in the drawing with their ink, as the zone where the drawing stays over the cut-out bat"""
    k=cv2.morphologyEx(skin(r),cv2.MORPH_OPEN,EL(5))*z; n,l,s,_=cv2.connectedComponentsWithStats(k); k=np.isin(l,[i for i in range(1,n) if s[i,4]>keep]).astype(np.uint8); return cv2.dilate(cv2.morphologyEx(k,cv2.MORPH_CLOSE,EL(9)),EL(d))
# 1. the hand comes to the handle and closes: everything but the near arm is r5's closed still
mv=[[(440,880),(800,880),(941,1010),(941,1370),(480,1370),(440,1000)]]; NEAR=poly([(448,905),(512,872),(700,872),(800,960),(935,1000),(941,1362),(505,1362),(505,1105),(470,1060)])
for n in ('r1b','r2c','c1c','c2c'):
    r=match(reg(OUT(n),TK,Dd,1-poly(*mv),n),TK,(141,740,941,1540)); z=grow(np.abs(r-TK).max(2),NEAR,18,11,200); im=zone(TK,r,z,1.4); o=overbat(im,bat.at(*POSE['take']),skinmask(r,NEAR)); zz=cv2.dilate(z,EL(5)); X[n]=zone(TK,o,zz,1.)
# 2. the frock with her arm on its way down
mvT=[[(0,900),(860,880),(940,1050),(940,1320),(640,1320),(640,1672),(60,1672),(60,1100),(0,1090)],[(480,725),(620,725),(620,900),(480,900)]]
CB=zone(E,match(reg(R5+'out/standd.png',E,Dd,1-poly(*mvT),'girl side'),E,Dd,False),poly([(0,885),(445,885),(445,1172),(330,1172),(330,1200),(80,1200),(50,1100),(0,1100)]),4)
GZ=poly([(40,850),(200,850),(200,1000),(318,1060),(318,1350),(40,1350)]); HER={0:CB}
def arms(q):
    k=cv2.morphologyEx(skin(q),cv2.MORPH_OPEN,EL(5))*GZ; n,l,s_,_=cv2.connectedComponentsWithStats(k); return np.isin(l,[i for i in range(1,n) if s_[i,4]>600]).astype(np.uint8)
RH={k:match(reg(OUT(f'h{k}'),ST_,Dd,1-GZ,f'h{k}'),ST_,(0,740,420,1400),False) for k in (1,2,3)}
HER[3]=zone(CB,RH[3],grow(np.abs(RH[3]-ST_).max(2),GZ,16,11,200),1.4)
HER[1]=zone(CB,RH[1],grow(np.abs(RH[1]-ST_).max(2),GZ,16,11,200),1.4)
for k in (2,): z=cv2.dilate(cv2.morphologyEx(np.maximum(arms(RH[k]),arms(HER[3])),cv2.MORPH_CLOSE,EL(15)),EL(9)); HER[k]=zone(HER[3],RH[k],z,1.2)
for k in HER: X[f'her{k}']=HER[k]
def fit(k,r):
    """the rigid bat laid on the bat of the drawing: best place and angle near the guide's"""
    sk=cv2.dilate(skin(r),EL(9)); g=ga(r,1.2)
    def cost(p):
        c,m,_=bat.at((p[0],p[1]),p[2]); w=(m>.5)&(sk==0); e=cv2.dilate((m>.5).astype(np.uint8),EL(13)).astype(bool)&(m<.5)&(sk==0); d=np.abs(ga(c,1.2)-g).max(2); return np.minimum(d[w],60).mean()
    p=np.array([*POSE[k][0],POSE[k][1]],float); b=cost(p); b0=b
    if b>14:
        pv=np.array(POSE[k][0])+0; C_=[np.array([pv[0]+x,pv[1]+y,p[2]+a]) for a in (-3,0,3,6) for x in (-30,-15,0,15) for y in (-15,0,15,30)]; v=[cost(q) for q in C_]; p,b=C_[int(np.argmin(v))],min(v)
    for st_ in (np.array([8,8,1.5]),np.array([4,4,.8]),np.array([2,2,.4]),np.array([1,1,.2])):
        go=True
        while go:
            go=False
            for i in range(3):
                for s_ in (-1,1):
                    q=p.copy(); q[i]+=s_*st_[i]; c=cost(q)
                    if c<b-1e-3: p,b,go=q,c,True
    print('   fit',k,np.round([*POSE[k][0],POSE[k][1]],1),'->',p.round(1),'cost %.1f -> %.1f'%(b0,b)); POSE[k]=((p[0],p[1]),p[2])
# 3. the turn and the lift
def turn(k,src,her,ex=(),hz=(),up=26,tips=None,near_=True):
    if k in ('d6','d16','d46','d68','l1','l2'): fit(k,reg(src,CB,Dd,1-poly(*mvT),'fit'))
    bm=(bat.at(*POSE[k])[1]>.01).astype(np.uint8); low=POSE[k][1]<35; wide=cv2.dilate(bm,EL(9 if low else 29)); wide[1672 if low else 1150:]=0; tl=cv2.findContours(np.maximum(wide,bm),0,2)[0][0][:,0]
    box=Dd; plate=HER[her]; r=match(reg(src,CB,box,1-poly(*mvT),src.split('/')[-1]),CB,box); z=poly(BOY,tl,*ex)
    if 'lift'==k: z[:752]=0
    if k in ('d6','d16','d46','d68','l1','l2'):          # wood and bat line of the drawing outside the cut-out bat: the clean frock and floor instead
        w=(r[...,2]>140)&(r[...,2]-r[...,1]<62)&(r[...,2]-r[...,0]>38)&(bm==0); w[:,446:]=0; w=cv2.morphologyEx(w.astype(np.uint8),cv2.MORPH_OPEN,EL(3)); sk=cv2.dilate(cv2.morphologyEx(skin(r),cv2.MORPH_OPEN,EL(7)),EL(7)); z=z*(1-cv2.dilate(w,EL(11))*(cv2.dilate(bm,EL(41))>0)*(1-sk))
    if tips: r=zone(r,match(reg(tips[0],CB,box,1-poly(*mvT),'tips'),CB,box),poly(tips[1]),1.5)
    im=zone(plate,r,z,3.5); h=poly(*hz) if hz else skinmask(r,poly(BOY,[(330,1000),(470,1000),(470,1330),(330,1330)]),d=5 if k in ('l1','l2') else 9); h=np.maximum(h,poly(handle(k,up=up))); return overbat(im,bat.at(*POSE[k]),h)
X['d6']=turn('d6',OUT('d6'),0,[[(340,1000),(480,1000),(480,1345),(400,1250),(340,1120)]])
X['d16']=turn('d16',OUT('d16b'),0,[[(340,1040),(480,1040),(480,1345),(400,1260),(340,1180)]])
X['s30']=turn('s30',R5+'out/s30c.png',1,[[(340,1120),(480,1080),(480,1345),(400,1260),(340,1240)]],[[(464,960),(480,925),(640,925),(640,1100),(505,1100),(464,1035)],[(345,1100),(475,1085),(475,1235),(345,1235)]])
X['d46']=turn('d46',OUT('d46b'),1,[[(380,1080),(480,1080),(480,1345),(400,1300)]])
X['s62']=turn('s62',R5+'out/s62a.png',2,[TIPS],[[(420,1000),(580,1000),(580,1180),(425,1170)],[(340,1150),(432,1150),(432,1290),(340,1290)]])
X['d68']=turn('d68',OUT('d68'),2,[TIPS])
X['stand']=turn('stand',R5+'out/standd.png',3,[[(322,1628),(420,1640),(420,1672),(322,1672)],TIPS],[[(425,1015),(580,1015),(580,1190),(432,1160)],[(335,1160),(430,1160),(430,1295),(335,1295)]])
for k in ('l1','l2'): X[k]=wallfix(turn(k,OUT({'l1':'l1','l2':'l2b'}[k]),3,[[(345,1080),(440,1080),(440,1280),(345,1280)]],up=10 if k=='l1' else -10))
X['lift']=wallfix(turn('lift',R5+'out/liftb.png',3,[[(385,1070),(450,1070),(450,1240),(385,1240)]],[[(425,910),(580,910),(580,1070),(425,1055)],[(380,1070),(452,1070),(452,1238),(380,1238)]],-30,(R5+'out/lifta.png',[(380,1068),(447,1068),(447,1238),(380,1238)])))
for n,i in X.items(): W6(n,i)
