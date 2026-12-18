from guides2 import *
p552=rd('in/p552.png'); C,Dd,Bx=(141,740,941,1540),(0,731,941,1672),(280,620,940,1280)
def grow(d,coarse,t=16,cl=13,small=150):
    c=((ga(d,.8)>t)&(coarse>0)).astype(np.uint8); c=cv2.morphologyEx(c,cv2.MORPH_CLOSE,EL(cl)); n,l,s,_=cv2.connectedComponentsWithStats(c); c=np.isin(l,[k for k in range(1,n) if s[k,4]>small]).astype(np.uint8)
    n,l,s,_=cv2.connectedComponentsWithStats(1-c,connectivity=4); c[np.isin(l,[k for k in range(1,n) if s[k,4]<4000])]=1; return cv2.dilate(c,EL(5))*(coarse>0)
def hands(r,B,coarse):
    """inside the bat's outline: where the drawing shows a hand and not the bat"""
    c,m,_=B; w=(m>.95)&(coarse==0); wood=w&(c[...,2]>c[...,0]+40); blue=w&(c[...,0]>c[...,2]+15); o=r.copy()
    off=np.median((c-r)[wood],0); q=ga(np.abs(r+off-c).max(2),.8); q2=ga(np.abs(r-c).max(2),.8); isw=cv2.dilate((c[...,2]>c[...,0]+25).astype(np.uint8),EL(3)); q=np.where(isw>0,np.minimum(q,q2),q2)
    h=((q>26)&(coarse>0)&(m>.02)).astype(np.uint8); h=cv2.morphologyEx(h,cv2.MORPH_OPEN,EL(3)); h=cv2.morphologyEx(h,cv2.MORPH_CLOSE,EL(9)); n,l,s,_=cv2.connectedComponentsWithStats(h); h=np.isin(l,[k for k in range(1,n) if s[k,4]>120]).astype(np.uint8)
    n,l,s,_=cv2.connectedComponentsWithStats(1-h,connectivity=4); h[np.isin(l,[k for k in range(1,n) if s[k,4]<600])]=1; return ga(cv2.dilate(h,EL(3)),.6)
SKIN=None
def match(r,plate,box,boy=True):
    """colours of the drawing to the plate: slow, local shift from everything that did not change; skin gets its own shift"""
    x,y,X,Y=box; d=plate-r; k=(np.abs(d).max(2)<24).astype(np.float32); k[:y]=k[Y:]=0; k[:,:x]=k[:,X:]=0; w=ga(k,22)[:,:,None]+1e-3; low=ga(d*k[:,:,None],22)/w; es=np.exp(-((r-np.array([90,156,248.]))**2).sum(2)/(2*42**2))[:,:,None]; es=np.maximum(es,np.exp(-((r-np.array([62,118,210.]))**2).sum(2)/(2*26**2))[:,:,None]); o=r+low*np.clip(w*4,0,1)*(1-es)
    if not boy: return r+low*np.clip(w*4,0,1)
    lit=lambda q:np.abs(q-np.array([98,158,250.])).max(2)<26
    m=lit(o); m[:y+150]=0; m[:,:430]=0; sk=np.array([88,154,249.]) if SKIN is None else SKIN; c=np.median(o[m],0); e=np.exp(-((o-c)**2).sum(2)/(2*38**2))[:,:,None]; print('   skin',c.round(),'->',np.round(sk)); return o+(sk-c)*e
def still04(src,k,plate,box,moving,z,hz,f=5,tips=None):
    r=match(reg(src,plate,box,1-poly(*moving),src),plate,box)
    if k=='lift': z=z.copy(); z[:752]=0
    if tips: r=zone(r,match(reg(tips[0],plate,box,1-poly(*moving),tips[0]),plate,box),poly(tips[1]),1.5)
    im=zone(plate,r,z,f); B=bat.at(*POSE[k]); return overbat(im,B,poly(*hz))
def handle(k,w=34,up=26):
    """B2: the whole handle above the fist as it is drawn (one line), not the cut-out: corridor round the axis of POSE[k], from the blade's end to past the top"""
    top,deg=np.array(POSE[k][0],float),POSE[k][1]; toe=bat.at(*POSE[k])[2]; a=(toe-top)/np.hypot(*(toe-top)); n=np.array([-a[1],a[0]]); p,q=top-a*up,top+a*250; return [tuple(p+n*w),tuple(q+n*w),tuple(q-n*w),tuple(p-n*w)]
def wallfix(i):
    """B1: the almirah ends at x 503; what shows of it right of the bat becomes wall (ink and edges keep their darkness)"""
    z=ga(poly([(512,780),(560,780),(560,985),(512,985)],[(512,1040),(552,1040),(552,1140),(512,1140)]),.6); b,g,r=[ga(i[...,k],.5) for k in range(3)]
    w=np.clip((r-b-18)/14,0,1)*np.clip((34-(r-g))/10,0,1)*np.clip((190-r)/15,0,1)*z; ol=np.median(i[(w>.9)&(r>95)],0); wall=np.median(E[800:890,509:514].reshape(-1,3),0); print('olive',ol,'wall',wall,'px',int((w>.5).sum())); return i*(1+(wall/ol-1)*w[:,:,None])
BOY=[(432,820),(470,806),(941,806),(941,1345),(432,1345)]
OUT_=dict(); TIPS=[(338,1150),(440,1150),(440,1292),(338,1292)]
def build():
    global SKIN; O=OUT_; m=np.zeros((H,Wd),bool); m[1090:1250,560:800]=1; m&=np.abs(P-np.array([98,158,250.])).max(2)<30; SKIN=np.median(P[m],0); print('plate skin',SKIN)
    mv=[[(270,890),(800,890),(940,1050),(940,1320),(400,1320),(270,1130)]]
    for n,s in (('take1','take1b'),('take2','take2b')):
        O[n]=still04(f'out/{s}.png','take',P,C,mv,poly(BOY,[(292,1000),(440,960),(440,1345),(330,1112),(292,1112)]),[[(519,870),(690,870),(690,1040),(519,1040)],[(335,985),(470,985),(470,1110),(335,1110)],[(140,1015),(290,1015),(290,1100),(140,1100)]])
    mv=[[(0,900),(860,880),(940,1050),(940,1320),(640,1320),(640,1672),(60,1672),(60,1100),(0,1090)],[(480,725),(620,725),(620,900),(480,900)]]
    CB=zone(E,match(reg('out/standd.png',E,Dd,1-poly(*mv),'girl side'),E,Dd,False),poly([(0,885),(445,885),(445,1172),(330,1172),(330,1200),(80,1200),(50,1100),(0,1100)]),4)
    for k,s,hz,ex in (('s30','s30c',[[(464,960),(480,925),(640,925),(640,1100),(505,1100),(464,1035)],[(345,1100),(475,1085),(475,1235),(345,1235)]],[[(340,1120),(480,1080),(480,1345),(400,1260),(340,1240)]]),
                   ('s62','s62a',[[(420,1000),(580,1000),(580,1180),(425,1170)],[(340,1150),(432,1150),(432,1290),(340,1290)]],[TIPS]),
                   ('stand','standd',[[(425,1015),(580,1015),(580,1190),(432,1160)],[(335,1160),(430,1160),(430,1295),(335,1295)]],[[(322,1628),(420,1640),(420,1672),(322,1672)],TIPS]),
                   ('lift','liftb',[[(425,910),(580,910),(580,1070),(425,1055)],[(380,1070),(452,1070),(452,1238),(380,1238)]],[[(385,1070),(450,1070),(450,1240),(385,1240)]])):
        bm=(bat.at(*POSE[k])[1]>.01).astype(np.uint8); wide=cv2.dilate(bm,EL(29 if k!='s30' else 9)); wide[1150 if k!='s30' else 1672:]=0; tl=cv2.findContours(np.maximum(wide,bm),0,2)[0][0][:,0]
        O[k]=still04(f'out/{s}.png',k,CB,Dd,mv,poly(BOY,tl,*ex),hz+[handle(k,up=-30 if k=='lift' else 26)],3.5,('out/lifta.png',[(380,1068),(447,1068),(447,1238),(380,1238)]) if k=='lift' else None)
    O['lift']=wallfix(O['lift'])
    mv=[[(330,760),(560,760),(860,930),(860,1300),(480,1300),(480,1180),(330,1180)]]; co=[[(384,772),(480,772),(560,905),(600,958),(735,985),(745,960),(800,975),(862,960),(862,1280),(590,1280),(560,1180),(384,1180)]]
    for n,s in (('hold','holdb'),('slip','slipb')):
        r=reg(f'out/{s}.png',p552,Bx,1-poly(*mv),s); gz=grow(np.abs(r-p552).max(2),poly(*co)); O[n]=room(zone(p552,r,gz,1.4),r)
        if n=='hold':
            for q,f in (('hold0','p537'),('hold1','p545')): b=rd(f'in/{f}.png'); k=(np.abs(O['hold']-p552).max(2)>1.5).astype(np.uint8)*(1-poly([(330,690),(403,690),(403,786),(330,786)])); O[q]=zone(b,O['hold'],cv2.dilate(k,EL(3)),.8)
    from a1 import farback; O['slip']=farback(O['hold'],O['slip'])
    for n,s in (('slip2','slip2d'),('slip3','slip2b')): O[n]=mid(f'out/{s}.png',O['slip'])
    for n,i in O.items(): S(f'out/F-{n}.png',i)
PZ=[(472,735),(735,735),(735,885),(622,885),(606,889),(570,902),(528,938),(500,964),(472,985)]
def room(o,r):
    """Papa's clothes beside the arm and everything behind the boy's back: always the r4 plate, never the drawing"""
    sk=((r[...,2]>185)&(r[...,2]-r[...,0]>88)&(r[...,1]-r[...,0]<92)&(r[...,2]-r[...,1]>66)).astype(np.uint8); sk=cv2.morphologyEx(sk,cv2.MORPH_OPEN,EL(7)); n,l,s,c=cv2.connectedComponentsWithStats(sk); arm=np.zeros((H,Wd),np.uint8)
    for k in range(1,n):
        if s[k,4]>2500 and s[k,0]<480 and s[k,0]+s[k,2]>540: arm|=(l==k).astype(np.uint8)
    assert arm.sum()>8000,'near arm not found'; arm=cv2.dilate(cv2.morphologyEx(arm,cv2.MORPH_CLOSE,EL(9)),EL(13)); b=poly(PZ)*(1-arm); b[:,806:]=1; b[:735]=0; m=ga(b,1.)[:,:,None]; return o*(1-m)+p552*m
def mid(src,slip):
    """A2: the hand on its way down the blade, set on `slip`: only arm, hand, sleeves and what they uncover; the collar stays"""
    mv=[[(330,850),(480,850),(700,930),(860,950),(860,1300),(480,1300),(480,1180),(330,1180)]]; r=reg(src,slip,Bx,1-poly(*mv),src)
    co=poly([(384,858),(470,858),(560,930),(640,975),(735,985),(745,960),(800,975),(862,960),(862,1280),(590,1280),(560,1200),(384,1180)],[(540,893),(640,893),(700,952),(738,962),(738,1000),(540,1000)])
    col=((slip[...,2]>190)&(slip[...,0]<90)).astype(np.uint8)*poly([(615,870),(760,870),(760,975),(615,975)]); z=grow(np.abs(r-slip).max(2),co,18,9)*(1-cv2.dilate(cv2.morphologyEx(col,cv2.MORPH_CLOSE,EL(7)),EL(7))); return room(zone(slip,r,z,1.3),r)
Z=dict(take1=(270,860,750,1180),take2=(270,860,750,1180),s30=(330,900,810,1220),s62=(320,980,800,1300),stand=(320,1010,800,1330),lift=(330,900,810,1220),hold=(340,660,660,873),slip=(340,760,660,973))
Z.update(slip2=(340,830,680,1057),slip3=(340,880,680,1107),hold0=Z['hold'],hold1=Z['hold'])
SHEET=[('take1','495  open, about to take it'),('take2','501  closed on the lower handle'),('s30','537  turning, 30 deg'),('s62','540  turning, 62 deg'),('stand','543  stands, toe on the rug'),('lift','561  lifted a hand\'s width'),('hold0','567  Papa\'s hand open, boy holds'),('hold1','574  Papa\'s fingers close'),('hold','578  both hold it'),('slip','582  the boy lets go'),('slip2','585  the hand slides down'),('slip3','587  lower still'),('r4','588  = r4 558')]
def sheet():
    O=dict(OUT_); O['r4']=rd('in/p558.png'); Z['r4']=(340,800,740,1067); R=[]
    for k,t in SHEET:
        a=cv2.resize(O[k],(540,960),interpolation=cv2.INTER_AREA); b=Z[k]; z=cv2.resize(O[k][b[1]:b[3],b[0]:b[2]],(1440,960),interpolation=cv2.INTER_CUBIC); c=side(a,np.full((960,12,3),255.),z)
        h=np.full((54,c.shape[1],3),255,np.uint8); cv2.putText(h,f'{t}   ({k})',(10,38),0,1.05,(0,0,0),2,cv2.LINE_AA); R.append(np.vstack([h,c]))
    if len(R)%2: R.append(np.full_like(R[0],255))
    cv2.imwrite('stills-sheet.png',np.vstack([np.hstack(R[i:i+2]) for i in range(0,len(R),2)]))
if __name__=='__main__': build(); sheet()
